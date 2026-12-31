import urllib.request
import urllib.parse
import datetime
import json
import random

MAIN_URL = "https://zerocentplus.framer.website/"
HUB_URL = "https://zerocentplus-global-hub.vercel.app"
SOL_URL = "https://solana-reclaimer.vercel.app/"
SIM_URL = "https://smart-deal-arcade-hub.vercel.app/"
NOW = datetime.datetime.now(datetime.timezone.utc)

thematic_posts = [
    {
        "channel": "Web3 & Solana Security",
        "title": "Eliminating Wallet-Connect Risk: Read-Only On-Chain Hygiene & Rent Recovery",
        "url": SOL_URL,
        "summary": "Most DeFi losses stem from blind transaction signing and forgotten token approvals. ZeroCentPlus Solana Fountain provides 18 deterministic, read-only modules to audit public SPL/Token-2022 authorities and calculate reclaimable SOL rent locally in browser RAM."
    },
    {
        "channel": "Post-Quantum & AI Governance",
        "title": "Preparing Treasury Keys for 2027: Client-Side Quantum Readiness & AI Policy Auditing",
        "url": f"{HUB_URL}/aegis-2027.html",
        "summary": "As autonomous AI agents begin executing on-chain settlements, verifying system prompt integrity via SHA-256 drift checks and auditing asymmetric key exposure becomes critical. Explore Aegis-2027 with zero server telemetry."
    },
    {
        "channel": "Smart Account Security (EIP-7702)",
        "title": "Auditing EIP-7702 Delegations & Session TTL Risks Before Execution",
        "url": f"{HUB_URL}/eip7702-guard.html",
        "summary": "Account abstraction brings seamless UX alongside new delegation vectors. Simulate Smart Account session key scopes, spend caps, and revocation boundaries deterministically prior to signing."
    },
    {
        "channel": "Bitcoin & DeFi Settlement Defense",
        "title": "Defending Against Address Poisoning & Inspecting Raw PSBTs Locally",
        "url": f"{HUB_URL}/store.html",
        "summary": "Verify look-alike vanity addresses and decode Partially Signed Bitcoin Transactions (PSBT) offline without exposing transaction metadata to third-party RPC nodes."
    },
    {
        "channel": "Institutional FinTech & Infrastructure",
        "title": "ZeroCentPlus Architecture: Non-Custodial Guardrails for Digital Asset Treasuries",
        "url": MAIN_URL,
        "summary": "An independent suite of deterministic security protocols, 0G-verified AI agent guardrails (AevumGuard), and quantitative risk terminals designed for global digital asset operators."
    },
    {
        "channel": "Quantitative Market Simulation",
        "title": "Multi-Currency Execution & Risk Modeling Across 12 Languages",
        "url": SIM_URL,
        "summary": "Test order-book mechanics, volatility scenarios, and liquidity routing across 12 supported languages with zero capital exposure."
    }
]

selected = random.sample(thematic_posts, len(thematic_posts))

# 1. Generate Rich Thematic RSS 2.0 Feed (feed.xml -> feeds dlvr.it, LinkedIn, Blogger, Medium/Hashnode)
rss_items = ""
for idx, p in enumerate(selected):
    pub = (NOW - datetime.timedelta(hours=idx*2)).strftime("%a, %d %b %Y %H:%M:%S +0000")
    guid = f"{p['url']}?topic={NOW.strftime('%Y%m%d%H')}-{idx}"
    rss_items += f"""  <item>
    <title>{p['title']}</title>
    <link>{p['url']}</link>
    <category>{p['channel']}</category>
    <guid isPermaLink="false">{guid}</guid>
    <pubDate>{pub}</pubDate>
    <description>{p['summary']}</description>
  </item>\n"""

rss_xml = f"""<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0">
<channel>
  <title>ZeroCentPlus — Institutional Web3 Security &amp; FinTech Research</title>
  <link>{MAIN_URL}</link>
  <description>Technical insights on non-custodial treasury protection, post-quantum readiness, and decentralized AI guardrails.</description>
  <lastBuildDate>{NOW.strftime("%a, %d %b %Y %H:%M:%S +0000")}</lastBuildDate>
{rss_items}</channel>
</rss>"""

with open("feed.xml", "w", encoding="utf-8") as f:
    f.write(rss_xml)

# 2. Generate JSON Feed (feed.json) for Modern Developer & Tech Aggregators
json_feed = {
    "version": "https://jsonfeed.org",
    "title": "ZeroCentPlus — Institutional Web3 Security & FinTech Research",
    "home_page_url": MAIN_URL,
    "feed_url": f"{HUB_URL}/feed.json",
    "items": [
        {
            "id": f"{p['url']}#{NOW.strftime('%Y%m%d%H')}-{i}",
            "url": p["url"],
            "title": p["title"],
            "content_text": p["summary"],
            "tags": [p["channel"], "Web3Security", "FinTech", "ZeroCentPlus"],
            "date_published": (NOW - datetime.timedelta(hours=i*2)).isoformat()
        } for i, p in enumerate(selected)
    ]
}
with open("feed.json", "w", encoding="utf-8") as f:
    json.dump(json_feed, f, indent=2)

# 3. Notify Global WebSub Hubs so Subscribed Channels Pick Up New Thematic Articles Immediately
for wh in ["https://appspot.com", "https://superfeedr.com"]:
    try:
        data = urllib.parse.urlencode({"hub.mode": "publish", "hub.url": f"{HUB_URL}/feed.xml"}).encode("utf-8")
        req = urllib.request.Request(wh, data=data)
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"[THEMATIC SYNDICATION OK] {wh} -> {r.status}")
    except Exception:
        pass