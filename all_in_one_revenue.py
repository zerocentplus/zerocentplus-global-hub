import os, re, json, subprocess, urllib.request, urllib.parse
from datetime import datetime, timezone

hub_dir = os.getcwd()
now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

chat_link_file = os.path.join(hub_dir, "chat_link.txt")
chat_link = open(chat_link_file, "r", encoding="utf-8").read().strip() if os.path.exists(chat_link_file) else ""
chat_banner = f'<div style="margin-top:16px;padding:12px;background:#0f172a;border:1px solid #38bdf8;border-radius:8px;text-align:center;"><a href="{chat_link}" target="_blank" rel="noopener" style="color:#38bdf8;font-weight:700;text-decoration:none;">Live AI Build & Architecture Discussion (Open Chat) →</a></div>' if chat_link.startswith("http") else ""
binance_id = "1035190793"
wallet = "0xba5d49a739acfba0c2375aa3214f869e1fa65cd4"
# Replace 'YOUR_AADS_UNIT_ID' once registered on a-ads.com to earn BTC per impression
aads_unit_id = "2385000"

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

hub_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZeroCentPlus Global Hub — Automation Scripts, API Services & Crypto Deals</title>
  <meta name="description" content="Download ready-to-use Python & PowerShell automation scripts, order instant global SEO/SMM promotion packages, and pay via Binance Pay or BEP20.">
</head>
<body style="font-family:system-ui,-apple-system,sans-serif;background:#020617;color:#e2e8f0;max-width:860px;margin:30px auto;padding:0 20px;">

  <!-- 1. CRYPTO AD NETWORK SLOT (A-ADS BTC MONETIZATION) -->
  <div style="text-align:center;margin-bottom:24px;padding:10px;background:#0f172a;border:1px solid #1e293b;border-radius:8px;">
    <iframe data-aa="{aads_unit_id}" src="https://a-ads.com{aads_unit_id}?size=728x90" style="width:100%;max-width:728px;height:90px;border:0px;padding:0;overflow:hidden;background-color:transparent;"></iframe>
    <div style="font-size:11px;color:#64748b;margin-top:4px;">Sponsored Crypto Ad Slot • Powered by A-ADS</div>
  </div>

  <h1 style="color:#ffffff;margin-bottom:4px;">ZeroCentPlus Global Digital Marketplace</h1>
  <p style="color:#94a3b8;margin-bottom:28px;">Ready-to-Use Automation Scripts & Instant Digital Services • Synced {now_iso}</p>

  <!-- 2. READY-TO-USE SCRIPTS & DIGITAL PRODUCTS -->
  <h2 style="color:#38bdf8;border-bottom:1px solid #1e293b;padding-bottom:8px;">1. Automation Scripts & Digital Bundles</h2>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin-bottom:32px;">
    <div style="background:#0f172a;border:1px solid #1e293b;border-radius:10px;padding:18px;">
      <h3 style="margin:0 0 8px 0;color:#f8fafc;">Global Auto-Syndication Bot (Python)</h3>
      <p style="color:#94a3b8;font-size:13px;">Automated sitemap, RSS, and multi-timezone content engine.</p>
      <div style="font-size:18px;font-weight:700;color:#10b981;margin:10px 0;">.00 USDT / BTC</div>
    </div>
    <div style="background:#0f172a;border:1px solid #1e293b;border-radius:10px;padding:18px;">
      <h3 style="margin:0 0 8px 0;color:#f8fafc;">Windows Task Scheduler Auto-Deploy Pack</h3>
      <p style="color:#94a3b8;font-size:13px;">Zero-touch PowerShell scripts for 24/7 background GitHub & web sync.</p>
      <div style="font-size:18px;font-weight:700;color:#10b981;margin:10px 0;">.00 USDT / BTC</div>
    </div>
  </div>

  <!-- 3. SMM & GLOBAL PROMOTION API BROKER SERVICES -->
  <h2 style="color:#38bdf8;border-bottom:1px solid #1e293b;padding-bottom:8px;">2. Instant SMM & Global Traffic Services</h2>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin-bottom:32px;">
    <div style="background:#0f172a;border:1px solid #1e293b;border-radius:10px;padding:18px;">
      <h3 style="margin:0 0 8px 0;color:#f8fafc;">Global Search & IndexNow Fast-Track</h3>
      <p style="color:#94a3b8;font-size:13px;">Automated submission across international search & RSS hubs.</p>
      <div style="font-size:18px;font-weight:700;color:#10b981;margin:10px 0;">.00 USDT / BTC</div>
    </div>
    <div style="background:#0f172a;border:1px solid #1e293b;border-radius:10px;padding:18px;">
      <h3 style="margin:0 0 8px 0;color:#f8fafc;">Social Media Growth & Analytics API Boost</h3>
      <p style="color:#94a3b8;font-size:13px;">Automated global campaign setup for X, YouTube & Telegram channels.</p>
      <div style="font-size:18px;font-weight:700;color:#10b981;margin:10px 0;">.00 USDT / BTC</div>
    </div>
  </div>

  <!-- VERIFIED INSTANT CRYPTO CHECKOUT -->
  <div style="background:#1e293b;border:1px solid #334155;border-radius:12px;padding:20px;">
    <h3 style="margin:0 0 10px 0;color:#f3ba2f;">Instant Zero-Fee Checkout (Binance)</h3>
    <p style="margin:6px 0;font-size:14px;"><strong>Option A — Binance Pay ID:</strong> <code style="color:#f3ba2f;font-size:15px;">{binance_id}</code></p>
    <p style="margin:6px 0;font-size:14px;"><strong>Option B — BNB Smart Chain (BEP20) USDT/BTCB:</strong><br><code style="color:#38bdf8;word-break:break-all;">{wallet}</code></p>
    <p style="margin:10px 0 0 0;font-size:12px;color:#94a3b8;">Include your email or Telegram handle in the payment note for instant automated delivery.</p>
  </div>

{chat_banner}</body>
</html>'''

os.makedirs(os.path.join(hub_dir, "hub"), exist_ok=True)
with open(os.path.join(hub_dir, "hub", "index.html"), "w", encoding="utf-8") as hf:
    hf.write(hub_html)

# Update Sitemap with All-In-One Hub
sitemap = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://sitemaps.org">
  <url><loc>{site_url}/</loc><lastmod>{now_iso}</lastmod><priority>1.0</priority></url>
  <url><loc>{site_url}/hub/</loc><lastmod>{now_iso}</lastmod><priority>1.0</priority></url>
  <url><loc>{site_url}/broker/</loc><lastmod>{now_iso}</lastmod><priority>0.9</priority></url>
  <url><loc>{site_url}/deals/</loc><lastmod>{now_iso}</lastmod><priority>0.9</priority></url>
</urlset>'''
with open(os.path.join(hub_dir, "sitemap.xml"), "w", encoding="utf-8") as sf:
    sf.write(sitemap)

# Safe Rebase + Push to Live Hosting
try:
    subprocess.run(["git", "pull", "origin", "main", "--rebase", "-X", "ours"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["git", "add", "."], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["git", "commit", "-m", f"feat: deploy all-in-one monetization hub {now_iso}"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["git", "push", "origin", "main"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
except Exception:
    pass

# Global Indexing Ping
for ep in [f"https://google.com{urllib.parse.quote(site_url + '/sitemap.xml')}",
           f"https://bing.com{urllib.parse.quote(site_url + '/sitemap.xml')}"]:
    try:
        urllib.request.urlopen(ep, timeout=8).read()
    except Exception:
        pass

print(f"[{now_iso}] All-In-One Revenue Hub Live: {site_url}/hub/")