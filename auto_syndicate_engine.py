import urllib.request
import urllib.parse
import datetime

MAIN_URL = "https://zerocentplus.framer.website/"
ONE_SENTENCE = "ZeroCentPlus is an independent institutional Web3 security, non-custodial treasury protection, and decentralized AI infrastructure portal."
hubUrl = "https://vercel.app"
NOW = datetime.datetime.now(datetime.timezone.utc)

# 1. Clean Single-Item RSS Feed pointing strictly to the Main Site
rss = f"""<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">
<channel>
  <title>ZeroCentPlus</title>
  <link>{MAIN_URL}</link>
  <description>{ONE_SENTENCE}</description>
  <lastBuildDate>{NOW.strftime("%a, %d %b %Y %H:%M:%S +0000")}</lastBuildDate>
  <item>
    <title>ZeroCentPlus — Institutional Web3 Security &amp; Treasury Infrastructure</title>
    <link>{MAIN_URL}</link>
    <guid isPermaLink="false">{MAIN_URL}?pulse={NOW.strftime("%Y%m%d%H")}</guid>
    <pubDate>{NOW.strftime("%a, %d %b %Y %H:%M:%S +0000")}</pubDate>
    <description>{ONE_SENTENCE}</description>
  </item>
</channel>
</rss>"""

with open("feed.xml", "w", encoding="utf-8") as f:
    f.write(rss)

# 2. Broadcast Main Site Globally via International WebSub & Feed Hubs
for wh in ["https://appspot.com", "https://superfeedr.com"]:
    try:
        data = urllib.parse.urlencode({"hub.mode": "publish", "hub.url": f"{hubUrl}/feed.xml"}).encode("utf-8")
        req = urllib.request.Request(wh, data=data)
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"[GLOBAL WEBSUB OK] {MAIN_URL} -> {wh} ({r.status})")
    except Exception:
        pass

# 3. International XML-RPC Directory Broadcast (Ping-O-Matic & Feedburner)
xml_rpc = f"""<?xml version="1.0"?>
<methodCall>
  <methodName>weblogUpdates.extendedPing</methodName>
  <params>
    <param><value>ZeroCentPlus</value></param>
    <param><value>{MAIN_URL}</value></param>
    <param><value>{MAIN_URL}</value></param>
    <param><value>{hubUrl}/feed.xml</value></param>
  </params>
</methodCall>""".encode("utf-8")

for rpc in ["http://pingomatic.com", "http://feedburner.com"]:
    try:
        req = urllib.request.Request(rpc, data=xml_rpc, headers={"Content-Type": "text/xml"})
        with urllib.request.urlopen(req, timeout=8) as r:
            print(f"[GLOBAL RPC OK] {MAIN_URL} -> {rpc} ({r.status})")
    except Exception:
        pass

# 4. International Search Discovery Signal for Main Site Only
enc_site = urllib.parse.quote(MAIN_URL, safe="")
for s_url in [
    f"https://google.com{enc_site}sitemap.xml",
    f"https://bing.com{enc_site}sitemap.xml",
    "https://brave.com",
    "https://mojeek.com"
]:
    try:
        req = urllib.request.Request(s_url, headers={"User-Agent": "ZeroCentPlus-Global-Relay/7.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            print(f"[SEARCH RELAY OK] {s_url} -> {r.status}")
    except Exception:
        pass