from pathlib import Path
p=Path('index.html');s=p.read_bytes().decode('utf-8')
def sub(a,b):
 global s
 if s.count(a)!=1: raise RuntimeError('Expected exactly one legacy planner patch anchor: '+a[:120])
 s=s.replace(a,b,1)
sub("add(box,'p',(p.fv426_date||'Date not set')+' · '+(p.fv426_status||'Planned'));add(box,'p',check(p.fv426_male,p.fv426_female).message);if(p.fv426_notes)add(box,'p',p.fv426_notes);const del=add(box,'button','Move to Trash');","add(box,'p',(p.fv426_date||'Date not set')+' · '+(p.fv573_group?.state||p.fv426_status||'Planned'));add(box,'p',check(p.fv426_male,p.fv426_female).message);if(p.fv426_notes)add(box,'p',p.fv426_notes);if(p.fv573_group){add(box,'p','Activated history: manage this group in Breeding season planner.');continue;}const del=add(box,'button','Move to Trash');")
sub("if(!confirm('Move this pairing plan to Trash? Bird profiles and family links will not change.'))return;try{const payload={...p,_fv_trashed_at:new Date().toISOString()};const {error}=await api.from('farm_records').update({payload}).eq('farm_id',farm).eq('id',r.id);if(error)throw error;await load();","if(!confirm('Move this pairing plan to Trash? Bird profiles and family links will not change.'))return;try{const payload={...p,_fv_trashed_at:new Date().toISOString()};const {data,error}=await api.from('farm_records').update({payload}).eq('farm_id',farm).eq('id',r.id).eq('record_type','hatch').eq('payload',JSON.stringify(p)).select('id').single();if(error||!data?.id)throw Error('Plan changed or could not be verified; refresh before retrying.');await load();")
p.write_bytes(s.encode('utf-8'))
