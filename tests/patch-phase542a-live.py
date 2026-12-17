"""Apply the tested interactive calendar only to the exact LIVE 54.1 baseline."""
import re, subprocess
from pathlib import Path
root=Path(__file__).resolve().parent.parent
index=root/'index.html'; worker=root/'service-worker.js'
assert subprocess.check_output(['git','hash-object',str(index)],text=True).strip()=='c80122db16b6bc021748624ce48bfe37e98d2c5b','LIVE index changed'
assert subprocess.check_output(['git','hash-object',str(worker)],text=True).strip()=='8c0d3608dea701cf9bd3491b16c9b5735bdf2269','LIVE service worker changed'
h=index.read_bytes().decode('utf-8')
matches=list(re.finditer(r'<section class="panel fv46off" id="fv54CalendarPanel"[\s\S]*?</section>',h))
assert len(matches)==1
assert 'Customer pickups are not connected in LIVE yet' in matches[0].group(0)
panel=(root/'tests/phase542a-live-panel.html').read_text().rstrip('\n')
assert 'fv54NewForm' in panel and 'Customer pickups are not connected in LIVE yet' in panel
m=matches[0];h=h[:m.start()]+panel+h[m.end():]
sw=worker.read_bytes().decode('utf-8')
assert sw.count("CACHE_PREFIX + '541'")==1
assert "CACHE_PREFIX = 'flockvault-live-shell:' + self.registration.scope + ':'" in sw
sw=sw.replace("CACHE_PREFIX + '541'","CACHE_PREFIX + '542a'",1)
index.write_bytes(h.encode('utf-8'));worker.write_bytes(sw.encode('utf-8'))
print('Exact LIVE baseline checked. Calendar panel and scoped app-shell cache only; no data or authentication changes.')
