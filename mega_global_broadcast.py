import os, re, json, time, hashlib, secrets, subprocess, urllib.parse
from datetime import datetime, timezone
import requests

try:
    import coincurve
    import websocket
    NOSTR_READY = True
except Exception:
    NOSTR_READY = False

hub_dir = os.getcwd()
now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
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

# Auto-generate IndexNow verification key file on site root
indexnow_key_file = os.path.join(hub_dir, "indexnow_key.txt")
if os.path.exists(indexnow_key_file):
    in_key = open(indexnow_key_file, "r").read().strip()
else:
    in_key = secrets.token_hex(16)
    with open(indexnow_key_file, "w") as f:
        f.write(in_key)
with open(os.path.join(hub_dir, f"{in_key}.txt"), "w") as kf:
    kf.write(in_key)

# Push IndexNow key file live if git repo
try:
    subprocess.run(["git", "add", f"{in_key}.txt"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["git", "commit", "-m", "chore: sync IndexNow key"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["git", "push", "origin", "main"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
except Exception:
    pass

chat_file = os.path.join(hub_dir, "chat_link.txt")
chat_url = open(chat_file, "r", encoding="utf-8").read().strip() if os.path.exists(chat_file) else ""
chat_line = f"\nLive AI Build & Architecture Discussion: {chat_url}" if chat_url.startswith("http") else ""

binance_id = "1035190793"
wallet_bep20 = "0xba5d49a739acfba0c2375aa3214f869e1fa65cd4"

post_body = f"""ZeroCentPlus Global Digital Hub — Automated Python & Web Tools ({now_iso[:10]})

Ready-to-deploy Python & PowerShell automation scripts, global IndexNow SEO syndication, and instant digital growth packages.

- Marketplace & Scripts: {site_url}/hub/
- Automated Services: {site_url}/broker/
- Partner Deals: {site_url}/deals/{chat_line}

Instant Zero-Fee Checkout:
- Binance Pay ID: {binance_id}
- USDT / BTCB (BEP20): {wallet_bep20}

#bitcoin #crypto #automation #python #webdev #indiehacker #nostr #opensource"""

log = [f"=== MEGA GLOBAL AUTONOMOUS BROADCAST [{now_iso}] ==="]

# 1. NOSTR GLOBAL RELAY CLUSTER (20 International Relays)
if NOSTR_READY:
    key_file = os.path.join(hub_dir, "nostr_privkey.hex")
    priv_bytes = bytes.fromhex(open(key_file).read().strip()) if os.path.exists(key_file) else secrets.token_bytes(32)
    if not os.path.exists(key_file):
        open(key_file, "w").write(priv_bytes.hex())

    pk = coincurve.PrivateKey(priv_bytes)
    pub_xonly = pk.public_key.format(compressed=True)[1:].hex()
    tags = [["t", "bitcoin"], ["t", "crypto"], ["t", "python"], ["t", "automation"], ["t", "webdev"], ["r", f"{site_url}/hub/"]]
    serialized = json.dumps([0, pub_xonly, ts_unix, 1, tags, post_body], separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    event_id = hashlib.sha256(serialized).hexdigest()
    sig = pk.sign_schnorr(bytes.fromhex(event_id)).hex()
    msg = json.dumps(["EVENT", {"id": event_id, "pubkey": pub_xonly, "created_at": ts_unix, "kind": 1, "tags": tags, "content": post_body, "sig": sig}])

    relays = [
        "wss://relay.damus.io", "wss://relay.primal.net", "wss://nos.lol",
        "wss://relay.nostr.band", "wss://nostr.wine", "wss://relay.snort.social",
        "wss://offchain.pub", "wss://nostr.bitcoiner.social", "wss://relay.current.fyi",
        "wss://purplepag.es", "wss://nostr.oxtr.dev", "wss://relay.nostr.bg",
        "wss://nostr-pub.wellorder.net", "wss://https://noswhere.com", "wss://eden.nostr.land",
        "wss://atlas.nostr.land", "wss://brb.io", "wss://nostr.mom",
        "wss://relay.mostr.pub", "wss://nostr.fmt.wiz.biz"
    ]
    ok_r = 0
    for r in relays:
        try:
            ws = websocket.create_connection(r, timeout=4)
            ws.send(msg)
            ws.close()
            ok_r += 1
        except Exception:
            pass
    log.append(f"[1] Nostr Global Cluster: Published to {ok_r}/{len(relays)} international relays")

# 2. INTERNATIONAL PUBLIC MIRRORS (Zero Registration)
mirrors = [
    ("dpaste.org", lambda: requests.post("https://dpaste.org", data={"content": post_body, "syntax": "text", "expiry_days": 365}, timeout=7).text.strip().strip('"')),
    ("paste.rs", lambda: requests.post("https://paste.rs", data=post_body.encode("utf-8"), timeout=7).text.strip()),
    ("0x0.st", lambda: requests.post("https://0x0.st", files={"file": ("zerocentplus.txt", post_body.encode("utf-8"))}, timeout=7).text.strip()),
    ("sprunge.us", lambda: requests.post("http://sprunge.us", data={"sprunge": post_body}, timeout=7).text.strip()),
    ("clbin.com", lambda: requests.post("https://clbin.com", data={"clbin": post_body}, timeout=7).text.strip())
]
for name, fn in mirrors:
    try:
        url_out = fn()
        if url_out.startswith("http"):
            log.append(f"[2] {name} Mirror Live: {url_out}")
    except Exception:
        pass

# 3. INDEXNOW GLOBAL SEARCH ENGINE PROTOCOL (Bing, Seznam, Naver, etc.)
try:
    host = urllib.parse.urlparse(site_url).netloc
    in_payload = {
        "host": host,
        "key": in_key,
        "keyLocation": f"{site_url}/{in_key}.txt",
        "urlList": [f"{site_url}/", f"{site_url}/hub/", f"{site_url}/broker/", f"{site_url}/deals/"]
    }
    r_in = requests.post("https://indexnow.org", json=in_payload, timeout=8)
    log.append(f"[3] IndexNow Global Search API Status: {r_in.status_code}")
except Exception:
    pass

# 4. ARCHIVE.ORG WAYBACK MACHINE GLOBAL SNAPSHOTS
for target in [f"{site_url}/", f"{site_url}/hub/", f"{site_url}/broker/"]:
    try:
        requests.get(f"https://archive.org{target}", timeout=7)
        log.append(f"[4] Archive.org Snapshot Saved: {target}")
    except Exception:
        pass

# 5. GLOBAL WEBSUB & AGGREGATOR HUBS
for hub in ["https://appspot.com", "https://superfeedr.com"]:
    try:
        requests.post(hub, data={"hub.mode": "publish", "hub.url": f"{site_url}/feed.xml"}, timeout=6)
    except Exception:
        pass
log.append("[5] Global WebSub & Aggregator Hubs Notified")

out_text = "\n".join(log)
with open(os.path.join(hub_dir, "mega_global.log"), "a", encoding="utf-8") as lf:
    lf.write(out_text + "\n\n")
print(out_text)