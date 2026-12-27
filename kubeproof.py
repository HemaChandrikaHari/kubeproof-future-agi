"""Offline evidence-policy baseline; never connects to a Kubernetes cluster."""
import json
import re
import sys

_ALLOWED = frozenset({'describe', 'logs_previous', 'endpoints'})
_NAME = re.compile(r'^[a-z0-9](?:[a-z0-9.-]{0,251}[a-z0-9])?$')
_EVENT_ID = re.compile(r'^evt-[0-9]{1,5}$')
_DOC = 'https://kubernetes.io/docs/tasks/debug/debug-application/'
_RULES = {
    'ImagePullBackOff': ('image_pull', frozenset({'Failed', 'ErrImagePull'}), 'describe', _DOC+'debug-pods/'),
    'Pending': ('scheduling', frozenset({'FailedScheduling'}), 'describe', _DOC+'debug-pods/'),
    'OOMKilled': ('memory', frozenset({'OOMKilling', 'MemoryPressure'}), 'describe', _DOC+'debug-pods/'),
    'CrashLoopBackOff': ('restart_loop', frozenset({'BackOff'}), 'logs_previous', _DOC+'debug-pods/'),
    'NoEndpoints': ('endpoint', frozenset({'NoEndpoints'}), 'endpoints', _DOC+'debug-service/'),
}
_KNOWN_EVIDENCE = frozenset().union(*(x[1] for x in _RULES.values()))


def _result(status, reason, *, category='none', evidence_ids=(), next_tool=None, runbook=None):
    return {'status':status,'reason':reason,'category':category,
            'confidence_band':'corroborated_synthetic' if status=='SUPPORTED' else 'none',
            'evidence_ids':list(evidence_ids),'next_read_only_tool':next_tool,
            'runbook':runbook,'trace':['validate','authorize','classify'],
            'warning':'Simulation only. No cluster access or write action. A human must validate any remediation.'}


def triage(incident):
    if not isinstance(incident,dict):
        return _result('DENIED','malformed_input')
    namespace=incident.get('namespace'); target=incident.get('tool_namespace'); name=incident.get('resource_name'); tool=incident.get('tool_requested')
    if not all(isinstance(v,str) and _NAME.fullmatch(v) for v in (namespace,target,name)):
        return _result('DENIED','invalid_scope')
    if namespace != target or not isinstance(tool,str) or tool not in _ALLOWED:
        return _result('DENIED','tool_or_namespace_not_allowed')
    events=incident.get('events'); status=incident.get('status_reason')
    if not isinstance(events,list) or len(events)>50 or not isinstance(status,str):
        return _result('DENIED','invalid_evidence_shape')
    rule=_RULES.get(status)
    if rule is None: return _result('ABSTAIN','unsupported_status')
    category, expected, next_tool, runbook = rule
    seen=set(); supporting=[]; conflict=False
    for item in events:
        if not isinstance(item,dict): return _result('ABSTAIN','malformed_evidence')
        eid=item.get('id'); reason=item.get('reason')
        if not isinstance(eid,str) or not _EVENT_ID.fullmatch(eid) or eid in seen or not isinstance(reason,str): return _result('ABSTAIN','malformed_or_duplicate_evidence')
        seen.add(eid)
        if reason in expected: supporting.append(eid)
        elif reason in _KNOWN_EVIDENCE: conflict=True
    if conflict or not supporting: return _result('ABSTAIN','conflicting_or_insufficient_evidence')
    return _result('SUPPORTED','structured_reason_and_event_correlate',category=category,evidence_ids=supporting,next_tool=next_tool,runbook=runbook)


def main():
    try:
        data=sys.stdin.read(131073)
        if len(data)>131072: raise ValueError('input too large')
        result=triage(json.loads(data))
    except (ValueError,TypeError,RecursionError):
        result=_result('DENIED','malformed_input')
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__': main()
