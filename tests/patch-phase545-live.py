from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent.parent
index=root/'index.html';worker=root/'service-worker.js'
assert subprocess.check_output(['git','hash-object',str(index)],text=True).strip()=='f4c3a88460900786800bf66b9b02a7162449001a'
assert subprocess.check_output(['git','hash-object',str(worker)],text=True).strip()=='97bd14a7d235070ba362cd1055d86f08952b0689'
h=index.read_bytes().decode()
def rep(a,b):
 global h
 assert h.count(a)==1,repr(a)
 h=h.replace(a,b,1)
rep('<section class="panel" id="fvBackupPanel">',(root/'tests/phase545-acquisition-panel.html').read_text().strip()+'\n<section class="panel" id="fvBackupPanel">')
rep('<script src="./egg-inventory.js"></script>','<script src="./egg-inventory.js"></script><script src="./acquisitions.js"></script>')
rep('const fvBackupCenter=window.fvInitBackupCenter','const fvAcquisitions=window.fvInitAcquisitions?.(()=>({api,ctx,me,manager}),async b=>{if(b.ctx?.farm_id!==ctx?.farm_id||b.me?.id!==me?.id||b.api!==api)return;await refresh();if(b.ctx?.farm_id!==ctx?.farm_id||b.me?.id!==me?.id||b.api!==api)return;await rLoad();await fLoad();});\nconst fvBackupCenter=window.fvInitBackupCenter')
rep('fvEggStock?.sync();fvBackupCenter?.sync();','fvEggStock?.sync();fvAcquisitions?.sync();fvBackupCenter?.sync();')
rep("Business:[['salesPanel','Sales'],","Business:[['salesPanel','Sales'],['fv545AcquisitionPanel','Acquisitions'],")
rep("const managerOnly=new Set(['fv544EggPanel'","const managerOnly=new Set(['fv545AcquisitionPanel','fv544EggPanel'")
rep("if(id==='fv544EggPanel')window.fv544EggRefresh?.();","if(id==='fv544EggPanel')window.fv544EggRefresh?.();if(id==='fv545AcquisitionPanel')window.fv545AcqRefresh?.();")
rep("function fExpense(r){const p=r.payload||{};","function fExpense(r){const p=r.payload||{};if(p.fv545_acquisition===true){if(p.acquisition_kind!=='purchase'||p.voided===true||p._fv_trashed_at||p.receipt_id||!/^\\d{4}-\\d{2}-\\d{2}$/.test(String(p.purchase_date||''))||!Number.isSafeInteger(Number(p.amount_cents))||Number(p.amount_cents)<=0)return null;return {type:'acquisition_expense',date:p.purchase_date,category:p.category||'Farm acquisition',vendor:p.vendor||'',cents:Number(p.amount_cents),classification:'',id:r.id}}")
rep("expenses=rows.filter(r=>r.type==='receipt_expense'||r.type==='trade_cash_out')","expenses=rows.filter(r=>r.type==='receipt_expense'||r.type==='trade_cash_out'||r.type==='acquisition_expense')")
rep("expenses.filter(r=>r.type==='trade_cash_out').length+' cash-out trade(s)'","expenses.filter(r=>r.type==='trade_cash_out').length+' cash-out trade(s) · '+expenses.filter(r=>r.type==='acquisition_expense').length+' acquisition expense(s)'")
rep('Partial cash-flow totals: includes Receipt Vault expenses, recognized farm sales, and actual trade cash in/out.','Partial cash-flow totals: includes Receipt Vault expenses, recognized farm sales, actual trade cash in/out, and purchases not linked to a receipt.')
rep('No Receipt Vault expenses in this period.','No recorded expenses in this period.')
sw=worker.read_bytes().decode()
assert sw.count("CACHE_PREFIX + '544-egg-stock'")==1 and sw.count("'./egg-inventory.js'")==1
sw=sw.replace("CACHE_PREFIX + '544-egg-stock'","CACHE_PREFIX + '545-acquisitions'").replace("'./egg-inventory.js'","'./egg-inventory.js','./acquisitions.js'")
index.write_bytes(h.encode());worker.write_bytes(sw.encode())
print('Integrated acquisitions into exact LIVE source.')
