/* Копія годинника на пристрої: відкривається одразу, без очікування мережі, і працює, коли разом зі світлом зник Wi-Fi.
   Збережене показуємо зразу, а свіже тихо докачуємо; нову версію сторінка помічає сама (checkUpdate) й перезавантажується.
   Радіо, погоду й графік не перехоплюємо. Назва CACHE записана й у freshReload() в index.html; міняти разом,
   а також щоразу, коли міняються картинки корпусів разом із координатами. */
var CACHE = 'godynnyk-3', PAGE = self.registration.scope;

function keep(key, res) {
  if (!res || !res.ok || res.type !== 'basic') return null;
  var copy = res.clone();
  return caches.open(CACHE).then(function (c) { return c.put(key, copy); });
}
function noop() {}
function within(ms, p, late) { /* у старому Safari сховище чи мережа інколи «зависають» */
  return new Promise(function (ok, fail) { var t = setTimeout(function () { late ? late(ok) : ok(); }, ms); p.then(function (v) { clearTimeout(t); ok(v); }, function (x) { clearTimeout(t); fail(x); }); });
}
/* копії немає і мережі немає: чекаємо й відкриваємо годинник самі, щойно інтернет з'явиться */
function waiting() {
  return new Response('<!DOCTYPE html><html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Годинник</title><style>html{height:100%;background:#10161f;color:#eef2f8;font:20px/1.5 -apple-system,sans-serif;text-align:center}body{margin:0;padding-top:28vh}#c{font-size:110px;line-height:1.1;font-weight:700}p{opacity:.75;padding:0 24px}</style></head><body><div id="c"></div><p>Немає інтернету. Годинник відкриється сам, щойно зв’язок з’явиться.</p><script>' +
    'function c(){var d=new Date(),m=d.getMinutes();document.getElementById("c").textContent=d.getHours()+":"+(m<10?"0":"")+m}c();setInterval(c,1000);' +
    'function t(){var x=new XMLHttpRequest();x.open("GET",location.pathname+"?w="+Date.now(),true);x.timeout=8000;x.onload=function(){if(x.status===200&&x.responseText.indexOf("id=\\"clock\\"")>0)location.reload()};x.send()}setInterval(t,5000);window.addEventListener("online",t)' +
    '</scr' + 'ipt></body></html>', { headers: { 'Content-Type': 'text/html; charset=utf-8' } });
}
self.addEventListener('install', function (e) {
  /* без нової копії не ставимося: тоді далі працює попередня версія зі своєю копією, а спроба повториться пізніше */
  e.waitUntil(fetch(PAGE, { cache: 'reload' }).then(function (res) {
    var k = keep(PAGE, res);
    if (!k) throw new Error('page');
    return k;
  }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (names) {
    return Promise.all(names.map(function (n) { return n.indexOf('godynnyk-') === 0 && n !== CACHE ? caches.delete(n) : null; }));
  }).then(function () { return self.clients.claim(); }));
});
self.addEventListener('fetch', function (e) {
  var r = e.request, url = r.url.split(/[?#]/)[0], page = r.mode === 'navigate' && (url === PAGE || url === PAGE + 'index.html');
  if (r.method !== 'GET' || !(page || url.indexOf(PAGE + 'assets/retro/') === 0)) return;
  var key = page ? PAGE : url, stored;
  var saved = within(3000, caches.open(CACHE).then(function (c) { return c.match(key); }).catch(noop));
  var net = saved.then(function (c) { return c && page ? fetch(PAGE, { cache: 'no-cache' }) : fetch(r); }).then(function (res) { stored = keep(key, res); return res; });
  e.respondWith(saved.then(function (c) { return c || (page ? within(20000, net, function (ok) { ok(waiting()); }).catch(waiting) : net); }));
  e.waitUntil(net.then(function () { return stored; }).catch(noop));
});
