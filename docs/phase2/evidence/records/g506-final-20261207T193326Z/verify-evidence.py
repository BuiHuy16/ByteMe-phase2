from pathlib import Path
import hashlib, json, subprocess, sys, xml.etree.ElementTree as ET
R=Path(sys.argv[1]);current="2363c38aac01cd872966d2a620250c34b6aa75c3";historical="2e1d54b1daedc2babb0fef9b64d557f4df8852cb"
for pkg,count in [("docs/huyhoang/Evidence/g505-review-20261207T192348Z",19),("docs/huyhoang/Evidence/g5-20261206T082051Z-6df3d9",337),("docs/huyhoang/Evidence/cp2-20261202T132446Z",23),("docs/huyhoang/Evidence/cp45-20261202T145015Z",404),("docs/phase2/evidence/G5-05",9)]:
    res=subprocess.run(["sha256sum","-c","SHA256SUMS"],cwd=R/pkg,capture_output=True,text=True)
    assert res.returncode==0 and len(res.stdout.splitlines())==count,pkg
    print(pkg+": "+str(count)+"/"+str(count)+" hashes verified")
for n in ["src/main","src/test","pom.xml","Dockerfile","compose.yaml",".mvn","mvnw",".dockerignore",".github"]:
    a=subprocess.check_output(["git","rev-parse",historical+":"+n],cwd=R)
    b=subprocess.check_output(["git","rev-parse",current+":"+n],cwd=R)
    assert a==b,n
print("Production/test/dependency/build/runtime/schema/security identities unchanged")
H=R/"docs/huyhoang/Evidence/g5-20261206T082051Z-6df3d9";totals=[0,0,0,0];files=list((H/"reports/surefire-reports").glob("TEST-*.xml"))
for p in files:
    r=ET.parse(p).getroot()
    for i,k in enumerate(["tests","failures","errors","skipped"]):totals[i]+=int(r.attrib.get(k,"0"))
assert len(files)==21 and totals==[275,0,0,0]
c=json.loads((H/"analysis/campaign-summary.json").read_text());assert c["total_attempts"]==c["eligible_overlapping_rounds"]==c["passed_rounds"]==45 and c["failed_rounds"]==0
assert len(list((H/"analysis/rounds").glob("C1-*.json")))==45
print("Historical raw XML21 suites/275 tests/0 failures/errors/skips; C1 45 attempts/45 eligible/45 pass; source-scoped reuse, no application execution")
