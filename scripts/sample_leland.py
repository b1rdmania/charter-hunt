"""Random sample of Leland's own pages, to test whether Hearne's printed edition left anything out."""
import json,random,glob,os,subprocess,csv
from concurrent.futures import ThreadPoolExecutor
random.seed(1545);os.makedirs("sources/leland/pages",exist_ok=True);P=[]
for f in sorted(glob.glob("sources/man_*.json")):
    d=json.load(open(f));l=str(d.get("label"))
    if not l.endswith(("gen. c. 1","gen. c. 2","gen. c. 3")):continue
    C=[c for c in d["sequences"][0]["canvases"] if c["label"].startswith("p. ") and c["label"][3].isdigit()]
    P+=[(l[-4:].replace(" ",""),c["label"],c["images"][0]["resource"]["service"]["@id"]) for c in random.sample(C,10)]
def get(p):
    f=f"sources/leland/pages/{p[0]}_{p[1].replace(' ','').replace('.','')}.jpg"
    return f,subprocess.run(["curl","-sL","-m","60","-o",f,"-w","%{http_code} %{size_download}",p[2]+"/full/1500,/0/default.jpg"],capture_output=True,text=True).stdout
with ThreadPoolExecutor(3) as ex:
    for x in ex.map(get,P):print(*x)
