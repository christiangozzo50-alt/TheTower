// Rende The Tower installabile come app e tiene sul telefono ciò che non cambia mai (forme, suoni, libreria 3D, caratteri):
// dalla seconda apertura non si riscaricano più. La pagina del gioco invece arriva sempre dalla rete, così è sempre l'ultima versione;
// se la rete non c'è si usa l'ultima copia.
const FISSI='torre-fissi-4',PAGINA='torre-pagina-1';      // cambiare il numero butta via le copie vecchie
const fisso=u=>u.origin===location.origin?/\/(eroi|audio)\/[^/]+-\d+\.(bin|json|mp3)$/.test(u.pathname):/^(cdn\.jsdelivr\.net|fonts\.gstatic\.com)$/.test(u.hostname);
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('torre-')&&k!==FISSI&&k!==PAGINA)await caches.delete(k);await self.clients.claim();})()));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
  if(fisso(u)){e.respondWith((async()=>{let c=null;try{c=await caches.open(FISSI);const h=await c.match(u.href);if(h)return h;}catch(x){}
    const altro=u.origin!==location.origin,a=await fetch(altro?new Request(u.href,{mode:'cors',credentials:'omit'}):r);
    if(c&&a.status===200&&a.type!=='opaque'){const k=a.clone();e.waitUntil(c.put(u.href,k).catch(()=>{}));}return a;})().catch(()=>fetch(r)));return;}
  if(r.mode==='navigate'&&u.origin===location.origin){e.respondWith(fetch(r).then(a=>{if(a.status===200){const k=a.clone();e.waitUntil(caches.open(PAGINA).then(c=>c.put('pagina',k)).catch(()=>{}));}return a;}).catch(async x=>{const h=await caches.open(PAGINA).then(c=>c.match('pagina')).catch(()=>null);if(h)return h;throw x;}));}
});
