import os, re
from datetime import datetime, timezone

hub_dir = os.getcwd()
now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

site_url = "https://github.io"
for root, _, files in os.walk(hub_dir):
    for fn in files:
        if fn.endswith((".py", ".html", ".md", ".txt")):
            try:
                txt = open(os.path.join(root, fn), "r", encoding="utf-8", errors="ignore").read()
                m = re.search(r"https?://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._-]+)?", txt)
                if m and "zerocentplus" in m.group(0).lower():
                    site_url = m.group(0).rstrip("/")
                    break
            except Exception:
                pass

urls = [
    f"{site_url}/",
    f"{site_url}/crypto-bonus/", f"{site_url}/tetris/", f"{site_url}/miner/", f"{site_url}/game/", f"{site_url}/store/", f"{site_url}/academy/",
    f"{site_url}/blog/",
    f"{site_url}/tools/",
    f"{site_url}/earn/",
    f"{site_url}/hub/",
    f"{site_url}/promo/",
    f"{site_url}/stats/",
    f"{site_url}/booklet/"
]

blog_dir = os.path.join(hub_dir, "blog")
if os.path.exists(blog_dir):
    for f in sorted(os.listdir(blog_dir), reverse=True):
        if f.startswith("research-") and f.endswith(".html"):
            urls.append(f"{site_url}/blog/{f}")

url_entries = "\n".join([f"  <url><loc>{u}</loc><lastmod>{now_iso}</lastmod><priority>0.9</priority></url>" for u in urls])
sitemap_xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://sitemaps.org">
{url_entries}
</urlset>'''

with open(os.path.join(hub_dir, "sitemap.xml"), "w", encoding="utf-8") as sf:
    sf.write(sitemap_xml)

rss_items = "\n".join([f"  <item><title>{u}</title><link>{u}</link><pubDate>{now_iso}</pubDate></item>" for u in urls[:15]])
feed_xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>ZeroCentPlus Global Hub</title>
  <link>{site_url}/</link>
  <description>Open Automation Academy, Daily Research &amp; Digital Tools</description>
{rss_items}
</channel></rss>'''

with open(os.path.join(hub_dir, "feed.xml"), "w", encoding="utf-8") as rf:
    rf.write(feed_xml)

print(f"[{now_iso}] Master Sitemap & RSS Synced ({len(urls)} total indexed URLs)")