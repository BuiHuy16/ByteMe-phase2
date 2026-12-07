from pathlib import Path
import re,json,hashlib,subprocess,collections,urllib.parse
R=Path('/home/hoang/ByteMe-phase2');D=R/'docs/huyhoang';P=Path('/tmp/independent-completion-20261206');E=Path(json.loads((P/'state.json').read_text())['evidence']);W=Path('/tmp/g5-20261206T082051Z-6df3d9-source');before=json.loads((P/'before.json').read_text());records=json.loads((P/'records.json').read_text())
changed=[]
for f,h in before.items():
 assert (R/f).exists(),('deleted',f)
 if hashlib.sha256((R/f).read_bytes()).hexdigest()!=h:changed.append(f)
assert all(f.startswith('docs/huyhoang/') and f.endswith('.md') for f in changed),changed
assert all(not f.startswith('docs/huyhoang/Evidence/') or f=='docs/huyhoang/Evidence/EVIDENCE_INDEX.md' for f in changed),changed
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()=='553e9fc35c6509f7980d8749931a00402bbc375b'
assert subprocess.check_output(['git','status','--porcelain=v1','--untracked-files=all'],cwd=W)==b''
assert subprocess.check_output(['git','diff','--name-only','--','src','pom.xml','.mvn','.github','docs/phase2'],cwd=R)==b''
assert subprocess.run(['git','diff','--check'],cwd=R,capture_output=True).returncode==0
counts=collections.Counter(x['class_code'] for x in records);assert counts=={'A':36,'C':5,'D':2,'F':26};assert len(records)==len({x['id'] for x in records})==69
assert sum(x['role']=='PRIMARY' for x in records)==30
matrix=(D/'FINAL_TASK_COMPLETION_MATRIX.md').read_text().split('<details>')[0];assert len(re.findall(r'^### G[3-7]-(?:[A-D]-)?\d\d$',matrix,re.M))==69
assert sum(x['effort'][0] for x in records)==17 and sum(x['effort'][1] for x in records)==34.25
for id in ['G5-02','G5-04']:
 x=next(x for x in records if x['id']==id);assert x['decision'].startswith('Technical recommendation') and x['status']=='TODO'
for id in ['G7-01','G7-08']:assert next(x for x in records if x['id']==id)['class_code']=='D'
syntax=0
for p in [D/'G7/01_ARCHITECTURE_IMPROVEMENT_REPORT.md',D/'G7/05_DEMO_SCRIPT.md',D/'G7/06_DEFENSE_QA.md']:
 text=p.read_text().split('<details>')[0];assert text.count('```')%2==0
 for lang,body in re.findall(r'```(bash|json)\n(.*?)```',text,re.S):
  if lang=='bash':assert subprocess.run(['bash','-n'],input=body,text=True,capture_output=True).returncode==0
  else:json.loads(body)
  syntax+=1
cmd=(E/'publication/git-commands.txt').read_text();assert subprocess.run(['bash','-n'],input=cmd,text=True,capture_output=True).returncode==0
py=re.search(r"<<'PYCOPY'\n(.*?)\nPYCOPY",cmd,re.S)[1];compile(py,'future-copy-script','exec')
# Current prose references: raw snapshots' relative links are immutable context, not rewritten.
broken=[];linkcount=0
for p in [R/f for f in changed]+list((D/'Reviews').glob('G5-*.md')):
 text=p.read_text().split('<details>')[0]
 for label,t in re.findall(r'\[([^\]]+)\]\(([^)]+)\)',text):
  if t.startswith(('http:','https:','#')):continue
  linkcount+=1;target=p.parent/urllib.parse.unquote(t.split('#')[0])
  # Future controls materialized during publication sealing.
  if not target.exists() and target.name not in ['file-inventory.json','paths.txt','SHA256SUMS','validation.json']:broken.append((str(p.relative_to(R)),t))
assert not broken,broken
# Existing sealed current/historical evidence unchanged and source scoped.
manifestcounts={}
for pkg,man in [('g5-20261206T082051Z-6df3d9','SHA256SUMS'),('cp2-20261202T132446Z','SHA256SUMS'),('cp45-20261202T145015Z','SHA256SUMS')]:
 m=D/'Evidence'/pkg/man;n=0
 for line in m.read_text().splitlines():
  h,rel=line.split(None,1);assert hashlib.sha256((m.parent/rel.lstrip('*')).read_bytes()).hexdigest()==h;n+=1
 manifestcounts[pkg]=n
assert list(manifestcounts.values())==[337,23,404]
for filename in ['g5-02-review-checks.json','g5-04-review-checks.json']:
 o=json.loads((E/'analysis'/filename).read_text());assert o['result']=='PASS' and o['recommendation']=='RECOMMEND_APPROVAL' and o['status']=='TECHNICAL_REVIEW_COMPLETE_PENDING_HUMAN_DECISION'
summary={'type':'READ_ONLY_REVIEW_DOCUMENTATION_PUBLICATION_PREPARATION_VALIDATION','result':'PASS','changed_existing_docs':changed,'new_review_docs':[str(p.relative_to(R)) for p in (D/'Reviews').glob('G5-*.md')],'scope':'No executable/official source changes, new application tests/benchmark/rehearsal or Git writes','syntax_blocks':syntax+1,'current_relative_links_checked':linkcount,'missing_links':broken,'manifest_counts':manifestcounts,'classification':dict(counts),'official_complete':36,'technical_deliverables':41,'immediate_independent_next_actions':0,'permitted_predrafts':'COMPLETE; final external inputs pending','human_approval':'NOT_CREATED','publication':'PREPARED_NOT_EXECUTED','raw_evidence':'UNCHANGED'}
(E/'analysis/validation.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary))
