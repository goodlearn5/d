/* 嵹基接單後台 PWA Service Worker（僅快取靜態介面殼層，絕不快取雲端 API 與客戶隱私圖影） */
const CACHE_NAME = "jiangji-admin-shell-v1";
const SHELL_ASSETS = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "../assets/css/admin.css",
  "../assets/js/site-config.js",
  "../assets/js/admin.js",
  "../assets/img/favicon.svg",
  "../assets/img/pwa-icon-192.png"
];

self.addEventListener("install", function (event) {
  self.skipWaiting();
  event.waitUntil(
    caches.open(CACHE_NAME).then(function (cache) {
      return cache.addAll(SHELL_ASSETS).catch(function () {});
    })
  );
});

self.addEventListener("activate", function (event) {
  event.waitUntil(
    caches
      .keys()
      .then(function (keys) {
        return Promise.all(
          keys
            .filter(function (k) {
              return k !== CACHE_NAME;
            })
            .map(function (k) {
              return caches.delete(k);
            })
        );
      })
      .then(function () {
        return self.clients.claim();
      })
  );
});

self.addEventListener("fetch", function (event) {
  var req = event.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);

  // 嚴禁快取 Supabase API、Auth 與簽章媒體網址
  if (url.hostname.indexOf("supabase.co") !== -1) {
    return;
  }

  event.respondWith(
    fetch(req)
      .then(function (networkRes) {
        if (networkRes && networkRes.status === 200 && url.origin === self.location.origin) {
          var clone = networkRes.clone();
          caches.open(CACHE_NAME).then(function (cache) {
            cache.put(req, clone);
          });
        }
        return networkRes;
      })
      .catch(function () {
        return caches.match(req);
      })
  );
});
