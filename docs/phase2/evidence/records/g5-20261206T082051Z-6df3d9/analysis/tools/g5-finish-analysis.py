import pathlib,json,re,hashlib,collections
s=json.loads(pathlib.Path('/tmp/g5-active.json').read_text());e=pathlib.Path(s['evidence']);a=e/'analysis';w=pathlib.Path(s['worktree'])
def save(path,d):(e/path).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
raw=[]
for f in (e/'raw').rglob('*.json'):
 d=json.loads(f.read_text())
 if isinstance(d,dict) and 'observations' in d:raw.append((f,d))
def case(prefix):return next((f,d) for f,d in raw if d['case'].startswith(prefix))
def stock(state,id=1):return next(x['stock_quantity'] for x in state['foods'] if x['id']==id)
def overlap(d,table):
 ev=d['events'];held=[v for v in ev if v['actor']=='winner' and v['event']=='TARGET_LOCK_HELD'];sql=[v for v in ev if v['actor']=='stale' and v['event'].startswith('SQL ') and table in v['event'].lower() and 'for update nowait' in v['event'].lower()];rb=[v for v in ev if v['actor']=='stale' and v['event']=='ROLLBACK'];cm=[v for v in ev if v['actor']=='winner' and v['event']=='COMMIT']
 return bool(held and sql and rb and cm and held[0]['elapsed_ns']<sql[0]['elapsed_ns']<rb[-1]['elapsed_ns']<cm[-1]['elapsed_ns'] and held[0]['connection_id']!=sql[0]['connection_id'] and sql[0]['transaction_active'])
checks=[]
f,d=case('c2SameCart');o=d['observations'];st=o['after'];c={'overlap_cart_lock':overlap(d,'carts'),'statuses':[x['status'] for x in o['responses']]==[201,409],'conflict':o['responses'][1]['code']=='CONCURRENT_UPDATE' and o['responses'][1]['cacheControl']=='no-store','stock8':stock(st)==8,'one_order_qty2':len(st['orders'])==1 and len(st['items'])==1 and st['items'][0]['quantity']==2,'cart_empty':st['carts']==[],'sequential_empty':o['post_commit_request']['status']==400 and o['post_commit_request']['code']=='EMPTY_CART','violations0':o['violations']==[]};checks.append({'case':'C2','raw_ref':str(f.relative_to(e)),'assertions':c,'result':'PASS' if all(c.values()) else 'FAIL','observed':{'stock':stock(st),'orders':len(st['orders']),'quantity':st['items'][0]['quantity'],'statuses':[r['status'] for r in o['responses']],'sequential_status':o['post_commit_request']['status']}})
f,d=case('c4Admin');o=d['observations'];st=o['after'];c={'overlap_food_lock':overlap(d,'foods'),'admin200_checkout409':[x['status'] for x in o['responses']]==[200,409],'conflict':o['responses'][1]['code']=='CONCURRENT_UPDATE' and o['responses'][1]['cacheControl']=='no-store','stock20':stock(st)==20,'no_order_or_items':not st['orders'] and not st['items'],'loser_cart3':st['carts']==[{'user_id':4,'food_id':1,'quantity':3}],'violations0':o['violations']==[]};checks.append({'case':'C4','raw_ref':str(f.relative_to(e)),'assertions':c,'result':'PASS' if all(c.values()) else 'FAIL','observed':{'stock':stock(st),'orders':len(st['orders']),'statuses':[r['status'] for r in o['responses']],'covered_outcome':'Admin commits absolute20; concurrent checkout conflicts and fully rolls back','limits':'Deterministic scheduled outcome; allowable both-success17/20 are contract states, not observed in this schedule'}})
f,d=case('reversedMultiFood');o=d['observations'];st=o['after'];c={'stock3_7':stock(st)==3 and stock(st,2)==7,'one_order':len(st['orders'])==1,'overlap':overlap(d,'foods'),'statuses':[r['status'] for r in o['responses']]==[201,409]};checks.append({'case':'REVERSED_MULTI_FOOD','raw_ref':str(f.relative_to(e)),'assertions':c,'result':'PASS' if all(c.values()) else 'FAIL'})
f,d=case('concurrentCancellation');o=d['observations'];st=o['after'];c={'stock_restored_once':stock(st)==10,'one_cancelled_order':len(st['orders'])==1 and st['orders'][0]['status']=='CANCELLED','order_overlap':overlap(d,'orders'),'statuses':[r['status'] for r in o['responses']]==[200,409]};checks.append({'case':'CONCURRENT_CANCELLATION','raw_ref':str(f.relative_to(e)),'assertions':c,'result':'PASS' if all(c.values()) else 'FAIL'})
for f,d in raw:
 o=d['observations']
 if d['case'].startswith('[') and 'failure=' in d['case'] or d['case'].startswith('clearFailure'):
  intentional=d['case'].startswith('clearFailure');c={'before_equals_after':o['before']==o['after'],'expected_status':o['response']['status']==(500 if intentional else 409),'intentional_fault_exclusion':o.get('synthetic_500_excluded_from_contention_denominator',False) if intentional else True}
  checks.append({'case':d['case'],'raw_ref':str(f.relative_to(e)),'assertions':c,'result':'PASS' if all(c.values()) else 'FAIL','expected_injected_500':intentional})
 if o.get('kind') in ['CART','FOOD','FOOD_ADMIN_UPDATE','FOOD_ADMIN_DELETE','ORDER_CANCEL','ORDER_CONFIRM']:
  c={'before_equals_after':o['before']==o['after'],'http409':o['response']['status']==409,'conflict':o['response']['code']=='CONCURRENT_UPDATE' and o['response']['cacheControl']=='no-store'}
  checks.append({'case':'PRODUCTION_ROUTE_'+o['kind'],'raw_ref':str(f.relative_to(e)),'assertions':c,'result':'PASS' if all(c.values()) else 'FAIL'})
