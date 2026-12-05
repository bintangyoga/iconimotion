// Tells IndexNow search engines (Bing, Yandex, Seznam, Naver and others) that the
// pages in site/dist/sitemap.xml changed, so they recrawl soon. Bing also feeds
// ChatGPT search and Copilot. Runs after a deploy; a failure never fails the deploy.
// The key is public by design: the same value is served at /5a2ad2d0f12d528b794c268dbbc72fea.txt.
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";

const KEY = "5a2ad2d0f12d528b794c268dbbc72fea";
const HOST = "iconimotion.bintangyoga.dev";

const sitemap = readFileSync(fileURLToPath(new URL("../dist/sitemap.xml", import.meta.url)), "utf8");
const urlList = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);

const res = await fetch("https://api.indexnow.org/indexnow", {
  method: "POST",
  headers: { "Content-Type": "application/json; charset=utf-8" },
  body: JSON.stringify({ host: HOST, key: KEY, keyLocation: `https://${HOST}/${KEY}.txt`, urlList }),
});
console.log(`IndexNow: ${res.status} ${res.statusText} for ${urlList.length} URLs`);
if (!res.ok) console.log(await res.text());
