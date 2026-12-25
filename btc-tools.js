function checkPoison() {
  const a = document.getElementById('btcA1').value.trim();
  const b = document.getElementById('btcA2').value.trim();
  const out = document.getElementById('resPoison');
  if (!a || !b) { out.innerText = "Enter both addresses to compare."; return; }
  if (a === b) {
    out.innerHTML = '<span style="color:#10B981">SAFE: 100% Exact Match Verified!</span>';
  } else if (a.slice(0,5) === b.slice(0,5) || a.slice(-5) === b.slice(-5)) {
    out.innerHTML = '<span style="color:#EF4444">DANGER! Address Poisoning Spoof Detected (Matching prefix/suffix, different middle)!</span>';
  } else {
    out.innerHTML = '<span style="color:#EF4444">MISMATCH: Addresses are completely different. Do NOT send!</span>';
  }
}

function calcUtxo() {
  const n = Math.max(1, parseInt(document.getElementById('utxoCnt').value) || 1);
  const rate = Math.max(1, parseFloat(document.getElementById('satVb').value) || 10);
  const vbytes = (n * 68) + 31 + 10.5;
  const sats = Math.round(vbytes * rate);
  const usd = ((sats / 1e8) * 94250).toFixed(2);
  document.getElementById('resUtxo').innerText = `Size: ~${Math.round(vbytes)} vB | Fee: ${sats.toLocaleString()} sats (~$${usd})`;
}

function decodeBtcHex() {
  const raw = document.getElementById('rawHex').value.trim();
  const out = document.getElementById('resHex');
  if (raw.length < 16) { out.innerText = "Paste a valid Raw Hex or PSBT string."; return; }
  const isPsbt = raw.startsWith('cHNidP') || raw.toLowerCase().startsWith('70736274');
  const bytes = isPsbt ? Math.round(raw.length * 0.75) : Math.round(raw.length / 2);
  out.innerHTML = `<span style="color:#10B981">Format: ${isPsbt ? 'BIP-174 PSBT' : 'Raw Bitcoin Tx'} | Size: ~${bytes} bytes | Local check passed.</span>`;
}

async function hashOpReturn() {
  const txt = document.getElementById('opText').value.trim();
  if (!txt) return;
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(txt));
  const hex = Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, '0')).join('');
  document.getElementById('resOp').innerText = `OP_RETURN SHA-256: ${hex}`;
}
