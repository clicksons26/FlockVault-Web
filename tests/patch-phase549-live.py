from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent.parent
index=root/'index.html';worker=root/'service-worker.js'
assert subprocess.check_output(['git','hash-object',str(index)],text=True).strip()=='3ee743b1c250c0905ce825543051bac18fb2fb06'
assert subprocess.check_output(['git','hash-object',str(worker)],text=True).strip()=='dbcab93ebde183ad9e0142e22b656121cae1073c'
h=index.read_bytes().decode()
def rep(a,b):
 global h
 assert h.count(a)==1,repr(a)
 h=h.replace(a,b,1)
rep('<section class="panel" id="fvBackupPanel">',(root/'tests/phase549-recovery-panel.html').read_text().strip()+'\n<section class="panel" id="fvBackupPanel">')
rep('<script src="./health-center.js"></script>','<script src="./health-center.js"></script><script src="./recovery-center.js"></script>')
rep('const fvBackupCenter=window.fvInitBackupCenter','const fvRecoveryCenter=window.fvInitRecoveryCenter?.(()=>({api,ctx,me,manager}));\nconst fvBackupCenter=window.fvInitBackupCenter')
rep('fvHealthCenter?.sync();fvBackupCenter?.sync();','fvHealthCenter?.sync();fvRecoveryCenter?.sync();fvBackupCenter?.sync();')
rep("Care:[['fv548HealthPanel','Farm health'],","Care:[['fv548HealthPanel','Farm health'],['fv549RecoveryPanel','Quarantine & recovery'],")
rep("const managerOnly=new Set(['fv548HealthPanel'","const managerOnly=new Set(['fv549RecoveryPanel','fv548HealthPanel'")
rep("if(id==='fv548HealthPanel')window.fv548HealthRefresh?.();","if(id==='fv548HealthPanel')window.fv548HealthRefresh?.();if(id==='fv549RecoveryPanel')window.fv549RecoveryRefresh?.();")
sw=worker.read_bytes().decode()
assert sw.count('548-health')==1 and sw.count("'./health-center.js'")==1
sw=sw.replace('548-health','549-recovery').replace("'./health-center.js'","'./health-center.js','./recovery-center.js'")
index.write_bytes(h.encode());worker.write_bytes(sw.encode())
print('Integrated recovery center against exact LIVE baseline.')
