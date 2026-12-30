// Apply only the approved planner panel, navigation entry and script tag to the pinned LIVE HTML.
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync('index.html'),old=raw.toString('utf8');
const blobHash=crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
assert.equal(blobHash,"bb566b181b2fb38e39620e8b1c240611760b284e",'LIVE index changed: refuse patch');
assert(Buffer.from(old,'utf8').equals(raw),'Expected lossless UTF-8');
const panel="<section class=\"panel fv46off\" id=\"fvPersonalPlannerPanel\" aria-label=\"Private personal daily planner\" hidden>\n<style>\n#fvPersonalPlannerPanel [hidden]{display:none!important}\n#fvPersonalPlannerPanel .fv601-actions{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0;align-items:center}\n#fvPersonalPlannerPanel .fv601-actions button{max-width:100%;white-space:normal}\n#fvPersonalPlannerPanel .fv601-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,195px),1fr));gap:10px;margin:10px 0;align-items:end}\n#fvPersonalPlannerPanel label{display:block;min-width:0}\n#fvPersonalPlannerPanel label input:not([type=checkbox]),#fvPersonalPlannerPanel label select,#fvPersonalPlannerPanel label textarea{display:block;width:100%;min-width:0;max-width:100%;box-sizing:border-box;margin-top:5px}\n#fvPersonalPlannerPanel .fv601-check{display:flex;align-items:center;gap:8px;margin:10px 0}\n#fvPersonalPlannerPanel .fv601-check input{width:auto;margin:0}\n#fvPersonalPlannerPanel .fv601-list{display:grid;gap:8px;margin-top:12px}\n#fvPersonalPlannerPanel .fv601-list h3{margin:12px 0 0}\n#fvPersonalPlannerPanel .fv601-entry{min-width:0;overflow-wrap:anywhere;margin:0}\n#fvPersonalPlannerPanel .fv601-entry p{margin:6px 0}\n#fvPersonalPlannerPanel .fv601-notes{white-space:pre-wrap}\n#fvPersonalPlannerPanel .fv601-actions button[aria-pressed=true]{font-weight:700}\n</style>\n</section>\n";
function one(h,re,replacer){const matches=[...h.matchAll(re)];assert.equal(matches.length,1,'Expected one anchor: '+re);return h.replace(re,replacer);}
let h=one(old,/<section\b[^>]*\bid="fvFamilyCenterPanel"[^>]*>/g,m=>panel+m);
h=one(h,/'Farm & Family':\[\['fvFamilyCenterPanel','[^']+'\]/g,m=>m+",['fvPersonalPlannerPanel','Personal planner']");
h=one(h,/<script src="(?:\.\/)?farm-calendar\.js"><\/script>/g,m=>m+'\n<script src="./personal-planner.js"></script>');
const reverse=h.replace(panel,'').replace(",['fvPersonalPlannerPanel','Personal planner']",'').replace('\n<script src="./personal-planner.js"></script>','');
assert.equal(reverse,old,'Patch must be three additive changes only');
fs.writeFileSync('index.html',h);
console.log('PASS: original LIVE app shell preserved byte-for-byte except the three approved planner insertions.');
