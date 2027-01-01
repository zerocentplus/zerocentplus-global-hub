import os, random
from datetime import datetime, timezone

hub_dir = os.getcwd()
now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

offers = [
    {
        "badge": "HIGHEST REWARD • UP TO $600+ BONUS",
        "title": "Claim Verified Crypto Exchange Welcome Bonuses (Binance, Bybit & OKX)",
        "desc": "Unlock lower trading fees, zero-fee P2P, and new-user reward vouchers across the top 3 global exchanges.",
        "cta": "Claim Exchange Bonuses Now →",
        "url": "crypto-bonus/",
        "accent": "#f3ba2f"
    },
    {
        "badge": "PRO TRADING INDICATOR • PINE SCRIPT V5",
        "title": "Spot Hidden Liquidity Sweeps With Volatility & Liquidation Zone Shield",
        "desc": "Full TradingView Pine Script v5 source code to detect stop-hunts and extreme volatility spikes before entry.",
        "cta": "Get Liquidation Shield ($25) →",
        "url": "https://payhip.com",
        "accent": "#10b981"
    },
    {
        "badge": "ALGO RISK PROTECTION • PYTHON BOT",
        "title": "Protect Your Exchange Balance Automatically With Python Risk Guard Bot",
        "desc": "Automated drawdown & liquidation circuit-breaker for Binance and Bybit APIs with zero cloud custody.",
        "cta": "Download Risk Guard Bot ($35) →",
        "url": "https://payhip.com",
        "accent": "#38bdf8"
    },
    {
        "badge": "WEB3 SECURITY • INSTANT PRE-AUDIT",
        "title": "Audit Solidity & Solana Contracts Before Investing ($6.99 Suite)",
        "desc": "Detect hidden mints, rug-pull traps, and honeypot functions in seconds with our AI & Python security kits.",
        "cta": "Get Security Audit Suite ($6.99) →",
        "url": "https://payhip.com",
        "accent": "#a78bfa"
    }
]

chosen = random.choice(offers)

spotlight_html = f'''<!-- SMART_SPOTLIGHT_START -->
<div style="background:linear-gradient(135deg,#0f172a 0%,#1e1b4b 100%);border:2px solid {chosen['accent']};border-radius:14px;padding:22px;margin:20px auto;max-width:860px;text-align:center;font-family:system-ui,sans-serif;">
  <span style="background:{chosen['accent']};color:#020617;font-weight:800;padding:4px 12px;border-radius:999px;font-size:11px;letter-spacing:0.6px;">{chosen['badge']}</span>
  <h2 style="color:#ffffff;margin:12px 0 8px 0;font-size:22px;">{chosen['title']}</h2>
  <p style="color:#cbd5e1;font-size:14px;max-width:680px;margin:0 auto 16px auto;">{chosen['desc']}</p>
  <a href="{chosen['url']}" style="display:inline-block;background:{chosen['accent']};color:#020617;font-weight:800;padding:11px 22px;border-radius:8px;text-decoration:none;font-size:15px;">{chosen['cta']}</a>
  <div style="font-size:11px;color:#64748b;margin-top:10px;">Smart Offer Rotation Active • Synced: {now_iso}</div>
</div>
<!-- SMART_SPOTLIGHT_END -->'''

main_idx = os.path.join(hub_dir, "index.html")
if os.path.exists(main_idx):
    html = open(main_idx, "r", encoding="utf-8", errors="ignore").read()
    import re
    if "<!-- SMART_SPOTLIGHT_START -->" in html:
        html = re.sub(r"<!-- SMART_SPOTLIGHT_START -->.*?<!-- SMART_SPOTLIGHT_END -->", spotlight_html, html, flags=re.S)
    elif "ZEROCENTPLUS COMPLETE ECOSYSTEM" in html:
        html = html.replace("<!-- ZEROCENTPLUS COMPLETE ECOSYSTEM -->", spotlight_html)
        if "SMART_SPOTLIGHT_START" not in html:
            html = html.replace('<div style="background:#0f172a;border:1px solid #38bdf8;', spotlight_html + '\n<div style="background:#0f172a;border:1px solid #38bdf8;', 1)
    else:
        html = spotlight_html + "\n" + html
    open(main_idx, "w", encoding="utf-8").write(html)

print(f"[{now_iso}] Smart Conversion Spotlight Rotated -> {chosen['title']}")