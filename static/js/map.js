// Floor map: zoom (buttons, mouse wheel, two-finger pinch), pan, and start zoomed on the red store.
// Without JavaScript the map still works: every zone is a link to its store card.
(function () {
  var wrap = document.getElementById("map");
  if (!wrap || !window.svgPanZoom) return;
  var svg = wrap.querySelector("svg.floorplan");

  // svg-pan-zoom has no pinch of its own; this handler adds it with Pointer Events (no extra library).
  var pinch = {
    haltEventListeners: ["touchstart", "touchend", "touchmove", "touchleave", "touchcancel"],
    init: function (o) {
      var inst = o.instance, el = o.svgElement, pts = {}, lastDist = null, lastMid = null;
      this.down = function (e) {
        if (e.pointerType !== "touch") return;
        pts[e.pointerId] = { x: e.clientX, y: e.clientY }; lastDist = null; lastMid = null;
      };
      this.move = function (e) {
        if (!(e.pointerId in pts)) return;
        pts[e.pointerId] = { x: e.clientX, y: e.clientY };
        var ids = Object.keys(pts);
        if (ids.length >= 2) {
          var a = pts[ids[0]], b = pts[ids[1]];
          var d = Math.hypot(a.x - b.x, a.y - b.y), m = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
          var r = el.getBoundingClientRect();
          if (lastDist) {
            inst.zoomAtPointBy(d / lastDist, { x: m.x - r.left, y: m.y - r.top });
            inst.panBy({ x: m.x - lastMid.x, y: m.y - lastMid.y });
          }
          lastDist = d; lastMid = m;
        } else {
          var p = pts[ids[0]];
          if (lastMid) inst.panBy({ x: p.x - lastMid.x, y: p.y - lastMid.y });
          lastMid = { x: p.x, y: p.y }; lastDist = null;
        }
      };
      this.up = function (e) { delete pts[e.pointerId]; lastDist = null; lastMid = null; };
      el.addEventListener("pointerdown", this.down);
      el.addEventListener("pointermove", this.move);
      ["pointerup", "pointercancel", "pointerleave"].forEach(function (t) { el.addEventListener(t, this.up); }, this);
    },
    destroy: function (o) {
      var el = o.svgElement;
      el.removeEventListener("pointerdown", this.down);
      el.removeEventListener("pointermove", this.move);
      ["pointerup", "pointercancel", "pointerleave"].forEach(function (t) { el.removeEventListener(t, this.up); }, this);
    }
  };

  var pz = svgPanZoom(svg, {
    controlIconsEnabled: false, dblClickZoomEnabled: false, mouseWheelZoomEnabled: true,
    minZoom: 1, maxZoom: 5, fit: true, center: true, customEventsHandler: pinch
  });

  function focus(cx, cy, scale) {
    pz.zoom(scale);
    var s = pz.getSizes();
    pz.pan({ x: s.width / 2 - cx * s.realZoom, y: s.height / 2 - cy * s.realZoom });
  }
  var target = wrap.dataset.target && svg.querySelector("#" + CSS.escape(wrap.dataset.target));
  if (target) {
    focus(+target.getAttribute("x") + target.getAttribute("width") / 2,
          +target.getAttribute("y") + target.getAttribute("height") / 2, 2);
  }

  var btns = wrap.querySelector(".zoom-btns");
  btns.hidden = false;
  btns.addEventListener("click", function (e) {
    var k = e.target.closest("button") && e.target.closest("button").dataset.zoom;
    if (k === "in") pz.zoomIn(); else if (k === "out") pz.zoomOut(); else if (k === "fit") { pz.reset(); }
  });

  // A drag must not count as a tap on a store.
  var start = null, moved = false;
  wrap.addEventListener("pointerdown", function (e) { start = { x: e.clientX, y: e.clientY }; moved = false; });
  wrap.addEventListener("pointermove", function (e) {
    if (start && Math.hypot(e.clientX - start.x, e.clientY - start.y) > 8) moved = true;
  });
  wrap.addEventListener("click", function (e) {
    if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; }
  }, true);

  window.addEventListener("resize", function () { pz.resize(); pz.fit(); pz.center(); });
})();
