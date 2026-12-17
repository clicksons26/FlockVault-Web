"""Apply only the reviewed read-only calendar integration to the exact LIVE source."""
from pathlib import Path
import re, subprocess
root=Path(__file__).resolve().parent.parent
index=root/'index.html'; worker=root/'service-worker.js'
assert subprocess.check_output(['git','hash-object',str(index)], text=True).strip()=='7432f484c9e3d5d42ec4c0466b2f61bb0801a06d', 'LIVE index changed: review first'
assert subprocess.check_output(['git','hash-object',str(worker)], text=True).strip()=='d77f68fe78b1215e66f4eeed88bc03a1103c6949', 'LIVE worker changed: review first'
h=index.read_bytes().decode('utf-8')
sw=worker.read_bytes().decode('utf-8')
def once(s,old,new):
    assert s.count(old)==1, ('unexpected marker',old,s.count(old))
    return s.replace(old,new,1)
assert 'fv54CalendarPanel' not in h
# Preserve the LIVE nav groups, account flow, data setup, all existing panels and code.
m=re.findall(r'<section\b[^>]*\bid="fvBackupPanel"[^>]*>',h)
assert len(m)==1, 'Backup panel marker changed'
panel=(root/'tests/phase54-live-panel.html').read_text()
h=once(h,m[0],panel+'\n'+m[0])
h=once(h,"Home:[['commandCenter','Dashboard'],","Home:[['commandCenter','Dashboard'],['fv54CalendarPanel','Farm calendar'],")
h=once(h,"Chores:[['fvChoresPanel','Daily chores'],","Chores:[['fvChoresPanel','Daily chores'],['fv54CalendarPanel','Farm calendar'],")
h=once(h,'<script src="smart-farm-assistant.js"></script>','<script src="smart-farm-assistant.js"></script><script src="./farm-calendar.js"></script>')
# Sync immediately whenever existing account bar renders and also on nav changes.
if 'function fvAccountUpdate(){' in h:
    h=once(h,'function fvAccountUpdate(){','function fvAccountUpdate(){window.fv54CalendarSync?.();')
else:
    h=once(h,'if(sig!==signature){signature=sig;','if(sig!==signature){window.fv54CalendarSync?.();signature=sig;')
sw=once(sw,"CACHE_PREFIX + '530'","CACHE_PREFIX + '541'")
sw=once(sw,"'./smart-farm-assistant.js','./manifest.webmanifest'","'./smart-farm-assistant.js','./farm-calendar.js','./manifest.webmanifest'")
assert "CACHE_PREFIX = 'flockvault-live-shell:' + self.registration.scope + ':'" in sw
index.write_bytes(h.encode('utf-8'));worker.write_bytes(sw.encode('utf-8'))
print('LIVE-only integration; exact baseline verified. No settings, auth, schema or farm data changes.')
