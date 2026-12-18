/* MADIVA service worker. Caches ONLY public static site files.
   Never caches: other origins (Supabase API, Google, etc.), non-GET requests,
   /admin/, client portal pages, responses marked private/no-store, or requests carrying credentials headers. */
var VER='v20261230-4';
var STATIC='madiva-static-'+VER, PAGES='madiva-pages-'+VER;
var PRECACHE=['/offline.html','/assets/logo.png','/assets/favicon.png','/assets/icons/icon-192.png','/assets/style.css','/assets/header.css','/assets/pwa.css'];
var PRIVATE=[/^\/admin(\/|$)/,/^\/client-(login|signup|dashboard|portal)(\.html)?$/,/^\/qr(\.html)?$/,/^\/assets\/(admin|ca-admin|alert-admin|resource-admin|app-release-admin|portal)\.js$/];
function isPrivate(p){for(var i=0;i<PRIVATE.length;i++)if(PRIVATE[i].test(p))return true;return false;}
self.addEventListener('install',function(e){
  self.skipWaiting();
  e.waitUntil(caches.open(STATIC).then(function(c){return Promise.all(PRECACHE.map(function(u){return c.add(u).catch(function(){});}));}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k.indexOf('madiva-')===0&&k!==STATIC&&k!==PAGES;}).map(function(k){return caches.delete(k);}));}).then(function(){return self.clients.claim();}));
});
self.addEventListener('message',function(e){
  var d=e.data||{};
  if(d.type==='SKIP_WAITING')self.skipWaiting();
  if(d.type==='CLEAR_CACHES')e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k.indexOf('madiva-')===0;}).map(function(k){return caches.delete(k);}));}));
});
function cacheable(res){
  if(!res||res.status!==200||res.type!=='basic')return false;
  var cc=(res.headers.get('Cache-Control')||'').toLowerCase();
  if(/no-store|private/.test(cc))return false;
  return true;
}
self.addEventListener('fetch',function(e){
  var r=e.request;
  if(r.method!=='GET')return;
  var u=new URL(r.url);
  if(u.origin!==self.location.origin)return;           // never touch Supabase / third parties
  if(isPrivate(u.pathname))return;                       // portal & admin: browser default, no SW cache
  if(r.headers.has('authorization'))return;
  if(r.mode==='navigate'){
    e.respondWith(fetch(r).then(function(res){
      if(cacheable(res)){var cp=res.clone();caches.open(PAGES).then(function(c){c.put(r,cp);});}
      return res;
    }).catch(function(){
      return caches.match(r,{ignoreSearch:true}).then(function(m){return m||caches.match('/offline.html');});
    }));
    return;
  }
  var ext=u.pathname.split('.').pop().toLowerCase();
  var imgFont=/^(png|jpg|jpeg|webp|svg|gif|ico|woff2?|ttf)$/.test(ext);
  if(imgFont){                                            // cache-first for images/fonts
    e.respondWith(caches.match(r).then(function(m){return m||fetch(r).then(function(res){if(cacheable(res)){var cp=res.clone();caches.open(STATIC).then(function(c){c.put(r,cp);});}return res;});}));
    return;
  }
  if(/^(css|js|json|webmanifest)$/.test(ext)&&u.pathname.indexOf('/assets/')===0){ // network-first so updates arrive; cache as offline fallback
    e.respondWith(fetch(r).then(function(res){if(cacheable(res)){var cp=res.clone();caches.open(STATIC).then(function(c){c.put(r,cp);});}return res;}).catch(function(){return caches.match(r);}));
  }
});
