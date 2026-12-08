from pathlib import Path
import json,hashlib,subprocess,re,datetime,shutil,yaml,ast
R=Path('/home/hoang/ByteMe-phase2');T=Path('/tmp/g505-review-20261208');now=datetime.datetime.now(datetime.timezone.utc).isoformat();E=Path((T/'evidence-path.txt').read_text());O=R/'docs/phase2/evidence/G5-05'
def git(*a):return subprocess.check_output(['git',*a],cwd=R).decode().strip()
def js(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def out(n,d):(E/n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
pr=js(Path('/tmp/g505-pr14.json'));base=pr['base']['sha'];head=pr['head']['sha'];merge=pr['merge_commit_sha'];hist='2e1d54b1daedc2babb0fef9b64d557f4df8852cb';assert git('rev-parse','HEAD')==merge
for x in [hist,base,head]:assert subprocess.run(['git','merge-base','--is-ancestor',x,merge],cwd=R).returncode==0
shutil.copy2('/tmp/g505-pr14.json',E/'pr14.json')
for n in ['ci-run.json','reviews.json','inline-comments.json','synthetic-commit.json','job.log']:shutil.copy2(T/n,E/n)
checks=[]
for line in (O/'SHA256SUMS').read_text().splitlines():
 h,n=line.split(None,1);raw=(O/n).read_bytes();assert hashlib.sha256(raw).hexdigest()==h,n
 assert raw==subprocess.check_output(['git','show',head+':'+str((O/n).relative_to(R))],cwd=R),n
 checks.append({'file':n,'sha256':h,'bytes':len(raw),'matches_manifest_head_and_current':True})
assert len(checks)==9
for pkg,n in [('g5-20261206T082051Z-6df3d9',337),('cp2-20261202T132446Z',23),('cp45-20261202T145015Z',404)]:
 p=R/'docs/huyhoang/Evidence'/pkg;res=subprocess.run(['sha256sum','-c','SHA256SUMS'],cwd=p,capture_output=True,text=True);assert res.returncode==0 and len(res.stdout.splitlines())==n
out('integrity.json',{'G5_05_entries':checks,'G5_01_03_manifest':337,'CP2_manifest':23,'CP45_manifest':404,'all_verified':True})
prov=js(O/'provenance.json');configs=[]
for n,h in prov['tracked_config_sha256'].items():
 raw=(R/n).read_bytes();crlf=raw.replace(b'\r\n',b'\n').replace(b'\n',b'\r\n');assert hashlib.sha256(crlf).hexdigest()==h
 configs.append({'path':n,'git_LF_sha256':hashlib.sha256(raw).hexdigest(),'owner_CRLF_sha256':h,'CRLF_reconstruction_matches':True,'raw_Git_equals_owner_working_copy_bytes':False})
# Run-independent source/config equivalence: no inferred runtime digest equality.
protected=['src/main','src/test','pom.xml','Dockerfile','compose.yaml','.mvn','mvnw','.dockerignore','.github']
identities={n:{s:git('rev-parse',s+':'+n) for s in [hist,base,head,merge]} for n in protected}
assert all(len(set(v.values()))==1 for v in identities.values())
synthetic=js(T/'synthetic-commit.json');assert synthetic['tree']['sha']==git('rev-parse',merge+'^{tree}')
changed=git('diff','--name-only',hist,merge).splitlines();classes={}
for n in changed:classes[n]='evidence' if '/Evidence/' in n or '/evidence/' in n else 'verification_harness' if n=='scripts/test-endpoints.py' else 'documentation'
assert set(classes.values())<={'evidence','documentation','verification_harness'}
source={'checked_utc':now,'branch':git('branch','--show-current'),'HEAD':merge,'local_main':git('rev-parse','main'),'remote_main':git('ls-remote','origin','refs/heads/main').split()[0],'PR_base':base,'PR_head':head,'PR_merge':merge,'CI_workflow_head':head,'CI_checked_out_synthetic_merge':'249e3f134c9156f261c69399aaccd67cdd1a1283','CI_synthetic_and_actual_merge_tree_equal':True,'CI_synthetic_tree':synthetic['tree']['sha'],'immutable_subtree_identities':identities,'changes_since_historical':classes,'dirty_before_review':False,'retained_applicability':'Historical G5-01/02/03/04 source contracts remain applicable to unchanged executable/config trees; historical runtime envelopes stay scoped, new G5-05 deployment evidence is separate. Harness change scripts/test-endpoints.py adds G5-02 checks, not production code. No application rerun warranted for documentation/evidence changes.'};out('source-impact.json',source)
sm=js(O/'smoke-results.json');assert len(sm['checks'])==16 and all(c['pass'] is True for c in sm['checks']) and sm['passed']==16 and sm['failed']==0
ast.parse((O/'smoke.py').read_text());spec=yaml.safe_load((R/'src/main/resources/static/openapi.yaml').read_text());op=sum(k in ['get','post','put','patch','delete'] for v in spec['paths'].values() for k in v);assert op==18
assert '409' in spec['paths']['/api/auth/register']['post']['responses'];assert 'CONCURRENT_UPDATE' in spec['paths']['/api/orders']['post']['description'];assert spec['paths']['/api/orders']['post']['security']==[{'bearerAuth':[]}]
ps=[json.loads(l) for l in (O/'compose-ps.json').read_text(encoding='utf-8-sig').splitlines() if l.strip()];assert len(ps)==2 and all(p['State']=='running' for p in ps);assert next(p for p in ps if p['Service']=='mysql')['Health']=='healthy'
up=(O/'compose-up.log').read_bytes().decode('utf-16');down=(O/'compose-down.log').read_bytes().decode('utf-16');assert prov['backend_image_id'] in up and '#11 CACHED' in up
clean=js(O/'cleanup.json');assert clean['down_exit']==0 and not clean['remaining_containers'] and not clean['remaining_volumes'] and not clean['remaining_networks']
log=(T/'job.log').read_text();cirows=re.findall(r'Tests run: (\d+), Failures: (\d+), Errors: (\d+), Skipped: (\d+).* -- in ([\w.]+)',log);assert len(cirows)==21 and sum(int(r[0]) for r in cirows)==275 and all(r[1:4]==('0','0','0') for r in cirows);assert 'BUILD SUCCESS' in log and source['CI_checked_out_synthetic_merge'] in log
out('verification-analysis.json',{'owner_smoke_records':sm['checks'],'smoke_total':16,'OpenAPI_operation_count':op,'OpenAPI_owner_hash_matches_CRLF_source':True,'config_eol_reconciliation':configs,'runtime_container_services':[{'service':p['Service'],'state':p['State'],'health':p['Health'],'ports':p['Ports']} for p in ps],'build_steps_cached':True,'Maven_wrapper_version':'3.3.4','Maven_distribution':'3.9.11','JDK_Dockerfile':'21-jdk','JRE_observed':'21.0.13.1','Boot_observed':'3.5.16','Hibernate_observed':'6.6.53.Final','MySQL_observed':'8.4.13','backend_recorded_identity_type':'Buildx manifest list digest; platform manifest0557a8dc matches Compose label; not synonymous with image config5f0cb837','jar_sha256_owner_recorded':prov['application_jar_sha256'],'jar_measurement_command_or_extract_log_retained':False,'CI_suite_rows':cirows,'CI_total':275,'CI_result':'BUILD SUCCESS; tests275/0/0/0; existing remote run, no reviewer rerun','cleanup':clean,'new_application_runs':0})
# Incremental owner inventory/status from current official tracker, never a whole-project audit.
tracker=(R/'docs/phase2/TASK_TRACKER.md').read_text();tasks=[]
for line in tracker.splitlines():
 if not re.match(r'\| G[3-7]-\d|\| G4-[ABCD]-\d',line):continue
 cols=[c.strip() for c in line.strip('|').split('|')]
 if len(cols)<13:continue
 if 'Nguyễn Văn Huy Hoàng' not in cols[4:6]:continue
 tasks.append({'id':cols[0],'role':'PRIMARY' if cols[4]=='Nguyễn Văn Huy Hoàng' else 'REVIEWER','owner':cols[4],'reviewer':cols[5],'official_status':cols[-1]})
assert len(tasks)==69 and sum(x['role']=='PRIMARY' for x in tasks)==30 and sum(x['official_status']=='DONE' for x in tasks)==40
out('incremental-responsibilities.json',{'tasks':tasks,'official_complete':40,'primary_complete':20,'reviewer_complete':20,'technical_current_scope_complete':41,'technical_primary_current_scope':20,'technical_reviewer_current_scope':21,'historical_preliminary_G5_06_not_counted_as_final':True,'classes':{'A':40,'C':1,'D':2,'F':26},'human_G5_05_decision':'PENDING','final_G5_06':'GATED'})
print(str(E))
