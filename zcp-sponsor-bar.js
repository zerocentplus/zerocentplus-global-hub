(function(){
  if(location.pathname.endsWith('sponsor.html')) return;
  window.addEventListener('DOMContentLoaded', function(){
    if(document.getElementById('zcpUnifiedSponsorBar')) return;
    const isHome = location.pathname === '/' || location.pathname.endsWith('index.html');
    const wrap = document.createElement('div');
    wrap.id = 'zcpUnifiedSponsorBar';
    wrap.style.cssText = 'max-width:960px;margin:28px auto 18px;padding:16px 20px;background:#111216;border:1px solid ' + (isHome ? '#FBBF24' : '#334155') + ';border-radius:16px;text-align:center;font-family:system-ui,sans-serif';

    const topRow = document.createElement('div');
    topRow.style.cssText = 'display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:12px;padding-bottom:10px;border-bottom:1px dashed #27272A';
    topRow.innerHTML = '<span style="color:#94A3B8;font-size:12px;font-weight:700;letter-spacing:1px">' +
      (isHome ? 'PREMIUM 30-DAY SPONSORSHIP &amp; GLOBAL AD NETWORK' : 'SPONSORED PLACEMENT // ALL INDUSTRIES WELCOME') +
      '</span>' +
      '<a href="sponsor.html" style="background:#FBBF24;color:#050507;padding:6px 14px;border-radius:8px;font-size:12px;font-weight:900;text-decoration:none">Sponsor This Page (30 Days) &rarr;</a>';

    const adFrame = document.createElement('div');
    adFrame.style.cssText = 'display:flex;justify-content:center;align-items:center;overflow:hidden';
    adFrame.innerHTML = '<iframe data-aa="2466839" src="//ad.a-ads.com/2466839?size=728x90" style="width:728px;height:90px;border:0;max-width:100%"></iframe>';

    wrap.appendChild(topRow);
    wrap.appendChild(adFrame);

    const footer = document.querySelector('footer');
    if(footer && footer.parentNode){
      footer.parentNode.insertBefore(wrap, footer);
    } else {
      document.body.appendChild(wrap);
    }
  });
})();