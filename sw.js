const CACHE_NAME = "the-learning-pitch-offline-v1";
const APP_SHELL = [
  "./",
  "./index.html",
  "./course-foundations.html",
  "./course-intermediate.html",
  "./course-consolidation.html",
  "./assets/game-world.css",
  "./assets/index.css",
  "./assets/course.css",
  "./assets/course-visual.css",
  "./assets/adventure-world.png",
  "./assets/island-foundations.jpg",
  "./assets/island-intermediate.jpg",
  "./assets/island-consolidation.jpg"
];

self.addEventListener("install", event => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    await Promise.all(APP_SHELL.map(async path => {
      try {
        const request = new Request(path, {cache:"reload"});
        const response = await fetch(request);
        if (response.ok) await cache.put(request, response);
      } catch (error) {}
    }));
    await self.skipWaiting();
  })());
});

self.addEventListener("activate", event => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(k => k.startsWith("the-learning-pitch-offline-") && k !== CACHE_NAME).map(k => caches.delete(k)));
    await self.clients.claim();
  })());
});

self.addEventListener("fetch", event => {
  const request = event.request;
  if (request.method !== "GET") return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  if (request.mode === "navigate") {
    event.respondWith((async () => {
      try {
        const response = await fetch(request);
        if (response.ok) {
          const cache = await caches.open(CACHE_NAME);
          await cache.put(request, response.clone());
          if (url.pathname.endsWith("/") || url.pathname.endsWith("/index.html")) {
            await cache.put(new URL("./", self.registration.scope).href, response.clone());
          }
        }
        return response;
      } catch (error) {
        const cache = await caches.open(CACHE_NAME);
        const exact = await cache.match(request);
        if (exact) return exact;
        const filename = url.pathname.split("/").pop();
        return (await cache.match("./" + filename)) || (await cache.match("./index.html")) || Response.error();
      }
    })());
    return;
  }

  event.respondWith((async () => {
    const cache = await caches.open(CACHE_NAME);
    const cached = await cache.match(request);
    if (cached) return cached;
    try {
      const response = await fetch(request);
      if (response.ok) await cache.put(request, response.clone());
      return response;
    } catch (error) {
      return Response.error();
    }
  })());
});
