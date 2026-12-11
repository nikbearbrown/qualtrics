import csv,json,sys,tempfile
from pathlib import Path
from subprocess import run
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"scripts"))
from analyze_export import report
with tempfile.TemporaryDirectory() as t:
 p=Path(t); file=p/"example.csv"
 with file.open("w",newline="") as fp:
  w=csv.writer(fp);w.writerow(["ResponseId","Status","Finished","a","b"])
  for i,(a,b) in enumerate([["1","0"]]*10+[["0","1"]]*10+[["0","0"]]*5):
   w.writerow([i+1,0,1,a,b])
 q={"title":"Fictional","header_rows":1,"metadata":{"duration":None},"items":[{"id":"q","prompt":"Check","type":"multi","options":{"Audio":"a","None":"b"},"exclusive":["None"]}]}
 r=report(file,q)["items"][0];assert r["valid_n"]==20 and r["choices"][0]["percent"]==50
 assert r["missing"]=={"unknown_or_ambiguous":5}
 q["items"][0]["all_false"]="seen_skipped"
 r=report(file,q)["items"][0];assert r["valid_n"]==20 and r["missing"]=={"seen_skipped":5}
 q["items"][0]["all_false"]="answered_empty"
 r=report(file,q)["items"][0];assert r["valid_n"]==25 and r["choices"][0]["percent"]==40
 (p/"plan.json").write_text(json.dumps(q)); dest=p/"out"; dest.mkdir(); (dest/"old.svg").write_text("old output")
 res=run([sys.executable,str(root/"scripts"/"analyze_export.py"),str(file),str(p/"plan.json"),"--out-dir",str(dest)],capture_output=True,text=True)
 assert res.returncode!=0 and "fresh, empty" in res.stderr and not (dest/"survey-report.md").exists()
print("PASS: checkbox denominator and fresh output safeguards")
