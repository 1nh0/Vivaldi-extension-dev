const v = chrome.runtime.getManifest().version;
chrome.action.setBadgeText({ text: v.replace(/^0\.0\./, "") });
chrome.runtime.onInstalled.addListener((d) => {
  chrome.storage.local.set({ [`log_${Date.now()}`]: `${d.reason} -> ${v}` });
});
