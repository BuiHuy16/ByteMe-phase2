exec(open('/tmp/g5-preflight.py').read().split("(e/'source/status-before.txt')")[0])
import shutil
shutil.copy2('/tmp/G5EnvironmentProbe.java',e/'environment/G5EnvironmentProbe.java')
cp=(e/'environment/test-classpath.txt').read_text().strip();out=pathlib.Path('/tmp')/(s['id']+'-probe');out.mkdir()
assert run('probe-javac',[s['jdk']+'/bin/javac','-cp',cp,'-d',str(out),'/tmp/G5EnvironmentProbe.java']).returncode==0
assert run('probe-runtime',[s['jdk']+'/bin/java','-cp',str(out)+':'+cp,'G5EnvironmentProbe',str(e/'environment/mysql-testcontainers.json')]).returncode==0
probe=json.loads((e/'environment/mysql-testcontainers.json').read_text());assert probe['isolation_level']=='REPEATABLE-READ';assert probe['engine']=='InnoDB';assert probe['mysql_version'].startswith('8.4.')
(e/'environment/preflight-gate.json').write_text(json.dumps({'verdict':'GO_FOR_G5_EXECUTION','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_sha':s['sha'],'java':'21.0.12.1','maven':'3.9.11','docker':'29.1.3','docker_access':'authorized elevated sandbox; no host permission changes','mysql':probe,'database_scope':'Probe and suite use only disposable Testcontainers databases','clean_execution_worktree':True,'reviewer':'Bui Cong Huy; acceptance pending actual review'},indent=2))
print('GO_FOR_G5_EXECUTION',flush=True)
