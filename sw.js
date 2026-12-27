/* Офлайн-копія годинника: коли зникає світло, а з ним і Wi-Fi, сторінка однаково відкривається й показує збережений графік.
   Мережа завжди перша, тож оновлення приходять як звичайно; копія — лише коли мережі немає або вона мовчить 8 секунд.
   Радіо, погоду й графік не перехоплюємо. */
var CACHE = 'godynnyk-1', PAGE = self.registration.scope;

function keep(key, res) {
  if (!res || !res.ok || res.type !== 'basic') return;
  var copy = res.clone();
  return caches.open(CACHE).then(function (c) { return c.put(key, copy); }).catch(function () {});
}
self.addEventListener('install', function (e) {
  self.skipWaiting();
  e.waitUntil(fetch(PAGE).then(function (res) { return keep(PAGE, res); }).catch(function () {}));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (names) {
    return Promise.all(names.map(function (n) { return n.indexOf('godynnyk-') === 0 && n !== CACHE ? caches.delete(n) : null; }));
  }).then(function () { return self.clients.claim(); }));
});
self.addEventListener('fetch', function (e) {
  var r = e.request, url = r.url.split(/[?#]/)[0], page = r.mode === 'navigate' && (url === PAGE || url === PAGE + 'index.html');
  if (r.method !== 'GET' || !(page || url.indexOf(PAGE + 'assets/retro/') === 0)) return;
  var key = page ? PAGE : url;
  var net = fetch(r).then(function (res) { var k = keep(key, res); if (k) e.waitUntil(k); return res; });
  e.respondWith(new Promise(function (ok, fail) {
    var timer = setTimeout(saved, 8000);
    function saved() { caches.match(key).then(function (c) { if (c) ok(c); }); }
    net.then(function (res) { clearTimeout(timer); ok(res); }, function (err) {
      clearTimeout(timer);
      caches.match(key).then(function (c) { if (c) ok(c); else fail(err); }, fail);
    });
  }));
});
