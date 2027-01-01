import os, re, json, secrets
from datetime import datetime, timezone

hub_dir = os.getcwd()
blog_dir = os.path.join(hub_dir, "blog")
os.makedirs(blog_dir, exist_ok=True)

now_utc = datetime.now(timezone.utc)
date_str = now_utc.strftime("%Y-%m-%d")
now_iso = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
slug = f"research-{date_str}-{secrets.token_hex(2)}"

topics = [
    ("Decentralized Relay Propagation Across 90+ Regions", "Our automated telemetry node tested cryptographic event delivery across North America, Europe, Asia, Oceania, and Africa, confirming sub-second propagation on open Nostr relays without centralized gatekeepers."),
    ("Instant Search Engine Discovery via IndexNow Protocol", "Traditional web crawlers can take weeks to discover static pages. By integrating automated IndexNow payloads with XML sitemaps, new technical guides reach Bing, Seznam, and Naver immediately."),
    ("Zero-Cost Serverless Automation with Python & Git", "Combining scheduled local Python workers with automated GitHub Pages deployment creates a resilient, zero-monthly-cost publishing architecture for independent developers.")
]
title, body = topics[now_utc.day % len(topics)]

post_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} ({date_str}) — ZeroCentPlus Research Blog</title>
</head>
<body style="font-family:system-ui,-apple-system,sans-serif;background:#020617;color:#e2e8f0;max-width:780px;margin:40px auto;padding:0 20px;line-height:1.7;">
  <a href="./" style="color:#38bdf8;text-decoration:none;font-size:14px;">← Back to Research Blog Index</a>
  <article style="background:#0f172a;border:1px solid #1e293b;border-radius:14px;padding:28px;margin-top:16px;">
    <div style="color:#10b981;font-size:12px;font-weight:700;">AUTOMATED RESEARCH NOTE • {now_iso}</div>
    <h1 style="color:#ffffff;margin:10px 0 14px 0;">{title}</h1>
    <p style="color:#cbd5e1;">{body}</p>
    <hr style="border-color:#1e293b;margin:22px 0;">
    <p style="font-size:14px;color:#94a3b8;">Explore our free courses at <a href="../academy/" style="color:#38bdf8;">Open Academy</a> or try our <a href="../tools/" style="color:#38bdf8;">Free Crypto &amp; SEO Tools</a>.</p>
  </article>
<div style="margin:24px 0;padding:16px;background:#0f172a;border:1px solid #334155;border-radius:10px;text-align:center;font-size:13px;color:#cbd5e1;">
  <strong>Featured Global Partner Networks:</strong><br><br>
  <a href="https://uplcm.com/4/12617030" target="_blank" rel="nofollow sponsored noopener" style="display:inline-block;margin:4px 8px;padding:8px 14px;background:#10b981;color:#022c22;font-weight:700;border-radius:6px;text-decoration:none;">Explore Partner Offer →</a>
  <a href="https://aads.com/advertise/?partner=2467943" target="_blank" rel="nofollow sponsored noopener" style="display:inline-block;margin:4px 8px;padding:8px 14px;background:#38bdf8;color:#082f49;font-weight:700;border-radius:6px;text-decoration:none;">Advertise With Crypto (AADS) →</a>
</div>
<script>
(function(chabgbx){
var d = document,
    s = d.createElement(\'script\'),
    l = d.currentScript || d.scripts[d.scripts.length - 1];
s.settings = chabgbx || {};
s.src = "\/\/unfoldedtrade.com\/bcXWVzs.doG\/lo0hY\/Wucu\/ee\/mp9hueZPUSlZkIPtT\/c\/4RMTDeM\/2SN\/DPEctkNrzJgGwSMhzpYJ0wN\/QB";
s.async = true;
s.referrerPolicy = \'no-referrer-when-downgrade\';
l.parentNode.insertBefore(s, l);
})({})
</script>
</body>
</html>'''

with open(os.path.join(blog_dir, f"{slug}.html"), "w", encoding="utf-8") as pf:
    pf.write(post_html)

# Rebuild Blog Index (/blog/index.html)
posts = sorted([f for f in os.listdir(blog_dir) if f.startswith("research-") and f.endswith(".html")], reverse=True)
list_items = "".join([f'<li style="margin-bottom:10px;"><a href="{p}" style="color:#38bdf8;font-weight:600;text-decoration:none;">{p.replace(".html","").replace("-"," ").title()}</a></li>' for p in posts[:30]])

index_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZeroCentPlus Daily Research &amp; Automation Blog</title>
</head>
<body style="font-family:system-ui,-apple-system,sans-serif;background:#020617;color:#e2e8f0;max-width:820px;margin:40px auto;padding:0 20px;line-height:1.6;">
  <nav style="display:flex;justify-content:space-between;padding-bottom:16px;margin-bottom:24px;border-bottom:1px solid #1e293b;">
    <strong style="color:#fff;">ZeroCentPlus <span style="color:#10b981;">Research Blog</span></strong>
    <div style="display:flex;gap:14px;font-size:14px;">
      <a href="../" style="color:#94a3b8;text-decoration:none;">Home</a>
      <a href="../academy/" style="color:#94a3b8;text-decoration:none;">Academy</a>
      <a href="../tools/" style="color:#94a3b8;text-decoration:none;">Tools</a>
      <a href="../earn/" style="color:#94a3b8;text-decoration:none;">Partner Hub</a>
    </div>
  </nav>
  <h1 style="color:#ffffff;">Daily Automated Research &amp; Open Web Notes</h1>
  <p style="color:#94a3b8;">Auto-published every 8 hours • Total Articles: {len(posts)}</p>
  <ul style="background:#0f172a;border:1px solid #1e293b;border-radius:12px;padding:24px 32px;">{list_items}</ul>
<div style="margin:24px 0;padding:16px;background:#0f172a;border:1px solid #334155;border-radius:10px;text-align:center;font-size:13px;color:#cbd5e1;">
  <strong>Featured Global Partner Networks:</strong><br><br>
  <a href="https://uplcm.com/4/12617030" target="_blank" rel="nofollow sponsored noopener" style="display:inline-block;margin:4px 8px;padding:8px 14px;background:#10b981;color:#022c22;font-weight:700;border-radius:6px;text-decoration:none;">Explore Partner Offer →</a>
  <a href="https://aads.com/advertise/?partner=2467943" target="_blank" rel="nofollow sponsored noopener" style="display:inline-block;margin:4px 8px;padding:8px 14px;background:#38bdf8;color:#082f49;font-weight:700;border-radius:6px;text-decoration:none;">Advertise With Crypto (AADS) →</a>
</div>
<script>
(function(chabgbx){
var d = document,
    s = d.createElement(\'script\'),
    l = d.currentScript || d.scripts[d.scripts.length - 1];
s.settings = chabgbx || {};
s.src = "\/\/unfoldedtrade.com\/bcXWVzs.doG\/lo0hY\/Wucu\/ee\/mp9hueZPUSlZkIPtT\/c\/4RMTDeM\/2SN\/DPEctkNrzJgGwSMhzpYJ0wN\/QB";
s.async = true;
s.referrerPolicy = \'no-referrer-when-downgrade\';
l.parentNode.insertBefore(s, l);
})({})
</script>
</body>
</html>'''

with open(os.path.join(blog_dir, "index.html"), "w", encoding="utf-8") as idxf:
    idxf.write(index_html)

print(f"[{now_iso}] Auto-Blog Published: /blog/{slug}.html (Total posts: {len(posts)})")