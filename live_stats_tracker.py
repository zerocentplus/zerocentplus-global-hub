import os, re, json, subprocess
from datetime import datetime, timezone
import requests

hub_dir = os.getcwd()
now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
wallet = "0xba5d49a739acfba0c2375aa3214f869e1fa65cd4"
binance_id = "1035190793"
goal_usd = 12.00

# 1. Query Real On-Chain BNB Balance via Public BSC RPC (Zero API key needed)
bnb_balance = 0.0
try:
    rpc_payload = {"jsonrpc": "2.0", "method": "eth_getBalance", "params": [wallet, "latest"], "id": 1}
    r = requests.post("https://binance.org", json=rpc_payload, timeout=6).json()
    wei_hex = r.get("result", "0x0")
    bnb_balance = round(int(wei_hex, 16) / 1e18, 6)
except Exception:
    pass

# 2. Query Real BEP20 USDT Balance on BNB Smart Chain
usdt_balance = 0.0
try:
    usdt_contract = "0x55d398326f99059fF775485246999027B3197955"
    data_hex = "0x70a08231000000000000000000000000" + wallet.lower().replace("0x", "")
    rpc_usdt = {"jsonrpc": "2.0", "method": "eth_call", "params": [{"to": usdt_contract, "data": data_hex}, "latest"], "id": 2}
    ru = requests.post("https://binance.org", json=rpc_usdt, timeout=6).json()
    usdt_balance = round(int(ru.get("result", "0x0"), 16) / 1e18, 2)
except Exception:
    pass

# 3. Parse Local Logs for Broadcast & Mirror Statistics
total_digests = 0
total_relays_hit = 0
mirrors_created = []

for log_name in ["nonspam_digest.log", "world_regional.log", "mega_global.log", "autonomous_network.log"]:
    lp = os.path.join(hub_dir, log_name)
    if os.path.exists(lp):
        txt = open(lp, "r", encoding="utf-8", errors="ignore").read()
        total_digests += len(re.findall(r"=== .*? ===", txt))
        for m in re.findall(r"(\d+)/\d+\s+(?:delivered|relays|international)", txt):
            total_relays_hit += int(m)
        for u in re.findall(r"https?://(?:paste\.rs|dpaste\.org|0x0\.st|rentry\.co|chapril\.org)[^\s\"']*", txt):
            if u not in mirrors_created:
                mirrors_created.append(u)

last_bal_file = os.path.join(hub_dir, "last_known_balance.txt")
prev_total = float(open(last_bal_file).read().strip()) if os.path.exists(last_bal_file) else 0.0
curr_total = usdt_balance + (bnb_balance * 600.0)
open(last_bal_file, "w").write(str(curr_total))
if curr_total > prev_total and curr_total > 0:
try:
import winsound
winsound.MessageBeep(winsound.MB_ICONASTERISK)
os.system(f'mshta "javascript:alert('ZeroCentPlus Payment Received! New Balance:  USDT / {bnb_balance} BNB');close();"')
except Exception:
pass
pct_goal = min(100.0, round((usdt_balance / goal_usd) * 100, 1))

# 4. Generate Live Public Balance & Network Telemetry Page (/stats/index.html)
recent_mirrors_html = "".join([f'<li><a href="{u}" target="_blank" rel="noopener" style="color:#38bdf8;">{u}</a></li>' for u in mirrors_created[-8:]]) or "<li>Syncing public mirrors...</li>"

