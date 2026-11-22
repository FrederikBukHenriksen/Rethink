// Indsættes i javascript_tool på en dba.dk-fane. Udfyld ids.
const ids = "10110074 10110185".split(" ");
window.__res = {};
async function one(id) {
  try {
    const r = await fetch('/recommerce/forsale/item/' + id);
    const t = await r.text();
    const m = t.match(/property="og:image"[^>]*content="([^"]+)"/) || t.match(/content="([^"]+)"[^>]*property="og:image"/);
    let u = m ? m[1] : ('NOIMG ' + r.status);
    if (u.includes('android-chrome-192x192')) u = 'NOIMG sold-or-removed';
    window.__res[id] = u;
  } catch (e) { window.__res[id] = 'ERR ' + e.message; }
}
for (let i = 0; i < ids.length; i += 6) { await Promise.all(ids.slice(i, i + 6).map(one)); }
Object.keys(window.__res).length;
