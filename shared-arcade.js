const ZCP_DAILY_CAP = 150;
const ZCP_MIN_CASHOUT = 3000;

function zcpToday() { return new Date().toISOString().slice(0, 10); }
function getBal() { return parseFloat(localStorage.getItem('zcp_arcade_coins') || '0'); }
function getDailyEarned() {
  if (localStorage.getItem('zcp_earn_date') !== zcpToday()) {
    localStorage.setItem('zcp_earn_date', zcpToday());
    localStorage.setItem('zcp_daily_coins', '0');
  }
  return parseFloat(localStorage.getItem('zcp_daily_coins') || '0');
}

function addBal(c) {
  const daily = getDailyEarned();
  if (daily >= ZCP_DAILY_CAP) { updBal(); return false; }
  const allowed = Math.min(c, ZCP_DAILY_CAP - daily);
  localStorage.setItem('zcp_daily_coins', (daily + allowed).toFixed(2));
  localStorage.setItem('zcp_arcade_coins', (getBal() + allowed).toFixed(2));
  updBal();
  return true;
}

function updBal() {
  const c = getBal(), d = getDailyEarned();
  const elC = document.getElementById('coinVal'), elW = document.getElementById('walVal'), elD = document.getElementById('dailyVal');
  if (elC) elC.innerText = c.toFixed(1);
  if (elW) elW.innerText = (c * 0.001).toFixed(3);
  if (elD) elD.innerText = d.toFixed(1) + '/' + ZCP_DAILY_CAP;
}

function claimPayout() {
  const c = getBal();
  if (c < ZCP_MIN_CASHOUT) {
    alert('Minimum withdrawal is 3,000 Coins ($3.00). Your balance: ' + c.toFixed(1) + ' Coins ($' + (c * 0.001).toFixed(3) + '). Keep playing to reach $3.00!');
    return;
  }
  const modal = document.getElementById('payoutModal');
  if (modal) {
    document.getElementById('pmAmt').innerText = '$' + (c * 0.001).toFixed(2) + ' (' + c.toFixed(1) + ' Coins)';
    modal.style.display = 'flex';
  }
}

async function submitClaim() {
  const method = document.getElementById('pmMethod').value;
  const addr = document.getElementById('pmAddr').value.trim();
  const btn = document.getElementById('pmSubmitBtn');
  if (!addr) { alert('Please enter your FaucetPay email, Binance Pay ID, or USDT address.'); return; }

  const c = getBal();
  btn.disabled = true;
  btn.innerText = 'Processing Auto-Payout...';

  try {
    const res = await fetch('/api/payout', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ coins: c, method, address: addr })
    });
    const data = await res.json();
    if (res.ok && data.ticket) {
      localStorage.setItem('zcp_arcade_coins', '0');
      const hist = JSON.parse(localStorage.getItem('zcp_payout_history') || '[]');
      hist.unshift({ ticket: data.ticket, usd: (c * 0.001).toFixed(2), method, addr, status: data.status });
      localStorage.setItem('zcp_payout_history', JSON.stringify(hist.slice(0, 5)));
      updBal();
      document.getElementById('payoutModal').style.display = 'none';
      alert(data.message);
    } else {
      alert(data.error || 'Please try again.');
    }
  } catch (e) {
    alert('Network error. Please check your connection and try again.');
  } finally {
    btn.disabled = false;
    btn.innerText = 'Withdraw Now';
  }
}

document.addEventListener('DOMContentLoaded', () => {
  const wl = document.querySelector('.wl');
  if (wl) {
    wl.innerHTML = `
      <div style="text-align:left;max-width:520px">
        <div style="font-size:.92rem;font-weight:800;color:#10B981">Shared Arcade Wallet: $<span id="walVal">0.000</span> (<span id="coinVal">0.0</span> Coins) &nbsp;|&nbsp; <span style="color:#38BDF8;font-size:.8rem">Daily Cap: <b id="dailyVal">0.0/150</b></span></div>
        <div style="font-size:.75rem;color:#A1A1AA;margin-top:3px">1-Click Easy Withdrawal ($3.00 Min) via FaucetPay Instant, Binance Pay ID, or USDT BEP20 â€” funded by In-Game Sponsor Ads.</div>
      </div>
      <button class="btn" onclick="claimPayout()" style="background:#10B981;color:#052E16;border:none;padding:10px 18px;border-radius:8px;font-weight:800;cursor:pointer">Easy Withdraw ($3.00 Min)</button>
    `;
  }
  const m = document.createElement('div');
  m.id = 'payoutModal';
  m.style.cssText = 'display:none;position:fixed;inset:0;background:rgba(0,0,0,.85);z-index:999;justify-content:center;align-items:center;padding:16px';
  m.innerHTML = `
    <div style="background:#111216;border:2px solid #10B981;border-radius:16px;padding:24px;max-width:420px;width:100%;text-align:left;color:#fff;box-shadow:0 20px 50px rgba(0,0,0,.8)">
      <h3 style="margin:0 0 6px;color:#10B981">1-Click Easy Withdrawal</h3>
      <p style="font-size:.82rem;color:#A1A1AA;margin-bottom:14px">Available to Withdraw: <b id="pmAmt" style="color:#fff"></b></p>
      <label style="font-size:.78rem;color:#CBD5E1">Select Fast Payout Method (Zero Fee):</label>
      <select id="pmMethod" style="width:100%;padding:10px;margin:6px 0 12px;background:#18181B;color:#fff;border:1px solid #27272A;border-radius:8px">
        <option value="FaucetPay Instant">FaucetPay Email / Username (Instant Auto-Pay)</option>
        <option value="Binance Pay ID">Binance Pay ID (0 Fee)</option>
        <option value="USDT (BEP20 / BSC)">USDT (BEP20 / BNB Smart Chain)</option>
        <option value="USDT (Polygon)">USDT (Polygon Network)</option>
        <option value="PayPal">PayPal Email</option>
      </select>
      <label style="font-size:.78rem;color:#CBD5E1">Your Wallet Address / FaucetPay Email / Pay ID:</label>
      <input id="pmAddr" type="text" placeholder="e.g. player@email.com or 0x..." style="width:100%;padding:10px;margin:6px 0 16px;background:#18181B;color:#fff;border:1px solid #27272A;border-radius:8px;box-sizing:border-box">
      <div style="display:flex;gap:8px">
        <button id="pmSubmitBtn" onclick="submitClaim()" style="flex:1;background:#10B981;color:#052E16;border:none;padding:11px;border-radius:8px;font-weight:800;cursor:pointer">Withdraw Now</button>
        <button onclick="document.getElementById('payoutModal').style.display='none'" style="background:#27272A;color:#fff;border:none;padding:11px 14px;border-radius:8px;cursor:pointer">Cancel</button>
      </div>
    </div>
  `;
  document.body.appendChild(m);
  updBal();
});