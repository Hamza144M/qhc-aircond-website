/* QHC site interactions: nav, reveal, counters, sliders, map, gallery, form */
(function () {
  var WA = "601121194462";
  var doc = document.documentElement;
  doc.classList.add("js");

  /* sticky nav + back to top */
  var nav = document.querySelector(".nav");
  var top = document.querySelector(".f-top");
  function onScroll() {
    var y = window.scrollY || 0;
    if (nav) nav.classList.toggle("solid", y > 30 || document.body.classList.contains("menu-open"));
    if (top) top.classList.toggle("show", y > 600);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  if (top) top.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });

  /* mobile menu */
  var burger = document.querySelector(".burger");
  var drawer = document.querySelector(".drawer");
  if (burger && drawer) {
    burger.addEventListener("click", function () {
      var open = !drawer.classList.contains("open");
      drawer.classList.toggle("open", open);
      document.body.classList.toggle("menu-open", open);
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
      onScroll();
    });
    drawer.addEventListener("click", function (e) {
      if (e.target.closest("a")) { drawer.classList.remove("open"); document.body.classList.remove("menu-open"); document.body.style.overflow = ""; burger.setAttribute("aria-expanded", "false"); }
    });
  }

  /* scroll reveal + counters */
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function count(el) {
    var end = +el.getAttribute("data-count");
    if (reduce) { el.textContent = end; return; }
    var t0 = null, dur = 1600;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / dur);
      el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var revealEls = document.querySelectorAll(".rv");
  var counters = document.querySelectorAll("[data-count]");
  if ("IntersectionObserver" in window) {
    var revealObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); revealObs.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    revealEls.forEach(function (el) { revealObs.observe(el); });
    var countObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { count(en.target); countObs.unobserve(en.target); }
      });
    }, { threshold: 0.4 });
    counters.forEach(function (el) { countObs.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("in"); });
    counters.forEach(function (el) { el.textContent = el.getAttribute("data-count"); });
  }

  /* before / after slider */
  document.querySelectorAll(".ba").forEach(function (ba) {
    var input = ba.querySelector("input");
    function set(v) { ba.style.setProperty("--pos", v + "%"); }
    input.addEventListener("input", function () { set(input.value); });
    set(input.value);
  });
  document.querySelectorAll("[data-ba-src]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var ba = document.querySelector(".ba");
      var parts = btn.getAttribute("data-ba-src").split("|");
      ba.querySelector(".before").src = parts[0];
      ba.querySelector(".after").src = parts[1];
      document.querySelectorAll("[data-ba-src]").forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
    });
  });

  /* carousels */
  document.querySelectorAll(".car").forEach(function (car) {
    var track = car.querySelector(".car-track");
    function go(dir) {
      var item = track.querySelector(".car-item");
      var w = item ? item.getBoundingClientRect().width + 14 : 300;
      track.scrollBy({ left: dir * w, behavior: "smooth" });
    }
    var prev = car.querySelector("[data-prev]"), next = car.querySelector("[data-next]");
    if (prev) prev.addEventListener("click", function () { go(-1); });
    if (next) next.addEventListener("click", function () { go(1); });
    track.setAttribute("tabindex", "0");
    track.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); go(1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); go(-1); }
    });
  });

  /* review carousel: advances one card at a time, pauses on hover/focus/touch */
  document.querySelectorAll(".rvcar").forEach(function (car) {
    var track = car.querySelector(".rvcar-track");
    function step() { var it = track.querySelector(".rvcar-item"); return it ? it.getBoundingClientRect().width + 20 : 320; }
    function go(dir) {
      var max = track.scrollWidth - track.clientWidth - 4;
      if (dir > 0 && track.scrollLeft >= max) track.scrollTo({ left: 0, behavior: "smooth" });
      else track.scrollBy({ left: dir * step(), behavior: "smooth" });
    }
    var prev = car.querySelector("[data-prev]"), next = car.querySelector("[data-next]");
    if (prev) prev.addEventListener("click", function () { go(-1); });
    if (next) next.addEventListener("click", function () { go(1); });
    track.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); go(1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); go(-1); }
    });
    if (!car.hasAttribute("data-autoplay") || reduce) return;
    var paused = false, visible = false;
    ["mouseenter", "focusin", "touchstart"].forEach(function (ev) { car.addEventListener(ev, function () { paused = true; }, { passive: true }); });
    ["mouseleave", "focusout"].forEach(function (ev) { car.addEventListener(ev, function () { paused = false; }); });
    if ("IntersectionObserver" in window) new IntersectionObserver(function (en) { visible = en[0].isIntersecting; }).observe(car);
    setInterval(function () { if (!paused && visible && !document.hidden) go(1); }, 4500);
  });

  /* service area map */
  var chips = document.querySelectorAll("[data-area]");
  var areaText = document.querySelector("[data-area-text]");
  var areaLink = document.querySelector("[data-area-link]");
  function pickArea(name) {
    chips.forEach(function (c) { c.setAttribute("aria-pressed", c.getAttribute("data-area") === name ? "true" : "false"); });
    document.querySelectorAll(".map .pin").forEach(function (p) { p.classList.toggle("on", p.getAttribute("data-pin") === name); });
    if (areaText) areaText.textContent = "Yes, we serve " + name + ". Same-day slots when available.";
    if (areaLink) areaLink.href = "https://wa.me/" + WA + "?text=" + encodeURIComponent("Hi QHC, I need aircond service in " + name + ". Is there a slot available?");
  }
  chips.forEach(function (c) { c.addEventListener("click", function () { pickArea(c.getAttribute("data-area")); }); });
  document.querySelectorAll(".map .pin").forEach(function (p) {
    p.addEventListener("click", function () { pickArea(p.getAttribute("data-pin")); });
    p.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pickArea(p.getAttribute("data-pin")); } });
  });

  /* gallery filter */
  var gf = document.querySelectorAll("[data-filter]");
  gf.forEach(function (b) {
    b.addEventListener("click", function () {
      var f = b.getAttribute("data-filter");
      gf.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      document.querySelectorAll(".gitem").forEach(function (g) {
        g.classList.toggle("hide", f !== "all" && g.getAttribute("data-cat") !== f);
      });
    });
  });

  /* lightbox */
  var lb = document.querySelector(".lb");
  if (lb) {
    var lbImg = lb.querySelector("img"), lbCap = lb.querySelector("figcaption");
    document.querySelectorAll(".gitem").forEach(function (g) {
      g.addEventListener("click", function () {
        var img = g.querySelector("img");
        lbImg.src = img.src; lbImg.alt = img.alt;
        lbCap.textContent = g.querySelector("figcaption").firstChild.textContent;
        lb.classList.add("open");
        lb.querySelector("button").focus();
      });
    });
    function closeLb() { lb.classList.remove("open"); }
    lb.addEventListener("click", function (e) { if (e.target === lb || e.target.closest("button")) closeLb(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeLb(); });
  }

  /* quote form -> WhatsApp */
  document.querySelectorAll("form[data-wa]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (n) { var el = form.elements[n]; return el ? el.value.trim() : ""; };
      var msg = "Hi QHC, I'd like a free quote.\n" +
        "Name: " + v("name") + "\n" +
        "Phone: " + v("phone") + "\n" +
        "Service: " + v("service") + "\n" +
        "Area: " + v("area") + "\n" +
        (v("message") ? "Details: " + v("message") : "");
      var url = "https://wa.me/" + WA + "?text=" + encodeURIComponent(msg);
      var ok = form.querySelector(".form-ok");
      if (ok) { ok.classList.add("show"); ok.querySelector("a").href = url; }
      try { window.open(url, "_blank", "noopener"); } catch (err) {}
    });
  });

  /* year */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