assert len(checks)==13 and all(c['result']=='PASS' for c in checks)
save('analysis/database-invariants.json',{'source_sha':s['sha'],'result':'PASS','cases':checks,'expected_fault_500_cases':1,'unexpected_5xx_in_C1_C2_C4':0,'supplemental_unit_contracts':'FoodBatchStockTest6 and OrderMutationBatchTest3 XML verify managed-row validate-all-before-mutate, aggregation/overflow/status rollback; DB rollback alone is not claimed to prove pre-mutation discipline'})
log=(e/'reports/maven-console.log').read_text();matches=re.findall(r'G4-B-06 size=(\d+) app SELECT=(\d+) captured statements=(\d+) collection fetches=(\d+)',log);assert len(matches)==4
save('analysis/query-counts.json',{'source_sha':s['sha'],'rows':[{'size':int(n),'application_selects':int(app),'captured_statements':int(cap),'collection_fetches':int(cf)} for n,app,cap,cf in matches],'result':'PASS' if all(int(app)==3 and int(cap)<=4 and int(cf)==0 for n,app,cap,cf in matches) else 'FAIL','raw_ref':'reports/maven-console.log'})
security=[]
for f in (e/'raw').rglob('*.json'):
 d=json.loads(f.read_text())
 if isinstance(d,dict) and 'expectedStatus' in d:
  assert d['expectedStatus']==d['actualStatus'] and d['sourceSha']==s['sha'];security.append({'ref':str(f.relative_to(e)),'id':d['id'],'caller':d['caller'],'expected':d['expectedStatus'],'actual':d['actualStatus'],'controllerInvocations':d['controllerInvocations']})
assert len(security)==81
context=[]
for f in (e/'raw').rglob('D-CONTEXT-ISOLATION.json'):
 d=json.loads(f.read_text());assert d['securityChainBeans']==['protectedApi','publicAuth'] and not d['scopeFixturePolicyPresent'];context.append(str(f.relative_to(e)))
assert len(context)==1
for row in security:
 assert row['controllerInvocations']==(1 if row['expected']<400 else 0)
save('analysis/security-boundary.json',{'source_sha':s['sha'],'result':'PASS','role_matrix_cases':72,'context':context,'rows':security,'scope':'Production filter chains/controllers; mocked JWT decoder/services in D matrix; AuthIntegration uses real keys/MySQL; mocked infrastructure is not Huy Docker smoke'})
# Source no-retry proof plus actual C1 SQL attempts; NOT a general throughput claim.
retry=[]
for f in (w/'src/main/java').rglob('*.java'):
 if re.search(r'@Retryable|RetryTemplate|springframework.retry',f.read_text()):retry.append(str(f.relative_to(w)))
assert retry==[]
for f,d in raw:
 if d['case'].startswith('repetition '):
  assert sum(v['actor']=='stale' and 'SQL ' in v['event'] and 'foods' in v['event'].lower() and 'for update nowait' in v['event'].lower() for v in d['events'])==1
save('analysis/no-retry-verification.json',{'result':'PASS','production_retry_annotations_or_template':retry,'each_repeated_C1_contender_food_lock_sql_attempts':1,'source_ref':'source/input-hashes.json','raw_refs':'raw repetition event timelines','scope':'No server-side lock retry in scoped source or observed C1 attempts; no Retry-After assertion in repository probe XML'})
# Scan for credential artifacts without displaying values.
secret_flags=[]
for f in list((e/'raw').rglob('*'))+list((e/'reports').rglob('*')):
 if f.is_file():
  text=f.read_text(errors='replace')
  if re.search(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\beyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+',text):secret_flags.append(str(f.relative_to(e)))
save('analysis/secret-scan.json',{'checked':'raw/reports text, private-key headers and JWT serialization patterns; no complete environment dumped','flags':secret_flags,'result':'PASS' if not secret_flags else 'REQUIRES_REDACTION_DISPOSITION'})
assert not secret_flags
print('C2_C4_AND_11_RELATED_CHECKS_PASS; SECURITY81+CONTEXT1_PASS; QUERY4_PASS; RETRY_AND_SECRET_SCAN_PASS')
