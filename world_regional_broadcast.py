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

chat_file = os.path.join(hub_dir, "chat_link.txt")
chat_url = open(chat_file, "r", encoding="utf-8").read().strip() if os.path.exists(chat_file) else ""
chat_line = f"\nLive AI Build & Architecture Discussion: {chat_url}" if chat_url.startswith("http") else ""

binance_id = "1035190793"
wallet_bep20 = "0xba5d49a739acfba0c2375aa3214f869e1fa65cd4"

post_body = f"""ZeroCentPlus Global & Regional Digital Hub — Automated Python & Web Tools ({now_iso[:10]})

Ready-to-deploy Python & PowerShell automation scripts, global IndexNow SEO syndication, and instant digital growth packages.

- Marketplace & Scripts: {site_url}/hub/
- Automated Services: {site_url}/broker/
- Partner Deals: {site_url}/deals/{chat_line}

Instant Zero-Fee Checkout:
- Binance Pay ID: {binance_id}
- USDT / BTCB (BEP20): {wallet_bep20}

#bitcoin #crypto #automation #python #webdev #indiehacker #nostr #opensource #europe #asia #usa"""

tpl_path = os.path.join(hub_dir, "booklet_template.txt")
chat_block = f"5. Live AI Build Chat: {chat_url}\n" if chat_url.startswith("http") else ""
if os.path.exists(tpl_path):
    post_body = open(tpl_path, "r", encoding="utf-8").read().replace("{SITE_URL}", site_url).replace("{CHAT_BLOCK}", chat_block)
log = [f"=== WORLD + COUNTRY-LEVEL REGIONAL BOOKLET BROADCAST [{now_iso}] ==="]

# 1. GLOBAL + COUNTRY-SPECIFIC NOSTR RELAYS (US, DE, CH, JP, AU, BR, EU, ASIA)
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
        # North America (US / CA)
        "wss://relay.damus.io", "wss://relay.primal.net", "wss://nos.lol",
        "wss://relay.snort.social", "wss://nostr.bitcoiner.social", "wss://nostr-pub.wellorder.net",
        # Germany & DACH (DE / CH / AT)
        "wss://relay.nostrich.de", "wss://nostr.einundzwanzig.space", "wss://nostr.swiss-enigma.ch",
        "wss://nostr.lopp.social", "wss://nostr.cercatrova.me",
        # China & Sinophone Hubs (CN / HK / TW / SG)
        "wss://nostr.rikka.link", "wss://https://nostr.com.tw", "wss://nostr.hk", "wss://nostr.sg", "wss://nostr-relay.app",
        # Japan & East Asia (JP / KR / SG)
        "wss://relay.nostr.wirednet.jp", "wss://https://nokotaro.com", "wss://yabu.me",
        "wss://relay-jp.nostr.wirednet.jp", "wss://https://holybea.com",
        # Australia & Oceania (AU / NZ)
        "wss://https://nostr.com.au", "wss://nostr.inosta.cc",
        # Brazil & Latin America (BR / LATAM)
        "wss://https://nostr.com.br", "wss://nostr.br.tc",
        # Global High-Traffic Hubs
        "wss://relay.nostr.band", "wss://nostr.wine", "wss://offchain.pub",
        "wss://purplepag.es", "wss://nostr.oxtr.dev", "wss://eden.nostr.land",
        "wss://atlas.nostr.land", "wss://nostr.mom", "wss://relay.mostr.pub"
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
    log.append(f"[1] Global & Country Nodes (US/DE/CH/JP/AU/BR): Broadcasted to {ok_r}/{len(relays)} relays")

# 2. COUNTRY & REGIONAL DEVELOPER PASTE PLATFORMS (FR, DE, US, GLOBAL)
def send_termbin():
    with socket.create_connection(("termbin.com", 9999), timeout=6) as sock:
        sock.sendall((post_body + "\n").encode("utf-8"))
        return sock.recv(1024).decode("utf-8").strip()

