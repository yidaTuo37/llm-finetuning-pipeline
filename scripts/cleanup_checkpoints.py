"""Plan or remove checkpoint directories and optimizer state under the project."""
import argparse
import json
from pathlib import Path
import re
import shutil
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
PROTECTED = ("sft_final", "dpo_final", "dpo_awq", "distill_0.5b_final")


def candidates(models):
    for relative in ("checkpoints", "smoke/checkpoints"):
        root = models / relative
        if not root.is_dir() or root.resolve() != root or not root.is_relative_to(models):
            continue
        for path in sorted(root.rglob("*")):
            if path.resolve() != path:
                continue
            if any(re.fullmatch(r"checkpoint-\d+", part) for part in path.relative_to(root).parts[:-1]):
                continue
            if path.is_dir() and re.fullmatch(r"checkpoint-\d+", path.name):
                yield path
            elif path.is_file() and path.name in {"optimizer.pt", "optimizer.bin", "scheduler.pt"}:
                yield path


def bytes_on_disk(path):
    if path.is_file():
        info = path.stat()
        return getattr(info, "st_blocks", (info.st_size + 511) // 512) * 512
    return sum(bytes_on_disk(item) for item in path.rglob("*") if item.is_file() and not item.is_symlink())


def verify_final(path, check_config=False):
    config = path / "config.json"
    if not config.is_file():
        raise ValueError(f"Missing model config: {config}")
    json.loads(config.read_text(encoding="utf-8"))
    if check_config:
        from transformers import AutoConfig
        AutoConfig.from_pretrained(path, local_files_only=True)
    index_files = sorted(path.glob("*.index.json"))
    candidates = []
    for index in index_files:
        mapping = json.loads(index.read_text(encoding="utf-8")).get("weight_map")
        if mapping:
            for name in set(mapping.values()):
                if Path(name).name != name:
                    raise ValueError(f"Invalid shard path in {index}")
                candidates.append(path / name)
    if not candidates:
        candidates = list(path.glob("*.safetensors")) + list(path.glob("pytorch_model*.bin"))
    if not candidates or any(not f.is_file() or f.stat().st_size == 0 for f in candidates):
        raise ValueError(f"Missing or empty weight files: {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--dry-run", action="store_true")
    action.add_argument("--execute", action="store_true")
    parser.add_argument("--verify-models", action="store_true")
    args = parser.parse_args()
    models = ROOT / "models"
    if models.resolve() != models:
        raise ValueError("Expected the project-local models directory")
    finals = [models / name for name in PROTECTED]
    protected = {path.resolve() for path in finals}
    if args.execute or args.verify_models:
        for path in finals:
            verify_final(path, check_config=True)
            print(f"Verified config and declared weight shards: {path.relative_to(ROOT)}")
    planned = []
    for path in candidates(models):
        target = path.resolve()
        if any(target.is_relative_to(p) or p.is_relative_to(target) for p in protected):
            raise ValueError(f"Candidate overlaps a protected model: {path}")
        planned.append((path, bytes_on_disk(path)))
    mode = "execute" if args.execute else "dry-run"
    log = ROOT / "logs" / "cleanup_audit.log"
    log.parent.mkdir(exist_ok=True)
    start = shutil.disk_usage(ROOT)
    with log.open("a", encoding="utf-8") as audit:
        def note(message):
            print(message)
            print(message, file=audit, flush=True)

        note(f"{datetime.now(timezone.utc).isoformat()} {mode} free_before={start.free}")
        for path, size in planned:
            note(f"candidate {path.relative_to(ROOT)} allocated_bytes={size}")
        note(f"total_candidates={len(planned)} estimated_allocated_bytes={sum(n for _, n in planned)}")
        if args.execute:
            for path, _ in planned:
                if path.resolve() != path or any(path.is_relative_to(p) or p.is_relative_to(path) for p in protected):
                    raise ValueError(f"Path changed since planning: {path}")
                if path.is_dir():
                    shutil.rmtree(path)
                else:
                    path.unlink()
                note(f"removed {path.relative_to(ROOT)}")
        note(f"free_after={shutil.disk_usage(ROOT).free}")


if __name__ == "__main__":
    main()
