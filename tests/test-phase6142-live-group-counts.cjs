'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync('index.html','utf8'),a=html.indexOf('function fv481Render(){'),b=html.indexOf(" $('fv481Mode').addEventListener",a);assert(a>0&&b>a);
class E{constructor(tag){this.tag=tag;this.children=[];this.dataset={};this.value='';}append(...x){this.children.push(...x)}replaceChildren(){this.children=[]}querySelectorAll(){return []}}
const birds=new E('div'),mode={value:'all'},search={value:''},rows=[{id:'a',payload:{name:'Hen',sex:'Hen/Female',breed:'Silkie'}},{id:'b',payload:{name:'Roo',sex:'Roo/Male',breed:'Marans'}},{id:'c',payload:{name:'Unknown',sex:'Unknown'}}],doc={createElement:t=>new E(t)},text=(p,t,v)=>{const e=doc.createElement(t);e.textContent=v;p.append(e);return e};
vm.runInNewContext(html.slice(a,b)+'\nfv481Render();',{document:doc,$:id=>id==='birds'?birds:id==='fv481Mode'?mode:search,manager:false,photos:[],text,fv481Groups:()=>new Map([['pen',{name:'Example pen',rows}]]),birdLabel:r=>r.payload.name,penName:()=>'',fvBirdEditableCard:()=>{}});
assert.match(birds.children[0].children[0].textContent,/3 birds · 1 M \/ 1 F \/ 1 unknown/);
assert.equal(birds.children[0].children[1].children.length,3);
assert(html.includes('window.__fvRefreshBirdViews=(options)=>refresh(options);'));
assert(html.includes('if(current&&!preservePage)'));
console.log('PASS: LIVE grouped flock count recognizes both editor sex choices and keeps grouped cards; refresh retains page.');
