// Points each download button at the newest release's zip and shows its version. Without JavaScript, or when
// GitHub's API is unreachable or rate-limited (60 requests an hour per visitor), the button keeps its
// /releases/latest link, which works the same with one more click.
(() => {
  const buttons = document.querySelectorAll("a[data-repo]");
  const byRepo = {};
  buttons.forEach((a) => (byRepo[a.dataset.repo] ||= []).push(a));
  Object.entries(byRepo).forEach(async ([repo, links]) => {
    try {
      const res = await fetch(`https://api.github.com/repos/${repo}/releases/latest`, {
        headers: { Accept: "application/vnd.github+json" },
      });
      if (!res.ok) return;
      const release = await res.json();
      const zip = (release.assets || []).find((asset) => /-macos-arm64\.zip$/.test(asset.name));
      const version = String(release.tag_name || "").replace(/^v/, "");
      if (!zip || !/^\d+\.\d+\.\d+$/.test(version)) return;
      links.forEach((a) => {
        a.href = zip.browser_download_url;
        const label = a.querySelector("[data-version]");
        if (label) label.textContent = version;
      });
    } catch {
      // Offline or blocked: keep the release page link.
    }
  });
})();
