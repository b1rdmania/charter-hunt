"""Fetch one digitised manuscript, gently, from a saved IIIF manifest. usage: fetch_ms.py MANIFEST OUTDIR WIDTH"""
import json,sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
man,out,w=sys.argv[1:4];os.makedirs(out,exist_ok=True)
C=json.load(open(man))["sequences"][0]["canvases"]
def get(a):
    n,c=a;f=f"{out}/{n:03d}_{str(c['label']).replace(' ','_')}.jpg"
    if os.path.exists(f) and os.path.getsize(f)>5000:return "ok"
    u=c["images"][0]["resource"]["service"]["@id"]+f"/full/{w},/0/default.jpg"
    r=subprocess.run(["curl","-sL","-m","60","-o",f,"-w","%{http_code}",u],capture_output=True,text=True).stdout
    return "ok" if r=="200" else f+" "+r
with ThreadPoolExecutor(3) as ex:R=list(ex.map(get,enumerate(C)))
print(R.count("ok"),"of",len(C),[r for r in R if r!="ok"][:10])
