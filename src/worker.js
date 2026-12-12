// Strips the /deck prefix the app Worker forwards and serves the static file.
// Only GET/HEAD; anything else is refused. No public route exists (workers_dev false).
export default {
  async fetch(req, env) {
    if (req.method !== "GET" && req.method !== "HEAD") return new Response("method", { status: 405 });
    const u = new URL(req.url);
    u.pathname = u.pathname.replace(/^\/deck(?=\/)/, "");
    if (!/^\/(d|w|index|hub)\//.test(u.pathname)) return new Response("not found", { status: 404 });
    const r = await env.ASSETS.fetch(new Request(u, req));
    if (r.status === 200 && r.headers.get("content-type")?.includes("text/html")) return new Response("not found", { status: 404 });
    const h = new Headers(r.headers);
    h.set("Cache-Control", /^\/(d|w)\//.test(u.pathname) ? "public, max-age=31536000, immutable" : "no-cache");
    return new Response(r.body, { status: r.status, headers: h });
  },
};
