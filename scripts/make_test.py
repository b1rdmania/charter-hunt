"""Blind reading test. Mix pages known (Electronic Sawyer) to hold Anglo-Saxon charters
with pages from the same manuscripts that are not listed, under neutral names.
Key goes to data/test_key.csv; the reader only ever sees sources/test/."""
import json,re,random,html,csv,subprocess,os
from concurrent.futures import ThreadPoolExecutor
random.seed(1066)
MS={"O.2.41":27,"R.5.33":29}
def leaves(ref):
    """'ff. 8r-9v' / 'pp. 66-69' / 'f. 55r-v' -> set of side labels"""
    out=set();ref=ref.replace(" ","")
    if ref.startswith("p"):
        n=[int(x) for x in re.findall(r"\d+",ref)]
        return {str(i) for i in range(n[0],n[-1]+1)}
    m=re.match(r"ff?\.(\d+)([rv]?)(?:-(\d*)([rv]?))?$",ref)
    if not m:return {"?"+ref}
    a,s,b,t=m.groups();a=int(a);b=int(b) if b else a
    lo=a*2+(s=="v");hi=b*2+((t or s)=="v" if ("-" in ref) else (s=="v"))
    return {f"{i//2}{'rv'[i%2]}" for i in range(lo,hi+1)}
rows=[];report=[]
for ms,i in MS.items():
    t=re.sub(r"\s+"," ",html.unescape(re.sub("<[^>]+>"," ",open(f"sources/sawyer/ms_{i}.html").read())))
    refs=re.findall(r"\b(S ?\d+[a-z]?) ?, ((?:pp?|ff?)\. ?[\drv]+(?:-[\drv]+)?)",t)
    pos={}
    for s,r in refs:
        for l in leaves(r):pos.setdefault(l,[]).append(s)
    d=json.load(open(f"sources/wren/{ms}.json"));C=d["sequences"][0]["canvases"]
    L=[]
    for c in C:
        lab=c["label"];k=re.search(r"(\d+)\s*([rv]?)",str(lab));url=c["images"][0]["resource"]["service"]["@id"]
        L.append((str(lab),(str(int(k.group(1)))+k.group(2)) if k else "",url))
    P=[x for x in L if x[1] in pos];N=[x for x in L if x[1] and x[1] not in pos]
    report.append((ms,len(refs),"refs",sorted(pos)[:60],"canvases",len(L),[x[0] for x in L[:6]],"pos",len(P),"neg",len(N),d.get("license"),d.get("attribution")))
    rows+=[(ms,l,"Y",";".join(pos[k]),u) for l,k,u in random.sample(P,min(6,len(P)))]+[(ms,l,"N","",u) for l,k,u in random.sample(N,min(6,len(N)))]
for r in report:print(r)
random.shuffle(rows);os.makedirs("sources/test",exist_ok=True)
rows=[(f"page_{n:02d}",)+r for n,r in enumerate(rows,1)]
def get(r):
    return r[0],subprocess.run(["curl","-sL","-m","50","-o",f"sources/test/{r[0]}.jpg","-w","%{http_code} %{size_download}",r[5]+"/full/1500,/0/default.jpg"],capture_output=True,text=True).stdout
with ThreadPoolExecutor(3) as ex:
    for x in ex.map(get,rows):print(*x)
csv.writer(open("data/test_key.csv","w")).writerows([("page","manuscript","label","charter","sawyer","image")]+rows)
