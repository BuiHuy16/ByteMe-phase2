import pathlib,json,re,subprocess,hashlib,datetime
s=json.loads(pathlib.Path('/tmp/g5-active.json').read_text());r=pathlib.Path('/home/hoang/ByteMe-phase2');e=pathlib.Path(s['evidence']);w=pathlib.Path(s['worktree']);before=json.loads(pathlib.Path('/tmp/g5-execution-before.json').read_text())
changed=[];removed=[]
for f,h in before.items():
 p=r/f
 if not p.exists():removed.append(f)
 elif hashlib.sha256(p.read_bytes()).hexdigest()!=h:changed.append(f)
assert not removed;assert len(changed)==14,(len(changed),changed)
assert all(f.startswith('docs/huyhoang/') and f.endswith('.md') for f in changed)
assert all(not f.startswith(('src/','docs/phase2/')) for f in changed)
assert subprocess.check_output(['git','status','--porcelain=v1','--untracked-files=all'],cwd=w)==b''
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=r,text=True).strip()=='553e9fc35c6509f7980d8749931a00402bbc375b'
assert subprocess.check_output(['git','branch','--show-current'],cwd=r,text=True).strip()=='main'
assert subprocess.check_output(['git','diff','--name-only','--','src','pom.xml','.mvn','.github','docs/phase2'],cwd=r)==b''
assert subprocess.run(['git','diff','--check','--','docs/huyhoang'],cwd=r,capture_output=True).returncode==0
broken=[];links=0
for f in changed+['docs/huyhoang/G5/05_EVIDENCE_COLLECTION_SPECIFICATION.md','docs/huyhoang/G5/08_EXECUTION_PROMPTS.md','docs/huyhoang/G5/09_DOCUMENTATION_VALIDATION.md']:
 p=r/f
 # Changed docs' newly prepended current block and complete G5 text.
 text=p.read_text() if '/G5/' in f else p.read_text().split('\n\n',1)[0]
 for label,t in re.findall(r'\[([^\]]+)\]\(([^)]+)\)',text):
  if t.startswith(('http:','https:','#')):continue
  dest=p.parent/t.split('#')[0]
  if not dest.exists() and not t.endswith('SHA256SUMS'):broken.append((f,t))
  links+=1
assert not broken,broken
for p in [e/'EXECUTION_RESULT.md',e/'review/REVIEWER_CHECKLIST.md']:
 for label,t in re.findall(r'\[([^\]]+)\]\(([^)]+)\)',p.read_text()):
  if not (p.parent/t).exists() and t!='SHA256SUMS':broken.append((str(p),t))
assert not broken,broken
for p in (e/'analysis/rounds').glob('*.json'):
 d=json.loads(p.read_text());f=e/d['raw_evidence_refs'][0];assert hashlib.sha256(f.read_bytes()).hexdigest()==d['evidence_checksum'];assert d['result']=='ELIGIBLE_PASS'
assert len(list((e/'analysis/rounds').glob('*.json')))==45
original=r/'docs/huyhoang/Evidence/cp45-20261202T145015Z/SHA256SUMS';count=0
for line in original.read_text().splitlines():
 h,f=line.split(None,1);p=original.parent/f.lstrip('*');assert hashlib.sha256(p.read_bytes()).hexdigest()==h;count+=1
assert count==404
# Before snapshot covered existing raw evidence; no historical file changed.
assert not any(f.startswith('docs/huyhoang/Evidence/') and not f.endswith('EVIDENCE_INDEX.md') for f in changed)
info={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'result':'PASS','changed_existing_files':changed,'deleted_files':removed,'executable_or_official_changes':[],'execution_worktree_clean':True,'root_head_and_branch_preserved':True,'existing_dirty_files_preserved_except_requested_doc_updates':True,'links_checked':links,'missing_links':broken,'per_round_hashes_verified':45,'historical_cp45_hashes_verified':404,'test_invocations':275,'test_inventory_deltas':0,'g5_requirements_mapped':26,'human_review':'PENDING_REVIEW','tests_repeated_for_validation':False}
(e/'analysis/package-validation.json').write_text(json.dumps(info,indent=2)+'\n')
(e/'source/root-status-after.txt').write_bytes(subprocess.check_output(['git','status','--porcelain=v1','--untracked-files=all'],cwd=r))
(e/'source/worktrees-after.txt').write_bytes(subprocess.check_output(['git','worktree','list','--porcelain'],cwd=r))
print(json.dumps(info))
