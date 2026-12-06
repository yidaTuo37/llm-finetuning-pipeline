"""Manage this project's text-model deployment on Linux."""
import argparse
import csv
import fcntl
import json
import os
import signal
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
LOG=ROOT/"logs"
STATE=LOG/"deployment.json"

def birth(pid):
    try:
        fields=Path(f"/proc/{pid}/stat").read_text().rsplit(")",1)[1].split()
        return None if fields[0]=="Z" else fields[19]
    except FileNotFoundError:
        return None

def save(state):
    tmp=STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state,indent=2))
    tmp.replace(STATE)

def spawn(state,name,cmd):
    with (LOG/("gradio_app.log" if name=="gradio" else "vllm_server.log")).open("ab") as log:
        proc=subprocess.Popen(cmd,stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True)
    record={"pid":proc.pid,"birth":birth(proc.pid)}
    if not record["birth"]: raise RuntimeError(f"{name} exited on startup")
    state[name]=record
    save(state)
    (LOG/f"{name}.pid").write_text(str(proc.pid))

def alive(rec):
    return bool(rec and rec["birth"] and birth(rec["pid"])==rec["birth"])

def stop(state):
    for name in ("gradio","vllm"):
        rec=state.get(name)
        if alive(rec):
            os.killpg(rec["pid"],signal.SIGTERM)
            for _ in range(60):
                if not alive(rec): break
                time.sleep(0.5)
            if alive(rec): raise RuntimeError(f"{name} still shutting down; retained PID")
        state.pop(name,None)
        save(state)
        (LOG/f"{name}.pid").unlink(missing_ok=True)

def http(url,data=None):
    payload=None if data is None else json.dumps(data).encode()
    req=urllib.request.Request(url,payload,{"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=20) as resp:
        return resp.read()

def wait_for(rec, probe, name):
    end=time.monotonic()+180
    last="not ready"
    while time.monotonic()<end:
        if not alive(rec): break
        try:
            if probe(): return
        except (OSError,ValueError,KeyError,IndexError) as exc:
            last=str(exc)
        time.sleep(3)
    raise RuntimeError(f"{name} readiness failed ({last}); see {LOG}")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=["start","stop","status","restart"])
    p.add_argument("--model-path",type=Path,default=ROOT/"models/dpo_awq")
    p.add_argument("--vllm-port",type=int,default=8000)
    p.add_argument("--gradio-port",type=int,default=7860)
    a=p.parse_args()
    LOG.mkdir(exist_ok=True)
    with (LOG/"deployment.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        state=json.loads(STATE.read_text()) if STATE.exists() else {}
        if a.action=="status":
            print(json.dumps({k:alive(state.get(k)) for k in ("vllm","gradio")}))
            return 0 if all(alive(state.get(k)) for k in ("vllm","gradio")) else 1
        if a.action in ("stop","restart"):
            stop(state)
            if a.action=="stop": return 0
        if any(alive(state.get(k)) for k in ("vllm","gradio")):
            raise RuntimeError("Deployment already running; use status or restart")
        model=a.model_path.resolve()
        if not (model/"config.json").is_file():
            raise FileNotFoundError(f"Missing {model}/config.json; specify --model-path")
        if a.vllm_port==a.gradio_port: p.error("Choose two distinct ports")
        for port in (a.vllm_port,a.gradio_port):
            with socket.socket() as s: s.bind(("127.0.0.1",port))
        output=subprocess.check_output(["nvidia-smi","-i","0","--query-gpu=memory.free,memory.total","--format=csv,noheader,nounits"],text=True)
        free,total=map(int,next(csv.reader(output.splitlines())))
        if free<total*0.78: raise RuntimeError(f"GPU 0 free {free}/{total} MiB, requested 78%")
        env=Path(os.getenv("ENV_DEPLOY",str(Path.home()/"projects/llm-deploy-app/.envs/deploy")))
        bindir=env/"bin" if env.is_dir() else env.parent
        url=f"http://127.0.0.1:{a.vllm_port}"
        name=model.name
        try:
            spawn(state,"vllm",[str(bindir/"vllm"),"serve",str(model),"--host","127.0.0.1","--port",str(a.vllm_port),"--served-model-name",name,"--dtype","half","--gpu-memory-utilization","0.78","--max-model-len","2048","--enforce-eager"])
            def ready():
                http(url+"/health")
                if name not in [m["id"] for m in json.loads(http(url+"/v1/models"))["data"]]: return False
                body=dict(model=name,messages=[dict(role="user",content="用中文回答：一加一等于几？")],max_tokens=16)
                return bool(json.loads(http(url+"/v1/chat/completions",body))["choices"][0]["message"]["content"].strip())
            wait_for(state["vllm"],ready,"vllm")
            spawn(state,"gradio",[str(bindir/"python"),str(ROOT/"scripts/serve_chat.py"),url,name,str(a.gradio_port)])
            wait_for(state["gradio"],lambda:bool(http(f"http://127.0.0.1:{a.gradio_port}/")),"gradio")
        except BaseException:
            stop(state)
            raise
        print(f"Gradio ready: http://127.0.0.1:{a.gradio_port}")
        return 0

if __name__=="__main__":
    sys.exit(main())
