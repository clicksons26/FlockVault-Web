#!/usr/bin/env python3
"""Apply the verified Phase 51 TESTING housing controls to the existing LIVE HTML.
Candidate branch only. Never modifies user Supabase records or LIVE main.
Run from checkout of clicksons26/FlockVault-Web with TESTING checked out at testing/.
"""
from pathlib import Path
import re, subprocess

live_path = Path("index.html")
testing_path = Path("testing/index.html")
live = live_path.read_text(encoding="utf-8")
testing = testing_path.read_text(encoding="utf-8")
original = live

def replace_once(old, new, label):
    global live
    n = live.count(old)
    if n != 1:
        raise AssertionError(f"{label}: expected 1 match; got {n}")
    live = live.replace(old, new, 1)

start = testing.index("async function fv51PenChange(entry,kind){")
end = testing.index("function showHousing(){", start)
housing = testing[start:end]
if len(housing) < 3000 or len(housing) > 9000:
    raise AssertionError("Unexpected TESTING housing module length")
old_restore = "if(kind==='restore'){if(!confirm('Restore this pen?'))return;delete next._fv_trashed_at;delete next._fv_trashed_by;}"
new_restore = """if(kind==='restore'){const oldName=String(p.name||p.pen_name||p.penName||p.label||'').trim().toLowerCase();if(penRecords.some(x=>x.id!==r.id&&!x.payload?._fv_trashed_at&&String(x.payload?.name||x.payload?.pen_name||x.payload?.penName||x.payload?.label||'').trim().toLowerCase()===oldName))throw Error('Another active pen uses this name. Resolve the conflict before restoring.');if(!confirm('Restore this pen and its history?'))return;delete next._fv_trashed_at;delete next._fv_trashed_by;}"""
assert housing.count(old_restore)==1
housing = housing.replace(old_restore, new_restore)
old_trash = "if(kind==='trash'){if(linked)throw Error('This pen has linked records and is protected.');"
new_trash = """if(kind==='trash'){const entryNow=[...housingDirectory().pens,...housingDirectory().brooders].find(x=>x.record.id===r.id);if(entryNow&&(entryNow.count+entryNow.groupCount+entryNow.nurseryCount)>0)throw Error('Occupied pen: move its birds and group chicks before trashing.');if(linked)throw Error('This pen has linked records and is protected.');"""
assert housing.count(old_trash)==1
housing = housing.replace(old_trash, new_trash)

replace_once("<title>FlockVault LIVE | Phase 50.1</title>",
             "<title>FlockVault LIVE | Phase 51.0</title>", "page title")
replace_once('<h3>🏡 Permanent Pens</h3><p class="muted">',
             '<h3>🏡 Permanent Pens</h3><button type="button" id="fv51AddPen" hidden>➕ Add Pen / Brooder</button><p class="muted">', "add housing form")
replace_once('<div class="grid" id="brooderHousing"></div></section>',
             '<div class="grid" id="brooderHousing"></div><details class="card" id="fv51PenBin" hidden><summary>♻️ Restore trashed pens</summary><div id="fv51PenBinList"></div></details></section>', "housing trash bin")
replace_once("const all=penRecords.map(r=>{const payload=r.payload||{};const id=String(payload.id||r.id);",
             "const all=penRecords.filter(r=>!r.payload?._fv_trashed_at).map(r=>{const payload=r.payload||{};const id=String(payload.id||r.id);", "housing directory")
replace_once("function showHousing(){const {pens,brooders}=housingDirectory();",
             housing+"\nfunction showHousing(){fv51PenBinRender();const {pens,brooders}=housingDirectory();", "housing module")
replace_once("if(manager){const add=text(c,'button','📸 Add photo');add.onclick=()=>photoStart('pen',entry.id)}root.append(c)",
             "if(manager){const add=text(c,'button','📸 Add photo');add.onclick=()=>photoStart('pen',entry.id);fv51PenControls(c,entry)}root.append(c)", "photo controls")
replace_once("function penValues(){return [...new Set(penRecords.map(r=>String(r.payload?.id||r.id))",
             "function penValues(){return [...new Set(penRecords.filter(r=>!r.payload?._fv_trashed_at).map(r=>String(r.payload?.id||r.id))", "pen values")
replace_once("for(const r of penRecords.filter(r=>String(r.payload?.type||'').toLowerCase()!=='brooder'&&String(r.payload?.name||'').toLowerCase()!=='hillbilly hatch house'))",
             "for(const r of penRecords.filter(r=>!r.payload?._fv_trashed_at&&String(r.payload?.type||'').toLowerCase()!=='brooder'&&String(r.payload?.name||'').toLowerCase()!=='hillbilly hatch house'))", "group destination")
required = ["function farmInventoryTotals()", "function photoHousing()", "function photoStart(kind,id)",
            "function fvBirdEditableCard(card,r)", 'id="fvExport"', "function gbTotals(group)", "function fv51PenChange(entry,kind)"]
for marker in required:
    if marker not in live: raise AssertionError("Missing expected feature "+marker)
assert live.count("function showHousing()")==1
assert live.count('id="fv51AddPen"')==1
assert len(live)>len(original) and len(live)-len(original)<12000
# Check that each inline JavaScript block remains parseable before writing.
scripts = re.findall(r"<script([^>]*)>(.*?)</script\s*>", live, flags=re.S|re.I)
for idx,(attrs, code) in enumerate(scripts):
    if not code.strip(): continue
    mode = "module" if re.search(r'type\s*=\s*["\']module["\']', attrs, re.I) else "commonjs"
    result = subprocess.run(["node", "--check", "--input-type="+mode],
                            input=code, text=True, capture_output=True)
    if result.returncode != 0:
        raise AssertionError(f"JavaScript syntax check failed in script {idx}: {result.stderr[:1200]}")
live_path.write_text(live, encoding="utf-8")
print(f"PASS: {len(scripts)} JavaScript blocks checked; {len(live)-len(original)} added characters")
print("PASS: original LIVE modules, photo buttons, backup, and inventory functions preserved")
print("PASS: occupied-pen, linked-record, duplicate-name, trash, restore, and creation guards included")
