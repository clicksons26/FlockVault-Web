from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent.parent
index=root/'index.html';worker=root/'service-worker.js'
assert subprocess.check_output(['git','hash-object',str(index)],text=True).strip()=='7529419702e44e62cff09434b8e0b3a6d1db723b'
assert subprocess.check_output(['git','hash-object',str(worker)],text=True).strip()=='c60fd5b2a5dd3d05e78d0104145430207d555941'
h=index.read_bytes().decode()
def rep(a,b):
 global h
 assert h.count(a)==1,repr(a)
 h=h.replace(a,b,1)
rep('<section class="panel" id="fvBackupPanel">',(root/'tests/phase544-egg-panel.html').read_text().strip()+'\n<section class="panel" id="fvBackupPanel">')
rep('<script src="./trade-center.js"></script>','<script src="./trade-center.js"></script><script src="./egg-inventory.js"></script>')
rep('const fvBackupCenter=window.fvInitBackupCenter','const fvEggStock=window.fvInitEggStock?.(()=>({api,ctx,me,manager}));\nconst fvBackupCenter=window.fvInitBackupCenter')
rep('fvTradeCenter?.sync();fvBackupCenter?.sync();','fvTradeCenter?.sync();fvEggStock?.sync();fvBackupCenter?.sync();')
rep("['fv54CalendarPanel','Farm calendar'],['fvCommandPanel','Farm overview']", "['fv54CalendarPanel','Farm calendar'],['fv544EggPanel','Egg inventory'],['fvCommandPanel','Farm overview']")
rep("const managerOnly=new Set(['registrationPanel'", "const managerOnly=new Set(['fv544EggPanel','registrationPanel'")
rep('function show(id,notify=true){selected=id;', "function show(id,notify=true){selected=id;if(id==='fv544EggPanel')window.fv544EggRefresh?.();")
rep('<button type="button" id="incSave">','<label>Egg inventory source <select id="fv544BatchStockSource"><option value="review">Review later (not deducted yet)</option><option value="from_stock">From available egg inventory</option><option value="external">Outside tracked inventory / already excluded</option></select></label><p class="muted">Choose From available egg inventory only if these eggs are leaving your tracked stock now.</p><button type="button" id="incSave">')
rep('eggs_set:eggs,set_date:date,days,lockdown_day:lock,','eggs_set:eggs,set_date:date,fv544_egg_source:$(\'fv544BatchStockSource\').value,days,lockdown_day:lock,')
sw=worker.read_bytes().decode()
assert sw.count("CACHE_PREFIX + '543-trades'")==1 and sw.count("'./trade-center.js'")==1
sw=sw.replace("CACHE_PREFIX + '543-trades'","CACHE_PREFIX + '544-egg-stock'").replace("'./trade-center.js'","'./trade-center.js','./egg-inventory.js'")
index.write_bytes(h.encode());worker.write_bytes(sw.encode())
print('Integrated egg inventory into exact LIVE source.')
