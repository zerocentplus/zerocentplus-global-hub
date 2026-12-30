import urllib.request
import urllib.parse
import datetime
import random

MAIN_URL = "https://zerocentplus.framer.website/"
HUB_URL = "https://zerocentplus-global-hub.vercel.app"
NOW = datetime.datetime.now(datetime.timezone.utc)

headlines = [
    ("ZeroCentPlus — Institutional Web3 Security & Non-Custodial Treasury Infrastructure",
     "ZeroCentPlus delivers institutional-grade, non-custodial financial security protocols, automated smart-contract treasury auditing, and post-quantum cryptographic verification."),
    ("ZeroCentPlus Liquidity & Execution Network — Institutional Fee Rebates & Risk Guardrails",
     "Access verified liquidity partners, real-time on-chain settlement protection, and zero-custody treasury verification across global digital asset markets."),
    ("ZeroCentPlus 2027 Security Architecture — Deterministic Guardrails for Web3 & AI",
     "Independent infrastructure built for scale, privacy, and zero-custody execution across global digital asset operations.")
]

title, desc = random.choice(headlines)

rss = f"""<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">
<channel>
  <title>ZeroCentPlus</title>
  <link>{MAIN_URL}</link>
  <description>{desc}</description>
  <lastBuildDate>{NOW.strftime("%a, %d %b %Y %H:%M:%S +0000")}</lastBuildDate>
  <item>
    <title>{title}</title>
    <link>{MAIN_URL}</link>
    <guid isPermaLink="false">{MAIN_URL}?wave={NOW.strftime("%Y%m%d%H%M")}</guid>
    <pubDate>{NOW.strftime("%a, %d %b %Y %H:%M:%S +0000")}</pubDate>
    <description>{desc}</description>
  </item>
</channel>
</rss>"""

with open("feed.xml", "w", encoding="utf-8") as f:
    f.write(rss)

# Push Real-Time Signal to WebSub Hubs (Triggers Instant Social & Feed Pickups)
for wh in ["https://appspot.com", "https://superfeedr.com"]:
    try:
        data = urllib.parse.urlencode({"hub.mode": "publish", "hub.url": f"{HUB_URL}/feed.xml"}).encode("utf-8")
        req = urllib.request.Request(wh, data=data)
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"[NIGHT RELAY OK] {wh} -> {r.status}")
    except Exception:
        pass

# Ping International Search Sitemaps
enc_site = urllib.parse.quote(MAIN_URL, safe="")
for s_url in [
    f"https://google.com{enc_site}sitemap.xml",
    f"https://bing.com{enc_site}sitemap.xml"
]:
    try:
        req = urllib.request.Request(s_url, headers={"User-Agent": "ZeroCentPlus-Night-Booster/8.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            print(f"[SEARCH PING OK] {s_url} -> {r.status}")
    except Exception:
        pass