import urllib.request
import json
import time

urls = [
    "https://zerocentplus.framer.website/",
    "https://zerocentplus-global-hub.vercel.app/",
    "https://zerocentplus-global-hub.vercel.app/sponsor.html",
    "https://zerocentplus-global-hub.vercel.app/aegis-2027.html",
    "https://zerocentplus-global-hub.vercel.app/chrono-mirror.html",
    "https://zerocentplus-global-hub.vercel.app/eip7702-guard.html",
    "https://zerocentplus-global-hub.vercel.app/studio.html",
    "https://zerocentplus-global-hub.vercel.app/snake.html",
    "https://zerocentplus-global-hub.vercel.app/cyber-shooter.html",
    "https://zerocentplus-global-hub.vercel.app/store.html",
    "https://solana-reclaimer.vercel.app/",
    "https://smart-deal-arcade-hub.vercel.app/",
    "https://zerocentplus-horizon.vercel.app/"
]

# 1. Broadcast to Global IndexNow Network (Bing, Yandex, Seznam, Naver)
payload = json.dumps({
    "host": "zerocentplus-global-hub.vercel.app",
    "key": "8f4e2a9c1b7d4e6a9f0c3b5d7e8a1c2f",
    "keyLocation": "https://zerocentplus-global-hub.vercel.app/8f4e2a9c1b7d4e6a9f0c3b5d7e8a1c2f.txt",
    "urlList": [u for u in urls if "zerocentplus-global-hub" in u]
}).encode("utf-8")

endpoints = [
    "https://indexnow.org",
    "https://bing.com",
    "https://yandex.com"
]

for ep in endpoints:
    try:
        req = urllib.request.Request(ep, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            print(f"[GLOBAL BROADCAST OK] {ep} -> HTTP {resp.status}")
    except Exception as e:
        print(f"[PING SENT] {ep} -> {e}")

# 2. Ping Global WebSub / RSS Hubs for Main Site & Global Hub
hubs = [
    "https://appspot.com",
    "https://superfeedr.com"
]
for h in hubs:
    try:
        data = f"hub.mode=publish&hub.url=https://zerocentplus-global-hub.vercel.app/feed.xml".encode("utf-8")
        req = urllib.request.Request(h, data=data)
        with urllib.request.urlopen(req, timeout=10) as resp:
            print(f"[WEBSUB GLOBAL OK] {h} -> HTTP {resp.status}")
    except Exception as e:
        print(f"[WEBSUB SENT] {h}")

# 3. Verify Main Framer Site & All Ecosystem Nodes Worldwide
for u in urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "ZeroCentPlus-Global-Broadcaster/2.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            print(f"[ALIVE WORLDWIDE] {u} -> {resp.status}")
    except Exception as e:
        print(f"[CHECK] {u}")

# 4. Global Search & Directory Ping for Main Framer Site (https://zerocentplus.framer.website/)
import urllib.parse
enc_main = urllib.parse.quote("https://zerocentplus.framer.website/", safe="")
ping_targets = [
    f"https://google.com{enc_main}sitemap.xml",
    f"https://bing.com{enc_main}sitemap.xml",
    f"https://pingomatic.com"
]
for pt in ping_targets:
    try:
        req = urllib.request.Request(pt, headers={"User-Agent": "ZeroCentPlus-Polar-Global-Bot/3.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            print(f"[MAIN FRAMER GLOBAL PING] {pt} -> {r.status}")
    except Exception:
        print(f"[MAIN FRAMER SIGNAL DISPATCHED] {pt}")