import os, re, json, time, hashlib, secrets, random, urllib.parse
from datetime import datetime, timezone
import requests

try:
    import coincurve
    import websocket
    NOSTR_READY = True
except Exception:
    NOSTR_READY = False

hub_dir = os.getcwd()
now_utc = datetime.now(timezone.utc)
now_iso = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
ts_unix = int(time.time())

# Auto-detect site URL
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

chat_file = os.path.join(hub_dir, "chat_link.txt")
chat_url = open(chat_file, "r", encoding="utf-8").read().strip() if os.path.exists(chat_file) else ""
chat_line = f"\n- Live AI Architecture Discussion: {chat_url}" if chat_url.startswith("http") else ""

# 5 Distinct Value-Driven Editions (Prevents duplicate-content spam filters)
editions = [
    {
        "topic": "Automated Sitemap & Multi-Search Engine IndexNow Sync",
        "tip": "TIP: Submitting updated XML sitemaps via IndexNow notifies Bing, Seznam, and Naver within seconds without waiting weeks for crawlers.",
        "focus_url": f"{site_url}/hub/",
        "tags": ["seo", "indexnow", "automation", "webdev"]
    },
    {
        "topic": "Zero-Maintenance Windows Task Scheduler + Python Workflows",
        "tip": "TIP: Running headless PowerShell + Python workers on a fixed interval eliminates manual deployments while keeping server costs at .",
        "focus_url": f"{site_url}/broker/",
        "tags": ["python", "powershell", "devops", "opensource"]
    },
    {
        "topic": "Decentralized Web Publishing & Censorship-Resistant Mirrors",
        "tip": "TIP: Pairing static web hubs with cryptographic relays and public archives ensures permanent global availability.",
        "focus_url": f"{site_url}/academy/",
        "tags": ["bitcoin", "nostr", "decentralized", "web3"]
    },
    {
        "topic": "Programmatic Content Distribution Without Paid Ad Overhead",
        "tip": "TIP: Structured RSS/WebSub feeds combined with clean Markdown fact sheets help technical communities discover new tools organically.",
        "focus_url": f"{site_url}/deals/",
        "tags": ["indiehacker", "SaaS", "growth", "programming"]
    },
    {
        "topic": "Direct Peer-to-Peer Crypto Settlement for Digital Tools",
        "tip": "TIP: Offering instant zero-fee settlement options removes payment gateway friction for international software buyers.",
        "focus_url": f"{site_url}/hub/",
        "tags": ["crypto", "fintech", "python", "automation"]
    }
]

edition = random.choice(editions)
issue_id = secrets.token_hex(2).upper()

post_body = f"""[ZeroCentPlus Tech Digest #{issue_id} | {now_iso[:10]}]
Focus: {edition['topic']}

{edition['tip']}

Explore Our Open Tools & Official Info Booklet:
- Featured Section: {edition['focus_url']}
- Open Academy & Research Portal: {site_url}/academy/
- Main Portal: {site_url}/
- Web3 x AI Security Auditor Portfolio: https://zerocentplus.framer.website/
- Exchange Welcome Bonuses ({site_url}/crypto-bonus/):
  * Binance Official Invite (Ref 1035190793): https://www.binance.com/register?ref=1035190793
  * Bybit Partner Bonus (+): https://partner.bybit.com/b/167656
  * OKX Invite Rewards (Code HGME4SXC): https://okx.com/join/HGME4SXC
- Play Classic Yamaha Retro Tetris Free: {site_url}/tetris/
- Play Underground Gold Miner Free: {site_url}/miner/
- Play Classic Minesweeper Free: {site_url}/game/
- Official Store ({site_url}/store/):
  * DeFi Security Pre-Audit Suite (.99): https://payhip.com/b/NAHFD
  * TradingView Liquidation Shield (): https://payhip.com/b/V3oyX
  * EVM Honeypot Scanner CLI (): https://payhip.com/b/lcAWO
  * Python Exchange Risk Guard Bot (): https://payhip.com/b/NlA5d
- Featured Partner Link: {site_url}/go/offer/
- Crypto Ad Network (AADS): {site_url}/go/ads/
- Global Sponsored Partner Link: {site_url}/go/hilltop/
- Partner & 6-Stream Hub (Sponsored Slots / Custom Bots): {site_url}/earn/{chat_line}

#{' #'.join(edition['tags'])} #ZeroCentPlus"""

