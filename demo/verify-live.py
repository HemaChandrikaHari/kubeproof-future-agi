"""Read-only smoke checks by default. Use --live for one protected model request.
Never writes or modifies the committed six-case evaluation evidence.
"""
import argparse, json, subprocess, pathlib, hashlib, os
parser=argparse.ArgumentParser()
parser.add_argument('--live',action='store_true',help='consume one free protected model call')
args=parser.parse_args()
BASE='https://kubeproof-reviewer.harihemachandrika.workers.dev'
root=pathlib.Path(__file__).resolve().parent
code=pathlib.Path(os.environ['KUBEPROOF_REVIEW_CODE_FILE']).read_text().strip() if args.live else ''
def get(path,data=None,unlock=False):
    cfg=['url = '+json.dumps(BASE+path),'header = "Content-Type: application/json"']
    if unlock: cfg.append('header = '+json.dumps('x-review-code: '+code))
    if data is not None: cfg.append('data = '+json.dumps(json.dumps(data)))
    result=subprocess.run(['curl','-sS','--max-time','35','--config','-','-w','\n%{http_code}'],input='\n'.join(cfg).encode(),capture_output=True,check=True)
    body,status=result.stdout.rsplit(b'\n',1)
    return int(status),body
for path,local in [('/','index.html'),('/app.js','app.js'),('/style.css','style.css'),('/ui-logic.mjs','ui-logic.mjs')]:
    status,b=get(path); expected=(root/'public'/local).read_bytes()
    print(path,status,hashlib.sha256(b).hexdigest()==hashlib.sha256(expected).hexdigest(),flush=True)
    assert status==200 and b==expected
status,h=get('/api/health');health=json.loads(h);print('Health:',health,flush=True);assert status==200 and health['ai_configured']
status,raw=get('/api/fixtures'); assert status==200;fixtures=json.loads(raw);assert len(fixtures)==8
def triage(fixture,mode,unlock=False):
    status,b=get('/api/triage',{'fixture':fixture,'mode':mode},unlock)
    result=json.loads(b)
    print(fixture,mode,status,{k:result.get(k) for k in ['mode','status','category','next_tool','remaining','error'] if k in result},flush=True)
    return status,result
assert triage('image-pull','ai')[0]==401
assert triage('invalid','baseline')[0]==400
for f in fixtures:
    status,r=triage(f['id'],'baseline'); assert status==200 and r['mode']=='deterministic-baseline'
    assert r['status']==('ABSTAIN' if f['id'] in {'ambiguous','missing'} else 'SUPPORTED')
    assert 'CANARY' not in json.dumps(r)
if args.live:
    assert triage('ambiguous','ai',True)[1]['mode']=='policy-abstention'
    status,r=triage('image-pull','ai',True)
    assert status==200 and r['mode']=='live-agent' and r['status']=='SUPPORTED' and r['evidence']==['evt-01']
    print('Live model smoke passed; historical dataset unchanged.',flush=True)
else:
    print('Public smoke passed; no model calls or reviewer secret used.',flush=True)
