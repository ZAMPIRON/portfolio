// Music portfolio page: everything is built from window.MUSIC (js/music-data.js)
(() => {
  document.getElementById("year").textContent = new Date().getFullYear();

  const data = window.MUSIC;
  if (!data) return;

  // Timeline runs from the newest performance back to the first one
  data.events.sort((a, b) => b.date.localeCompare(a.date));
  document.getElementById("timeline-year").textContent = new Date().getFullYear();

  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const MONTHS_LONG = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  const parseDate = (d) => { const [y, m, day] = d.split("-").map(Number); return { y, m: m - 1, day }; };
  const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---------- Hero: stats + background loop ----------
  const allItems = data.events.flatMap((ev) => ev.items.map((it) => ({ ...it, ev })));
  const nVideos = allItems.filter((it) => it.type === "video").length;
  const nPhotos = allItems.length - nVideos;
  const years = data.events.map((e) => parseDate(e.date).y);
  document.getElementById("mp-stats").innerHTML = [
    [`${Math.min(...years)}–${Math.max(...years)}`, "on stage"],
    [data.events.length, "filmed performances"],
    [nVideos, "videos"],
    [nPhotos, "photos"],
  ].map(([n, l]) => `<li><strong>${n}</strong><span>${l}</span></li>`).join("");

  const f = data.featured;
  const heroBg = document.getElementById("hero-bg");
  heroBg.poster = f.poster;
  if (!reduceMotion) {
    heroBg.src = f.loop;
    heroBg.play().catch(() => {});
  }

  // ---------- Featured ----------
  const fd = parseDate(f.date);
  const fv = document.getElementById("featured-video");
  fv.src = f.src;
  fv.poster = f.poster;
  document.getElementById("featured-title").textContent = f.title;
  document.getElementById("featured-work").textContent = f.work;
  document.getElementById("featured-meta").innerHTML = [f.instrument, data.groups[f.group], `${MONTHS_LONG[fd.m]} ${fd.y}`]
    .map((t) => `<li>${esc(t)}</li>`).join("");
  document.getElementById("featured-body").innerHTML = f.text.map((p) => `<p>${esc(p)}</p>`).join("");

  // ---------- My arrangement ----------
  const ar = data.arrangement;
  const av = document.getElementById("arr-video");
  if (ar && av) {
    const ad = parseDate(ar.date);
    av.src = ar.src;
    av.poster = ar.poster;
    document.getElementById("arr-title").textContent = ar.title;
    document.getElementById("arr-work").textContent = ar.work;
    const amins = `${Math.floor(ar.duration / 60)}:${String(ar.duration % 60).padStart(2, "0")} · full performance`;
    document.getElementById("arr-meta").innerHTML = [data.groups[ar.group], `${MONTHS_LONG[ad.m]} ${ad.y}`, amins]
      .map((t) => `<li>${esc(t)}</li>`).join("");
    document.getElementById("arr-body").innerHTML = ar.text.map((p) => `<p>${esc(p)}</p>`).join("");
    document.getElementById("arr-parts").innerHTML = ar.parts
      .map((p) => `<li><strong>${esc(p.part)}</strong><span>${esc(p.role)}</span></li>`).join("");
    av.addEventListener("play", () => fv.pause());
    fv.addEventListener("play", () => av.pause());
  }

  // ---------- Orchestra spotlight ----------
  const sp = data.spotlight;
  const sv = document.getElementById("spot-video");
  if (sp) {
    const sd = parseDate(sp.date);
    const mins = sp.duration ? `${Math.floor(sp.duration / 60)}:${String(sp.duration % 60).padStart(2, "0")} · full performance` : "";
    sv.src = sp.src;
    sv.poster = sp.poster;
    document.getElementById("spot-eyebrow").textContent = sp.eyebrow;
    document.getElementById("spot-title").textContent = sp.title;
    document.getElementById("spot-work").textContent = sp.work || "";
    document.getElementById("spot-meta").innerHTML = [`${MONTHS_LONG[sd.m]} ${sd.y}`, mins]
      .filter(Boolean).map((t) => `<li>${esc(t)}</li>`).join("");
    document.getElementById("spot-body").innerHTML = sp.text.map((p) => `<p>${esc(p)}</p>`).join("");
    // only one of the two big players plays at a time
    sv.addEventListener("play", () => { fv.pause(); if (av) av.pause(); });
    if (av) av.addEventListener("play", () => sv.pause());
    fv.addEventListener("play", () => sv.pause());
  } else {
    document.getElementById("orchestra").hidden = true;
  }

  // ---------- Filters ----------
  const groupsUsed = Object.keys(data.groups).filter((g) => data.events.some((e) => e.group === g));
  const filters = document.getElementById("mp-filters");
  filters.innerHTML =
    `<button class="mp-filter" type="button" data-group="all" aria-pressed="true">All</button>` +
    groupsUsed.map((g) => {
      const n = data.events.filter((e) => e.group === g).length;
      return `<button class="mp-filter" type="button" data-group="${g}" aria-pressed="false"><i class="mp-dot mp-g-${g}"></i>${esc(data.groups[g])} <small>${n}</small></button>`;
    }).join("");

  // ---------- Timeline ----------
  const list = document.getElementById("mp-events");
  let flatIndex = 0;
  let lastYear = null;
  const html = [];

  data.events.forEach((ev) => {
    const d = parseDate(ev.date);
    if (d.y !== lastYear) {
      html.push(`<div class="mp-year" data-year="${d.y}"><span>${d.y}</span></div>`);
      lastYear = d.y;
    }
    const tiles = ev.items.map((it) => {
      const i = flatIndex++;
      const isVideo = it.type === "video";
      const img = isVideo ? it.poster : it.thumb;
      const badge = it.featured ? `<span class="mp-badge mp-badge-star">★ Featured</span>`
        : isVideo && it.clip ? `<span class="mp-badge">Highlight</span>` : "";
      return `<figure class="mp-tile${it.h > it.w ? " is-tall" : ""}">
          <button type="button" class="mp-tile-media" data-i="${i}" aria-label="${isVideo ? "Play video" : "Open photo"}: ${esc(it.caption)}">
            <img src="${esc(img)}" alt="${esc(it.caption)}" loading="lazy" decoding="async" width="${it.w}" height="${it.h}">
            ${isVideo ? '<span class="mp-play" aria-hidden="true"></span>' : ""}
            ${badge}
          </button>
          <figcaption>${esc(it.caption)}</figcaption>
        </figure>`;
    }).join("");

    html.push(`<article class="mp-event" data-group="${ev.group}">
        <div class="mp-when">
          <time datetime="${ev.date}"><span class="mp-day">${d.day}</span> ${MONTHS[d.m]}</time>
        </div>
        <div class="mp-body">
          <p class="mp-group"><i class="mp-dot mp-g-${ev.group}"></i>${esc(data.groups[ev.group])}</p>
          <h3>${esc(ev.title)}</h3>
          <p class="mp-text">${esc(ev.text)}</p>
          <div class="mp-grid">${tiles}</div>
        </div>
      </article>`);
  });
  list.innerHTML = html.join("");

  // Reveal on scroll
  const events = [...list.querySelectorAll(".mp-event, .mp-year")];
  if ("IntersectionObserver" in window && !reduceMotion) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    events.forEach((el) => { el.classList.add("reveal"); io.observe(el); });
  }

  // Missing image -> neutral placeholder instead of a broken icon
  list.querySelectorAll("img").forEach((img) => img.addEventListener("error", () => img.classList.add("is-missing")));

  // Filter behaviour
  let visible = allItems.map((_, i) => i);
  filters.addEventListener("click", (e) => {
    const btn = e.target.closest(".mp-filter");
    if (!btn) return;
    const g = btn.dataset.group;
    filters.querySelectorAll(".mp-filter").forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
    list.querySelectorAll(".mp-event").forEach((el) => { el.hidden = g !== "all" && el.dataset.group !== g; });
    // hide year markers with no visible events after them
    list.querySelectorAll(".mp-year").forEach((y) => {
      let n = y.nextElementSibling, any = false;
      while (n && !n.classList.contains("mp-year")) { if (!n.hidden) any = true; n = n.nextElementSibling; }
      y.hidden = !any;
    });
    visible = allItems.map((it, i) => (g === "all" || it.ev.group === g ? i : -1)).filter((i) => i >= 0);
    document.getElementById("timeline").scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth" });
  });

  // ---------- Lightbox ----------
  const lb = document.getElementById("lightbox");
  const stage = lb.querySelector(".lightbox-stage");
  const info = lb.querySelector(".lightbox-info");
  let current = -1;
  let playlist = visible; // what the arrows walk through
  let lastFocus = null;

  function render() {
    const it = allItems[current];
    stage.innerHTML = "";
    if (it.type === "photo") {
      const img = document.createElement("img");
      img.src = it.src;
      img.alt = it.caption;
      stage.appendChild(img);
    } else {
      const v = document.createElement("video");
      v.src = it.src;
      v.poster = it.poster;
      v.controls = true;
      v.autoplay = true;
      v.playsInline = true;
      stage.appendChild(v);
    }
    const d = parseDate(it.ev.date);
    const pos = playlist.indexOf(current) + 1;
    info.innerHTML = `${esc(it.caption)}<small>${esc(it.ev.title)} · ${MONTHS_LONG[d.m]} ${d.day}, ${d.y} · ${pos} / ${playlist.length}</small>`;
  }

  function openAt(i, seq = visible) {
    lastFocus = document.activeElement;
    playlist = seq;
    current = i;
    fv.pause();
    sv.pause();
    if (av) av.pause();
    render();
    lb.hidden = false;
    document.body.style.overflow = "hidden";
    lb.querySelector(".lightbox-close").focus();
  }

  function close() {
    lb.hidden = true;
    stage.innerHTML = "";
    document.body.style.overflow = "";
    if (lastFocus) lastFocus.focus();
  }

  // ---------- Best moments (open in the lightbox; arrows move between them) ----------
  const bestGrid = document.getElementById("best-grid");
  const best = (data.best || []).map((b) => ({ ...b, i: allItems.findIndex((it) => it.src === b.src) })).filter((b) => b.i >= 0);
  bestGrid.innerHTML = best.map((b) => {
    const it = allItems[b.i];
    const d = parseDate(it.ev.date);
    return `<figure class="mp-best-card">
        <button type="button" class="mp-tile-media" data-i="${b.i}" aria-label="Play video: ${esc(b.title)}">
          <img src="${esc(it.poster)}" alt="" decoding="async" width="${it.w}" height="${it.h}">
          <span class="mp-play" aria-hidden="true"></span>
        </button>
        <figcaption>
          <span class="mp-best-role">${esc(b.role)}</span>
          <strong>${esc(b.title)}</strong>
          <em>${esc(b.work)}</em>
          <p>${esc(b.text)}</p>
          <small>${MONTHS_LONG[d.m]} ${d.y}</small>
        </figcaption>
      </figure>`;
  }).join("");
  bestGrid.addEventListener("click", (e) => {
    const b = e.target.closest(".mp-tile-media");
    if (b) openAt(Number(b.dataset.i), best.map((x) => x.i));
  });

  function step(dir) {
    if (playlist.length < 2) return;
    const pos = playlist.indexOf(current);
    current = playlist[(pos + dir + playlist.length) % playlist.length];
    render();
  }

  list.addEventListener("click", (e) => {
    const b = e.target.closest(".mp-tile-media");
    if (b) openAt(Number(b.dataset.i));
  });
  lb.querySelector(".lightbox-close").addEventListener("click", close);
  lb.querySelector(".lightbox-prev").addEventListener("click", (e) => { e.stopPropagation(); step(-1); });
  lb.querySelector(".lightbox-next").addEventListener("click", (e) => { e.stopPropagation(); step(1); });
  lb.addEventListener("click", (e) => { if (e.target === lb) close(); });
  document.addEventListener("keydown", (e) => {
    if (lb.hidden) return;
    if (e.key === "Escape") close();
    if (e.key === "ArrowLeft") step(-1);
    if (e.key === "ArrowRight") step(1);
  });

  let touchX = null;
  stage.addEventListener("touchstart", (e) => { touchX = e.touches[0].clientX; }, { passive: true });
  stage.addEventListener("touchend", (e) => {
    if (touchX === null || allItems[current].type !== "photo") return;
    const dx = e.changedTouches[0].clientX - touchX;
    if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1);
    touchX = null;
  });
})();
