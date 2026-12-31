import os, re, urllib.request, urllib.parse, json
from datetime import datetime

# Auto-detect site URL from existing project files
site_url = "https://zerocentplus.com"
for root, _, files in os.walk(os.getcwd()):
    for f in files:
        if f.endswith((".py", ".html", ".md", ".json", ".txt")):
            try:
                content = open(os.path.join(root, f), "r", encoding="utf-8", errors="ignore").read()
                m = re.search(r"https?://[a-zA-Z0-9.-]*zerocentplus[a-zA-Z0-9.-]*", content)
                if m:
                    site_url = m.group(0).rstrip("/")
                    break
            except Exception:
                pass

sitemap_url = f"{site_url}/sitemap.xml"
rss_url = f"{site_url}/feed"

# International Non-Spammy Ping & Discovery Endpoints (No Russian/Georgian channels)
endpoints = [
    f"https://google.com{urllib.parse.quote(sitemap_url)}",
    f"https://bing.com{urllib.parse.quote(sitemap_url)}",
    "https://appspot.com",
    "https://superfeedr.com",
    "https://pingomatic.com",
    "https://feedburner.com"
]

log_lines = [f"[{datetime.utcnow().isoformat()}Z] Global Non-Spam Broadcast for {site_url}"]

for ep in endpoints:
    try:
        if "appspot.com" in ep or "superfeedr.com" in ep:
            data = urllib.parse.urlencode({"hub.mode": "publish", "hub.url": rss_url}).encode("utf-8")
            req = urllib.request.Request(ep, data=data, method="POST")
        else:
            req = urllib.request.Request(ep, headers={"User-Agent": "ZeroCentPlus-GlobalSyndicator/1.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            log_lines.append(f"  OK ({resp.status}): {ep}")
    except Exception as e:
        log_lines.append(f"  SKIP: {ep} -> {type(e).__name__}")

with open("global_broadcast.log", "a", encoding="utf-8") as lf:
    lf.write("\n".join(log_lines) + "\n")

print("\n".join(log_lines))