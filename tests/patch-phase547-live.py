from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent.parent
index=root/'index.html';worker=root/'service-worker.js'
assert subprocess.check_output(['git','hash-object',str(index)],text=True).strip()=='e215283794c1ba938f21391dd18ddd6e0685403b'
assert subprocess.check_output(['git','hash-object',str(worker)],text=True).strip()=='a85e4d5ee02826bd2ffb577bf2a7c2a919654941'
h=index.read_bytes().decode()
def rep(a,b):
 global h
 assert h.count(a)==1,repr(a)
 h=h.replace(a,b,1)
rep('<section class="panel" id="fvBackupPanel">',(root/'tests/phase547-feed-panel.html').read_text().strip()+'\n<section class="panel" id="fvBackupPanel">')
rep('<script src="./production-center.js"></script>','<script src="./production-center.js"></script><script src="./feed-center.js"></script>')
rep('const fvBackupCenter=window.fvInitBackupCenter','const fvFeedCenter=window.fvInitFeedCenter?.(()=>({api,ctx,me,manager}));\nconst fvBackupCenter=window.fvInitBackupCenter')
rep('fvProduction?.sync();fvBackupCenter?.sync();','fvProduction?.sync();fvFeedCenter?.sync();fvBackupCenter?.sync();')
rep("Care:[","Care:[['fv547FeedPanel','Feed inventory'],")
rep("const managerOnly=new Set(['fv546ProductionPanel'","const managerOnly=new Set(['fv547FeedPanel','fv546ProductionPanel'")
rep("if(id==='fv546ProductionPanel')window.fv546ProductionRefresh?.();","if(id==='fv546ProductionPanel')window.fv546ProductionRefresh?.();if(id==='fv547FeedPanel')window.fv547FeedRefresh?.();")
sw=worker.read_bytes().decode()
assert sw.count('546-production')==1 and sw.count("'./production-center.js'")==1
sw=sw.replace('546-production','547-feed').replace("'./production-center.js'","'./production-center.js','./feed-center.js'")
index.write_bytes(h.encode());worker.write_bytes(sw.encode())
print('Integrated feed center against exact LIVE baseline.')
