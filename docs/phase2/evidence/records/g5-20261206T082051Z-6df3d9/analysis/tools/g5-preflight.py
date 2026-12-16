import json,pathlib,subprocess,os,datetime,hashlib
s=json.loads(pathlib.Path('/tmp/g5-active.json').read_text());e=pathlib.Path(s['evidence']);w=pathlib.Path(s['worktree']);env=os.environ.copy();env['JAVA_HOME']=s['jdk'];env['PATH']=s['jdk']+'/bin:'+env['PATH']
def run(name,args,cwd=w):
 t=datetime.datetime.now(datetime.timezone.utc).isoformat();p=subprocess.run(args,cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(e/'environment'/f'{name}.log').write_bytes(p.stdout);(e/'environment'/f'{name}.command.json').write_text(json.dumps({'argv':args,'cwd':str(cwd),'start_utc':t,'end_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit_code':p.returncode},indent=2));print(name,p.returncode,flush=True);return p
(e/'source/status-before.txt').write_bytes(subprocess.check_output(['git','status','--porcelain=v1','--untracked-files=all'],cwd=w));assert not (e/'source/status-before.txt').read_text()
(e/'source/working-tree.patch').write_bytes(subprocess.check_output(['git','diff','--binary','HEAD'],cwd=w))
ids=subprocess.check_output(['git','rev-parse','HEAD','HEAD^{tree}','HEAD:src/main','HEAD:src/test'],cwd=w,text=True).splitlines();assert ids[0]==s['sha'];(e/'source/identity.json').write_text(json.dumps({'repository':subprocess.check_output(['git','remote','get-url','origin'],cwd=w,text=True).strip(),'branch':'DETACHED','commit':ids[0],'tree':ids[1],'main_tree':ids[2],'test_tree':ids[3],'patch_sha256':hashlib.sha256(b'').hexdigest()},indent=2))
anc={a:subprocess.run(['git','merge-base','--is-ancestor',a,s['sha']],cwd=w).returncode for a in ['c63ece3','553e9fc','245eed6','213db40']};assert set(anc.values())=={0};(e/'source/ancestry.json').write_text(json.dumps(anc,indent=2))
files=['AGENTS.md','pom.xml','.mvn/wrapper/maven-wrapper.properties','.github/workflows/ci.yml','docs/phase2/TASK_TRACKER.md','docs/phase2/GIT_WORKFLOW.md','docs/phase2/03_ARCHITECTURE_DECISIONS.md','docs/huyhoang/06_OPEN_DECISION_REGISTER.md']
files += [str(p.relative_to(w)) for p in (w/'src').rglob('*') if p.is_file()]
(e/'source/input-hashes.json').write_text(json.dumps({f:hashlib.sha256((w/f).read_bytes()).hexdigest() for f in files if (w/f).exists()},indent=2))
(e/'source/g5-protocol-hashes.json').write_text(json.dumps({p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in pathlib.Path('/home/hoang/ByteMe-phase2/docs/huyhoang/G5').glob('*.md')},indent=2))
(e/'environment/override-names.json').write_text(json.dumps(sorted(k for k in env if k.startswith(('DB_','AUTH_','DOCKER_','TESTCONTAINERS_','MAVEN_','JAVA_'))),indent=2))
for name,args in [('identity',['id']),('socket',['stat','-c','%A %U %G','/var/run/docker.sock']),('java',['java','-version']),('maven',['./mvnw','--version']),('docker',['docker','version']),('context',['docker','context','inspect','--format','{{.Endpoints.docker.Host}}']),('containers-before',['docker','ps','--format','{{.ID}} {{.Image}} {{.Ports}}']),('memory',['free','-h']),('disk',['df','-h','/tmp']),('cpu',['getconf','_NPROCESSORS_ONLN']),('ports',['ss','-ltn']),('remote',['git','ls-remote','origin','refs/heads/main']),('pr9',['gh','pr','view','9','--json','number,url,headRefOid,mergeCommit,mergedAt,reviews']),('pr10',['gh','pr','view','10','--json','number,url,headRefOid,mergeCommit,mergedAt,reviews'])]:
 p=run(name,args)
 if name in ['java','maven','docker','context','remote','pr9','pr10']:assert p.returncode==0,name
assert s['sha'] in (e/'environment/remote.log').read_text()
for name,args in [('effective-pom',['./mvnw','--batch-mode','--no-transfer-progress','help:effective-pom','-Doutput='+str(e/'environment/effective-pom.xml')]),('dependencies',['./mvnw','--batch-mode','--no-transfer-progress','dependency:tree']),('classpath',['./mvnw','--batch-mode','--no-transfer-progress','dependency:build-classpath','-Dmdep.outputFile='+str(e/'environment/test-classpath.txt'),'-DincludeScope=test'])]:
 assert run(name,args).returncode==0,name
print('METADATA_PREFLIGHT_COMPLETE',flush=True)
