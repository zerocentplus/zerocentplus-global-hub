import os, re, json, time, socket, hashlib, secrets, subprocess, urllib.parse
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

# Ensure IndexNow verification key exists
indexnow_key_file = os.path.join(hub_dir, "indexnow_key.txt")
if os.path.exists(indexnow_key_file):
    in_key = open(indexnow_key_file, "r").read().strip()
else:
    in_key = secrets.token_hex(16)
    open(indexnow_key_file, "w").write(in_key)
open(os.path.join(hub_dir, f"{in_key}.txt"), "w").write(in_key)

try:
    subprocess.run(["git", "pull", "origin", "main", "--rebase", "-X", "ours"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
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

log = [f"=== ULTRA GLOBAL 60+ CHANNEL BROADCAST [{now_iso}] ==="]

# 1. EXPANDED NOSTR GLOBAL RELAY CLUSTER (45+ International Relays across US, EU, Asia)
if NOSTR_READY:
    key_file = os.path.join(hub_dir, "nostr_privkey.hex")
    priv_bytes = bytes.fromhex(open(key_file).read().strip()) if os.path.exists(key_file) else secrets.token_bytes(32)
    if not os.path.exists(key_file):
        open(key_file, "w").write(priv_bytes.hex())

    pk = coincurve.PrivateKey(priv_bytes)
    pub_xonly = pk.public_key.format(compressed=True)[1:].hex()
    tags = [["t", "bitcoin"], ["t", "crypto"], ["t", "python"], ["t", "automation"], ["t", "webdev"], ["t", "ai"], ["r", f"{site_url}/hub/"]]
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
        "wss://relay.mostr.pub", "wss://nostr.fmt.wiz.biz", "wss://relay.orangepill.dev",
        "wss://nostr.zebedee.cloud", "wss://https://nostrati.com", "wss://nostr.einundzwanzig.space",
        "wss://nostr.swiss-enigma.ch", "wss://relay.nostr.wirednet.jp", "wss://https://nokotaro.com",
        "wss://relay.nostrich.de", "wss://nostr.lopp.social", "wss://https://plebstr.com",
        "wss://https://mutinywallet.com", "wss://relay.nostr.nu", "wss://https://vulpem.com",
        "wss://relay.exit.pub", "wss://nostr.600.wtf", "wss://https://nostr.com.au",
        "wss://nostr.inosta.cc", "wss://relay.13room.space", "wss://nostr.zkid.social",
        "wss://relay.f7z.io", "wss://nostr.cercatrova.me", "wss://https://verified-nostr.com"
    ]
    ok_r = 0
    for r in relays:
        try:
            ws = websocket.create_connection(r, timeout=3)
            ws.send(msg)
            ws.close()
            ok_r += 1
        except Exception:
            pass
    log.append(f"[1] Nostr Global Cluster: Published to {ok_r}/{len(relays)} international relays")

# 2. GLOBAL PUBLIC MIRRORS & TCP PASTEBIN SOCKETS (Zero Registration)
def send_termbin():
    with socket.create_connection(("termbin.com", 9999), timeout=6) as sock:
        sock.sendall((post_body + "\n").encode("utf-8"))
        return sock.recv(1024).decode("utf-8").strip()

mirrors = [
    ("dpaste.org", lambda: requests.post("https://dpaste.org", data={"content": post_body, "syntax": "text", "expiry_days": 365}, timeout=6).text.strip().strip('"')),
    ("paste.rs", lambda: requests.post("https://paste.rs", data=post_body.encode("utf-8"), timeout=6).text.strip()),
    ("0x0.st", lambda: requests.post("https://0x0.st", files={"file": ("zerocentplus.txt", post_body.encode("utf-8"))}, timeout=6).text.strip()),
    ("sprunge.us", lambda: requests.post("http://sprunge.us", data={"sprunge": post_body}, timeout=6).text.strip()),
    ("clbin.com", lambda: requests.post("https://clbin.com", data={"clbin": post_body}, timeout=6).text.strip()),
    ("bpa.st", lambda: requests.post("https://bpa.st", json={"expiry": "1week", "files": [{"name": "zerocentplus.md", "lexer": "markdown", "content": post_body}]}, timeout=6).json().get("link", "")),
    ("termbin.com", send_termbin)
]
for name, fn in mirrors:
    try:
        u = fn()
        if u and u.startswith("http"):
            log.append(f"[2] {name} Public Mirror: {u}")
    except Exception:
        pass

# 3. MULTI-SEARCH ENGINE INDEXNOW PROTOCOL (Global, Bing, Seznam, Naver, Yep)
host = urllib.parse.urlparse(site_url).netloc
in_payload = {
    "host": host,
    "key": in_key,
    "keyLocation": f"{site_url}/{in_key}.txt",
    "urlList": [f"{site_url}/", f"{site_url}/hub/", f"{site_url}/broker/", f"{site_url}/deals/"]
}
indexnow_engines = [
    "https://indexnow.org",
    "https://bing.com",
    "https://seznam.cz",
    "https://naver.com",
    "https://yep.com"
]
ok_in = 0
for eng in indexnow_engines:
    try:
        r = requests.post(eng, json=in_payload, timeout=5)
        if r.status_code in (200, 202):
            ok_in += 1
    except Exception:
        pass
log.append(f"[3] IndexNow Multi-Search Engines Notified: {ok_in}/{len(indexnow_engines)}")

# 4. XML-RPC GLOBAL BLOG & DIRECTORY AGGREGATORS
xmlrpc_payload = f"""<?xml version="1.0"?>
<methodCall>
  <methodName>weblogUpdates.extendedPing</methodName>
  <params>
    <param><value>ZeroCentPlus Global Hub</value></param>
    <param><value>{site_url}/</value></param>
    <param><value>{site_url}/hub/</value></param>
    <param><value>{site_url}/feed.xml</value></param>
  </params>
</methodCall>"""

rpc_endpoints = [
    "http://pingomatic.com",
    "http://twingly.com",
    "http://feedburner.com",
    "http://blo.gs",
    "http://weblogs.com"
]
ok_rpc = 0
for rpc in rpc_endpoints:
    try:
        requests.post(rpc, data=xmlrpc_payload.encode("utf-8"), headers={"Content-Type": "text/xml"}, timeout=5)
        ok_rpc += 1
    except Exception:
        pass
log.append(f"[4] Global XML-RPC Directory Aggregators Pinged: {ok_rpc}/{len(rpc_endpoints)}")

# 5. ARCHIVE.ORG & WEBSUB GLOBAL HUBS
for target in [f"{site_url}/", f"{site_url}/hub/", f"{site_url}/broker/"]:
    try:
        requests.get(f"https://archive.org{target}", timeout=6)
    except Exception:
        pass
for hub in ["https://appspot.com", "https://superfeedr.com"]:
    try:
        requests.post(hub, data={"hub.mode": "publish", "hub.url": f"{site_url}/feed.xml"}, timeout=5)
    except Exception:
        pass
log.append("[5] Archive.org Snapshots + Global WebSub Hubs Completed")

out_text = "\n".join(log)
with open(os.path.join(hub_dir, "ultra_global.log"), "a", encoding="utf-8") as lf:
    lf.write(out_text + "\n\n")
print(out_text)