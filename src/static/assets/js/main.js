/* QEBOX Market — progressive enhancements. Every section still reads fine without JS. */
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, root) { return (root || document).querySelector(s); };
  var $$ = function (s, root) { return Array.prototype.slice.call((root || document).querySelectorAll(s)); };

  /* Runs fn every `ms` only while `el` is on screen and the tab is visible. */
  function whileVisible(el, ms, fn) {
    var timer = null, onScreen = false;
    var sync = function () {
      var run = onScreen && !document.hidden;
      if (run && !timer) timer = setInterval(fn, ms);
      if (!run && timer) { clearInterval(timer); timer = null; }
    };
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (en) { onScreen = en[0].isIntersecting; sync(); }).observe(el);
    } else { onScreen = true; }
    document.addEventListener("visibilitychange", sync);
    sync();
  }

  /* ---- Header: compact + shadow once the page scrolls ---- */
  var header = $("[data-header]");
  if (header) {
    var ticking = false;
    var onScroll = function () {
      header.classList.toggle("is-scrolled", window.scrollY > 12);
      ticking = false;
    };
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
    }, { passive: true });
    onScroll();
  }

  /* ---- Mobile navigation ---- */
  var toggle = $(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    var setOpen = function (open) {
      toggle.setAttribute("aria-expanded", String(open));
      nav.classList.toggle("open", open);
    };
    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) { setOpen(false); toggle.focus(); }
    });
  }

  /* ---- Highlight the nav link of the section in view ---- */
  var spyLinks = $$("[data-spy]");
  if (spyLinks.length && "IntersectionObserver" in window) {
    var setCurrent = function (id) {
      spyLinks.forEach(function (a) {
        if (a.getAttribute("data-spy") === id) a.setAttribute("aria-current", "true");
        else a.removeAttribute("aria-current");
      });
    };
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) setCurrent(en.target.getAttribute("data-spy-target"));
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    spyLinks.forEach(function (a) {
      var id = a.getAttribute("data-spy");
      var el = id === "top" ? $(".hero") : document.getElementById(id); // "top" is the hero
      if (el) { el.setAttribute("data-spy-target", id); spy.observe(el); }
    });
  }

  /* ---- Scroll reveal ---- */
  var items = $$(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

  if (reduce) return; // everything below is decorative motion

  /* ---- Touch screens: play the hover effects while an item crosses the middle of the screen ---- */
  if (window.matchMedia("(hover: none)").matches && "IntersectionObserver" in window) {
    document.addEventListener("touchstart", function () {}, { passive: true }); // lets iOS show :active on tap
    var lit = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var steps = en.target.parentElement && en.target.parentElement.classList.contains("steps");
        if (en.isIntersecting) en.target.classList.add("lit");
        else if (!steps) en.target.classList.remove("lit"); // the step bars stay filled
      });
    }, { rootMargin: "-35% 0px -35% 0px" });
    $$(".card, .feature, .steps li, .cat-grid li").forEach(function (el) { lit.observe(el); });
  }

  /* ---- App mock-up: "Delivering to …" cycles through real delivery areas ---- */
  $$("[data-rotate]").forEach(function (b) {
    var names; try { names = JSON.parse(b.getAttribute("data-rotate")); } catch (e) { return; }
    if (!names || names.length < 2) return;
    var i = 0;
    whileVisible(b, 2800, function () {
      b.classList.add("swap");
      setTimeout(function () {
        i = (i + 1) % names.length;
        b.textContent = names[i];
        b.classList.remove("swap");
      }, 260);
    });
  });

  /* ---- App mock-up: search bar types example products ---- */
  var typer = $("[data-live] .ui-type");
  if (typer) {
    var words; try { words = JSON.parse(typer.getAttribute("data-words")); } catch (e) { words = null; }
    if (words && words.length) {
      var w = 0, ch = 0, deleting = false, hold = 0;
      typer.textContent = "";
      typer.classList.add("typing");
      whileVisible(typer, 90, function () {
        if (hold > 0) { hold--; return; }
        var word = words[w];
        if (!deleting) {
          ch++;
          if (ch >= word.length) { ch = word.length; deleting = true; hold = 16; }
        } else {
          ch--;
          if (ch <= 0) { ch = 0; deleting = false; w = (w + 1) % words.length; hold = 4; }
        }
        typer.textContent = word.slice(0, ch);
      });
    }
  }

  /* ---- Order tracking: Placed → Preparing → On the way ---- */
  $$("[data-track]").forEach(function (card) {
    var stepsEl = $("[data-steps]", card), status = $("[data-status]", card);
    var steps = $$(".track-step", card), labels;
    try { labels = JSON.parse(stepsEl.getAttribute("data-steps")); } catch (e) { return; }
    var i = 0;
    whileVisible(card, 2200, function () {
      i = (i + 1) % steps.length;
      steps.forEach(function (s, k) { s.classList.toggle("on", k <= i); });
      status.style.opacity = "0";
      setTimeout(function () { status.textContent = labels[i]; status.style.opacity = ""; }, 200);
    });
  });

  /* ---- Delivery-area wall: pause / play ---- */
  var wrap = $(".areas-wall-wrap"), btn = $(".wall-toggle");
  if (wrap && btn) {
    btn.addEventListener("click", function () {
      var paused = wrap.classList.toggle("paused");
      btn.setAttribute("aria-pressed", String(paused));
      btn.setAttribute("aria-label", btn.getAttribute(paused ? "data-play" : "data-pause"));
    });
  }
})();
