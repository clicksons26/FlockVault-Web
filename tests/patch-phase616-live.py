from pathlib import Path
import hashlib

p=Path('index.html')
s=p.read_bytes()
original=s
expected='6b621c5bffbeacfec1c5ec43a70a21556a6ce6be'
assert hashlib.sha1(b'blob '+str(len(s)).encode()+bytes([0])+s).hexdigest()==expected, 'LIVE base index changed; stop and rebase'
patches=[
(b'<script id="fv46script">',b'<script src="./family-flock.js"></script><script id="fv46script">'),
(b"Flock:[['viewer','Flock & pens'],",b"Flock:[['viewer','Flock & pens'],['fv616FamilyFlockPanel','Family birds'],['fv549RecoveryPanel','Quarantine & recovery'],"),
(b"const managerOnly=new Set(['fv615Panel',",b"const managerOnly=new Set(['fv616FamilyFlockPanel','fv615Panel',"),
(b"if(id==='fv549RecoveryPanel')window.fv549RecoveryRefresh?.();",b"if(id==='fv549RecoveryPanel')window.fv549RecoveryRefresh?.();if(id==='fv616FamilyFlockPanel')window.fv616FamilyRefresh?.();")
]
for a,b in patches:
    assert s.count(a)==1, 'Unexpected LIVE navigation layout'
    s=s.replace(a,b,1)
for a,b in reversed(patches):
    assert s.count(b)==1
    s=s.replace(b,a,1)
assert s==original
for a,b in patches:s=s.replace(a,b,1)
p.write_bytes(s)
print('LIVE index patched without changing any unrelated bytes.')
