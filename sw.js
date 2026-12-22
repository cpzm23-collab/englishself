// 오프라인용: 앱 화면·데이터는 새 버전을 먼저 받고(브라우저 임시 저장도 건너뜀, 안 되면 저장본), 소리·글꼴·아이콘은 저장본을 먼저 써요.
const C = "egapp-v3";
self.addEventListener("install", e => { e.waitUntil(caches.open(C).then(c => c.addAll(["./", "index.html", "data.js", "manifest.json", "icons/icon-192.png"]))); self.skipWaiting(); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k))))); self.clients.claim(); });
self.addEventListener("fetch", e => {
  const r = e.request; if (r.method !== "GET") return;
  const u = new URL(r.url);
  const keep = res => { if (res.ok || res.type === "opaque") { const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); } return res; };
  const fresh = u.origin === location.origin && !/\/(audio_src|icons)\//.test(u.pathname);
  e.respondWith(fresh
    ? fetch(r, { cache: "no-cache" }).then(keep).catch(() => caches.match(r, { ignoreSearch: true }))
    : caches.match(r).then(hit => hit || fetch(r).then(keep)));
});
