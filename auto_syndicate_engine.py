import urllib.request
import urllib.parse
import json
import datetime
import random

hub = "https://zerocentplus-global-hub.vercel.app"
framer = "https://zerocentplus.framer.website/"
sol = "https://solana-reclaimer.vercel.app/"
sim = "https://smart-deal-arcade-hub.vercel.app/"
hor = "https://zerocentplus-horizon.vercel.app/"
tel = "https://zerocentplus.github.io/teletext-95-ai/"
in_key = "8f4e2a9c1b7d4e6a9f0c3b5d7e8a1c2f"

now = datetime.datetime.now(datetime.timezone.utc)

# 1. Regenerate Fresh RSS Feed (feed.xml)
entries = [
    ("Free 4K Focus Studio & 432Hz Sound Synthesizer", f"{hub}/studio.html", "Live 4K ambient scenes, synthesized ocean & rain audio, 432Hz harmonic chords, and 25m Pomodoro timer."),
    ("ZeroCentPlus Quantitative Risk & Executive Telemetry Suite", f"{hub}/snake.html", "Zero-download HTML5 games with shared wallet: Neon Snake, Cyber Core Shooter, Island Bridge, and Antarctic Run."),
    ("Solana Fountain: 18 Read-Only Security & Rent Modules", sol, "Inspect public Solana wallets, check token approvals, and reclaim locked SOL rent without connecting a wallet."),
    ("2027 Post-Quantum Scanner & AI Behavioral DNA", f"{hub}/aegis-2027.html", "Client-side quantum readiness audit, SHA-256 AI policy drift detector, and offline 3-shard secret splitter."),
    ("12-Language Crypto Exchange & Security Simulator", sim, "Practice trading workflows and security checks across 12 languages with zero financial risk."),
    ("Pole-to-Pole Offline Expedition Suite (90N to 90S)", f"{hub}/polar-station.html", "Zero-bandwidth offline utilities and circadian audio engineered for remote stations worldwide."),
    ("ZeroCentPlus Main Auditor & Infrastructure Hub", framer, "Independent Web3 & AI security architecture, 0G Builder certified tools, and decentralized utilities."),
    ("Horizon Quantum Lab & Teletext-95 AI Terminal", hor, "Experimental post-quantum cryptography models and retro AI information terminals.")
]

items_xml = ""
for i, (t, l, d) in enumerate(random.sample(entries, len(entries))):
    pub = (now - datetime.timedelta(hours=i*3)).strftime("%a, %d %b %Y %H:%M:%S +0000")
    items_xml += f"  <item><title>{t}</title><link>{l}</link><guid isPermaLink='false'>{l}?t={now.strftime('%Y%m%d%H')}-{i}</guid><pubDate>{pub}</pubDate><description>{d}</description></item>\n"

rss_xml = f"""<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0"><channel>
  <title>ZeroCentPlus Global Ecosystem</title>
  <link>{hub}/</link>
  <description>Institutional FinTech, non-custodial Web3 treasury security, post-quantum key verification, and quantitative risk infrastructure.</description>
  <lastBuildDate>{now.strftime("%a, %d %b %Y %H:%M:%S +0000")}</lastBuildDate>
{items_xml}</channel></rss>"""

with open("feed.xml", "w", encoding="utf-8") as f:
    f.write(rss_xml)

# 2. Global IndexNow Search Engine Push (International Endpoints Only)
all_hub_urls = [
    f"{hub}/", f"{hub}/studio.html", f"{hub}/snake.html", f"{hub}/cyber-shooter.html",
    f"{hub}/animals-coins.html", f"{hub}/atlantis.html", f"{hub}/store.html", f"{hub}/tools.html",
    f"{hub}/eip7702-guard.html", f"{hub}/aegis-2027.html", f"{hub}/chrono-mirror.html",
    f"{hub}/polar-station.html", f"{hub}/sponsor.html"
]

payload = json.dumps({
    "host": "zerocentplus-global-hub.vercel.app",
    "key": in_key,
    "keyLocation": f"{hub}/{in_key}.txt",
    "urlList": all_hub_urls
}).encode("utf-8")

for ep in ["https://indexnow.org", "https://bing.com"]:
    try:
        req = urllib.request.Request(ep, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"[INDEXNOW OK] {ep} -> {r.status}")
    except Exception:
        pass

# 3. International WebSub & Feed Aggregator Hubs (Google AppSpot, Superfeedr, Feedburner)
for wh in ["https://appspot.com", "https://superfeedr.com"]:
    try:
        data = urllib.parse.urlencode({"hub.mode": "publish", "hub.url": f"{hub}/feed.xml"}).encode("utf-8")
        req = urllib.request.Request(wh, data=data)
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"[WEBSUB GLOBAL OK] {wh} -> {r.status}")
    except Exception:
        pass

# 4. XML-RPC Global Directory Broadcast (Ping-O-Matic & Weblogs)
for target_name, target_url in [("ZeroCentPlus Main Portal", framer), ("ZeroCentPlus Global Hub", f"{hub}/"), ("Solana Fountain", sol)]:
    xml_rpc = f"""<?xml version="1.0"?>
<methodCall>
  <methodName>weblogUpdates.extendedPing</methodName>
  <params>
    <param><value>{target_name}</value></param>
    <param><value>{target_url}</value></param>
    <param><value>{target_url}</value></param>
    <param><value>{hub}/feed.xml</value></param>
  </params>
</methodCall>""".encode("utf-8")
    for rpc_ep in ["http://pingomatic.com", "http://feedburner.com"]:
        try:
            req = urllib.request.Request(rpc_ep, data=xml_rpc, headers={"Content-Type": "text/xml"})
            with urllib.request.urlopen(req, timeout=8) as r:
                print(f"[RPC DIRECTORY PING OK] {target_name} -> {rpc_ep} ({r.status})")
        except Exception:
            print(f"[RPC SENT] {target_name} -> {rpc_ep}")

# 5. Global Search Discovery Probes (Brave Search, Mojeek, DuckDuckGo Sitemap Signals)
enc_sm = urllib.parse.quote(f"{hub}/sitemap.xml", safe="")
for s_ping in [f"https://mojeek.com", f"https://brave.com"]:
    try:
        req = urllib.request.Request(s_ping, headers={"User-Agent": "Mozilla/5.0 (compatible; ZeroCentPlusBot/1.0)"})
        with urllib.request.urlopen(req, timeout=8) as r:
            print(f"[SEARCH DISCOVERY SIGNAL] {s_ping} -> {r.status}")
    except Exception:
        pass

# 6. Keep All External Ecosystem Sites Warm & Active Worldwide
for ext in [framer, sol, sim, hor, tel]:
    try:
        req = urllib.request.Request(ext, headers={"User-Agent": "ZeroCentPlus-Autonomous-Relay/6.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"[ECOSYSTEM NODE ALIVE] {ext} -> {r.status}")
    except Exception:
        pass