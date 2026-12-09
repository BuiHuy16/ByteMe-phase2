"""Offline reviewer verification; never runs application/tests/benchmark or writes raw evidence.

python3 verify_evidence.py --after-root /path/to/PR21/source --output /tmp/g6-review.json
AFTER root must contain docs/phase2/evidence/G6-{04,05,06,10}; archives stay external.
The output is reviewer-derived evidence, not an owner G6-10 aggregate or approval.
"""
import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import statistics
import subprocess
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
FROZEN = '780193d86361833453c771c74174de83f9b55c0b'
JAR = '75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436'
REVIEWED = '7f8571106825d72d71e02e975380afe538b12362'

def module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result

def stats(values):
    mean = statistics.mean(values)
    return dict(median=statistics.median(values), min=min(values), max=max(values),
                mean=mean, population_stddev=statistics.pstdev(values),
                cv=statistics.pstdev(values)/mean if mean else None)

def c4_review(archive):
    rounds = json.loads(archive.read('w3/result.json'))['scenarios']['admin_stock_vs_checkout']['rounds']
    results = []
    for item in rounds:
        left, right = item['responses']; pair = [left['http_status'], right['http_status']]
        after = item['after']
        if pair == [201, 200]:
            valid = after['orders']==1 and after['committed_quantity']==3 and after['cart_items']==0 and after['stock'] in [17,20]
        elif pair == [201, 409]:
            valid = right.get('body',{}).get('code')=='CONCURRENT_UPDATE' and after==dict(orders=1,committed_quantity=3,stock=7,cart_items=0)
        elif pair == [409, 200]:
            valid = left.get('body',{}).get('code')=='CONCURRENT_UPDATE' and after==dict(orders=0,committed_quantity=0,stock=20,cart_items=1)
        else:
            valid = False
        results.append(dict(round=item['round'],before=item['before'],statuses=pair,
                            codes=[r.get('body',{}).get('code') for r in item['responses']],
                            after=after,raw_violations=item['violations'],supplementary_valid=valid))
    return results

def c1_c2_review(archive):
    scenarios=json.loads(archive.read('w3/result.json'))['scenarios']
    result={}
    for scenario,quantity,stock,cart_items in [('same_food_checkout',7,3,1),('same_cart_checkout',2,8,0)]:
        rounds=scenarios[scenario]['rounds']
        good=[r['after']==dict(orders=1,committed_quantity=quantity,stock=stock,cart_items=cart_items)
              and sum(v['http_status']==201 for v in r['responses'])==1
              and all(v['http_status'] in [201,400,409] for v in r['responses']) for r in rounds]
        assert all(good),scenario
        result[scenario]=dict(rounds=len(rounds),states_match=sum(good))
    return result

def g5_case_review():
    root=ROOT/'docs/huyhoang/Evidence/g5-20261206T082051Z-6df3d9'
    suites=[ET.parse(p).getroot().attrib for p in (root/'reports/surefire-reports').glob('TEST-*.xml')]
    totals={key:sum(int(float(s.get(key,0))) for s in suites) for key in ['tests','failures','errors','skipped']}
    assert totals==dict(tests=275,failures=0,errors=0,skipped=0)
    cases=[]
    for p in root.glob('raw/**/*.json'):
        data=json.loads(p.read_text())
        if not {'expectedStatus','actualStatus','controllerInvocations','caller','id'}<=data.keys():continue
        assert data['expectedStatus']==data['actualStatus']
        assert data['sourceSha']=='2e1d54b1daedc2babb0fef9b64d557f4df8852cb'
        cases.append(dict(path=str(p.relative_to(ROOT)),**{k:data[k] for k in ['id','caller','expectedStatus','actualStatus','controllerInvocations']}))
    matrix=[c for c in cases if c['id'].startswith('UC')]
    probes=[c for c in cases if c['id']=='D-UNLISTED']
    assert len(matrix)==72 and len(probes)==4
    assert all(c['controllerInvocations']==(1 if c['actualStatus']<400 else 0) for c in matrix)
    assert all(c['controllerInvocations']==0 for c in probes)
    return dict(xml_suites=len(suites),xml_totals=totals,matrix_cases=len(matrix),unlisted_cases=probes,security_cases=cases)