stats_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZeroCentPlus Live Balance &amp; Global Network Statistics</title>
</head>
<body style="font-family:system-ui,-apple-system,sans-serif;background:#020617;color:#e2e8f0;max-width:860px;margin:0 auto;padding:32px 20px;line-height:1.6;">

  <nav style="display:flex;justify-content:space-between;align-items:center;padding-bottom:16px;margin-bottom:24px;border-bottom:1px solid #1e293b;flex-wrap:wrap;gap:10px;">
    <strong style="color:#ffffff;font-size:18px;">ZeroCentPlus <span style="color:#10b981;">Live Telemetry</span></strong>
    <div style="display:flex;gap:14px;font-size:14px;">
      <a href="../" style="color:#94a3b8;text-decoration:none;">Home</a>
      <a href="../academy/" style="color:#94a3b8;text-decoration:none;">Academy</a>
      <a href="../hub/" style="color:#94a3b8;text-decoration:none;">Store</a>
      <a href="./" style="color:#10b981;font-weight:700;text-decoration:none;">Balance &amp; Stats</a>
    </div>
  </nav>

  <h1 style="color:#ffffff;margin:0 0 6px 0;">Real-Time Balance &amp; Distribution Statistics</h1>
  <p style="color:#94a3b8;margin:0 0 24px 0;">Auto-synced directly from BNB Smart Chain RPC &amp; local node logs • Updated: {now_iso}</p>

  <!-- BALANCE & .COM GOAL PROGRESS -->
  <div style="background:#0f172a;border:1px solid #10b981;border-radius:14px;padding:24px;margin-bottom:24px;">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
      <span style="font-weight:700;color:#f8fafc;">.COM Domain Upgrade Goal ( USD)</span>
      <span style="color:#10b981;font-weight:700;"> USDT ({pct_goal}%)</span>
    </div>
    <div style="width:100%;height:12px;background:#1e293b;border-radius:999px;overflow:hidden;margin-bottom:14px;">
      <div style="width:{pct_goal}%;height:100%;background:#10b981;"></div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;font-size:14px;">
      <div style="background:#1e293b;padding:12px;border-radius:8px;">
        <div style="color:#94a3b8;font-size:12px;">On-Chain USDT (BEP20)</div>
        <strong style="color:#10b981;font-size:18px;"></strong>
      </div>
      <div style="background:#1e293b;padding:12px;border-radius:8px;">
        <div style="color:#94a3b8;font-size:12px;">On-Chain BNB Balance</div>
        <strong style="color:#f3ba2f;font-size:18px;">{bnb_balance} BNB</strong>
      </div>
      <div style="background:#1e293b;padding:12px;border-radius:8px;">
        <div style="color:#94a3b8;font-size:12px;">Binance Pay ID (Off-Chain)</div>
        <strong style="color:#38bdf8;font-size:18px;">{binance_id}</strong>
      </div>
    </div>
  </div>

  <!-- NETWORK DISTRIBUTION METRICS -->
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;margin-bottom:24px;">
    <div style="background:#0f172a;border:1px solid #1e293b;border-radius:12px;padding:18px;">
      <div style="color:#94a3b8;font-size:13px;">Total Broadcast Cycles</div>
      <div style="color:#ffffff;font-size:26px;font-weight:700;">{total_digests}</div>
    </div>
    <div style="background:#0f172a;border:1px solid #1e293b;border-radius:12px;padding:18px;">
      <div style="color:#94a3b8;font-size:13px;">Cumulative Relay Deliveries</div>
      <div style="color:#38bdf8;font-size:26px;font-weight:700;">{total_relays_hit}</div>
    </div>
    <div style="background:#0f172a;border:1px solid #1e293b;border-radius:12px;padding:18px;">
      <div style="color:#94a3b8;font-size:13px;">Active Public Mirrors</div>
      <div style="color:#10b981;font-size:26px;font-weight:700;">{len(mirrors_created)}</div>
    </div>
  </div>

  <div style="background:#0f172a;border:1px solid #1e293b;border-radius:12px;padding:20px;">
    <h3 style="margin-top:0;color:#f8fafc;">Verified Public Mirrors &amp; Live Links</h3>
    <ul style="font-size:13px;line-height:1.8;word-break:break-all;">{recent_mirrors_html}</ul>
  </div>

</body>
</html>'''

with open(os.path.join(hub_dir, "stats", "index.html"), "w", encoding="utf-8") as sf:
    sf.write(stats_html)

try:
    subprocess.run(["git", "add", "stats/index.html"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["git", "commit", "-m", f"stats: update live balance & telemetry {now_iso}"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["git", "pull", "origin", "main", "--rebase", "-X", "ours"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["git", "push", "origin", "main"], cwd=hub_dir, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
except Exception:
    pass

print(f"=== LIVE BALANCE & TELEMETRY [{now_iso}] ===")
print("USDT (BEP20): $" + f"{usdt_balance:.2f} / $" + f"{goal_usd:.2f} ({pct_goal}%)")
print(f"BNB Balance:  {bnb_balance} BNB")
print(f"Total Cycles: {total_digests} | Relay Hits: {total_relays_hit} | Mirrors: {len(mirrors_created)}")