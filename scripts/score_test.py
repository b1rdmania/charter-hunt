"""Score the blind reading against the key."""
import csv
k={r["page"]:r for r in csv.DictReader(open("data/test_key.csv"))}
a={"page_%02d"%int(r["page"].replace(".jpg","").replace("page_","")):r for r in csv.DictReader(open("data/test_blind_reading.csv"))}
assert set(k)==set(a),set(k)^set(a)
tp=[p for p in k if k[p]["charter"]=="Y" and a[p]["answer"]=="Y"]
print("found",len(tp),"of",sum(r["charter"]=="Y" for r in k.values()),"| missed",[p for p in k if k[p]["charter"]=="Y" and a[p]["answer"]!="Y"],"| false alarms",[p for p in k if k[p]["charter"]=="N" and a[p]["answer"]=="Y"],"of",sum(r["charter"]=="N" for r in k.values()))
for p in tp:print(p,k[p]["sawyer"],"|",a[p]["issuer_and_beneficiary"][:80],"|",a[p]["quoted_words"][:90])
