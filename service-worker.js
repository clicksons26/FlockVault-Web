/* FlockVault offline app-shell cache v1. This does NOT queue or sync farm records. */
const CACHE_PREFIX = 'flockvault-live-shell:' + self.registration.scope + ':';
const CACHE = CACHE_PREFIX + '616-family-flock-615-bulk-bird-editor-6142-shared-bird-editor-6141-cleanup-edit-614-cleanup-613-data-health-612-smart-search-611-dashboard-cleanup-610-dashboard-navigation-609-farm-goals-608-monthly-farm-review-607-weekly-farm-summary-606-favorite-shortcuts-605-custom-dashboard-604-daily-overview-603-household-planner-602-farm-projects-601-private-planner-591-chore-alert-times-588-next-season-planning-587-season-next-steps-586-goal-progress-review-585-nursery-readiness-584-incubation-workload-5832-saved-incubation-list-5831-all-incubations-583-breeding-calendar-582-readiness-581-breeding-alerts-580-hub-579-season-report-578-candidates-577-lineage-5762-manual-pen-5761-existing-register-576-traceability-575-season-targets-574-performance-573-breeding-group-lifecycle-572-season-command-center-5711-breeding-planner-private-family-growout-5622-puppy-history-5633b-scheduled-pilot';
const CORE = ['./','./index.html','./smart-farm-assistant.js','./farm-calendar.js','./family-center.js','./family-flock.js','./personal-planner.js','./farm-projects.js','./household-planner.js','./dashboard-preferences.js','./weekly-farm-summary.js','./daily-overview.js','./smart-search.js','./farm-data-health.js','./bird-profile-editor.js','./bulk-bird-editor.js','./growout-center.js','./breeding-planner.js','./sales-center.js','./trade-center.js','./egg-inventory.js','./acquisitions.js','./production-center.js','./feed-center.js','./health-center.js','./recovery-center.js','./task-center.js','./quick-log.js','./reservations-center.js','./backup-center.js','./manifest.webmanifest','./icons/flockvault-192.png','./icons/flockvault-512.png','./assets/founding-tribute.png','./assets/founding-roosters.png','./assets/colt-ford-dashboard.png'];
const SUPABASE_CDN = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.min.js';
self.addEventListener('install',event=>event.waitUntil((async()=>{const cache=await caches.open(CACHE);await cache.addAll(CORE);try{await cache.add(new Request(SUPABASE_CDN,{mode:'cors'}));}catch(e){console.warn('Optional CDN caching failed',e);}await self.skipWaiting();})()));
self.addEventListener('activate',event=>event.waitUntil((async()=>{const keys=await caches.keys();await Promise.all(keys.filter(k=>k.startsWith(CACHE_PREFIX)&&k!==CACHE).map(k=>caches.delete(k)));await self.clients.claim();})()));
self.addEventListener('fetch',event=>{const req=event.request;if(req.method!=='GET')return;const url=new URL(req.url);if(url.origin===self.location.origin && url.pathname.startsWith(new URL(self.registration.scope).pathname)){if(url.pathname.endsWith('/smart-farm-assistant.js')){event.respondWith((async()=>{const cache=await caches.open(CACHE);try{const res=await fetch(req,{cache:'no-cache'});if(res.ok){try{await cache.put('./smart-farm-assistant.js',res.clone());}catch(e){console.warn('Assistant cache write failed',e);}return res;}return (await cache.match('./smart-farm-assistant.js'))||res;}catch(e){const hit=await cache.match('./smart-farm-assistant.js');if(hit)return hit;throw e;}})());return;}if(req.mode==='navigate'){event.respondWith(fetch(req).then(res=>{if(res.ok){const clone=res.clone();caches.open(CACHE).then(c=>c.put('./index.html',clone));}return res;}).catch(async()=>await (await caches.open(CACHE)).match('./index.html')||Response.error()));return;}event.respondWith(caches.open(CACHE).then(c=>c.match(req)).then(hit=>hit||fetch(req).then(res=>{if(res.ok){const clone=res.clone();caches.open(CACHE).then(c=>c.put(req,clone));}return res;}).catch(()=>Response.error())));return;}if(url.href===SUPABASE_CDN){event.respondWith(caches.open(CACHE).then(c=>c.match(req)).then(hit=>hit||fetch(req).then(res=>{if(res.ok){const clone=res.clone();caches.open(CACHE).then(c=>c.put(req,clone));}return res;}).catch(()=>Response.error())));}});

/* Version handshake prevents queueing while an older worker is still installed. */
self.addEventListener('message',event=>{
 if(event.data?.type==='fv5633b-live-check-ready'&&new URL(self.registration.scope).pathname.toLowerCase()==='/flockvault-web/'&&event.ports?.[0])event.ports[0].postMessage({type:'fv5633b-live-ready'});
});
/* Phase 56.3.1: a transport-only LIVE test. Accept only a fixed marker, never display remote text or links. */
self.addEventListener('push',event=>{
 let data;try{data=event.data?.json();}catch{return;}
 const pilot=data?.type==='fv5633b-live-scheduled-test'&&typeof data.id==='string'&&/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(data.id);
 if(data?.type!=='fv5631-live-background-test'&&!pilot)return;
 const scope=new URL(self.registration.scope);
 if(scope.pathname.toLowerCase()!=='/flockvault-web/')return;
 if(pilot){
  event.waitUntil(self.registration.showNotification('FlockVault LIVE · Scheduled test',{
   body:'Your device received a scheduled server notification. No farm details were included.',
   tag:'flockvault-5633b-live-scheduled-test-'+data.id,icon:new URL('icons/flockvault-192.png',scope).href,data:{fv5633bLiveTest:true}
  }));return;
 }
 event.waitUntil(self.registration.showNotification('FlockVault LIVE · Background test',{
  body:'Your device received a server-sent FlockVault test notification.',
  tag:'flockvault-5631-live-background-test',
  icon:new URL('icons/flockvault-192.png',scope).href,
  data:{fv5631LiveTest:true}
 }));
});
/* Scope-safe clicks for both the existing local test and the background test. */
self.addEventListener('notificationclick',event=>{
 const local=event.notification.tag==='flockvault-530-test'&&event.notification.data?.fv530Test===true;
 const background=event.notification.tag==='flockvault-5631-live-background-test'&&event.notification.data?.fv5631LiveTest===true&&new URL(self.registration.scope).pathname.toLowerCase()==='/flockvault-web/';
 const pilot=event.notification.data?.fv5633bLiveTest===true&&/^flockvault-5633b-live-scheduled-test-[0-9a-f-]{36}$/i.test(event.notification.tag)&&new URL(self.registration.scope).pathname.toLowerCase()==='/flockvault-web/';
 if(!local&&!background&&!pilot)return;
 event.notification.close();
 event.waitUntil((async()=>{
  const scope=new URL(self.registration.scope);
  const windows=await self.clients.matchAll({type:'window',includeUncontrolled:false});
  for(const client of windows){const u=new URL(client.url);if(u.origin===scope.origin&&u.pathname.startsWith(scope.pathname)&&typeof client.focus==='function'){try{await client.focus();return;}catch(e){/* Try next scoped client. */}}}
  if(typeof self.clients.openWindow==='function')await self.clients.openWindow(scope.href);
 })());
});