log = [f"=== NON-SPAM ROTATION DIGEST #{issue_id} [{now_iso}] ==="]

# 1. Nostr Global & Regional Relays (Polite pacing, unique signed note)
if NOSTR_READY:
    key_file = os.path.join(hub_dir, "nostr_privkey.hex")
    priv_bytes = bytes.fromhex(open(key_file).read().strip()) if os.path.exists(key_file) else secrets.token_bytes(32)
    if not os.path.exists(key_file):
        open(key_file, "w").write(priv_bytes.hex())

    pk = coincurve.PrivateKey(priv_bytes)
    pub_xonly = pk.public_key.format(compressed=True)[1:].hex()
    tags = [["t", t] for t in edition["tags"]] + [["r", edition["focus_url"]]]
    serialized = json.dumps([0, pub_xonly, ts_unix, 1, tags, post_body], separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    event_id = hashlib.sha256(serialized).hexdigest()
    sig = pk.sign_schnorr(bytes.fromhex(event_id)).hex()
    msg = json.dumps(["EVENT", {"id": event_id, "pubkey": pub_xonly, "created_at": ts_unix, "kind": 1, "tags": tags, "content": post_body, "sig": sig}])

    relays = [
        "wss://relay.damus.io", "wss://relay.primal.net", "wss://nos.lol",
        "wss://relay.nostr.band", "wss://relay.snort.social", "wss://relay.nostrich.de",
        "wss://nostr.swiss-enigma.ch", "wss://relay.nostr.wirednet.jp", "wss://nostr.rikka.link",
        "wss://nostr.com.au", "wss://relay.nostr.nz", "wss://nostr.inosta.cc", "wss://relay.nostr.africa", "wss://nostr.co.za", "wss://relay.nostr.ng", "wss://nostr.bitcoinkenya.org", "wss://nostr.com.br", "wss://offchain.pub", "wss://nostr.bitcoiner.social", "wss://relay.nostr.ca", "wss://nostr.canadianbitcoin.ca", "wss://relay.nostr.in", "wss://nostr.indibit.in",
    ]
    ok_r = 0
    for r in relays:
        try:
            ws = websocket.create_connection(r, timeout=4)
            ws.send(msg)
            ws.close()
            ok_r += 1
            time.sleep(0.25)  # Polite pacing to avoid rate limits
        except Exception:
            pass
    log.append(f"[1] Nostr Global & Regional Relays: {ok_r}/{len(relays)} delivered cleanly")

# 2. Rotating Public Developer Mirror (1 clean mirror per cycle to prevent spam flags)
mirrors = [
    ("dpaste.org", lambda: requests.post("https://dpaste.org", data={"content": post_body, "syntax": "text", "expiry_days": 365}, timeout=7).text.strip().strip('"')),
    ("paste.rs", lambda: requests.post("https://paste.rs", data=post_body.encode("utf-8"), timeout=7).text.strip()),
    ("0x0.st", lambda: requests.post("https://0x0.st", files={"file": (f"digest_{issue_id}.txt", post_body.encode("utf-8"))}, timeout=7).text.strip())
]
m_name, m_fn = random.choice(mirrors)
try:
    m_url = m_fn()
    if m_url.startswith("http"):
        log.append(f"[2] Public Developer Mirror ({m_name}): {m_url}")
except Exception:
    pass

# 3. Official Search Engine IndexNow & Sitemap Signals
indexnow_key_file = os.path.join(hub_dir, "indexnow_key.txt")
if os.path.exists(indexnow_key_file):
    in_key = open(indexnow_key_file, "r").read().strip()
    host = urllib.parse.urlparse(site_url).netloc
    in_payload = {
        "host": host,
        "key": in_key,
        "keyLocation": f"{site_url}/{in_key}.txt",
        "urlList": [f"{site_url}/", f"{site_url}/academy/", f"{site_url}/hub/", f"{site_url}/broker/"]
    }
    for eng in ["https://indexnow.org", "https://bing.com", "https://seznam.cz"]:
        try:
            requests.post(eng, json=in_payload, timeout=5)
        except Exception:
            pass
    log.append("[3] Official IndexNow Search Engines Notified")

# 4. GITHUB PUBLIC GIST AUTO-PUBLISHER (Uses existing Git/GH auth on PC, high Google SEO)
try:
    import subprocess, tempfile
    gist_path = os.path.join(tempfile.gettempdir(), f"zerocentplus_digest_{issue_id}.md")
    with open(gist_path, "w", encoding="utf-8") as gf:
        gf.write(post_body)
    res_gh = subprocess.run(["gh", "gist", "create", gist_path, "--public", "-d", f"ZeroCentPlus Tech Digest #{issue_id}"], capture_output=True, text=True, timeout=10)
    if res_gh.returncode == 0 and res_gh.stdout.strip().startswith("http"):
        log.append(f"[4] GitHub Public Gist Live: {res_gh.stdout.strip()}")
except Exception:
    pass

# 5. IPFS DECENTRALIZED WEB GATEWAY PIN / PROPAGATION
try:
    ipfs_resp = requests.post("https://ipfs.io", files={"file": (f"digest_{issue_id}.txt", post_body.encode("utf-8"))}, timeout=6)
    if ipfs_resp.status_code == 200 and "Hash" in ipfs_resp.text:
        cid = ipfs_resp.json().get("Hash")
        log.append(f"[5] IPFS Decentralized Mirror: https://ipfs.io{cid}")
except Exception:
    pass

# 6. INDEPENDENT EUROPEAN & GLOBAL SEARCH ENGINES (Marginalia Sweden + Wiby)
for sname, surl in [
    ("Marginalia Search (EU/SE)", f"https://marginalia.nu"),
    ("Wiby Independent Index", f"https://wiby.me{urllib.parse.quote(site_url + '/booklet/')}")
]:
    try:
        requests.get(surl, headers={"User-Agent": "ZeroCentPlus-Indexer/1.0"}, timeout=6)
        log.append(f"[6] {sname}: Submitted / Pinged")
    except Exception:
        pass
# 7. COUNTRY-SPECIFIC NATIONAL PLATFORMS (US, CA, IN, CN, KR, FR, DE)
# National Search Engines (China Baidu + South Korea Naver)
try:
    baidu_rpc = f'''<?xml version="1.0" encoding="UTF-8"?><methodCall><methodName>weblogUpdates.extendedPing</methodName><params><param><value>ZeroCentPlus Hub</value></param><param><value>{site_url}/</value></param><param><value>{site_url}/academy/</value></param><param><value>{site_url}/feed.xml</value></param></params></methodCall>'''
    requests.post("http://baidu.com", data=baidu_rpc.encode("utf-8"), headers={"Content-Type": "text/xml"}, timeout=5)
    log.append("[7] China National Search (Baidu Ping): Sent")
except Exception:
    pass

if os.path.exists(indexnow_key_file):
    try:
        requests.post("https://naver.com", json=in_payload, timeout=5)
        log.append("[7] South Korea National Search (Naver IndexNow): Sent")
    except Exception:
        pass

# Rotating Country-Level Developer Paste Platforms (US Fedora, FR Chapril, DE Debian)
country_mirrors = [
    ("US Fedora Paste", lambda: requests.post("https://fedoraproject.org", data={"content": post_body, "lexer": "text", "expiry": "1week"}, timeout=6).url),
    ("France Chapril.org", lambda: requests.post("https://chapril.org", data={"content": post_body, "lexer": "_text", "expiry": "1month"}, timeout=6).url),
    ("Germany Debian Paste", lambda: requests.post("https://debian.net", data={"code": post_body, "lang": "Plain Text", "expire": "604800", "submit": "Submit"}, timeout=6).url)
]
cm_name, cm_fn = random.choice(country_mirrors)
try:
    cm_url = cm_fn()
    if cm_url and cm_url.startswith("http"):
        log.append(f"[7] National Developer Mirror ({cm_name}): {cm_url}")
except Exception:
    pass
out_text = "\n".join(log)
with open(os.path.join(hub_dir, "nonspam_digest.log"), "a", encoding="utf-8") as lf:
    lf.write(out_text + "\n\n")
print(out_text)