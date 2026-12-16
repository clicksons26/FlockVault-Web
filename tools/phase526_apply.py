from pathlib import Path
import hashlib, re
p=Path("index.html")
raw=p.read_bytes()
expected="49ce52e483133faddcefa7b3d561762041ec3b6c"
actual=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
assert actual==expected, "LIVE index base drifted; stop rather than overwrite."
s=raw.decode("utf-8")
assert s.count('<title>FlockVault LIVE | Phase 51.0</title>')==1
assert 'id="commandCenter"' in s and 'window.__fvBreedingResultsBridge=' in s
assert 'smart-farm-assistant.js' not in s
s=s.replace('<title>FlockVault LIVE | Phase 51.0</title>','<title>FlockVault LIVE | Phase 52.6</title>',1)
s,n=re.subn(r'(</body>\s*</html>\s*)\Z',r'<script src="smart-farm-assistant.js"></script>\n\1',s)
assert n==1, "Missing final page anchor"
p.write_bytes(s.encode("utf-8"))
w=Path("service-worker.js")
s=w.read_text()
assert s.count("CACHE_PREFIX + '510'")==1 and s.count("const CORE = ['./','./index.html',")==1
w.write_text(s.replace("CACHE_PREFIX + '510'","CACHE_PREFIX + '526'").replace("const CORE = ['./','./index.html',","const CORE = ['./','./index.html','./smart-farm-assistant.js',",1))
print("LIVE integration installed on candidate branch; original auth and farm connection preserved.")
