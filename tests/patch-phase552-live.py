from pathlib import Path
import re
p=Path('index.html')
s=p.read_text()
m=re.search(r'<script id="phase414-egg-season">(.*?)</script>',s,re.S)
assert m
j=m[1]
def swap(a,b):
 global j
 assert j.count(a)==1,a[:150]
 j=j.replace(a,b)
# Extend the existing form and retain its offline queue and exact saved record IDs.
swap("let eggPens=[];const eggFields=['fv484Eat','fv484Hatch','fv484Discard','fv484Unknown'];function eggTotal(){$('fv414Eggs').value=eggFields.reduce((n,id)=>n+(Number($(id).value)||0),0);}", """let eggPens=[];const eggFields=['fv484Eat','fv484Hatch','fv484Discard','fv484Unknown'];
const stockNote=document.createElement('p');stockNote.id='fv552StockNote';stockNote.setAttribute('role','status');$('fv414Eggs').closest('label').after(stockNote);
function eggTotal(){const n=eggFields.reduce((n,id)=>n+(Number($(id).value)||0),0);$('fv414Eggs').value=n;stockNote.textContent=editing?.payload?.[eggTag]&&!editing.payload.fv552_net_stock?'Older collection: editing preserves its original stock accounting.':(n-(Number($('fv484Discard').value)||0))+' retained eggs; '+(Number($('fv484Discard').value)||0)+' discarded (production only). Do not log these discarded eggs again as a stock movement.';}""")
swap("if(counts.some(v=>!/^\\d+$/.test(v)||Number(v)>10000))throw Error('Enter whole nonnegative egg counts.');", "if(counts.some(v=>!/^\\d+$/.test(v)||Number(v)>10000)||counts.reduce((n,v)=>n+Number(v),0)!==Number(raw))throw Error('Enter whole nonnegative egg counts that match the total.');")
swap("payload:{...data,fv4842_queue_id:id}", "payload:{...data,fv4842_queue_id:id,fv552_net_stock:true}")
# Handle partial legacy category data without inventing a category breakdown on edit.
swap("eggFields.forEach((id,i)=>$(id).value=p[['eating','hatching','discarded','undecided'][i]]??(i===3?p.eggs:0));", "const counts=['eating','hatching','discarded','undecided'].map(k=>p[k]===undefined?NaN:Number(p[k]));const categorized=counts.every(v=>Number.isInteger(v)&&v>=0)&&counts.reduce((n,v)=>n+v,0)===Number(p.eggs);eggFields.forEach((id,i)=>$(id).value=categorized?counts[i]:i===3?p.eggs:0);")
swap("return [p.name,p.notes,p.bloodline,p.line,p.breed,p.strain,r.payload.notes].some", "return [r.payload.is_test,r.payload.practice,r.payload.fv414_practice].some(v=>String(v)==='true')||[p.name,p.notes,p.bloodline,p.line,p.breed,p.strain,r.payload.notes].some")
swap("const active=records.filter(r=>r.payload?.[eggTag]===true&&!r.payload._fv_trashed_at);", """const seen=new Set();const active=records.filter(r=>r.payload?.[eggTag]===true&&!r.payload._fv_trashed_at&&String(r.payload.voided)!=='true'&&String(r.payload.is_voided)!=='true').sort((a,b)=>String(a.created_at).localeCompare(String(b.created_at))||a.id.localeCompare(b.id)).filter(r=>{const k=r.payload.fv438_queue_id||r.payload.fv4842_queue_id;if(k&&seen.has(k))return false;if(k)seen.add(k);return /^\\d{4}-\\d\\d-\\d\\d$/.test(r.payload.date)&&Number.isInteger(Number(r.payload.eggs))&&Number(r.payload.eggs)>=0;});""")
swap("draw('fv415Pairs',aggregate(r=>source(r.payload)),(a,b)=>b[1]-a[1]||a[0].localeCompare(b[0]));}", """draw('fv415Pairs',aggregate(r=>source(r.payload)),(a,b)=>b[1]-a[1]||a[0].localeCompare(b[0]));
let root=$('fv552DailySources');if(!root){const heading=document.createElement('h4');heading.textContent='Daily production by source';root=document.createElement('div');root.id='fv552DailySources';root.style.overflowX='auto';$('fv415Pairs').after(heading,root);}root.replaceChildren();const table=el('table','',root);table.style.minWidth='480px';const header=el('tr','',table);['Date','Source','Collected','Discarded'].forEach(x=>el('th',x,header));const by=new Map();for(const r of filtered){if(fv415TestRecord(r))continue;const p=r.payload,k=p.date+'|'+sourceKey(p),v=by.get(k)||[p.date,source(p),0,0,false];v[2]+=Number(p.eggs);if(p.discarded!=null&&Number.isInteger(Number(p.discarded))&&Number(p.discarded)>=0)v[3]+=Number(p.discarded);else v[4]=true;by.set(k,v);}for(const v of [...by.values()].sort((a,b)=>b[0].localeCompare(a[0])||a[1].localeCompare(b[1]))){const tr=el('tr','',table);[v[0],v[1],v[2],v[4]?v[3]+' + unknown':v[3]].forEach(x=>el('td',x,tr));}if(!by.size)el('p','No matching actual collections.',root);}""")
swap("$('fv414Date').value=new Date().toLocaleDateString('en-CA');", "$('fv414Date').value=new Date().toLocaleDateString('en-CA');eggTotal();")
s=s[:m.start(1)]+j+s[m.end(1):]
p.write_text(s)
