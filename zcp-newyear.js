(function(){
  const target = new Date('2027-01-01T00:00:00').getTime();
  let fired = false;

  function playCelebrationChime(){
    try {
      const ac = new (window.AudioContext || window.webkitAudioContext)();
      const notes =;
      notes.forEach((hz, i) => {
        const osc = ac.createOscillator();
        const gain = ac.createGain();
        osc.type = 'sine';
        osc.frequency.value = hz;
        gain.gain.setValueAtTime(0.08, ac.currentTime + i * 0.18);
        gain.gain.exponentialRampToValueAtTime(0.0001, ac.currentTime + i * 0.18 + 2.2);
        osc.connect(gain); gain.connect(ac.destination);
        osc.start(ac.currentTime + i * 0.18);
        osc.stop(ac.currentTime + i * 0.18 + 2.3);
      });
    } catch(e){}
  }

  function triggerMidnightSignal(){
    if(fired) return;
    fired = true;
    playCelebrationChime();

    const bar = document.getElementById('zcpNyBanner');
    if(bar){
      bar.style.background = 'linear-gradient(90deg, #052E16, #1E1B4B, #052E16)';
      bar.style.borderColor = '#FBBF24';
      bar.innerHTML = '<span style="color:#FBBF24;font-weight:900;letter-spacing:1.2px">&#10024; HAPPY NEW YEAR 2027 // ZEROCENTPLUS GLOBAL NETWORK ACTIVE (90&deg;N &harr; 90&deg;S) &#10024;</span>';
    }

    if(!localStorage.getItem('zcp_ny2027_sent')){
      localStorage.setItem('zcp_ny2027_sent', '1');
      fetch('https://api.web3forms.' + 'com/submit', {
        method: 'POST',
        headers: {'Content-Type':'application/json','Accept':'application/json'},
        body: JSON.stringify({
          access_key: 'd7b2318d-39aa-46ee-8d7e-6efe98ee17df',
          subject: '[2027 MIDNIGHT SIGNAL] Happy New Year 2027 — ZeroCentPlus Live!',
          Event: 'NEW_YEAR_2027_00_00_SIGNAL',
          Timestamp: new Date().toString(),
          Site: location.href
        })
      }).catch(()=>{});
    }
  }

  window.addEventListener('DOMContentLoaded', function(){
    if(document.getElementById('zcpNyBanner')) return;
    const banner = document.createElement('div');
    banner.id = 'zcpNyBanner';
    banner.style.cssText = 'width:100%;background:#09090B;border-bottom:1px solid #38BDF8;color:#E2E8F0;text-align:center;padding:8px 14px;font-family:monospace;font-size:12px;font-weight:800;letter-spacing:1px;position:relative;z-index:99999';
    document.body.insertBefore(banner, document.body.firstChild);

    function updateClock(){
      const now = Date.now();
      const diff = target - now;
      if(diff <= 0){
        triggerMidnightSignal();
        return;
      }
      const h = Math.floor(diff / 3600000);
      const m = Math.floor((diff % 3600000) / 60000);
      const s = Math.floor((diff % 60000) / 1000);
      banner.innerHTML = '2027 NEW YEAR GLOBAL SIGNAL COUNTDOWN: <span style="color:#38BDF8">' +
        String(h).padStart(2,'0') + 'h ' + String(m).padStart(2,'0') + 'm ' + String(s).padStart(2,'0') + 's</span>';
    }
    updateClock();
    setInterval(updateClock, 1000);
  });
})();