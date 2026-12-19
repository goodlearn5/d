/* 嵹基接單後台 PWA Service Worker v2（支援手機鎖屏 Web Push 推播響鈴與靜態介面快取） */
const CACHE_NAME = "jiangji-admin-shell-v2";
const SHELL_ASSETS = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "../assets/css/admin.css",
  "../assets/js/site-config.js",
  "../assets/js/admin.js",
  "../assets/img/favicon.svg",
  "../assets/img/pwa-icon-192.png",
  "../assets/img/pwa-icon-512.png"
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

// 接收後端 Edge Function 發送之 Web Push（鎖屏跳出高優先級通知與震動）
self.addEventListener("push", function (event) {
  var data = {
    title: "🚨 嵹基環保清潔工程新工單通知",
    body: "有新客戶送出報修或師傅回報完工，請點開接單後台查看。",
    tag: "jiangji-order",
    url: "./"
  };

  if (event.data) {
    try {
      var parsed = event.data.json();
      if (parsed && parsed.title) data = Object.assign(data, parsed);
    } catch (_e) {
      data.body = event.data.text() || data.body;
    }
  }

  event.waitUntil(
    self.registration.showNotification(data.title, {
      body: data.body,
      icon: "../assets/img/pwa-icon-192.png",
      badge: "../assets/img/pwa-icon-192.png",
      tag: data.tag || "jiangji-order",
      renotify: true,
      requireInteraction: true,
      vibrate: [260, 120, 260, 120, 420],
      data: { url: data.url || "./" }
    })
  );
});

self.addEventListener("notificationclick", function (event) {
  event.notification.close();
  var targetUrl = (event.notification.data && event.notification.data.url) || "./";

  event.waitUntil(
    self.clients.matchAll({ type: "window", includeUncontrolled: true }).then(function (clientList) {
      for (var i = 0; i < clientList.length; i++) {
        var client = clientList[i];
        if (client.url.indexOf("/admin/") !== -1 && "focus" in client) {
          return client.focus();
        }
      }
      if (self.clients.openWindow) {
        return self.clients.openWindow(targetUrl);
      }
    })
  );
});

self.addEventListener("fetch", function (event) {
  var req = event.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);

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