mirrors = [
    ("Global dpaste.org", lambda: requests.post("https://dpaste.org", data={"content": post_body, "syntax": "text", "expiry_days": 365}, timeout=6).text.strip().strip('"')),
    ("Global paste.rs", lambda: requests.post("https://paste.rs", data=post_body.encode("utf-8"), timeout=6).text.strip()),
    ("EU/FR Chapril.org", lambda: requests.post("https://chapril.org", data={"content": post_body, "lexer": "_text", "expiry": "1month"}, timeout=6).url),
    ("EU/DE Debian Paste", lambda: requests.post("https://debian.net", data={"code": post_body, "lang": "Plain Text", "expire": "604800", "submit": "Submit"}, timeout=6).url),
    ("US Fedora Paste", lambda: requests.post("https://fedoraproject.org", data={"content": post_body, "lexer": "text", "expiry": "1week"}, timeout=6).url),
    ("Global 0x0.st", lambda: requests.post("https://0x0.st", files={"file": ("zerocentplus.txt", post_body.encode("utf-8"))}, timeout=6).text.strip()),
    ("Global sprunge.us", lambda: requests.post("http://sprunge.us", data={"sprunge": post_body}, timeout=6).text.strip()),
    ("Global bpa.st", lambda: requests.post("https://bpa.st", json={"expiry": "1week", "files": [{"name": "zerocentplus.md", "lexer": "markdown", "content": post_body}]}, timeout=6).json().get("link", "")),
    ("Global termbin.com", send_termbin)
]
for name, fn in mirrors:
    try:
        u = fn()
        if u and u.startswith("http"):
            log.append(f"[2] {name} Regional Mirror: {u}")
    except Exception:
        pass

# 3. NATIONAL SEARCH ENGINES VIA INDEXNOW (US Bing, Czech Seznam, Korean Naver, Global Yep)
host = urllib.parse.urlparse(site_url).netloc
in_payload = {
    "host": host,
    "key": in_key,
    "keyLocation": f"{site_url}/{in_key}.txt",
    "urlList": [f"{site_url}/", f"{site_url}/hub/", f"{site_url}/broker/", f"{site_url}/deals/"]
}
national_search_engines = [
    ("Global IndexNow", "https://indexnow.org"),
    ("US/Global Bing", "https://bing.com"),
    ("Czech Republic Seznam.cz", "https://seznam.cz"),
    ("South Korea Naver.com", "https://naver.com"),
    ("Global Yep.com", "https://yep.com")
]
for sname, eng in national_search_engines:
    try:
        r = requests.post(eng, json=in_payload, timeout=5)
        log.append(f"[3] {sname} Index Status: {r.status_code}")
    except Exception:
        pass

# 4. EUROPEAN & GLOBAL DIRECTORY AGGREGATORS (Twingly Sweden/EU, Ping-O-Matic US, Blo.gs)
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

for rpc in ["http://pingomatic.com", "http://twingly.com", "http://blo.gs", "http://weblogs.com"]:
    try:
        requests.post(rpc, data=xmlrpc_payload.encode("utf-8"), headers={"Content-Type": "text/xml"}, timeout=5)
    except Exception:
        pass
log.append("[4] EU (Twingly) & US/Global Directory Aggregators Pinged")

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
log.append("[5] Archive.org Global Snapshots + WebSub Hubs Completed")

# 6. CHINA NATIONAL SEARCH ENGINE (BAIDU) & SINOPHONE MIRRORS
try:
    baidu_rpc = f'''<?xml version="1.0" encoding="UTF-8"?>
<methodCall>
  <methodName>weblogUpdates.extendedPing</methodName>
  <params>
    <param><value>ZeroCentPlus Global Hub</value></param>
    <param><value>{site_url}/</value></param>
    <param><value>{site_url}/hub/</value></param>
    <param><value>{site_url}/feed.xml</value></param>
  </params>
</methodCall>'''
    rb = requests.post("http://baidu.com", data=baidu_rpc.encode("utf-8"), headers={"Content-Type": "text/xml"}, timeout=6)
    log.append(f"[6] China National Search (Baidu Ping): Status {rb.status_code}")
except Exception as e:
    log.append(f"[6] Baidu Ping Skip: {type(e).__name__}")

try:
    cn_paste = requests.post("https://ubuntu.org.cn", data={"poster": "ZeroCentPlus", "syntax": "text", "content": post_body}, timeout=7)
    if cn_paste.status_code in (200, 302):
        log.append(f"[6] China Developer Paste Mirror: {cn_paste.url}")
except Exception:
    pass
out_text = "\n".join(log)
with open(os.path.join(hub_dir, "world_regional.log"), "a", encoding="utf-8") as lf:
    lf.write(out_text + "\n\n")
print(out_text)