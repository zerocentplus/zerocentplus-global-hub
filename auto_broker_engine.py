import os, re, json, subprocess
from datetime import datetime, timezone

hub_dir = os.getcwd()
with open(os.path.join(hub_dir, "broker_config.json"), "r", encoding="utf-8") as f:
    cfg = json.load(f)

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

now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
pay = cfg["payments"]

items_html = ""
for s in cfg["services"]:
    items_html += f'''
    <div style="border:1px solid #1f2937;border-radius:12px;padding:20px;margin-bottom:18px;background:#0f172a;">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <h2 style="margin:0;color:#f8fafc;font-size:19px;">{s["name"]}</h2>
        <span style="background:#059669;color:#fff;padding:4px 10px;border-radius:6px;font-weight:700;"></span>
      </div>
      <p style="color:#94a3b8;font-size:14px;margin:8px 0 14px 0;">{s["delivery"]}</p>
      <div style="background:#1e293b;padding:12px;border-radius:6px;font-size:13px;color:#f8fafc;margin-bottom:10px;">
        <div style="margin-bottom:6px;"><strong>1. Instant Binance Pay ID (0 Fee):</strong> <code style="color:#f3ba2f;font-size:14px;">{pay["binance_pay_id"]}</code></div>
        <div><strong>2. Crypto Transfer ({pay["network"]}):</strong><br><code style="color:#38bdf8;word-break:break-all;">{pay["wallet_address"]}</code></div>
      </div>
      <a href="{pay["paypal_me_link"]}/{s["sell_price_usd"]}" target="_blank" rel="noopener"
         style="display:inline-block;background:#0070ba;color:#ffffff;font-weight:700;padding:8px 14px;border-radius:6px;text-decoration:none;font-size:13px;">
         Pay via PayPal
      </a>
    </div>'''

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZeroCentPlus Global Digital Hub — Automated Services & Tools</title>
</head>
<body style="font-family:system-ui,-apple-system,sans-serif;background:#020617;color:#e2e8f0;max-width:780px;margin:40px auto;padding:0 20px;">
  <h1 style="color:#ffffff;margin-bottom:6px;">Automated Digital Services & Global Tools</h1>
  <p style="color:#94a3b8;margin-bottom:24px;">Instant Binance Pay (ID: {pay["binance_pay_id"]}) & BEP20 Crypto Checkout • Synced {now_iso}</p>
  {items_html}
</body>
</html>'''

os.makedirs(os.path.join(hub_dir, "broker"), exist_ok=True)
with open(os.path.join(hub_dir, "broker", "index.html"), "w", encoding="utf-8") as bf:
    bf.write(html)

try:
    subprocess.run(["git", "pull", "origin", "main", "--rebase", "-X", "ours"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); subprocess.run(["git", "add", "."], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["git", "commit", "-m", f"feat: bind Binance ID {pay['binance_pay_id']} & BEP20 wallet"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["git", "push", "origin", "main"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
except Exception:
    pass

print(f"[{now_iso}] Binance Pay ID ({pay['binance_pay_id']}) & Wallet Live at {site_url}/broker/")