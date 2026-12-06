import argparse
import fcntl
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
LOG=ROOT/"logs"

def utc():
    return datetime.now(timezone.utc).isoformat()

def main():
    p=argparse.ArgumentParser(description="Run data, SFT/DPO, evaluation, and deployment in order.")
    for stage in ("data","train","eval","deploy"):
        p.add_argument("--skip-"+stage,action="store_true")
    p.add_argument("--quick",action="store_true")
    p.add_argument("--resume",action="store_true")
    p.add_argument("--model-for-eval",type=Path)
    p.add_argument("--deploy-model",type=Path,default=ROOT/"models/dpo_awq")
    a=p.parse_args()
    os.chdir(ROOT)
    py=os.getenv("PIPELINE_TRAIN_PYTHON",str(Path.home()/"miniconda3/envs/llm_exp/bin/python"))
    quick=["--quick"] if a.quick else []
    model=(a.model_for_eval or ROOT/"models"/("smoke/dpo_final" if a.quick else "dpo_final")).resolve()
    data=ROOT/"data/processed"/("quick" if a.quick else "")
    train=ROOT/"models"/("smoke" if a.quick else "")
    jobs={
        "data":([py,"scripts/step1_data_prep.py",*quick],[data/f for f in ("train.json","val.json","data_stats.json","dataset_info.json")]),
        "train":(["bash","scripts/step2_train.sh","--stage","all",*quick],[train/"sft_final/config.json",train/"dpo_final/config.json"]),
        "eval":([py,"scripts/step3_eval.py","--model-path",str(model),*quick],[ROOT/"reports/eval_summary.csv"]),
        "deploy":(["bash","scripts/step4_deploy.sh","start","--model-path",str(a.deploy_model.resolve())],[])
    }
    LOG.mkdir(exist_ok=True)
    path=LOG/"pipeline_state.json"
    def save():
        tmp=path.with_suffix(".tmp")
        tmp.write_text(json.dumps(state,indent=2),encoding="utf8")
        tmp.replace(path)
    with (LOG/"pipeline.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        state=json.loads(path.read_text()) if path.exists() else {}
        stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        with (LOG/f"pipeline_{stamp}.log").open("w",encoding="utf8") as log:
            def note(msg):
                print(msg,flush=True)
                print(msg,file=log,flush=True)
            for stage,(cmd,outputs) in jobs.items():
                if getattr(a,"skip_"+stage):
                    note(f"{stage} skipped by request")
                    continue
                digest=hashlib.sha256(json.dumps(cmd).encode())
                for item in cmd:
                    if item.startswith("scripts/"): digest.update(Path(item).read_bytes())
                for item in {"data":["configs/asset_manifest.yaml"],"train":["scripts/train_pipeline.py","configs/sft_best.yaml","configs/dpo_best.yaml",data/"data_stats.json"],"eval":[model/"config.json","configs/opencompass_template.py","configs/eval_20q.jsonl"],"deploy":["scripts/deploy_services.py","scripts/serve_chat.py"]}[stage]:
                    if Path(item).is_file(): digest.update(Path(item).read_bytes())
                sig=digest.hexdigest()
                old=state.get(stage,{})
                if a.resume and old.get("status")=="success" and old.get("signature")==sig and all(x.is_file() and x.stat().st_size for x in outputs):
                    if stage!="deploy" or subprocess.run(["bash","scripts/step4_deploy.sh","status"]).returncode==0:
                        note(f"{stage} resumed from {old.get('ended')}")
                        continue
                start=time.monotonic()
                state[stage]=dict(status="running",started=utc(),signature=sig,command=cmd)
                save()
                note(f"{utc()} START {stage}: {cmd}")
                try:
                    with subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors="replace") as proc:
                        for line in proc.stdout:
                            print(line,end="",flush=True)
                            log.write(line)
                            log.flush()
                        code=proc.wait()
                    if code: raise subprocess.CalledProcessError(code,cmd)
                except BaseException as exc:
                    state[stage].update(status="failed",error=str(exc),exit_code=getattr(exc,"returncode",1),ended=utc(),elapsed_s=round(time.monotonic()-start,2))
                    save()
                    raise
                state[stage].update(status="success",exit_code=0,ended=utc(),elapsed_s=round(time.monotonic()-start,2),output_artifacts=list(map(str,outputs)))
                save()
                note(f"{utc()} END {stage} exit=0 elapsed={state[stage]['elapsed_s']}s")

if __name__=="__main__":
    main()
