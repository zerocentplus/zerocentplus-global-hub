(function(){
  const KEY = "d7b2318d-39aa-46ee-8d7e-6efe98ee17df";
  const EP = "https://api.web3forms." + "com/submit";
  const isOwner = localStorage.getItem("zcp_owner_shield") === "1";

  function sendAlert(eventType, details){
    if(isOwner && eventType !== "OWNER_TEST") return;
    fetch(EP, {
      method: "POST",
      headers: {"Content-Type": "application/json", "Accept": "application/json"},
      body: JSON.stringify({
        access_key: KEY,
        subject: "[ZeroCentPlus Radar] " + eventType + " on " + location.hostname + location.pathname,
        from_name: "ZeroCentPlus Silent Radar",
        Site: location.href,
        Event: eventType,
        Details: details,
        Timezone: Intl.DateTimeFormat().resolvedOptions().timeZone || "Unknown",
        Language: navigator.language || "Unknown",
        Referrer: document.referrer || "Direct Visit",
        Time: new Date().toISOString()
      })
    }).catch(function(){});
  }

  const vKey = "zcp_v_" + location.pathname;
  if(!sessionStorage.getItem(vKey)){
    sessionStorage.setItem(vKey, "1");
    sendAlert("NEW_VISITOR_VIEW", "Visitor opened " + (document.title || location.pathname));
  }

  document.addEventListener("click", function(e){
    const el = e.target.closest("a, button");
    if(!el) return;
    const txt = (el.innerText || "").trim().slice(0, 45);
    if(txt && !sessionStorage.getItem("zcp_c_" + txt)){
      sessionStorage.setItem("zcp_c_" + txt, "1");
      sendAlert("ACTION_CLICK", "Clicked: " + txt);
    }
  });

  window.addEventListener("DOMContentLoaded", function(){
    if(document.getElementById("zcpChatBtn")) return;
    const btn = document.createElement("button");
    btn.id = "zcpChatBtn";
    btn.innerText = "Message ZeroCentPlus";
    btn.style.cssText = "position:fixed;bottom:18px;right:18px;z-index:9999;background:#111216;color:#38BDF8;border:1px solid #38BDF8;padding:10px 16px;border-radius:999px;font-weight:800;font-size:12px;cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,0.6)";
    
    const box = document.createElement("div");
    box.style.cssText = "display:none;position:fixed;bottom:64px;right:18px;z-index:9999;width:300px;background:#111216;border:1px solid #38BDF8;border-radius:16px;padding:16px;color:#fff;font-family:system-ui,sans-serif;box-shadow:0 12px 32px rgba(0,0,0,0.8)";
    box.innerHTML = '<div style="font-weight:800;font-size:13px;color:#38BDF8;margin-bottom:8px">Direct Message to ZeroCentPlus</div>' +
      '<input id="zcpCName" placeholder="Your Name / Handle" style="width:100%;background:#050507;color:#fff;border:1px solid #27272A;border-radius:8px;padding:8px;margin-bottom:8px;font-size:12px">' +
      '<input id="zcpCEmail" placeholder="Your Email or Telegram" style="width:100%;background:#050507;color:#fff;border:1px solid #27272A;border-radius:8px;padding:8px;margin-bottom:8px;font-size:12px">' +
      '<textarea id="zcpCMsg" rows="3" placeholder="Write your message..." style="width:100%;background:#050507;color:#fff;border:1px solid #27272A;border-radius:8px;padding:8px;margin-bottom:8px;font-size:12px"></textarea>' +
      '<button id="zcpCSend" style="width:100%;background:#10B981;color:#052E16;border:none;padding:9px;border-radius:8px;font-weight:800;font-size:12px;cursor:pointer">Send Instant Alert</button>' +
      '<div id="zcpCStat" style="font-size:11px;color:#34D399;margin-top:6px"></div>';

    btn.onclick = function(){ box.style.display = box.style.display === "none" ? "block" : "none"; };
    document.body.appendChild(btn);
    document.body.appendChild(box);

    document.getElementById("zcpCSend").onclick = function(){
      const n = document.getElementById("zcpCName").value || "Visitor";
      const em = document.getElementById("zcpCEmail").value || "No contact";
      const ms = document.getElementById("zcpCMsg").value.trim();
      if(!ms) return;
      document.getElementById("zcpCStat").innerText = "Sending...";
      fetch(EP, {
        method: "POST",
        headers: {"Content-Type": "application/json", "Accept": "application/json"},
        body: JSON.stringify({
          access_key: KEY,
          subject: "[CHAT MESSAGE] From " + n + " (" + location.hostname + ")",
          Name: n,
          Contact: em,
          Message: ms,
          Page: location.href
        })
      }).then(function(){
        document.getElementById("zcpCStat").innerText = "Delivered to ZeroCentPlus!";
        document.getElementById("zcpCMsg").value = "";
      }).catch(function(){
        document.getElementById("zcpCStat").innerText = "Error sending.";
      });
    };
  });
})();