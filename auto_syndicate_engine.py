import urllib.request
import urllib.parse
import datetime
from zoneinfo import ZoneInfo, available_timezones

MAIN_URL = "https://zerocentplus.framer.website/"
HUB_URL = "https://zerocentplus-global-hub.vercel.app"
SOL_URL = "https://solana-reclaimer.vercel.app/"
NOW_UTC = datetime.datetime.now(datetime.timezone.utc)

# Scan every official city timezone worldwide (400+ cities across all continents)
fresh_midnight_cities = []
all_2027_cities = []

for tz_name in sorted(available_timezones()):
    if "/" not in tz_name or tz_name.startswith(("Etc/", "SystemV/")):
        continue
    try:
        local_dt = NOW_UTC.astimezone(ZoneInfo(tz_name))
        city = tz_name.split("/")[-1].replace("_", " ")
        if local_dt.year >= 2027:
            all_2027_cities.append(city)
            # Check if midnight arrived in this city within the last 60 minutes
            if local_dt.month == 1 and local_dt.day == 1 and local_dt.hour == 0:
                fresh_midnight_cities.append(city)
    except Exception:
        continue

target_cities = fresh_midnight_cities if fresh_midnight_cities else (all_2027_cities[-12:] if all_2027_cities else ["Auckland", "Kiritimati"])
cities_str = ", ".join(target_cities[:15])
if len(target_cities) > 15:
    cities_str += f" (+{len(target_cities) - 15} more cities)"

title = f"Happy New Year 2027 to every city, village & community across {cities_str} — From the ZeroCentPlus Team!"
desc = (
    f"As 2027 arrives in {cities_str}, the ZeroCentPlus Team sends warm New Year greetings to builders, researchers, and partners across every city, village, island, and settlement worldwide. "
    f"Explore our non-custodial Web3 security & FinTech portals: "
    f"Main Portal: {MAIN_URL} | Global Hub: {HUB_URL}/ | Solana Suite: {SOL_URL}"
)

rss = f"""<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">
<channel>
  <title>ZeroCentPlus — Worldwide City-by-City 2027 New Year Wave</title>
  <link>{MAIN_URL}</link>
  <description>Real-time New Year 2027 greetings across every city, village, island, and settlement worldwide from the ZeroCentPlus Team.</description>
  <lastBuildDate>{NOW_UTC.strftime("%a, %d %b %Y %H:%M:%S +0000")}</lastBuildDate>
  <item>
    <title>{title}</title>
    <link>{MAIN_URL}</link>
    <guid isPermaLink="false">{MAIN_URL}?ny2027-city-{NOW_UTC.strftime('%Y%m%d%H%M')}</guid>
    <pubDate>{NOW_UTC.strftime("%a, %d %b %Y %H:%M:%S +0000")}</pubDate>
    <description>{desc}</description>
  </item>
</channel>
</rss>"""

with open("feed.xml", "w", encoding="utf-8") as f:
    f.write(rss)

print(f"[2027 CITY WAVE] Active Cities: {cities_str}")

for wh in ["https://appspot.com", "https://superfeedr.com"]:
    try:
        data = urllib.parse.urlencode({"hub.mode": "publish", "hub.url": f"{HUB_URL}/feed.xml"}).encode("utf-8")
        req = urllib.request.Request(wh, data=data)
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"[GLOBAL RELAY OK] {wh} -> {r.status}")
    except Exception:
        pass