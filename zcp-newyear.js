(function(){
  const target = new Date('2027-01-01T00:00:00').getTime();
  let fired = false;

  // Synthesize ABBA - "Happy New Year" Chorus Melody ("Happy New Year, Happy New Year, May we all have a vision...")
  function playAbbaMelody(){
    try {
      const ac = new (window.AudioContext || window.webkitAudioContext)();
      const seq = [
        // "Hap-py New Year"
        {f: 440.00, d: 0.25, t: 0.00}, // A4
        {f: 493.88, d: 0.25, t: 0.28}, // B4
        {f: 554.37, d: 0.30, t: 0.56}, // C#5
        {f: 440.00, d: 0.65, t: 0.90}, // A4
        // "Hap-py New Year"
        {f: 440.00, d: 0.25, t: 1.75}, // A4
        {f: 493.88, d: 0.25, t: 2.03}, // B4
        {f: 554.37, d: 0.30, t: 2.31}, // C#5
        {f: 493.88, d: 0.70, t: 2.65}, // B4
        // "May we all have a vi-sion now and then"
        {f: 369.99, d: 0.25, t: 3.55}, // F#4
        {f: 440.00, d: 0.25, t: 3.83}, // A4
        {f: 493.88, d: 0.30, t: 4.11}, // B4
        {f: 554.37, d: 0.25, t: 4.44}, // C#5
        {f: 587.33, d: 0.25, t: 4.72}, // D5
        {f: 554.37, d: 0.30, t: 5.00}, // C#5
        {f: 493.88, d: 0.25, t: 5.33}, // B4
        {f: 440.00, d: 0.85, t: 5.62}  // A4
      ];
      seq.forEach(n => {
        const osc = ac.createOscillator();
        const gain = ac.createGain();
        osc.type = 'triangle';
        osc.frequency.value = n.f;
        gain.gain.setValueAtTime(0.14, ac.currentTime + n.t);
        gain.gain.exponentialRampToValueAtTime(0.0001, ac.currentTime + n.t + n.d + 0.15);
        osc.connect(gain);
        gain.connect(ac.destination);
        osc.start(ac.currentTime + n.t);
        osc.stop(ac.currentTime + n.t + n.d + 0.2);
      });
    } catch(e){}
  }

  // Full-Screen Vibrant Fireworks Canvas Animation (18 seconds)
  function launchFireworks(){
    if(document.getElementById('zcpFwCanvas')) return;
    const cv = document.createElement('canvas');
    cv.id = 'zcpFwCanvas';
    cv.style.cssText = 'position:fixed;top:0;left:0;width:100vw;height:100vh;pointer-events:none;z-index:2147483646';
    document.body.appendChild(cv);
    const ctx = cv.getContext('2d');
    cv.width = window.innerWidth;
    cv.height = window.innerHeight;

    const colors = ['#FBBF24', '#38BDF8', '#10B981', '#F43F5E', '#A855F7', '#FFFFFF'];
    let particles = [];
    let running = true;

    function boom(){
      const cx = Math.random() * cv.width * 0.8 + cv.width * 0.1;
      const cy = Math.random() * cv.height * 0.45 + cv.height * 0.1;
      const col = colors[Math.floor(Math.random() * colors.length)];
      for(let i = 0; i < 65; i++){
        const ang = (Math.PI * 2 * i) / 65;
        const spd = Math.random() * 5.5 + 1.5;
        particles.push({
          x: cx, y: cy,
          vx: Math.cos(ang) * spd,
          vy: Math.sin(ang) * spd,
          alpha: 1,
          color: col,
          size: Math.random() * 3 + 1.5
        });
      }
    }

    boom();
    const boomIv = setInterval(() => { if(running) boom(); }, 650);

    function loop(){
      ctx.clearRect(0, 0, cv.width, cv.height);
      particles.forEach(p => {
        p.x += p.vx;
        p.y += p.vy;
        p.vy += 0.05;
        p.alpha -= 0.015;
        ctx.globalAlpha = Math.max(0, p.alpha);
        ctx.fillStyle = p.color;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
        ctx.fill();
      });
      particles = particles.filter(p => p.alpha > 0);
      if(running || particles.length > 0){
        requestAnimationFrame(loop);
      } else {
        cv.remove();
      }
    }
    loop();

    setTimeout(() => {
      running = false;
      clearInterval(boomIv);
    }, 18000);
  }

  function triggerMidnightSignal(isTest){
    if(fired && !isTest) return;
    if(!isTest) fired = true;

    launchFireworks();
    playAbbaMelody();

    const bar = document.getElementById('zcpNyBanner');
    if(bar){
      bar.style.background = 'linear-gradient(90deg, #052E16, #1E1B4B, #052E16)';
      bar.style.borderColor = '#FBBF24';
      bar.innerHTML = '<span style="color:#FBBF24;font-weight:900;letter-spacing:1.2px">&#127878; HAPPY NEW YEAR 2027 // ZEROCENTPLUS GLOBAL NETWORK LIVE (90&deg;N &harr; 90&deg;S) &#127878;</span>';
    }

    if(!isTest && !localStorage.getItem('zcp_ny2027_sent')){
      localStorage.setItem('zcp_ny2027_sent', '1');
      fetch('https://api.web3forms.' + 'com/submit', {
        method: 'POST',
        headers: {'Content-Type':'application/json','Accept':'application/json'},
        body: JSON.stringify({
          access_key: 'd7b2318d-39aa-46ee-8d7e-6efe98ee17df',
          subject: '[2027 MIDNIGHT FIREWORKS] Happy New Year 2027 — ZeroCentPlus Live!',
          Event: 'NEW_YEAR_2027_00_00_FIREWORKS_ABBA',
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
    banner.style.cssText = 'width:100%;background:#09090B;border-bottom:1px solid #38BDF8;color:#E2E8F0;text-align:center;padding:8px 14px;font-family:monospace;font-size:12px;font-weight:800;letter-spacing:1px;position:relative;z-index:99999;display:flex;justify-content:center;align-items:center;gap:12px;flex-wrap:wrap';
    document.body.insertBefore(banner, document.body.firstChild);

    function updateClock(){
      const now = Date.now();
      const diff = target - now;
      if(diff <= 0){
        triggerMidnightSignal(false);
        return;
      }
      const h = Math.floor(diff / 3600000);
      const m = Math.floor((diff % 3600000) / 60000);
      const s = Math.floor((diff % 60000) / 1000);
      banner.innerHTML = '<span>2027 NEW YEAR COUNTDOWN: <b style="color:#38BDF8">' +
        String(h).padStart(2,'0') + 'h ' + String(m).padStart(2,'0') + 'm ' + String(s).padStart(2,'0') + 's</b></span>' +
        '<button id="zcpTestNyBtn" style="background:#FBBF24;color:#050507;border:none;padding:3px 10px;border-radius:6px;font-weight:900;font-size:11px;cursor:pointer">&#127878; Test Fireworks &amp; ABBA</button>';
      const tBtn = document.getElementById('zcpTestNyBtn');
      if(tBtn) tBtn.onclick = () => triggerMidnightSignal(true);
    }
    updateClock();
    setInterval(updateClock, 1000);
  });
})();