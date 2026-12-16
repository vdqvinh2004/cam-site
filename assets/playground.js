// The "Try it" demo on each app page. It imitates the app's visible behaviour with fixed sample data; nothing here
// reads the visitor's Mac, camera or files. Strings come from build.py through #pg-text.
(() => {
  const root = document.querySelector("[data-pg]");
  const source = document.getElementById("pg-text");
  if (!root || !source) return;
  const T = JSON.parse(source.textContent);
  const fill = (text, values) => text.replace(/\{(\w+)\}/g, (_, k) => values[k]);
  const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)");
  const locale = document.documentElement.lang === "vi" ? "vi-VN" : "en-US";

  // h("div", {class: "x", onclick: f}, child, ...): a small element builder.
  function h(tag, attrs, ...kids) {
    const node = tag === "svg" || attrs?.svg ? document.createElementNS("http://www.w3.org/2000/svg", tag) : document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (k === "svg" || v == null || v === false) continue;
      if (k.startsWith("on")) node.addEventListener(k.slice(2), v);
      else if (k === "html") node.innerHTML = v;
      else node.setAttribute(k, v === true ? "" : v);
    }
    node.append(...kids.flat(Infinity).filter((k) => k != null && k !== false));
    return node;
  }
  const icon = (paths, cls = "pg-ico") => h("svg", { class: cls, viewBox: "0 0 24 24", "aria-hidden": "true", html: paths });
  // Updates a container to match freshly built children, reusing the nodes already there (same position, tag and
  // data-key). Focus stays where it was and running animations keep going; a node's listeners are the ones it was
  // built with, so a listener must not depend on values that change for the same data-key.
  function morph(from, to) {
    for (const a of [...from.attributes]) if (!to.hasAttribute(a.name)) from.removeAttribute(a.name);
    for (const a of to.attributes) if (from.getAttribute(a.name) !== a.value) from.setAttribute(a.name, a.value);
    patch(from, [...to.childNodes]);
  }
  function patch(parent, kids) {
    const old = [...parent.childNodes];
    kids.forEach((k, i) => {
      const o = old[i];
      const same = o && o.nodeName === k.nodeName && (o.dataset?.key ?? null) === (k.dataset?.key ?? null);
      if (!same) { if (o) parent.replaceChild(k, o); else parent.appendChild(k); }
      else if (k.nodeType === Node.TEXT_NODE) { if (o.nodeValue !== k.nodeValue) o.nodeValue = k.nodeValue; }
      else morph(o, k);
    });
    for (const o of old.slice(kids.length)) o.remove();
  }
  const swap = (container, ...kids) => patch(container, kids.flat(Infinity).filter(Boolean));
  const chip = (key, label, pressed, onclick) =>
    h("button", { type: "button", class: "pg-chip", "data-key": key, "aria-pressed": pressed == null ? null : String(pressed), onclick }, label);
  const clock = (ms) => { const s = Math.max(0, Math.round(ms / 1000)); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`; };
  const ring = (value, color) =>
    h("span", { class: "pg-ring", style: `--v:${value};--c:${color}` }, h("b", null, String(Math.round(value))));

  const ICONS = {
    bolt: '<path d="M13 2 4.5 13.5H11L10 22l8.5-11.5H12z" fill="currentColor"/>',
    moon: '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z" fill="currentColor"/>',
    pods: '<path d="M7 4a3 3 0 0 0-3 3v1.5A2.5 2.5 0 0 0 6.5 11H7v8a1.5 1.5 0 0 0 3 0V7a3 3 0 0 0-3-3zm10 0a3 3 0 0 1 3 3v1.5a2.5 2.5 0 0 1-2.5 2.5H17v8a1.5 1.5 0 0 1-3 0V7a3 3 0 0 1 3-3z" fill="currentColor"/>',
    speaker: '<path d="M4 9h4l5-4v14l-5-4H4z" fill="currentColor"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    video: '<rect x="2" y="2" width="20" height="20" rx="5" fill="#34c759"/><path d="M6 8.5h7.5a1 1 0 0 1 1 1v5a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-5a1 1 0 0 1 1-1zm9.5 2.6 3.5-2.1v6l-3.5-2.1z" fill="#fff"/>',
    rec: '<circle cx="12" cy="12" r="8.5" fill="none" stroke="#ff453a" stroke-width="2.4"/><circle cx="12" cy="12" r="4.2" fill="#ff453a"/>',
    down: '<circle cx="12" cy="12" r="9" fill="none" stroke="#0a84ff" stroke-width="2"/><path d="M12 7v9m-4-4 4 4 4-4" fill="none" stroke="#0a84ff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    dot: '<circle cx="12" cy="12" r="5" fill="#ff9f0a"/>',
    prev: '<path d="M11 6v12L3 12zm9 0v12l-8-6z" fill="currentColor"/>',
    next: '<path d="M13 6v12l8-6zM4 6v12l8-6z" fill="currentColor"/>',
    play: '<path d="M7 4.5v15l12.5-7.5z" fill="currentColor"/>',
    pause: '<path d="M6 4.5h4v15H6zm8 0h4v15h-4z" fill="currentColor"/>',
    live: '<circle cx="12" cy="12" r="2.4" fill="#30d158"/><path d="M8 8a5.6 5.6 0 0 0 0 8m8-8a5.6 5.6 0 0 1 0 8M5.2 5.2a9.6 9.6 0 0 0 0 13.6m13.6-13.6a9.6 9.6 0 0 1 0 13.6" fill="none" stroke="#30d158" stroke-width="1.8" stroke-linecap="round"/>',
    laptop: '<path d="M5 6h14v9H5zM2.5 17.5h19" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
    check: '<circle cx="18" cy="16" r="4.5" fill="currentColor"/><path d="m16 16 1.4 1.4L20 14.8" fill="none" stroke="var(--pg-check, #fff)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
    zz: '<path d="M14 4h5l-5 6h5M17.5 12A7.5 7.5 0 1 1 9 4.5a6 6 0 0 0 8.5 7.5z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
    warn: '<path d="M12 3 2 20h20z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M12 9.5v5m0 2.6v.1" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    sync: '<path d="M19 12a7 7 0 0 1-12.2 4.7M5 12a7 7 0 0 1 12.2-4.7M17.5 3.5v4h-4M6.5 20.5v-4h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    timer: '<circle cx="12" cy="13" r="8" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 9v4l2.5 2.5M10 2.5h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    plug: '<path d="M9 3v5m6-5v5M6.5 8h11v3a5.5 5.5 0 0 1-11 0zM12 16.5V21" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
    cpu: '<rect x="6" y="6" width="12" height="12" rx="2" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M10 2.5v3m4-3v3m-4 13v3m4-3v3M2.5 10h3m-3 4h3m13-4h3m-3 4h3" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>',
    flame: '<path d="M12 21a6 6 0 0 0 6-6c0-4-3-6-4-10-2 2-3 4-3 6-1-1-1.5-2-1.5-3C7 10 6 12.5 6 15a6 6 0 0 0 6 6z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>',
    lock: '<rect x="5" y="10.5" width="14" height="10" rx="2.5" fill="currentColor"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5" fill="none" stroke="currentColor" stroke-width="2"/>',
    face: '<path d="M4 8V6a2 2 0 0 1 2-2h2m8 0h2a2 2 0 0 1 2 2v2M4 16v2a2 2 0 0 0 2 2h2m8 0h2a2 2 0 0 0 2-2v-2M9 9.5v1.5m6-1.5v1.5M12 9.5v3.5h-1M9.5 16a4 4 0 0 0 5 0" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
  };

  const demos = {
    // ---- CamNotch: the island, its bubble, notices and the expanded pages ----
    camnotch() {
      const ORDER = ["call", "recording", "music", "download", "event"];
      const since = {};               // activity -> start time
      const on = new Set(["music"]);  // what is running
      let notice = null, noticeTimer = 0, expanded = false, openedAt = 0, openHeight = 0, leaveTimer = 0, page = 0, playing = true, volume = 50, progress = 0;
      since.music = Date.now() - 74000;

      const island = h("div", { class: "pg-island" });
      const bubble = h("div", { class: "pg-bubble", "aria-hidden": "true" });
      const desk = h("div", { class: "pg-desk" }, h("div", { class: "pg-menubar", "aria-hidden": "true" }), island, bubble);
      const said = h("p", { class: "sr", "aria-live": "polite" });
      const actButtons = h("div", { class: "pg-chips" });
      const noticeButtons = h("div", { class: "pg-chips" },
        Object.entries(T.notices).map(([k, label]) => chip(`n-${k}`, label, null, () => showNotice(k))));
      root.append(desk,
        h("div", { class: "pg-controls" },
          h("div", { role: "group", "aria-label": T.acts_h }, h("h3", null, T.acts_h), actButtons),
          h("div", { role: "group", "aria-label": T.notices_h }, h("h3", null, T.notices_h), noticeButtons)), said);
      // A short grace before closing, so a pointer that slips past the edge does not close it.
      island.addEventListener("mouseenter", () => { clearTimeout(leaveTimer); setExpanded(true); });
      island.addEventListener("mouseleave", () => { clearTimeout(leaveTimer); leaveTimer = setTimeout(() => setExpanded(false), 300); });
      island.addEventListener("keydown", (e) => { if (e.key === "Escape" && expanded) { setExpanded(false); island.querySelector(".pg-island-toggle")?.focus(); } });

      const active = () => ORDER.filter((k) => on.has(k));
      function setExpanded(value) { if (expanded !== value) { expanded = value; page = 0; openHeight = 0; openedAt = value ? Date.now() : 0; render(); } }
      function toggle(k) {
        if (on.has(k)) on.delete(k); else { on.add(k); since[k] = Date.now(); if (k === "download") progress = 6; }
        said.textContent = on.has(k) ? T.acts[k] : "";
        render();
      }
      function showNotice(k) {
        if (k === "volume") volume = volume >= 100 ? 10 : volume + 10;
        notice = k; clearTimeout(noticeTimer);
        noticeTimer = setTimeout(() => { notice = null; render(); }, 2600);
        said.textContent = { power: T.power, airpods: T.airpods, volume: `${T.volume} ${volume}%`, focus: T.focus, finished: T.finished }[k];
        render();
      }
      // The compact face of one activity or notice: [leading, trailing].
      function compact(k) {
        const elapsed = (key, color) => h("span", { class: "pg-num", style: `color:${color}`, "data-since": key }, clock(Date.now() - since[key]));
        switch (k) {
          case "music": return [h("span", { class: "pg-art", "aria-hidden": "true" }), h("span", { class: `pg-wave${playing ? "" : " paused"}`, "aria-hidden": "true" }, h("i"), h("i"), h("i"), h("i"), h("i"))];
          case "call": return [h("span", { class: "pg-lead" }, icon(ICONS.video), T.facetime), elapsed("call", "#30d158")];
          case "recording": return [h("span", { class: "pg-lead" }, icon(ICONS.rec), T.recording), elapsed("recording", "#ff453a")];
          case "download": return [h("span", { class: "pg-lead pg-file" }, icon(ICONS.down), T.file), h("span", { "data-progress": "" }, ring(progress, "#0a84ff"))];
          case "event": return [h("span", { class: "pg-lead" }, icon(ICONS.dot), T.event), h("span", { class: "pg-num", style: "color:#ff9f0a" }, fill(T.left, { n: 20 }))];
          case "power": return [h("span", { class: "pg-lead" }, icon(ICONS.bolt, "pg-ico green"), T.power), ring(64, "#30d158")];
          case "airpods": return [h("span", { class: "pg-lead" }, icon(ICONS.pods), T.airpods), ring(76, "#30d158")];
          case "focus": return [h("span", { class: "pg-lead" }, icon(ICONS.moon, "pg-ico indigo"), T.focus), h("span", { class: "pg-num", style: "color:#7d7aff" }, T.on)];
          case "finished": return [h("span", { class: "pg-lead pg-file" }, icon(ICONS.down), T.finished), h("span", { class: "pg-num", style: "color:#0a84ff" }, "✓")];
          case "volume": return [h("span", { class: "pg-lead" }, icon(ICONS.speaker)),
            h("span", { class: "pg-level" }, h("span", { class: "pg-bar" }, h("span", { style: `width:${volume}%` })), h("span", { class: "pg-num" }, `${volume}%`))];
        }
        return [null, null];
      }
      function livePage(list) {
        const row = (k) => {
          const [glyph, title, sub, value] = {
            call: [ICONS.video, T.facetime, T.video_call, h("span", { class: "pg-num", style: "color:#30d158", "data-since": "call" }, clock(Date.now() - since.call))],
            recording: [ICONS.rec, T.recording, fill(T.started, { t: new Date(since.recording).toLocaleTimeString(locale, { hour: "2-digit", minute: "2-digit" }) }),
              h("span", { class: "pg-num", style: "color:#ff453a", "data-since": "recording" }, clock(Date.now() - since.recording))],
            download: [ICONS.down, T.file, T.downloading, h("span", { class: "pg-num", style: "color:#0a84ff", "data-percent": "" }, `${Math.round(progress)}%`)],
          }[k];
          return h("li", null, icon(glyph), h("span", null, h("b", null, title), h("small", null, sub)), value);
        };
        return h("div", { class: "pg-page" }, h("p", { class: "pg-page-h" }, icon(ICONS.live), T.live), h("ul", { class: "pg-live" }, list.map(row)));
      }
      function musicPage() {
        const btn = (key, glyph, label, onclick, big) => h("button", { type: "button", class: `pg-media${big ? " big" : ""}`, "data-key": key, "aria-label": label, title: label, onclick }, icon(glyph));
        const elapsed = Math.min(Date.now() - since.music, 214000);
        return h("div", { class: "pg-page pg-music" },
          h("div", { class: "pg-music-row" }, h("span", { class: "pg-art big", "aria-hidden": "true" }),
            h("span", { class: "pg-track" }, h("b", null, T.track), h("small", null, T.artist)),
            h("span", { class: "pg-media-row" },
              btn("prev", ICONS.prev, T.prev, () => { since.music = Date.now(); render(); }),
              btn("play", playing ? ICONS.pause : ICONS.play, playing ? T.pause : T.play, () => {
                if (playing) since.pausedAt = Date.now(); else since.music += Date.now() - (since.pausedAt || Date.now());
                playing = !playing; render();
              }, true),
              btn("next", ICONS.next, T.next, () => { since.music = Date.now(); render(); }))),
          h("div", { class: "pg-scrub" }, h("span", { class: "pg-num", "data-music": "elapsed" }, clock(elapsed)),
            h("span", { class: "pg-bar" }, h("span", { "data-music": "bar", style: `width:${(elapsed / 214000) * 100}%` })),
            h("span", { class: "pg-num" }, "3:34")));
      }
      function eventPage() {
        const now = new Date(), start = new Date(now - 15 * 60000), end = new Date(+now + 20 * 60000);
        const hm = (d) => d.toLocaleTimeString(locale, { hour: "2-digit", minute: "2-digit" });
        return h("div", { class: "pg-page pg-event" }, h("p", { class: "pg-page-h" }, icon(ICONS.dot), T.calendar),
          h("div", { class: "pg-event-row" }, h("span", { class: "pg-event-bar" }),
            h("span", null, h("b", null, T.event), h("small", null, `${hm(start)} – ${hm(end)}`)),
            h("span", { class: "pg-num", style: "color:#ff9f0a" }, fill(T.left, { n: 20 })),
            h("button", { type: "button", class: "pg-pill", "data-key": "cal" }, T.open_cal)));
      }
      // Open, the island is as tall as its tallest page so far: it grows to fit but never shrinks under the pointer
      // (a shorter page would leave the pointer outside and close it). The explicit height lets the change animate.
      function fitHeight() {
        if (expanded) openHeight = Math.max(openHeight, island.querySelector(".pg-island-body").scrollHeight);
        island.style.height = expanded ? `${openHeight}px` : "";
      }
      function render() {
        const list = active();
        swap(actButtons, ORDER.map((k) => chip(`a-${k}`, T.acts[k], on.has(k), () => toggle(k))));
        // Pages when open: music, the live list (call, recording, download), the event.
        const live = list.filter((k) => ["call", "recording", "download"].includes(k));
        const pages = [on.has("music") && musicPage, live.length && (() => livePage(live)), on.has("event") && eventPage].filter(Boolean);
        page = Math.min(page, Math.max(pages.length - 1, 0));
        let face = "idle", body = [];
        if (expanded) {
          face = "open";
          body = [pages.length ? pages[page]() : h("div", { class: "pg-page pg-empty" }, h("b", null, T.nothing), h("small", null, T.nothing_d))];
          if (pages.length > 1) body.push(h("div", { class: "pg-dots" }, pages.map((_, i) =>
            h("button", { type: "button", "data-key": `p${i}`, "aria-label": fill(T.page, { n: i + 1 }), "aria-current": i === page ? "true" : null, onclick: () => { page = i; render(); } }))));
        } else if (notice || list.length) {
          face = notice === "volume" ? "level" : "compact";
          const [lead, trail] = compact(notice || list[0]);
          body = [h("span", { class: "pg-side" }, lead), h("span", { class: "pg-gap" }), h("span", { class: "pg-side end" }, trail)];
        }
        island.className = `pg-island ${face}`;
        swap(island,
          h("button", { type: "button", class: "pg-island-toggle", "data-key": "island", "aria-expanded": String(expanded), "aria-label": expanded ? T.close : T.toggle,
            onclick: () => { if (!(expanded && Date.now() - openedAt < 600)) setExpanded(!expanded); } }),
          h("div", { class: "pg-island-body" }, body));
        fitHeight();
        // The bubble holds the next activity while the island is closed; +N counts the rest.
        const second = !expanded && !notice ? list[1] : null;
        bubble.className = `pg-bubble${second ? " show" : ""}`;
        swap(bubble, second ? h("span", { class: "pg-bubble-in" },
          second === "music" ? h("span", { class: "pg-art" }) : icon({ call: ICONS.video, recording: ICONS.rec, download: ICONS.down, event: ICONS.dot }[second]),
          list.length > 2 ? h("b", null, `+${list.length - 2}`) : null) : "");
      }
      // Clocks and the download move once a second without redrawing (redrawing would restart the animations).
      setInterval(() => {
        root.querySelectorAll("[data-since]").forEach((n) => { n.textContent = clock(Date.now() - since[n.dataset.since]); });
        if (on.has("music") && playing) {
          const e = Math.min(Date.now() - since.music, 214000);
          root.querySelectorAll('[data-music="elapsed"]').forEach((n) => { n.textContent = clock(e); });
          root.querySelectorAll('[data-music="bar"]').forEach((n) => { n.style.width = `${(e / 214000) * 100}%`; });
        }
        if (on.has("download")) {
          progress = Math.min(100, progress + 4);
          root.querySelectorAll("[data-progress]").forEach((n) => n.replaceChildren(ring(progress, "#0a84ff")));
          root.querySelectorAll("[data-percent]").forEach((n) => { n.textContent = `${progress}%`; });
          if (progress >= 100) { on.delete("download"); showNotice("finished"); }
        }
      }, 1000);
      render();
      // The body is measured mid-animation, while the island still widens; measure again whenever its size changes.
      new ResizeObserver(fitHeight).observe(island.querySelector(".pg-island-body"));
    },

    // ---- CamLid: a Mac with a lid, the Dashboard and the decision it leads to ----
    camlid() {
      const s = { session: null, working: false, lidClosed: false, charger: true, hot: false, graceEnd: 0, stopped: null, refused: false, ended: false };
      const GRACE = 12000; // the 2-minute Sleep when done, counted 10x faster

      const screen = h("div", { class: "pg-screen" });
      const mac = h("div", { class: "pg-mac", role: "img" },
        h("div", { class: "pg-lid" }, h("div", { class: "pg-lid-front" }, screen), h("div", { class: "pg-lid-back" })), h("div", { class: "pg-base" }));
      const verdict = h("p", { class: "pg-verdict", "aria-live": "polite" });
      const dash = h("div", { class: "pg-dash", role: "group", "aria-label": T.dashboard });
      const controls = h("div", { class: "pg-chips" });
      root.append(h("div", { class: "pg-stage" }, h("div", { class: "pg-mac-col" }, mac, verdict), dash),
        h("div", { class: "pg-controls" }, h("div", { role: "group", "aria-label": T.controls }, h("h3", null, T.controls), controls)));

      const state = () => {
        if (s.stopped) return "stopped";
        if (s.session === "timed") return "protected";
        if (s.session === "auto") return s.working ? "protected" : s.graceEnd > Date.now() ? "grace" : "waiting";
        return "ready";
      };
      const awakeHeld = () => ["protected", "grace"].includes(state());
      function safety() {
        if (!s.session) return;
        if (!s.charger) { s.session = null; s.graceEnd = 0; s.stopped = "unplugged"; }
        else if (s.hot && s.lidClosed) { s.session = null; s.graceEnd = 0; s.stopped = "heat"; }
      }
      function start(mode) {
        s.refused = false; s.ended = false;
        if (s.session === mode) { s.session = null; s.graceEnd = 0; render(); return; } // clicking it again stops it
        if (!s.charger) { s.refused = true; render(); return; }
        s.session = mode; s.stopped = null; s.graceEnd = 0; safety(); render();
      }
      function act(change) { change(); s.refused = false; safety(); render(); }
      function reason() {
        const st = state(), closed = s.lidClosed ? "closed" : "open";
        if (s.refused) return T.why.refused;
        if (st === "stopped") return T.why[s.stopped];
        if (st === "grace") return fill(T.why.grace, { t: clock((s.graceEnd - Date.now()) * 10) });
        if (s.session === "timed") return T.why.timed;
        if (st === "protected") return T.why[`work_${closed}`];
        if (st === "waiting") return T.why[`wait_${closed}`];
        return T.why[`${s.ended ? "ended" : "none"}_${closed}`];
      }
      function render() {
        const st = state();
        const asleep = s.lidClosed && !awakeHeld();
        mac.className = `pg-mac${s.lidClosed ? " closed" : ""}${asleep ? " asleep" : ""}`;
        mac.setAttribute("aria-label", `${T.mac}: ${s.lidClosed ? T.closed : T.open}, ${asleep ? T.asleep : T.awake}`);
        swap(screen, h("div", { class: "pg-term", "aria-hidden": "true" },
          h("p", null, h("b", null, "claude"), " ", s.working ? "› Refactoring the auth middleware…" : "› Ready"),
          s.working ? h("p", { class: "pg-spin" }, "✻ Working") : h("p", { class: "pg-muted" }, "$ _")));
        verdict.className = `pg-verdict ${asleep ? "asleep" : "awake"}`;
        verdict.replaceChildren(h("b", null, icon(asleep ? ICONS.zz : ICONS.laptop), asleep ? T.asleep : T.awake), h("span", { "data-reason": "" }, reason()));

        const head = { ready: [ICONS.laptop, T.ready], waiting: [ICONS.laptop, T.waiting], protected: [ICONS.laptop + ICONS.check, T.protected],
          grace: [ICONS.zz, T.grace], stopped: [ICONS.warn, T.stopped] }[st];
        // The Dashboard opens from the menu bar, which is out of reach with the lid closed.
        const mode = (key, glyph, label) => h("button", { type: "button", class: "pg-mode", "data-key": key, "aria-pressed": String(s.session === key),
          disabled: s.lidClosed, onclick: () => start(key) }, icon(glyph), label);
        const temp = s.hot ? "45.2°C" : "31.4°C";
        swap(dash,
          h("div", { class: `pg-dash-head tone-${st}` }, icon(head[0]), h("b", null, head[1])),
          h("div", { class: "pg-modes" }, mode("auto", ICONS.sync, T.auto), mode("timed", ICONS.timer, T.timed),
            s.lidClosed ? h("p", { class: "pg-dash-note" }, T.dash_closed) : null),
          s.session === "auto" ? h("div", { class: "pg-dash-row" }, icon(ICONS.zz), h("span", null, T.sleep_done),
            h("span", { class: "pg-pop", "data-grace": "" }, st === "grace" ? fill(T.in, { t: clock((s.graceEnd - Date.now()) * 10) }) : T.after)) : null,
          h("div", { class: "pg-dash-chips" },
            h("span", null, icon(ICONS.plug), `82% · ${temp}`, s.charger ? null : h("i", { class: "pg-warn-dot", title: T.unplug })),
            h("span", null, icon(ICONS.cpu), s.working ? "64%" : "9%"), h("span", null, icon(ICONS.flame), s.working ? "52.0°C" : "41.5°C"),
            h("span", null, icon(ICONS.laptop), s.lidClosed ? T.closed : T.open)),
          h("div", { class: "pg-agents" }, h("span", { class: `pg-agent${s.working ? " on" : ""}` },
            h("span", { class: "pg-agent-ico", "aria-hidden": "true" }, "✻"), h("b", null, "Claude Code"), h("small", null, s.working ? T.working : T.idle))));
        const work = chip("work", s.working ? T.agent_stop : T.agent_start, null, () => act(() => {
            if (s.working && s.session === "auto") s.graceEnd = Date.now() + GRACE;
            s.working = !s.working; s.ended = false; if (s.working) s.graceEnd = 0;
          }));
        work.disabled = asleep && !s.working; // a sleeping Mac runs nothing
        swap(controls, work,
          chip("lid", s.lidClosed ? T.lid_open : T.lid_close, null, () => act(() => { s.lidClosed = !s.lidClosed; })),
          chip("power", s.charger ? T.unplug : T.plug, null, () => act(() => { s.charger = !s.charger; })),
          chip("heat", s.hot ? T.cool : T.heat, null, () => act(() => { s.hot = !s.hot; })));
      }
      setInterval(() => {
        if (s.graceEnd && s.graceEnd <= Date.now()) { s.graceEnd = 0; if (s.session === "auto" && !s.working) { s.session = null; s.ended = true; } render(); return; }
        if (s.graceEnd) {
          root.querySelectorAll("[data-grace]").forEach((n) => { n.textContent = fill(T.in, { t: clock((s.graceEnd - Date.now()) * 10) }); });
          root.querySelectorAll("[data-reason]").forEach((n) => { n.textContent = reason(); });
        }
      }, 250);
      render();
    },

    // ---- CamFace: the Lock Screen, a scan and the safety pause ----
    camface() {
      const s = { who: "you", phase: "asleep", frame: 0, fails: 0, paused: null, message: T.asleep };
      let timers = [];
      const later = (ms, f) => timers.push(setTimeout(f, reduceMotion.matches ? Math.min(ms, 150) : ms));
      const stop = () => { timers.forEach(clearTimeout); timers = []; };

      const lock = h("div", { class: "pg-lock" });
      const said = h("p", { class: "sr", "aria-live": "polite" });
      const who = h("div", { class: "pg-chips" });
      const actions = h("div", { class: "pg-chips" });
      root.append(lock, h("div", { class: "pg-controls" },
        h("div", { role: "group", "aria-label": T.who_h }, h("h3", null, T.who_h), who),
        h("div", { role: "group", "aria-label": T.actions_h }, h("h3", null, T.actions_h), actions)), said);

      function say(text, phase) { s.message = text; if (phase) s.phase = phase; said.textContent = text; render(); }
      function wake() {
        stop();
        if (s.phase === "unlocked") return;
        if (s.paused) { say(T[`paused_${s.paused}`], "locked"); return; }
        say(T.scanning, "scanning");
        if (s.who === "nobody") { later(1600, () => say(T.no_face, "locked")); return; }
        if (s.who === "you") {
          [1, 2, 3].forEach((n) => later(500 + n * 450, () => { s.frame = n; say(fill(T.frame, { n })); }));
          later(2300, () => say(T.blink));
          later(3300, () => say(T.typing, "typing"));
          later(4500, () => { s.fails = 0; say(T.unlocked, "unlocked"); });
          return;
        }
        later(1700, () => {
          s.fails += 1;
          if (s.fails >= 3) { s.paused = "fail"; say(T.paused_fail, "locked"); }
          else say(fill(T[s.who], { n: s.fails }), "locked");
        });
      }
      function render() {
        const time = new Date().toLocaleTimeString(locale, { hour: "numeric", minute: "2-digit" }).replace(/\s?[AP]M$/i, "");
        const date = new Date().toLocaleDateString(locale, { weekday: "long", day: "numeric", month: "long" });
        lock.className = `pg-lock ${s.phase}`;
        swap(lock,
          h("div", { class: "pg-lock-top" }, h("small", null, date), h("b", { class: "pg-lock-time" }, time)),
          s.phase === "unlocked"
            ? h("div", { class: "pg-desktop" }, icon(ICONS.face, "pg-ico big"), h("b", null, T.unlocked), s.message === T.unlocked ? null : h("small", null, s.message))
            : h("div", { class: "pg-lock-user" },
              h("span", { class: `pg-avatar${s.phase === "scanning" ? " scan" : ""}` }, icon(ICONS.face, "pg-ico big")),
              h("b", null, T.user),
              h("span", { class: `pg-pass${s.phase === "typing" ? " typing" : ""}` }, s.phase === "typing" ? "••••••••" : T.enter),
              h("p", { class: "pg-lock-msg" }, s.message)));
        swap(who, Object.entries(T.who).map(([k, label]) => chip(`w-${k}`, label, s.who === k, () => { s.who = k; render(); })));
        swap(actions,
          s.phase === "unlocked"
            ? chip("lock", T.lock, null, () => { stop(); s.frame = 0; say(T.asleep, "asleep"); })
            : chip("wake", T.wake, null, wake),
          s.phase !== "unlocked" && s.phase !== "asleep" && chip("type", T.type, null, () => { stop(); s.paused = null; s.fails = 0; say(T.by_password, "unlocked"); }),
          chip("restart", T.restart, null, () => { stop(); s.paused = "restart"; s.fails = 0; say(T.paused_restart, "locked"); }));
      }
      setInterval(() => { if (!timers.length || s.phase === "unlocked" || s.phase === "locked") render(); }, 30000);
      render();
    },
  };

  demos[root.dataset.pg]?.();
})();
