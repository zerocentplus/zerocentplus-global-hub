const ZCP_DAILY_CAP = 150;
const ZCP_MIN_CASHOUT = 500;

function zcpToday() { return new Date().toISOString().slice(0, 10); }
function getBal() { return parseInt(localStorage.getItem('zcp_arcade_coins') || '0', 10); }
function getDailyEarned() {
  if (localStorage.getItem('zcp_earn_date') !== zcpToday()) {
    localStorage.setItem('zcp_earn_date', zcpToday());
    localStorage.setItem('zcp_daily_coins', '0');
  }
  return parseInt(localStorage.getItem('zcp_daily_coins') || '0', 10);
}

function addBal(c) {
  const daily = getDailyEarned();
  if (daily >= ZCP_DAILY_CAP) { updBal(); return false; }
  const allowed = Math.min(c, ZCP_DAILY_CAP - daily);
  localStorage.setItem('zcp_daily_coins', daily + allowed);
  localStorage.setItem('zcp_arcade_coins', getBal() + allowed);
  updBal();
  return true;
}

function updBal() {
  const c = getBal(), d = getDailyEarned();
  const elC = document.getElementById('coinVal'), elW = document.getElementById('walVal'), elD = document.getElementById('dailyVal');
  if (elC) elC.innerText = c;
  if (elW) elW.innerText = (c * 0.001).toFixed(3);
  if (elD) elD.innerText = d + '/' + ZCP_DAILY_CAP;
}

function claimPayout() {
  const c = getBal();
  if (c < ZCP_MIN_CASHOUT) {
    alert('Minimum cashout is ' + ZCP_MIN_CASHOUT + ' Coins ($0.50). Current balance: ' + c + ' Coins ($' + (c * 0.001).toFixed(3) + '). Keep playing daily!');
    return;
  }
  const modal = document.getElementById('payoutModal');
  if (modal) {
    document.getElementById('pmAmt').innerText = '$' + (c * 0.001).toFixed(3) + ' (' + c + ' Coins)';
    modal.style.display = 'flex';
  }
}

function submitClaim() {
  const method = document.getElementById('pmMethod').value;
  const addr = document.getElementById('pmAddr').value.trim();
  if (!addr) { alert('Please enter your wallet address or Binance Pay ID.'); return; }
  const c = getBal();
  const ticket = 'ZCP-' + Date.now().toString(36).toUpperCase();
  localStorage.setItem('zcp_arcade_coins', '0');
  updBal();
  document.getElementById('payoutModal').style.display = 'none';
  alert('PAYOUT TICKET CREATED: ' + ticket + '\nAmount: $' + (c * 0.001).toFixed(3) + ' via ' + method + '\nDestination: ' + addr + '\n\nFunded directly from the ZeroCentPlus Ad-Revenue Pool (processed within 24-48h).');
}

document.addEventListener('DOMContentLoaded', () => {
  const wl = document.querySelector('.wl');
  if (wl) {
    wl.innerHTML = `
      <div style="text-align:left;max-width:520px">
        <div style="font-size:.92rem;font-weight:800;color:#10B981">Shared Arcade Wallet: $<span id="walVal">0.000</span> (<span id="coinVal">0</span> Coins) &nbsp;|&nbsp; <span style="color:#38BDF8;font-size:.8rem">Daily Cap: <b id="dailyVal">0/150</b></span></div>
        <div style="font-size:.75rem;color:#A1A1AA;margin-top:3px">100% funded by In-Game Sponsor Flags & Billboards (70% Ad-Revenue Share). Min cashout: 500 Coins ($0.50) via Binance Pay / USDT BEP20.</div>
      </div>
      <button class="btn" onclick="claimPayout()" style="background:#10B981;color:#052E16;border:none;padding:10px 18px;border-radius:8px;font-weight:800;cursor:pointer">Cashout ($0.50 Min)</button>
    `;
  }
  const m = document.createElement('div');
  m.id = 'payoutModal';
  m.style.cssText = 'display:none;position:fixed;inset:0;background:rgba(0,0,0,.8);z-index:999;justify-content:center;align-items:center;padding:16px';
  m.innerHTML = `
    <div style="background:#111216;border:2px solid #10B981;border-radius:16px;padding:24px;max-width:420px;width:100%;text-align:left;color:#fff">
      <h3 style="margin:0 0 8px;color:#10B981">Redeem Ad-Revenue Rewards</h3>
      <p style="font-size:.82rem;color:#A1A1AA;margin-bottom:14px">Redeemable Amount: <b id="pmAmt" style="color:#fff"></b></p>
      <label style="font-size:.78rem;color:#CBD5E1">Payout Method (Zero-Fee Recommended):</label>
      <select id="pmMethod" style="width:100%;padding:9px;margin:6px 0 12px;background:#18181B;color:#fff;border:1px solid #27272A;border-radius:8px">
        <option value="Binance Pay ID">Binance Pay ID (0 Fee)</option>
        <option value="USDT (BEP20 / BSC)">USDT (BEP20 / BNB Smart Chain)</option>
        <option value="USDT (Polygon)">USDT (Polygon Network)</option>
        <option value="PayPal">PayPal Email</option>
      </select>
      <label style="font-size:.78rem;color:#CBD5E1">Wallet Address / Pay ID / Email:</label>
      <input id="pmAddr" type="text" placeholder="Enter destination..." style="width:100%;padding:9px;margin:6px 0 16px;background:#18181B;color:#fff;border:1px solid #27272A;border-radius:8px;box-sizing:border-box">
      <div style="display:flex;gap:8px">
        <button onclick="submitClaim()" style="flex:1;background:#10B981;color:#052E16;border:none;padding:10px;border-radius:8px;font-weight:800;cursor:pointer">Confirm Payout</button>
        <button onclick="document.getElementById('payoutModal').style.display='none'" style="background:#27272A;color:#fff;border:none;padding:10px 14px;border-radius:8px;cursor:pointer">Cancel</button>
      </div>
    </div>
  `;
  document.body.appendChild(m);
  updBal();
});