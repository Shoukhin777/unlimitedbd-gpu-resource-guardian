# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import subprocess,csv,io,time
def run(d):
    now=num(d["as_of"]);age=num(d["max_age"],1,3600);reserve=num(d["reserve_mb"],0,1000000);req=num(d["request_mb"],1,1000000);out=[];seen=set()
    for g in rows(d["gpus"],64):
        i=ident(g["id"]);at=num(g["at"],0,now);total=num(g["total_mb"],1,1000000);used=num(g["used_mb"],0,total)
        if i in seen or type(g["protected"]) is not bool or type(g["eligible"]) is not bool:raise ValueError("invalid GPU observation")
        seen.add(i);free=total-used;reasons=[]
        if now-at>age:reasons.append("stale_observation")
        if g["protected"]:reasons.append("protected_workload")
        if not g["eligible"]:reasons.append("not_eligible")
        if free<req+reserve:reasons.append("reserve_not_met")
        out.append({"id":i,"free_mb":free,"allowed":not reasons,"reasons":reasons})
    ok=sorted((g for g in out if g["allowed"]),key=lambda g:(-g["free_mb"],g["id"]))
    return {"recommended":ok[0]["id"] if ok else None,"gpus":out,"advisory":True}
def collect(executable):
    p=Path(executable).resolve(strict=True)
    if p.name.lower() not in ("nvidia-smi","nvidia-smi.exe") or not p.is_file():raise ValueError("trusted executable required")
    r=subprocess.run([str(p),"--query-gpu=index,memory.total,memory.used","--format=csv,noheader,nounits"],capture_output=True,check=True,timeout=10,text=True)
    if len(r.stdout)>10000:raise ValueError("inventory limit")
    out=[]
    for x in csv.reader(io.StringIO(r.stdout),skipinitialspace=True):
        if len(x)!=3:raise ValueError("invalid inventory")
        i,total,used=[int(v.strip()) for v in x]
        out.append({"id":"gpu-"+str(num(i,0,63)),"at":int(time.time()),"total_mb":num(total,1,1000000),"used_mb":num(used,0,total),"protected":True,"eligible":False})
    return {"gpus":out,"requires_operator_classification":True}
