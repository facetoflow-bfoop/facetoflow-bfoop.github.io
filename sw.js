// 조문 암기 오프라인 캐시. VER를 바꾸면 화면 파일을 새로 받음
const VER='202612201415',SHELL='shell-'+VER,DATA='data-v1',FONT='font-v1';
const CORE=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./privacy.html'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(SHELL).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('shell-')&&k!=SHELL).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!='GET')return;const u=new URL(r.url);
  // 화면: 인터넷 되면 새 것, 안 되면 저장본
  if(u.origin==location.origin&&(r.mode=='navigate'||u.pathname.endsWith('.html'))){e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(SHELL).then(x=>x.put(r,c));return res}).catch(()=>caches.match(r).then(m=>m||caches.match('./index.html'))));return}
  // 법 조각(d/): 저장본 먼저, 없으면 받아서 저장
  if(u.origin==location.origin&&u.pathname.includes('/d/')){e.respondWith(caches.open(DATA).then(c=>c.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok)c.put(r,res.clone());return res}))));return}
  // 글꼴
  if(/fonts\.(googleapis|gstatic)\.com|cdn\.jsdelivr\.net/.test(u.host)){e.respondWith(caches.open(FONT).then(c=>c.match(r).then(m=>m||fetch(r).then(res=>{c.put(r,res.clone());return res}))));return}
  if(u.origin==location.origin)e.respondWith(caches.match(r).then(m=>m||fetch(r)));
});
