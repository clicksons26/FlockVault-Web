from pathlib import Path
p=Path('index.html');s=p.read_bytes().decode('utf-8')
def sub(a,b):
 global s
 if s.count(a)!=1: raise RuntimeError('Expected exactly one patch anchor: '+a)
 s=s.replace(a,b,1)
sub('<section class="panel fv46off fv-family-live-page" id="fv570Panel" hidden>',Path('tests/phase571-breeding-panel.html').read_text(encoding='utf-8')+'\n<section class="panel fv46off fv-family-live-page" id="fv570Panel" hidden>')
sub('<script id="fv46script">','<script src="breeding-planner.js"></script><script id="fv46script">')
sub("Breeding:[['fvBreedingPanel','Breeding center'],","Breeding:[['fvBreedingPanel','Breeding center'],['fv571Panel','Breeding season planner'],")
sub("managerOnly=new Set(['fv570Panel',","managerOnly=new Set(['fv571Panel','fv570Panel',")
sub("selected=id;if(id==='fv570Panel')","selected=id;if(id==='fv571Panel')window.fv571PlannerRefresh?.();if(id==='fv570Panel')")
sub('const grow=window.fvInitGrowoutCenter?.(bridge);','const planner=window.fvInitBreedingPlanner?.(bridge);const grow=window.fvInitGrowoutCenter?.(bridge);')
sub('grow?.sync(signed);document.body','grow?.sync(signed);planner?.sync(signed);document.body')
p.write_bytes(s.encode('utf-8'))
p=Path('service-worker.js');s=p.read_bytes().decode('utf-8')
sub("'570-private-family-growout-5622-puppy-history'","'5711-breeding-planner-private-family-growout-5622-puppy-history'")
sub("'./growout-center.js',","'./growout-center.js','./breeding-planner.js',")
p.write_bytes(s.encode('utf-8'))
