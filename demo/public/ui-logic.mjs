export async function fetchJSON(path,options={},fetcher=fetch,timeout=26000){
 const controller=new AbortController();const timer=setTimeout(()=>controller.abort(),timeout);
 try{const response=await fetcher(path,{...options,signal:controller.signal});
 let data;try{data=await response.json()}catch{data={error:'UNAVAILABLE'}}
 return {ok:response.ok,status:response.status,data};
 }finally{clearTimeout(timer)}
}
function fixtureValid(x){return x&&typeof x.id==='string'&&typeof x.title==='string'&&typeof x.status==='string'&&Array.isArray(x.events)&&x.events.every(e=>e&&typeof e.id==='string'&&typeof e.reason==='string')}
export async function loadDemo(request=fetchJSON){
 const [f,h]=await Promise.allSettled([request('/api/fixtures',{},fetch,7000),request('/api/health',{},fetch,5000)]);
 if(f.status!=='fulfilled'||!f.value.ok||!Array.isArray(f.value.data)||!f.value.data.length||!f.value.data.every(fixtureValid))throw Error('Fixture list unavailable');
 return {fixtures:f.value.data,aiReady:h.status==='fulfilled'&&h.value.ok&&h.value.data?.ai_configured===true};
}
export function resultValid(r){
 return !!r&&['SUPPORTED','ABSTAIN'].includes(r.status)&&typeof r.mode==='string'&&typeof r.category==='string'&&typeof r.summary==='string'&&typeof r.reason==='string'&&Array.isArray(r.evidence)&&r.evidence.every(x=>typeof x==='string')&&(r.next_tool===null||typeof r.next_tool==='string')&&(r.runbook===null||typeof r.runbook==='string')&&Array.isArray(r.trace)&&r.trace.every(x=>x&&typeof x.step==='string'&&typeof x.detail==='string');
}
