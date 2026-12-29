/* Копія годинника на пристрої: відкривається одразу, без очікування мережі, і працює, коли разом зі світлом зник Wi-Fi.
   Збережене показуємо зразу, а свіже тихо докачуємо; нову версію сторінка помічає сама (checkUpdate) й перезавантажується.
   Радіо, погоду й графік не перехоплюємо. Назва CACHE записана й у freshReload() в index.html; міняти разом,
   а також щоразу, коли міняються картинки корпусів разом із координатами. */
var CACHE = 'godynnyk-2', PAGE = self.registration.scope;

function keep(key, res) {
  if (!res || !res.ok || res.type !== 'basic') return null;
  var copy = res.clone();
  return caches.open(CACHE).then(function (c) { return c.put(key, copy); });
}
function noop() {}
self.addEventListener('install', function (e) {
  self.skipWaiting();
  e.waitUntil(fetch(PAGE, { cache: 'reload' }).then(function (res) { return keep(PAGE, res); }).catch(noop));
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
  var saved = caches.open(CACHE).then(function (c) { return c.match(key); }).catch(noop);
  var net = saved.then(function (c) { return c && page ? fetch(PAGE, { cache: 'no-cache' }) : fetch(r); }).then(function (res) { stored = keep(key, res); return res; });
  e.respondWith(saved.then(function (c) { return c || net; }));
  e.waitUntil(net.then(function () { return stored; }).catch(noop));
});
