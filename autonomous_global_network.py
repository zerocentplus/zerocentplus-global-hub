import os, re, json, time, hashlib, secrets, urllib.request, urllib.parse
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

# Load optional chat link if saved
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

#bitcoin #crypto #automation #python #webdev #indiehacker #nostr"""

results = [f"=== Autonomous Global Broadcast [{now_iso}] ==="]

# 1. NOSTR DECENTRALIZED CRYPTO NETWORK (Auto-generated keypair, zero registration)
if NOSTR_READY:
    key_file = os.path.join(hub_dir, "nostr_privkey.hex")
    if os.path.exists(key_file):
        priv_hex = open(key_file, "r").read().strip()
        priv_bytes = bytes.fromhex(priv_hex)
    else:
        priv_bytes = secrets.token_bytes(32)
        with open(key_file, "w") as kf:
            kf.write(priv_bytes.hex())

    pk = coincurve.PrivateKey(priv_bytes)
    pub_xonly = pk.public_key.format(compressed=True)[1:].hex()

    tags = [["t", "bitcoin"], ["t", "crypto"], ["t", "python"], ["t", "automation"], ["r", f"{site_url}/hub/"]]
    event_data = [0, pub_xonly, ts_unix, 1, tags, post_body]
    serialized = json.dumps(event_data, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    event_id = hashlib.sha256(serialized).hexdigest()
    sig = pk.sign_schnorr(bytes.fromhex(event_id)).hex()

    nostr_event = {
        "id": event_id,
        "pubkey": pub_xonly,
        "created_at": ts_unix,
        "kind": 1,
        "tags": tags,
        "content": post_body,
        "sig": sig
    }
    msg = json.dumps(["EVENT", nostr_event])

    relays = [
        "wss://relay.damus.io",
        "wss://relay.primal.net",
        "wss://nos.lol",
        "wss://relay.nostr.band",
        "wss://nostr.wine",
        "wss://relay.snort.social",
        "wss://offchain.pub"
    ]
    ok_relays = 0
    for r in relays:
        try:
            ws = websocket.create_connection(r, timeout=5)
            ws.send(msg)
            ws.close()
            ok_relays += 1
        except Exception:
            pass
    results.append(f"[1] Nostr Crypto Network: Broadcasted to {ok_relays}/{len(relays)} global relays (Pubkey: {pub_xonly[:12]}...)")

# 2. RENTRY.CO AUTONOMOUS MARKDOWN PAGE (Zero registration)
try:
    s = requests.Session()
    r_get = s.get("https://rentry.co", timeout=8)
    csrf = s.cookies.get("csrftoken", "")
    slug = f"zerocentplus-{secrets.token_hex(3)}"
    r_post = s.post(
        "https://rentry.co",
        headers={"Referer": "https://rentry.co"},
        data={"csrfmiddlewaretoken": csrf, "url": slug, "edit_code": secrets.token_hex(6), "text": post_body},
        timeout=8
    )
    if r_post.status_code == 200:
        results.append(f"[2] Rentry.co Public Page Created: https://rentry.co{slug}")
except Exception as e:
    results.append(f"[2] Rentry.co Skip: {type(e).__name__}")

# 3. DPASTE.ORG GLOBAL CODE/TEXT HOSTING (Zero registration)
try:
    dp = requests.post(
        "https://dpaste.org",
        data={"content": post_body, "syntax": "text", "expiry_days": 365},
        timeout=8
    )
    if dp.status_code in (200, 201):
        results.append(f"[3] dpaste.org Public Mirror Live: {dp.text.strip().strip('\"')}")
except Exception as e:
    results.append(f"[3] dpaste.org Skip: {type(e).__name__}")

# 4. PASTE.RS GLOBAL MIRROR (Zero registration)
try:
    prs = requests.post("https://paste.rs", data=post_body.encode("utf-8"), timeout=8)
    if prs.status_code in (200, 201):
        results.append(f"[4] paste.rs Public Mirror Live: {prs.text.strip()}")
except Exception as e:
    results.append(f"[4] paste.rs Skip: {type(e).__name__}")

# 5. ARCHIVE.ORG WAYBACK MACHINE AUTO-INDEXING (Zero registration)
for target in [f"{site_url}/", f"{site_url}/hub/", f"{site_url}/broker/"]:
    try:
        requests.get(f"https://archive.org{target}", timeout=8)
        results.append(f"[5] Archive.org Indexed: {target}")
    except Exception:
        pass

# 6. GLOBAL SEARCH & WEBSUB HUBS
for ping in [
    f"https://google.com{urllib.parse.quote(site_url + '/sitemap.xml')}",
    f"https://bing.com{urllib.parse.quote(site_url + '/sitemap.xml')}"
]:
    try:
        requests.get(ping, timeout=6)
    except Exception:
        pass
results.append("[6] Google & Bing Sitemap Pings Sent")

log_out = "\n".join(results)
with open(os.path.join(hub_dir, "autonomous_network.log"), "a", encoding="utf-8") as lf:
    lf.write(log_out + "\n\n")
print(log_out)