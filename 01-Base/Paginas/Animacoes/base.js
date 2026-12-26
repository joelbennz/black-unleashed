/*
 * Utilidades usadas por todos os efeitos (cole UMA vez antes dos efeitos).
 * Origem: biblioteca de animações de Augusto Fonteboa (designer do time), https://augustofonte.com/animacao/
 */
var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
var root = document.documentElement;
var FX = {};
/* ---------- utilidades ---------- */
  var clamp = function (v, a, b) { return v < a ? a : v > b ? b : v; };
  var lerp = function (a, b, t) { return a + (b - a) * t; };
  var ease = function (t) { return 1 - Math.pow(1 - t, 3); };
  var pad2 = function (n) { return String(n).padStart(2, "0"); };

  function prog(box) {
    var max = box.scrollHeight - box.clientHeight;
    return max <= 0 ? 0 : clamp(box.scrollTop / max, 0, 1);
  }
  function onScroll(box, fn) { box.addEventListener("scroll", fn, { passive: true }); fn(); }

  function loop(el, draw) {
    var raf = null, on = false;
    function frame(t) { draw(t); raf = requestAnimationFrame(frame); }
    new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting && !on) { on = true; raf = requestAnimationFrame(frame); }
        else if (!e.isIntersecting && on) { on = false; cancelAnimationFrame(raf); }
      });
    }, { threshold: 0.04 }).observe(el);
  }
  function onEnter(el, run) {
    var fired = false;
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting && !fired) { fired = true; run(); } });
    }, { threshold: 0.3 }).observe(el);
    return run;
  }
  function fitCanvas(cv) {
    var r = cv.getBoundingClientRect();
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    cv.width = Math.max(1, Math.round(r.width * dpr));
    cv.height = Math.max(1, Math.round(r.height * dpr));
    var ctx = cv.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx: ctx, w: r.width, h: r.height };
  }
  function pointer(el, cb) {
    el.addEventListener("pointermove", function (e) {
      var r = el.getBoundingClientRect();
      cb(e.clientX - r.left, e.clientY - r.top, true);
    });
    el.addEventListener("pointerleave", function () { cb(-9999, -9999, false); });
  }
  var ORANGE = "#F97316", VIOLET = "#6C4BF4";
  var T = { inkRGB: "27,19,60", paperRGB: "243,241,248", ink: "#1B133C", paper: "#F3F1F8", dark: false };
  function readTheme() {
    var cs = getComputedStyle(root);
    T.inkRGB = (cs.getPropertyValue("--ink-rgb") || "27,19,60").trim();
    T.paperRGB = (cs.getPropertyValue("--paper-rgb") || "243,241,248").trim();
    T.ink = "rgb(" + T.inkRGB + ")";
    T.paper = "rgb(" + T.paperRGB + ")";
    T.dark = root.getAttribute("data-theme") === "dark";
  }
  var ink = function (a) { return "rgba(" + T.inkRGB + "," + a + ")"; };
  var paperA = function (a) { return "rgba(" + T.paperRGB + "," + a + ")"; };
