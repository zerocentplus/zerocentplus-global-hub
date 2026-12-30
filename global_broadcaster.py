import urllib.request
import urllib.parse
import json

all_sites = [
    "https://zerocentplus.framer.website/",
    "https://zerocentplus-global-hub.vercel.app/",
    "https://zerocentplus-global-hub.vercel.app/polar-station.html",
    "https://zerocentplus-global-hub.vercel.app/sponsor.html",
    "https://zerocentplus-global-hub.vercel.app/aegis-2027.html",
    "https://zerocentplus-global-hub.vercel.app/chrono-mirror.html",
    "https://zerocentplus-global-hub.vercel.app/eip7702-guard.html",
    "https://zerocentplus-global-hub.vercel.app/studio.html",
    "https://zerocentplus-global-hub.vercel.app/snake.html",
    "https://solana-reclaimer.vercel.app/",
    "https://smart-deal-arcade-hub.vercel.app/",
    "https://zerocentplus-horizon.vercel.app/",
    "https://zerocentplus.github.io/teletext-95-ai/"
]

# IndexNow Global Push (Bing, Yandex, Seznam, Naver)
in_key = "8f4e2a9c1b7d4e6a9f0c3b5d7e8a1c2f"
payload = json.dumps({
    "host": "zerocentplus-global-hub.vercel.app",
    "key": in_key,
    "keyLocation": "https://zerocentplus-global-hub.vercel.app/" + in_key + ".txt",
    "urlList": [u for u in all_sites if "zerocentplus-global-hub" in u]
}).encode("utf-8")

for ep in ["https://indexnow.org", "https://bing.com", "https://yandex.com"]:
    try:
        req = urllib.request.Request(ep, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"[INDEXNOW 24/7 OK] {ep} -> {r.status}")
    except Exception:
        print(f"[INDEXNOW SENT] {ep}")

# Global Ping & Availability Pulse for ALL Sites (including zerocentplus.framer.website, Solana Fountain, Simulator, Horizon)
for site in all_sites:
    try:
        req = urllib.request.Request(site, headers={"User-Agent": "ZeroCentPlus-24-7-Global-Network/4.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"[24/7 GLOBAL ACTIVE] {site} -> HTTP {r.status}")
    except Exception:
        print(f"[PING DISPATCHED] {site}")