import pathlib,json,re,hashlib,collections,xml.etree.ElementTree as X
s=json.loads(pathlib.Path('/tmp/g5-active.json').read_text());e=pathlib.Path(s['evidence']);a=e/'analysis'
def save(n,d): (a/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
expected=json.loads((a/'expected-inventory.json').read_text()); exp={row['class']:{m['method']:m['expected_invocations'] for m in row['methods']} for row in expected['classes']}
suites=[];cases={};delta=[]
for f in sorted((e/'reports/surefire-reports').glob('TEST-*.xml')):
 root=X.parse(f).getroot();cl=root.get('name');rows=[]
 for c in root.findall('testcase'):
  outcome='FAIL' if c.find('failure') is not None else 'ERROR' if c.find('error') is not None else 'SKIP' if c.find('skipped') is not None else 'PASS'
  row={'name':c.get('name'),'class':c.get('classname'),'time_seconds':c.get('time'),'result':outcome};rows.append(row)
  cases[(cl,c.get('name'))]=row
 observed=collections.Counter(re.split(r'[\[(]',r['name'])[0] for r in rows)
 if dict(observed)!=exp.get(cl):delta.append({'class':cl,'expected':exp.get(cl),'observed':dict(observed)})
 suites.append({'class':cl,'tests':int(root.get('tests')),'failures':int(root.get('failures')),'errors':int(root.get('errors')),'skips':int(root.get('skipped')),'xml':str(f.relative_to(e)),'cases':rows})
missing=set(exp)-{x['class'] for x in suites};totals={k:sum(x[k] for x in suites) for k in ('tests','failures','errors','skips')}
assert all(x['tests']==len(x['cases']) for x in suites)
run=json.loads((e/'reports/run.json').read_text())
full={'source_sha':s['sha'],'result':'PASS' if not delta and not missing and totals=={'tests':275,'failures':0,'errors':0,'skips':0} and run['exit_code']==0 else 'FAILED_OR_INCONCLUSIVE','class_count':len(suites),'expected_method_count':140,'totals':totals,'inventory_deltas':delta,'missing_classes':sorted(missing),'suites':suites,'run_ref':'reports/run.json','failsafe':'Not bound in effective project build; inherited pluginManagement does not execute it'}
save('full-regression.json',full)
raw=[]
for f in sorted((e/'raw').rglob('*.json')):
 try:d=json.loads(f.read_text())
 except (ValueError,UnicodeError):continue
 if isinstance(d,dict) and 'events' in d and 'observations' in d:raw.append((f,d))
rep=[]
for f,d in raw:
 m=re.fullmatch(r'repetition (\d+) of 45',d.get('case',''))
 if m:rep.append((int(m[1]),f,d))
rep.sort();rounds=[]
identity=json.loads((e/'source/identity.json').read_text())
for i,f,d in rep:
 events=d['events'];obs=d['observations'];before=obs.get('before',{});after=obs.get('after',{});responses=obs.get('responses',[])
 def ts(actor,kind):return [v['elapsed_ns'] for v in events if v['actor']==actor and (v['event']==kind if not kind.startswith('SQL ') else v['event'].startswith('SQL ') and kind[4:] in v['event'].lower())]
 held=ts('winner','TARGET_LOCK_HELD');sql=[v for v in events if v['actor']=='stale' and v['event'].startswith('SQL ') and 'foods' in v['event'].lower() and 'for update nowait' in v['event'].lower()];rb=ts('stale','ROLLBACK');commit=ts('winner','COMMIT');win_ids={v['connection_id'] for v in events if v['actor']=='winner' and v['connection_id']};lose_ids={v['connection_id'] for v in events if v['actor']=='stale' and v['connection_id']}
 timeline=bool(held and sql and rb and commit and held[0]<sql[0]['elapsed_ns']<rb[-1]<commit[-1] and sql[0]['transaction_active'])
 fixture=before.get('orders')==[] and before.get('items')==[] and before.get('carts')==[{'user_id':4,'food_id':1,'quantity':7},{'user_id':5,'food_id':1,'quantity':7}] and next((v['stock_quantity'] for v in before.get('foods',[]) if v['id']==1),None)==10
 ident=d.get('source_sha')==s['sha'] and d.get('working_tree_patch_sha256')==identity['patch_sha256'] and d.get('profile')=='TARGET_LOCK_CONTENTION'
 independent=len(win_ids)==len(lose_ids)==1 and not win_ids.intersection(lose_ids)
 proof=fixture and ident and independent and timeline and not d['harness_failures']
 stock=next((v['stock_quantity'] for v in after.get('foods',[]) if v['id']==1),None);orders=after.get('orders',[]);items=after.get('items',[]);carts=after.get('carts',[])
 checks={'fixture':fixture,'source_identity':ident,'independent_connections':independent,'held_lock_sql_rollback_commit_order':timeline,'statuses':len(responses)==2 and [r['status'] for r in responses]==[201,409],'conflict':len(responses)==2 and responses[1]['code']=='CONCURRENT_UPDATE' and 'no-store' in (responses[1]['cacheControl'] or ''),'stock3':stock==3,'order1':len(orders)==1 and orders[0]['user_id']==4 and orders[0]['status']=='PENDING','items7':len(items)==1 and items[0]['food_id']==1 and items[0]['quantity']==7 and len(orders)==1 and items[0]['order_id']==orders[0]['id'],'snapshot':len(items)==1 and items[0]['food_name']==before['foods'][0]['name'] and items[0]['unit_price']==before['foods'][0]['price'],'winner_cart_empty_loser7':carts==[{'user_id':5,'food_id':1,'quantity':7}],'no_reported_violations':obs.get('violations')==[],'no_unexpected_5xx':len(responses)==2 and all(r['status']<500 for r in responses),'typed_mysql_conflict':any('3572' in v for v in obs.get('stale_exception_types',[]))}
 xmlname=next((name for (cls,name) in cases if cls=='org.example.OrderConcurrencyIntegrationTest' and name==f'preIntegrationC1CampaignHasEligibleTransactionOverlap[{i}]'),None)
 if xmlname is None:xmlname=next((name for (cls,name) in cases if cls=='org.example.OrderConcurrencyIntegrationTest' and name.startswith('preIntegrationC1CampaignHasEligibleTransactionOverlap') and name.endswith(f'[{i}]')),None)
 xmlpass=xmlname is not None and cases[('org.example.OrderConcurrencyIntegrationTest',xmlname)]['result']=='PASS';checks['xml_repetition_pass']=xmlpass
 result='ELIGIBLE_PASS' if proof and all(checks.values()) else 'ELIGIBLE_FAIL' if proof else 'HARNESS_FAILURE' if d['harness_failures'] else 'INCONCLUSIVE'
 record={'campaign_id':s['id']+'-C1','round_id':f'C1-{i:03}','attempt_id':f'C1-{i:03}-a01','source_sha':s['sha'],'source_tree':identity['tree'],'test_source_identity':identity['test_tree'],'fixture_identity':{'schema_seed_refs':'source/input-hashes.json','before_ref':str(f.relative_to(e))+'#/observations/before'},'initial_stock':10 if fixture else 'NOT_ESTABLISHED','requested_quantities':[7,7] if fixture else 'NOT_ESTABLISHED','transaction_ids':'NOT_AVAILABLE: no database transaction IDs captured; transaction-bound connection/event proof used','connection_ids':{'winner':list(win_ids),'contender':list(lose_ids)},'holder_lock_acquired_elapsed_ns':held[0] if held else 'NOT_AVAILABLE','contender_start_elapsed_ns':sql[0]['elapsed_ns'] if sql else 'NOT_AVAILABLE','contender_start_boundary':'StatementInspector before contested Food lock SQL','contender_completion_elapsed_ns':rb[-1] if rb else 'NOT_AVAILABLE','contender_completion_boundary':'transaction afterCompletion ROLLBACK, not HTTP response completion','holder_release_elapsed_ns':'NOT_AVAILABLE: physical unlock instant not emitted','holder_release_upper_bound_elapsed_ns':commit[-1] if commit else 'NOT_AVAILABLE','http_statuses':[r['status'] for r in responses],'error_codes':[r['code'] for r in responses],'final_stock':stock,'final_order_count':len(orders),'cart_state':carts,'rollback_state':obs.get('stale_exception_types'),'overlap_classification':'GENUINE_HELD_LOCK_OVERLAP' if proof else 'NOT_ESTABLISHED','invariant_assertions':checks,'result':result,'failure_reason':[k for k,v in checks.items() if not v],'raw_evidence_refs':[str(f.relative_to(e)),'reports/surefire-reports/TEST-org.example.OrderConcurrencyIntegrationTest.xml'],'xml_testcase':xmlname,'evidence_checksum':hashlib.sha256(f.read_bytes()).hexdigest(),'raw_label_interpretation':'G4/provisional raw labels preserved; current source/protocol/approved OD01/02 provide G5 scope, no raw edits'}
 (a/'rounds').mkdir(exist_ok=True);save('rounds/'+record['round_id']+'.json',record);rounds.append(record)
counts=collections.Counter(r['result'] for r in rounds)
summary={'campaign_id':s['id']+'-C1','source_sha':s['sha'],'total_attempts':len(rounds),'eligible_overlapping_rounds':counts['ELIGIBLE_PASS']+counts['ELIGIBLE_FAIL'],'passed_rounds':counts['ELIGIBLE_PASS'],'failed_rounds':counts['ELIGIBLE_FAIL'],'ineligible_rounds':counts['INELIGIBLE'],'infrastructure_failures':counts['INFRASTRUCTURE_FAILURE'],'harness_failures':counts['HARNESS_FAILURE'],'inconclusive_rounds':counts['INCONCLUSIVE'],'round_ids_unique':len({r['round_id'] for r in rounds})==len(rounds),'oversell_or_lost_update_rounds':sum(not r['invariant_assertions']['stock3'] or not r['invariant_assertions']['items7'] for r in rounds),'unexpected_5xx_rounds':sum(not r['invariant_assertions']['no_unexpected_5xx'] for r in rounds),'round_records':[r['round_id'] for r in rounds],'reuse':'Exactly45 repeated invocations from this full verify; no historical rounds, no extra campaign','result':'PASS' if len(rounds)==45 and counts['ELIGIBLE_PASS']==45 and set(r['round_id'] for r in rounds)=={f'C1-{i:03}' for i in range(1,46)} else 'FAILED_OR_INCONCLUSIVE'}
save('campaign-summary.json',summary)
# Required single scenarios and fresh DB audit.
scenarios=[]
for f,d in raw:
 if re.fullmatch('repetition .*',d['case']):continue
 obs=d['observations'];row={'case':d['case'],'raw':str(f.relative_to(e)),'raw_classification':d['classification'],'harness_failures':d['harness_failures'],'observations':obs,'events_ref':str(f.relative_to(e))+'#/events'};scenarios.append(row)
save('required-scenarios.json',scenarios)
nowait=[]
for f in sorted((e/'raw').glob('*.json')):
 d=json.loads(f.read_text())
 if isinstance(d,dict) and d.get('kind') in ('CART','FOOD','ORDER') and 'contender_elapsed_ns' in d:
  checks={'under_1000ms':0<d['contender_elapsed_ns']<1000000000,'holder_over_3000ms':d['holder_lock_held_ns']>3000000000,'distinct_connections':d['holder_connection']!=d['contender_connection'] and d['contender_connection']>0,'http409':d['response_status']==409,'code':json.loads(d['response_body'])['code']=='CONCURRENT_UPDATE','no_store':d['cache_control']=='no-store','sql_nowait':any('for update nowait' in q.lower() for q in d['sql']),'vendor3572_cause':any('3572' in c for c in d['cause_chain']),'source':d['source_sha']==s['sha']}
  nowait.append({'kind':d['kind'],'raw_ref':str(f.relative_to(e)),'elapsed_ms':d['contender_elapsed_ns']/1e6,'holder_ms':d['holder_lock_held_ns']/1e6,'checks':checks,'result':'PASS' if all(checks.values()) else 'FAIL','approved_decision_ref':'source/input-hashes.json -> docs/huyhoang/06_OPEN_DECISION_REGISTER.md at tested source','proof_scope':'real ORM/repositories -> transactional test adapter/GlobalErrors; production-route six cases complement; XML asserts holder still active, marker rollback/no Retry-After/no vendor leakage/lock reuse'})
save('nowait-verification.json',{'cases':nowait,'result':'PASS' if len(nowait)==3 and all(x['result']=='PASS' for x in nowait) else 'FAILED_OR_INCONCLUSIVE'})
print(json.dumps({'full':full['result'],'totals':totals,'classes':len(suites),'inventory_deltas':delta,'campaign':summary,'nowait':nowait},ensure_ascii=False))
