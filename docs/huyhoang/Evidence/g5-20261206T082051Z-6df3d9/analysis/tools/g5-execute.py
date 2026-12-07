import json,pathlib,subprocess,os,datetime,hashlib,shutil,time
s=json.loads(pathlib.Path('/tmp/g5-active.json').read_text());e=pathlib.Path(s['evidence']);w=pathlib.Path(s['worktree']);env=os.environ.copy();env['JAVA_HOME']=s['jdk'];env['PATH']=s['jdk']+'/bin:'+env['PATH']
assert json.loads((e/'environment/preflight-gate.json').read_text())['verdict']=='GO_FOR_G5_EXECUTION'
assert subprocess.check_output(['git','status','--porcelain=v1','--untracked-files=all'],cwd=w)==b''
assert not (w/'target').exists()
args=['./mvnw','--batch-mode','--no-transfer-progress','-Dstyle.color=never','-Dbyteme.evidence.dir='+str(e/'raw'),'-Dbyteme.source.sha='+s['sha'],'-Dbyteme.patch.sha256='+hashlib.sha256(b'').hexdigest(),'-Dbyteme.concurrency.profile=TARGET_LOCK_CONTENTION','verify']
run={'task':'G5-01','run_id':s['id'],'argv':args,'cwd':str(w),'source_sha':s['sha'],'JAVA_HOME':s['jdk'],'start_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Official integrated G5 verification; no benchmark or freeze'}
(e/'reports/command.json').write_text(json.dumps(run,indent=2))
baseline=set(subprocess.check_output(['docker','ps','-q'],text=True).split());seen={}
query='SELECT VERSION(),@@transaction_isolation,@@default_storage_engine,@@session.time_zone'
with (e/'reports/maven-console.log').open('xb') as out:
 proc=subprocess.Popen(args,cwd=w,env=env,stdout=out,stderr=subprocess.STDOUT)
 while proc.poll() is None:
  ps=subprocess.run(['docker','ps','--format','{{.ID}} {{.Image}}'],text=True,capture_output=True)
  for line in ps.stdout.splitlines():
   cid,img=line.split(' ',1)
   if cid in baseline or not img.startswith('mysql:8.4') or seen.get(cid,{}).get('sql_exit')==0:continue
   metadata=json.loads(subprocess.check_output(['docker','inspect',cid],text=True))[0]
   if not any('testcontainers' in k for k in metadata['Config'].get('Labels',{})):continue
   result=subprocess.run(['docker','exec',cid,'sh','-c','MYSQL_PWD="$MYSQL_ROOT_PASSWORD" mysql -uroot --batch --skip-column-names -e "'+query+'"'],text=True,capture_output=True)
   seen[cid]={'container_id':metadata['Id'],'image':img,'image_id':metadata['Image'],'container_name':metadata['Name'],'created':metadata['Created'],'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sql':query,'sql_exit':result.returncode,'sql_stdout':result.stdout,'sql_stderr':result.stderr}
   (e/'environment/suite-mysql-observations.json').write_text(json.dumps(seen,indent=2))
  time.sleep(1)
 code=proc.wait()
run.update({'end_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit_code':code})
(e/'reports/run.json').write_text(json.dumps(run,indent=2))
for name in ('surefire-reports','failsafe-reports'):
 if (w/'target'/name).is_dir():shutil.copytree(w/'target'/name,e/'reports'/name)
(e/'source/status-after.txt').write_bytes(subprocess.check_output(['git','status','--porcelain=v1','--untracked-files=all'],cwd=w))
(e/'environment/containers-after.log').write_bytes(subprocess.check_output(['docker','ps','--format','{{.ID}} {{.Image}} {{.Ports}}']))
print(json.dumps(run),flush=True)
