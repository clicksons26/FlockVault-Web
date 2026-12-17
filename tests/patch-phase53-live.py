"""One-time integration of tested BETA modules into the exact LIVE 54.2A baseline."""
import re, subprocess
from pathlib import Path
root=Path(__file__).resolve().parent.parent
index=root/'index.html'; worker=root/'service-worker.js'
assert subprocess.check_output(['git','hash-object',str(index)],text=True).strip()=='95f46a173f04cf2cfa1e334dd3ab9159f9cb4bb6','LIVE index changed'
assert subprocess.check_output(['git','hash-object',str(worker)],text=True).strip()=='6a38b7303302a4a5c7a22852075c522820e6c074','LIVE worker changed'
h=index.read_bytes().decode('utf-8')
def unique(old,new):
 global h
 assert h.count(old)==1,old
 h=h.replace(old,new,1)
def fragment(name):
 return (root/'tests'/name).read_text().strip()
calendar=re.findall(r'<section class="panel fv46off" id="fv54CalendarPanel"[\s\S]*?</section>',h)
assert len(calendar)==1 and 'Customer pickups are not connected in LIVE yet' in calendar[0]
unique(calendar[0],fragment('phase53-live-calendar-panel.html'))
sales=re.findall(r'<section class="panel hidden" id="salesPanel"><h2>[^<]*</h2><p class="warn">[\s\S]*?</p>',h)
assert len(sales)==1
unique(sales[0],'<section class="panel hidden" id="salesPanel"><h2>💰 Farm Sales &amp; Income · Phase 54.2B</h2><p class="warn"><b>Owner/manager only.</b> Record a direct sale only for a completed, actual transaction. For a reserved order, complete the pickup in Customers &amp; Reservations to avoid duplicate sales. Registered bird sales update inventory in one transaction.</p>\n'+fragment('phase53-live-sales-panels.html'))
old='<button id="fv468Full" type="button">📦 Download complete farm backup</button>'
unique(old,fragment('phase53-live-backup-panel.html')+'\n<button id="fv468Full" type="button">📦 Download farm records + attachments</button>')
cdn='<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.min.js"></script><script id="fv464shared">'
unique(cdn,cdn.replace('<script id="fv464shared">','<script src="./sales-center.js"></script><script src="./reservations-center.js"></script><script src="./backup-center.js"></script><script id="fv464shared">'))
hook='function fvAccountUpdate(){window.fv54CalendarSync?.();'
inject='''const fvSalesCenter=window.fvInitSalesCenter?.(()=>({api,ctx,me,manager}));
const fvReservations=window.fvInitReservations?.(()=>({api,ctx,me,manager,birds:birds.filter(activeBird),birdLabel}),async b=>{if(b.ctx?.farm_id!==ctx?.farm_id||b.me?.id!==me?.id||b.api!==api)return;await refresh();if(b.ctx?.farm_id!==ctx?.farm_id||b.me?.id!==me?.id||b.api!==api)return;await sLoad();await fLoad()});
const fvBackupCenter=window.fvInitBackupCenter?.(()=>({api,ctx,me,manager,projectUrl:api?.supabaseUrl?.replace(/\/+$/,"")}));
'''
unique(hook,inject+hook+'fvSalesCenter?.sync();fvReservations?.sync();fvBackupCenter?.sync();')
# Refresh summary after each existing direct-sale load or void and after reservation completion.
unique("sRender();say('sStatus',saleRecords.length+' sale record(s) loaded.')","sRender();say('sStatus',saleRecords.length+' sale record(s) loaded.');void fvSalesCenter?.refreshSales()")
for name in ['activeBird','birdLabel','refresh','sLoad','fLoad']:
 assert re.search(r'function\s+'+name+r'\s*\(',h),'Missing '+name
for id in re.findall(r'\bid="([^"]+)"',fragment('phase53-live-sales-panels.html')+' '+fragment('phase53-live-backup-panel.html')):
 assert h.count('id="'+id+'"')==1,'Duplicate or absent new ID: '+id
for id in ['fv468Full','fvVerifyPanel','fvVerifyFile','fvVerifyStatus','fvVerifyDetails','sDate','sType','sQuantity','sAmount','sDescription','sBuyer','sTest','sSave']:
 assert h.count('id="'+id+'"')==1,'Missing existing LIVE element '+id
sw=worker.read_bytes().decode('utf-8')
assert sw.count("CACHE_PREFIX + '542a'")==1 and sw.count("'./farm-calendar.js'")==1
sw=sw.replace("CACHE_PREFIX + '542a'","CACHE_PREFIX + '542b-sales'",1).replace("'./farm-calendar.js'","'./farm-calendar.js','./sales-center.js','./reservations-center.js','./backup-center.js'",1)
index.write_bytes(h.encode());worker.write_bytes(sw.encode())
print('Exact LIVE baseline verified; only sales, reservation, backup, calendar, refresh wiring and scoped app-shell integration changed.')
