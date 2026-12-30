(function(){
  if(location.pathname.endsWith('sponsor.html')) return;
  function mountBar(){
    if(document.getElementById('zcpUnifiedSponsorBar')) return;
    const isHome = location.pathname === '/' || location.pathname.endsWith('index.html') || location.hostname.includes('framer');
    const wrap = document.createElement('div');
    wrap.id = 'zcpUnifiedSponsorBar';
    wrap.style.cssText = 'position:relative;z-index:9999;opacity:1 !important;filter:none !important;backdrop-filter:none !important;max-width:960px;margin:32px auto 24px;padding:18px 22px;background:#09090B;border:2px solid #FBBF24;border-radius:16px;text-align:center;font-family:system-ui,-apple-system,sans-serif;box-shadow:0 12px 35px rgba(0,0,0,0.9)';

    // 1. Verified Institutional Liquidity & Exchange Partners (Binance + OKX Affiliate Links)
    const affRow = document.createElement('div');
    affRow.style.cssText = 'display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:14px;padding-bottom:12px;border-bottom:1px solid #27272A';
    affRow.innerHTML = '<div style="text-align:left"><div style="color:#38BDF8;font-size:11px;font-weight:800;letter-spacing:1.2px">VERIFIED LIQUIDITY &amp; EXECUTION PARTNERS</div><div style="color:#CBD5E1;font-size:12px">Trade &amp; hedge with fee discounts via official ZeroCentPlus institutional links:</div></div>' +
      '<div style="display:flex;gap:8px;flex-wrap:wrap">' +
        '<a href="https://www.binance.com/register?ref=1035190793" target="_blank" rel="noopener" style="background:#FCD535;color:#0B0E11;padding:8px 14px;border-radius:8px;font-size:12px;font-weight:900;text-decoration:none">Binance (Fee Rebate) &rarr;</a>' +
        '<a href="https://okx.com/join/HGME4SXC" target="_blank" rel="noopener" style="background:#FFFFFF;color:#050507;padding:8px 14px;border-radius:8px;font-size:12px;font-weight:900;text-decoration:none">OKX Institutional ( Bonus) &rarr;</a>' +
      '</div>';

    // 2. Direct 30-Day Sponsorship Bar
    const topRow = document.createElement('div');
    topRow.style.cssText = 'display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin-bottom:14px;padding-bottom:12px;border-bottom:1px solid #27272A';
    topRow.innerHTML = '<span style="color:#F8FAFC;font-size:12px;font-weight:800;letter-spacing:0.8px">' +
      (isHome ? '&#9679; 24/7 GLOBAL BROADCAST (90&deg;N &harr; 90&deg;S) &bull; INSTITUTIONAL FINTECH PARTNERS' : 'STRATEGIC FINTECH &amp; CAPITAL NETWORK PLACEMENT') +
      '</span>' +
      '<a href="https://zerocentplus-global-hub.vercel.app/sponsor.html" target="_blank" style="background:#FBBF24;color:#050507;padding:7px 14px;border-radius:8px;font-size:12px;font-weight:900;text-decoration:none;display:inline-block">Institutional Placement (30D) &rarr;</a>';

    // 3. Ad Banners Grid (A-ADS + HilltopAds)
    const adGrid = document.createElement('div');
    adGrid.style.cssText = 'display:flex;justify-content:center;align-items:center;flex-wrap:wrap;gap:14px;background:#050507;border-radius:10px;padding:10px;overflow:hidden';

    const aadsBox = document.createElement('div');
    aadsBox.innerHTML = '<iframe data-aa="2466839" src="https://ad.a-ads.com/2466839?size=728x90" style="width:728px;height:90px;border:0;max-width:100%;opacity:1 !important"></iframe>';

    const htBox = document.createElement('div');
    htBox.id = 'zcpHilltopSlot';
    const hs = document.createElement('script');
    hs.src = '//unfoldedtrade.com/b.XsVnsodlGzl/0HY-WRcr/ceNms9TuBZaUZlck_P/Tick4tMBDTMD2WNUDiEHtwNQzNgpwtMlzHY_0CNGQN';
    hs.async = true;
    hs.referrerPolicy = 'no-referrer-when-downgrade';
    htBox.appendChild(hs);

    adGrid.appendChild(aadsBox);
    adGrid.appendChild(htBox);

    wrap.appendChild(affRow);
    wrap.appendChild(topRow);
    wrap.appendChild(adGrid);

    const footer = document.querySelector('footer');
    if(footer && footer.parentNode){
      footer.parentNode.insertBefore(wrap, footer);
    } else {
      document.body.appendChild(wrap);
    }
  }
  if(document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', mountBar);
  } else {
    mountBar();
  }
})();