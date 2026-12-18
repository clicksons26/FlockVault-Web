from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent.parent
index=root/'index.html';worker=root/'service-worker.js'
def exact(path,sha):
 assert subprocess.check_output(['git','hash-object',str(path)],text=True).strip()==sha,str(path)
exact(index,'663f21ce62baf0abe6bdd8582f984d16c8f08a10')
exact(worker,'c855430154ef8c0bd6b5e2730eafe3f278e877e4')
h=index.read_bytes().decode()
def rep(a,b):
 global h
 assert h.count(a)==1,repr(a)
 h=h.replace(a,b,1)
rep('<section class="panel" id="fvBackupPanel">',(root/'tests/phase550-task-panel.html').read_text().strip()+'\n<section class="panel" id="fvBackupPanel">')
rep('<script src="./recovery-center.js"></script>','<script src="./recovery-center.js"></script><script src="./task-center.js"></script>')
rep('const fvBackupCenter=window.fvInitBackupCenter','const fvTaskCenter=window.fvInitTaskCenter?.(()=>({api,ctx,me,manager}),()=>({smart:window.fv54CalendarSource,calendar:window.fv55CalendarModel,health:window.fv55HealthModel,recovery:window.fv55RecoveryModel,feed:window.fv55FeedModel}));\nconst fvBackupCenter=window.fvInitBackupCenter')
rep('fvRecoveryCenter?.sync();fvBackupCenter?.sync();','fvRecoveryCenter?.sync();fvTaskCenter?.sync();fvBackupCenter?.sync();')
rep("Home:[['commandCenter','Dashboard'],","Home:[['commandCenter','Dashboard'],['fv550TaskPanel','Farm tasks'],")
rep("const managerOnly=new Set(['fv549RecoveryPanel'","const managerOnly=new Set(['fv550TaskPanel','fv549RecoveryPanel'")
rep("if(id==='fv549RecoveryPanel')window.fv549RecoveryRefresh?.();","if(id==='fv549RecoveryPanel')window.fv549RecoveryRefresh?.();if(id==='fv550TaskPanel')window.fv550TaskRefresh?.();")
sw=worker.read_bytes().decode()
assert sw.count('549-recovery')==1 and sw.count("'./recovery-center.js'")==1
sw=sw.replace('549-recovery','550-tasks').replace("'./recovery-center.js'","'./recovery-center.js','./task-center.js'")
for filename,sha,anchor,exp in [
 ('feed-center.js','317d08f2059d6965b7994897f03df592a1717331','else root.fvInitFeedCenter=init;','else {root.fvInitFeedCenter=init;root.fv55FeedModel=calculate;}'),
 ('health-center.js','2237ee914aaa27471d3e366724a3ea65498ce85c','else root.fvInitHealthCenter=init;','else {root.fvInitHealthCenter=init;root.fv55HealthModel=calculate;}'),
 ('recovery-center.js','bdb6a30873d686a5a6c47cf3e2e99560bf14ca28','else root.fvInitRecoveryCenter=init;','else {root.fvInitRecoveryCenter=init;root.fv55RecoveryModel=calculate;}'),
 ('farm-calendar.js','9425ef21f733f6ae84041d838c497311033208e2','if(root.document){','if(root.document){\n root.fv55CalendarModel=calendarModel;')]:
 p=root/filename;exact(p,sha);s=p.read_bytes().decode();assert s.count(anchor)==1,filename;p.write_bytes(s.replace(anchor,exp,1).encode())
index.write_bytes(h.encode());worker.write_bytes(sw.encode())
print('Integrated task center and exposed existing calculation models against exact LIVE baseline.')
