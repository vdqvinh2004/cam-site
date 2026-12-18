// Points each download button at the newest release's disk image (its zip for a release made before the image) and
// shows its version. Without JavaScript, or when
// GitHub's API is unreachable or rate-limited (60 requests an hour per visitor), the button keeps its
// /releases/latest link, which works the same with one more click. An answer is kept for an hour in localStorage,
// so moving between pages does not spend the visitor's API allowance.
(() => {
  const HOUR = 3600e3;
  const buttons = document.querySelectorAll("a[data-repo]");
  const byRepo = {};
  buttons.forEach((a) => (byRepo[a.dataset.repo] ||= []).push(a));
  const apply = (links, { url, version }) => links.forEach((a) => {
    a.href = url;
    const label = a.querySelector("[data-version]");
    if (label) label.textContent = version;
  });
  Object.entries(byRepo).forEach(async ([repo, links]) => {
    const key = `cam-release:${repo}`;
    try {
      const saved = JSON.parse(localStorage.getItem(key) || "null");
      // The origin (vdqvinh2004.github.io) is shared by every Pages site of the account: use only a GitHub download link.
      if (saved && Date.now() - saved.at < HOUR && /^https:\/\/github\.com\//.test(saved.url) && /^\d+\.\d+\.\d+$/.test(saved.version)) {
        apply(links, saved); return;
      }
    } catch {}
    try {
      const res = await fetch(`https://api.github.com/repos/${repo}/releases/latest`, {
        headers: { Accept: "application/vnd.github+json" },
      });
      if (!res.ok) return;
      const release = await res.json();
      const assets = release.assets || [];
      // The disk image opens on a drag-to-Applications window; the zip is the in-app updater's.
      const zip = assets.find((asset) => /-macos-arm64\.dmg$/.test(asset.name))
        || assets.find((asset) => /-macos-arm64\.zip$/.test(asset.name));
      const version = String(release.tag_name || "").replace(/^v/, "");
      if (!zip || !/^\d+\.\d+\.\d+$/.test(version)) return;
      const found = { url: zip.browser_download_url, version, at: Date.now() };
      apply(links, found);
      try { localStorage.setItem(key, JSON.stringify(found)); } catch {}
    } catch {
      // Offline or blocked: keep the release page link.
    }
  });
})();
