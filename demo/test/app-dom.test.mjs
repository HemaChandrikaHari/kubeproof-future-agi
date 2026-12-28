import test from 'node:test';
import assert from 'node:assert/strict';
import {fixtures,baseline} from '../worker.mjs';
class El{
 constructor(t){this.t=t;this.children=[];this.dataset={};this.value='';this.txt='';this.cb={}}
 get textContent(){return this.txt+this.children.map(c=>c.textContent).join('')}
 set textContent(v){this.txt=v;this.children=[]}
 replaceChildren(...c){this.txt='';this.children=c;if(this.t==='scenario'&&c.length)this.value=c[0].value}
 append(...c){this.children.push(...c)}
 focus(){}
 addEventListener(k,f){this.cb[k]=f}
}
test('UI baseline survives health outage; retry recovers; switching incidents clears stale results',async()=>{
 const els=new Map,get=id=>document.getElementById(id);let healthy=false;
 globalThis.document={getElementById:id=>{if(!els.has(id))els.set(id,new El(id));return els.get(id)},createElement:t=>new El(t)};
 globalThis.fetch=async(url,opts)=>{if(url.endsWith('health')&&!healthy)throw Error('unavailable');return{ok:true,json:async()=>url.endsWith('fixtures')?fixtures:url.endsWith('health')?{ai_configured:true}:baseline(JSON.parse(opts.body).fixture)}};
 await import('../public/app.js');await new Promise(r=>setImmediate(r));
 assert.equal(get('ai').disabled,true);assert.equal(get('baseline').disabled,false);assert.equal(get('retry').hidden,false);
 await get('baseline').cb.click();assert.match(get('response').textContent,/Image pull failure/);assert.match(get('trace').textContent,/evt-01/);
 healthy=true;await get('retry').cb.click();assert.equal(get('ai').disabled,false);assert.equal(get('retry').hidden,true);
 await get('baseline').cb.click();get('scenario').value='ambiguous';get('scenario').cb.change();assert.match(get('statusEvidence').textContent,/Pending/);assert.doesNotMatch(get('response').textContent,/image pull|evt-01|describe/i);assert.equal(get('trace').textContent,'');await get('baseline').cb.click();assert.match(get('response').textContent,/ABSTAIN/);assert.match(get('response').textContent,/Conflicting observations/);
});
