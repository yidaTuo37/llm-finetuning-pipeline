#!/usr/bin/env python3
"""Prepare registered SFT and DPO datasets from the verified local assets."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
from functools import lru_cache
import hashlib
import heapq
import json
import math
from pathlib import Path
import random
import tempfile
import unicodedata
import zlib

import yaml

ROOT = Path(__file__).resolve().parents[1]
ROLE_MAP = {"system": "system", "user": "user", "human": "user",
            "assistant": "assistant", "gpt": "assistant", "bot": "assistant"}


def json_lines(handle, path):
    for number, line in enumerate(handle, 1):
        if not line.strip():
            continue
        try:
            yield json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{number}:{exc.colno}: {exc.msg}") from exc


def records(source, split=None):
    path = Path(source).expanduser()
    suffix = path.suffix.lower()
    if path.is_dir():
        files = sorted(p for p in path.iterdir() if p.suffix.lower() in {".json", ".jsonl"})
        if not files:
            raise ValueError(f"No JSON/JSONL inputs in {path}")
        for item in files:
            yield from records(str(item))
    elif suffix in {".json", ".jsonl"} or path.is_file() or path.is_absolute():
        with path.open(encoding="utf-8-sig") as handle:
            if suffix == ".jsonl":
                yield from json_lines(handle, path)
                return

            try:
                rows = json.load(handle)
            except json.JSONDecodeError as exc:
                # Some exports have a .json name but store one object per line.
                if exc.msg != "Extra data" or exc.lineno < 2 or not exc.doc.lstrip().startswith("{"):
                    raise ValueError(f"{path}:{exc.lineno}:{exc.colno}: {exc.msg}") from exc
            else:
                if isinstance(rows, dict):
                    rows = next((rows[key] for key in ("data", "records", "examples", "train")
                                 if isinstance(rows.get(key), list)), [rows])
                if not isinstance(rows, list):
                    raise ValueError(f"{path}: expected a JSON array or object")
                yield from rows
                return

            handle.seek(0)
            print(f"[data] {path}: reading line-delimited JSON", flush=True)
            yield from json_lines(handle, path)
    else:
        from datasets import load_dataset
        yield from load_dataset(source, split=split or "train")


def clean(value):
    if not isinstance(value, str):
        return ""
    return "".join(
        c for c in value.replace("\r\n", "\n").replace("\r", "\n")
        if c in "\t\n" or unicodedata.category(c) not in {"Cc", "Cf"}
    ).strip()


def normalize(row):
    if not isinstance(row, dict):
        return None
    raw = next((row[key] for key in ("conversations", "messages", "conversation")
                if row.get(key)), None)
    system = clean(row.get("system"))
    turns = []
    if raw is not None:
        if isinstance(raw, str):
            try:
                raw = json.loads(raw)
            except ValueError:
                return None
        if not isinstance(raw, list):
            return None
        for msg in raw:
            if not isinstance(msg, dict):
                return None
            role = ROLE_MAP.get(str(msg.get("from", msg.get("role", msg.get("speaker")))).strip().lower())
            value = clean(msg.get("value", msg.get("content", msg.get("text"))))
            if not value or role is None:
                return None
            if role == "system" and not turns:
                system = "\n".join(part for part in (system, value) if part)
            else:
                turns.append((role, value))
    else:
        history = row.get("history") or []
        if not isinstance(history, list):
            return None
        for pair in history:
            if not isinstance(pair, (list, tuple)) or len(pair) != 2:
                return None
            turns.extend((("user", clean(pair[0])), ("assistant", clean(pair[1]))))
        prompt = clean(row.get("instruction") or row.get("prompt") or row.get("question"))
        extra = clean(row.get("input") or row.get("context"))
        answer = clean(row.get("output") or row.get("response") or row.get("answer"))
        if not prompt or not answer:
            return None
        turns.extend((("user", "\n".join(filter(None, (prompt, extra)))), ("assistant", answer)))
    if not turns or len(turns) % 2 or any(
        role != ("user" if idx % 2 == 0 else "assistant") or not value
        for idx, (role, value) in enumerate(turns)
    ):
        return None
    return system, turns


def canonical(row):
    return json.dumps(row, ensure_ascii=False, separators=(",", ":"))


def output_row(row, fmt):
    system, turns = row
    if fmt == "sharegpt":
        return {"system": system, "conversations": [
            {"from": "human" if role == "user" else "gpt", "value": value}
            for role, value in turns
        ]}
    return {"system": system, "instruction": turns[-2][1], "input": "",
            "output": turns[-1][1],
            "history": [[turns[i][1], turns[i+1][1]] for i in range(0, len(turns)-2, 2)]}


@lru_cache(maxsize=128)
def shingles(text):
    text = " ".join(text.casefold().split())
    return {text[i:i+5] for i in range(max(1, len(text)-4))}


def near_deduplicate(rows):
    """Use a deterministic bottom-k MinHash sketch, then verify exact Jaccard."""
    index = defaultdict(list)
    kept = []
    for row in rows:
        text = canonical(row)
        grams = shingles(text)
        signature = heapq.nsmallest(32, {zlib.crc32(g.encode()) for g in grams})
        votes = Counter(item for gram in signature for item in index[gram])
        duplicate = False
        for item, overlap in votes.items():
            previous, size = kept[item]
            if overlap < min(4, len(signature)) or 10 * min(size, len(grams)) < 9 * max(size, len(grams)):
                continue
            intersection = len(grams & shingles(canonical(previous)))
            if 10 * intersection >= 9 * (len(grams) + size - intersection):
                duplicate = True
                break
        if not duplicate:
            for gram in signature:
                index[gram].append(len(kept))
            kept.append((row, len(grams)))
    return [row for row, _ in kept]


def token_stats(rows, model):
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(model, local_files_only=True)
    lengths = []
    for start in range(0, len(rows), 64):
        conversations = [
            ([{"role": "system", "content": system}] if system else []) +
            [{"role": role, "content": value} for role, value in turns]
            for system, turns in rows[start:start+64]
        ]
        encoded = tokenizer.apply_chat_template(
            conversations, tokenize=True, add_generation_prompt=False)
        lengths.extend(map(len, encoded))
    lengths.sort()
    return {"min": lengths[0], "max": lengths[-1], "mean": sum(lengths)/len(lengths),
            **{f"p{p}": lengths[math.ceil(p*len(lengths)/100)-1] for p in (50, 90, 99)}}


def write_json(path, value):
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=ROOT / "configs/asset_manifest.yaml")
    parser.add_argument("--input", nargs="+", help="Local JSON/JSONL path(s) or Hugging Face dataset ID(s)")
    parser.add_argument("--hf-split", default="train")
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--format", choices=("alpaca", "sharegpt"), default="sharegpt")
    parser.add_argument("--val-ratio", type=float, default=0.1)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--min-len", type=int, default=10)
    parser.add_argument("--max-len", type=int, default=8192)
    args = parser.parse_args()
    if not 0 < args.val_ratio < 1 or not 1 <= args.min_len <= args.max_len:
        parser.error("Invalid validation ratio or character limits.")
    assets = yaml.safe_load(args.manifest.read_text(encoding="utf-8-sig"))["assets"]
    sources = args.input or assets["ASSET_RAW_DATA"]["raw"]
    rng = random.Random(args.seed)
    counts = Counter()
    exact = {}
    raw = (row for source in sources for row in records(source, args.hf_split))
    if args.quick:
        # Reservoir sampling, with a full input count and no dependence on source ordering bias.
        sample = []
        for i, row in enumerate(raw):
            counts["input_count"] += 1
            pos = i if i < 100 else rng.randrange(i+1)
            if i < 100:
                sample.append(row)
            elif pos < 100:
                sample[pos] = row
        raw = iter(sample)
    for row in raw:
        counts["raw_count"] += 1
        normalized = normalize(row)
        if normalized is None:
            continue
        counts["after_null_filter"] += 1
        system, turns = normalized
        content = system + "".join(text for _, text in turns)
        if content.count("\ufffd") / max(1, len(content)) > 0.01:
            continue
        counts["after_encoding_filter"] += 1
        if not args.min_len <= len(content) <= args.max_len:
            continue
        counts["after_len_filter"] += 1
        digest = hashlib.sha256(canonical(normalized).encode()).hexdigest()
        exact.setdefault(digest, normalized)
    rows = near_deduplicate(exact.values())
    if len(rows) < 2:
        raise ValueError("Need at least two records after cleaning.")
    random.Random(args.seed).shuffle(rows)
    val_count = max(1, min(len(rows)-1, round(len(rows)*args.val_ratio)))
    val, train = rows[:val_count], rows[val_count:]
    dpo_asset = assets["ASSET_DPO_FINAL"]
    dpo = list(records(dpo_asset["train_dataset"]))
    if not dpo or any(not isinstance(row, dict) or not all(
        isinstance(row.get(key), str) and row[key].strip()
        for key in ("instruction", "chosen", "rejected")
    ) for row in dpo):
        raise ValueError("Invalid original Week 4 preference pairs.")
    dpo_total = len(dpo)
    if args.quick:
        dpo = random.Random(args.seed).sample(dpo, min(100, dpo_total))
    model = assets["ASSET_SFT_BEST"]["base_model_path_from_config"]
    stats = {key: counts[key] for key in ("raw_count", "after_null_filter",
                                          "after_encoding_filter", "after_len_filter")}
    stats.update(input_count=counts["input_count"] if args.quick else counts["raw_count"],
                 after_exact_dedup=len(exact), after_near_dedup=len(rows),
                 train_count=len(train), val_count=len(val), split_ratio_actual=len(val)/len(rows),
                 token_len_stats=token_stats(rows, model), format=args.format, seed=args.seed,
                 quick=args.quick, sources=sources, dpo_source_count=dpo_total, dpo_count=len(dpo),
                 min_chars=args.min_len, max_chars=args.max_len,
                 near_dedup="32 bottom-k CRC32 5-grams; exact Jaccard >= 0.90 for candidates",
                 generated_at=datetime.now(timezone.utc).isoformat())
    entries = {}
    for name in ("train", "val"):
        entry = {"file_name": f"{name}.json", "formatting": args.format}
        if args.format == "sharegpt":
            entry["columns"] = {"messages": "conversations", "system": "system"}
        else:
            entry["columns"] = {"prompt": "instruction", "query": "input", "response": "output",
                                "history": "history", "system": "system"}
        entries["sft_" + name] = entry
    entries["dpo_train"] = {
        "file_name": "dpo_train.json", "formatting": "alpaca", "ranking": True,
        "columns": {"prompt": "instruction", "query": "input",
                    "chosen": "chosen", "rejected": "rejected"},
    }
    output = args.output_dir or ROOT / "data/processed"
    if args.quick and args.output_dir is None:
        output /= "quick"
    output = output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as directory:
        temp = Path(directory)
        for name, value in (
            ("train.json", [output_row(row, args.format) for row in train]),
            ("val.json", [output_row(row, args.format) for row in val]),
            ("dpo_train.json", dpo), ("dataset_info.json", entries), ("data_stats.json", stats)
        ):
            write_json(temp / name, value)
        for path in temp.iterdir():
            path.replace(output / path.name)
    print(json.dumps(stats, ensure_ascii=False, indent=2))
    print(f"Output: {output}")


if __name__ == "__main__":
    main()
