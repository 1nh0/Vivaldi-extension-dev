document.getElementById("v").textContent = chrome.runtime.getManifest().version;
chrome.storage.local.get(null, (all) => {
  document.getElementById("log").textContent = Object.keys(all).sort().map(k => all[k]).join("\n");
});
