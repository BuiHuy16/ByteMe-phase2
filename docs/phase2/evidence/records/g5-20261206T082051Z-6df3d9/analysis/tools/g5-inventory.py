import json,pathlib,re
s=json.loads(pathlib.Path('/tmp/g5-active.json').read_text());e=pathlib.Path(s['evidence']);w=pathlib.Path(s['worktree'])
counts={'approvedOperationsPreserveRolePolicy':72,'registeredUnlistedRouteMustNeverInvokeController':4,'invalidBearerNeverReachesControllerInProtectedChain':3,'publicInfrastructureRemainsReachableThroughProductionChain':2,'laterRowFailureDoesNotMutateEarlierManagedRow':3,'preIntegrationC1CampaignHasEligibleTransactionOverlap':45,'laterFoodRejectionRollsBackEarlierReservation':2,'realMutationRoutesMapHeldLocksTo409AndRollback':6,'orderListMustUseAtMostFourSelects':4,'actualRepositoriesFailFastRollbackAndMapTo409':3,'createCustomerDetectsMySqlDuplicateAndPreservesCause':2}
rows=[]
for p in sorted((w/'src/test/java').rglob('*.java')):
 text=p.read_text();methods=[]
 for m in re.finditer(r'@(?:org\.junit\.jupiter\.(?:api|params)\.)?(Test|ParameterizedTest|RepeatedTest)\b',text):
  v=re.search(r'\bvoid\s+(\w+)\s*\(',text[m.end():]);methods.append({'method':v[1],'annotation':m[1],'expected_invocations':counts.get(v[1],1)})
 if methods:rows.append({'class':'.'.join(p.relative_to(w/'src/test/java').with_suffix('').parts),'path':str(p.relative_to(w)),'methods':methods})
assert len(rows)==21 and sum(len(x['methods']) for x in rows)==140 and sum(m['expected_invocations'] for x in rows for m in x['methods'])==275
assert not any(re.search(r'@Disabled\b|disabledWithoutDocker\s*=\s*true',p.read_text()) for p in (w/'src/test/java').rglob('*.java'))
(e/'analysis/expected-inventory.json').write_text(json.dumps({'source_sha':s['sha'],'classes':rows,'totals':{'classes':21,'methods':140,'invocations':275},'provider_cardinality_source':'Values/matrix/repetition inspected in current source; no disabled tests or *IT.java; no custom profiles or bound Failsafe'},indent=2))
print('STATIC_INVENTORY_VERIFIED_21_140_275')
