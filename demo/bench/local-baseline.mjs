import {baseline,fixtures} from '../worker.mjs';
import {performance} from 'node:perf_hooks';
const runs=[];for(let i=0;i<2000;i++){const t=performance.now();const r=baseline(fixtures[i%fixtures.length].id);runs.push(performance.now()-t);if(!['SUPPORTED','ABSTAIN'].includes(r.status))throw Error('invalid')}
runs.sort((a,b)=>a-b);console.log(JSON.stringify({local_synthetic_baseline_runs:runs.length,p50_ms:runs[Math.floor(runs.length*.5)],p95_ms:runs[Math.floor(runs.length*.95)],max_ms:runs.at(-1),external_requests:0}))