def verify(after_root):
    agg=module('review_agg','benchmarks/phase2/tools/aggregate_runs.py')
    smoke=module('review_smoke','docs/phase2/evidence/G6-03/validate_smoke_zip.py')
    baseline=json.loads((ROOT/'docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json').read_text())
    before=[agg.load_evidence(ROOT/r['evidence_path'].replace('\\','/')) for r in baseline['run_traceability']]
    paths=[after_root/f'docs/phase2/evidence/{task}/{name}-evidence.zip' for task,name in [
        ('G6-04','g604-after-run1-20261208T145307Z'),('G6-05','g605-after-run2-20261208T155303Z'),
        ('G6-06','g606-after-run3-20261208T164511Z')]]
    after=[agg.load_evidence(p) for p in paths]
    excluded=agg.load_evidence(after_root/'docs/phase2/evidence/G6-06/g606-after-run3-20261208T162726Z-evidence.zip')
    comp=agg.load_comparator()
    comparisons=[dict(before=b['run_id'],after=a['run_id'],**comp.compare_documents([b['manifest'],a['manifest']])) for b in before for a in after]
    assert all(c['comparable'] for c in comparisons)
    assert all(a['manifest']['source']['application_sha']==FROZEN and a['manifest']['source']['application_jar_sha256']==JAR for a in after+[excluded])
    exclusion=comp.compare_documents([before[0]['manifest'],excluded['manifest']])
    assert not exclusion['comparable'] and {m['field'] for m in exclusion['mismatches']}=={'hardware.cpu_model'}
    published=json.loads((after_root/'docs/phase2/evidence/G6-10/AFTER_AGGREGATE.json').read_text())
    fields=dict(w1_w2_operations=agg.aggregate_operations(after),w3_scenarios=agg.aggregate_w3(after),
                resources=agg.aggregate_resources(after),jvm_gc=agg.aggregate_simple(after,'jvm_gc'),
                mysql=agg.aggregate_mysql(after),mysql_query_digests=agg.aggregate_mysql_digests(after))
    matches={k:v==published[k] for k,v in fields.items()}
    assert all(matches.values())
    metrics=[]
    for workload,operation in [('w1','order_list'),('w2','checkout')]:
        for key in ['latency_p50_ms','latency_p95_ms','latency_p99_ms','request_rate_rps']:
            bs=stats([r['workloads'][workload]['operations'][operation][key] for r in before])
            af=stats([r['workloads'][workload]['operations'][operation][key] for r in after])
            for k in ['median','min','max','mean','population_stddev']:
                assert math.isclose(af[k],published['w1_w2_operations'][workload][operation]['across_runs'][key][k],rel_tol=1e-12)
            delta=af['median']-bs['median']
            metrics.append(dict(workload=workload,operation=operation,metric=key,before=bs,after=af,delta=delta,
                                percentage_change=delta/bs['median']*100 if bs['median'] else None))
    integrity=[]
    for directory in ['g5-20261206T082051Z-6df3d9','g506-final-20261207T193326Z']:
        manifest=ROOT/'docs/huyhoang/Evidence'/directory/'SHA256SUMS';count=0
        for line in manifest.read_text().splitlines():
            if not line.strip():continue
            expected,name=line.split(None,1);name=name.lstrip('*');p=ROOT/name
            if not p.is_file():p=manifest.parent/name
            assert hashlib.sha256(p.read_bytes()).hexdigest()==expected
            count+=1
        integrity.append(dict(path=str(manifest.relative_to(ROOT)),verified=count))
    comparator=ROOT/'benchmarks/phase2/kaggle/compare_manifests.py';lf=comparator.read_bytes()
    assert hashlib.sha256(lf.replace(b'\n',b'\r\n')).hexdigest()==smoke.APPROVED_COMPARATOR_SHA256
    portability=dict(lf_sha256=hashlib.sha256(lf).hexdigest(),recorded_crlf_sha256=smoke.APPROVED_COMPARATOR_SHA256,
                     approved_git_blob=smoke.APPROVED_BLOB,adaptation='Temporary CRLF comparator and POSIX baseline paths; repository files unchanged')
    with tempfile.TemporaryDirectory(prefix='g6-review-portability-') as temporary:
        folder=Path(temporary);smoke.COMPARATOR=folder/'comparator.py';smoke.COMPARATOR.write_bytes(lf.replace(b'\n',b'\r\n'))
        for r in baseline['run_traceability']:r['evidence_path']=r['evidence_path'].replace('\\','/')
        smoke.BASELINE=folder/'baseline.json';smoke.BASELINE.write_text(json.dumps(baseline))
        smoke_result=smoke.inspect(ROOT/'docs/phase2/evidence/G6-03/g603-after-smoke-20261208T141856Z-evidence.zip')
        smoke_result.pop('evidence_zip_path',None)
    with zipfile.ZipFile(ROOT/'docs/phase2/evidence/G6-03/g603-after-smoke-20261208T141856Z-evidence.zip') as z:
        smoke_result['c4_rounds']=c4_review(z)
    assert smoke_result['smoke_evidence_pass']
    records=[]
    for r in before+after+[excluded]:
        with zipfile.ZipFile(r['evidence_path']) as z:
            outcome=json.loads(z.read('official-result.json'));rounds=c4_review(z)
            logs=z.read('logs/backend.log').decode(errors='replace')
            events=[l for l in logs.splitlines() if 'Tranh chấp khóa tại /api/cart/items:' in l]
            records.append(dict(run_id=r['run_id'],sha256=r['evidence_sha256'],integrity=r['integrity'],
                source=r['manifest']['source'],locks=r['manifest']['locks'],started_at_utc=outcome['started_at_utc'],finished_at_utc=outcome['finished_at_utc'],
                operations={w:r['workloads'][w]['operations'] for w in ['w1','w2']},w3=r['w3'],
                c4_rounds=rounds,cart_add_deadlock_events=len(events),first_lock_event_utc=events[0][:24] if events else None,
                last_lock_event_utc=events[-1][:24] if events else None,
                io_sidecar_rows={n:len(z.read(n).splitlines()) for n in z.namelist() if n.endswith('.unavailable.jsonl')},
                w2_resources=r['resources']['w2']['labels'],whole_lifecycle_gc=r['jvm_gc'],
                c1_c2_state_review=c1_c2_review(z) if r in after else None))
    b5=[]
    ids={'BEFORE':['184b29add4f16d8bf1a0b5555672cbcbc559274014eb187fb9e63ab776ba5ff9','639f09cc4841cbce8dc66770e9e8265f220ce6feaeec6df1f067c83e232c9370','f4757c7eabd5cf1c761189dd2dc1d5c17ee80bf086369b45651204a8079e5f07'],
         'AFTER':['33667ee5ca23b320b8b684111335c01c2c4e361cdabd177612c49efb3fc33e45','639f09cc4841cbce8dc66770e9e8265f220ce6feaeec6df1f067c83e232c9370','376ffb1974160477d8c6287502c0a9218fe96ca8d11ac2002cae877e273e5422']}
    for group,group_records in [('BEFORE',before),('AFTER',after)]:
        for r in group_records:
            ds=[dict(digest=h,**r['mysql_digests']['w1'][h]) for h in ids[group]]
            totals={k:sum(d['delta'][k] for d in ds) for k in ['count_star','sum_timer_wait_ms','sum_rows_examined','sum_rows_sent']}
            requests=r['workloads']['w1']['operations']['order_list']['requests']
            b5.append(dict(group=group,run_id=r['run_id'],requests=requests,digests=ds,totals=totals,attributed_selects_per_request=totals['count_star']/requests))
    identities={}
    for sha in ['2e1d54b1daedc2babb0fef9b64d557f4df8852cb',FROZEN,'HEAD']:
        identities[sha]={p:subprocess.check_output(['git','rev-parse',sha+':'+p],cwd=ROOT,text=True).strip() for p in ['src/main','src/test','pom.xml','Dockerfile','compose.yaml','.mvn','mvnw','mvnw.cmd']}
    assert len({json.dumps(v,sort_keys=True) for v in identities.values()})==1
    return dict(kind='REVIEWER_DERIVED_EVIDENCE_NOT_OWNER_AGGREGATE_OR_HUMAN_APPROVAL',reviewed_head=REVIEWED,
                comparisons=comparisons,exclusion=exclusion,aggregate_field_matches=matches,metrics=metrics,
                manifests=integrity,smoke=smoke_result,validator_portability=portability,records=records,b5=b5,source_identities=identities,
                g5_cases=g5_case_review())

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--after-root',type=Path,required=True);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();result=verify(args.after_root)
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('PASS: offline reviewer verification; no application/test/benchmark execution; output:',args.output)
