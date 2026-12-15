// The readout of the stage chart, after the Robo House deck's ramp hover: a pointer, a tap or the arrow keys pick a stage.
(function () {
  var el = function (tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text !== undefined) n.textContent = text; return n; };
  var pct = function (v) { return Math.round(100 * v) + "%"; };
  document.querySelectorAll(".ramp-hover").forEach(function (figure) {
    var data = JSON.parse(figure.querySelector('script[type="application/json"]').textContent);
    var svg = figure.querySelector("svg");
    var rule = svg.querySelector(".hover-rule");
    var tip = figure.querySelector(".hover-tip");
    var colors = Array.prototype.map.call(svg.querySelectorAll('g[class^="reach-"]'), function (g) { return getComputedStyle(g).color; });
    var last = data.rungs.length - 1;
    var current = null;
    // On a phone the readout stays open under the chart and is its legend.
    var narrow = window.matchMedia("(max-width: 700px)");
    var clear = function () {
      if (narrow.matches) return;
      current = null; rule.style.opacity = 0; tip.classList.remove("is-open");
    };
    var show = function (rung) {
      current = rung;
      var x = 52 + 922 * rung / last;
      rule.setAttribute("x1", x); rule.setAttribute("x2", x); rule.style.opacity = 1;
      tip.replaceChildren(el("b", "tip-head", data.rungs[rung]));
      data.rows.forEach(function (row, r) {
        var k = row.counts[rung][0], n = row.counts[rung][1];
        var lo = row.wilson[rung][0], hi = row.wilson[rung][1];
        var line = el("span", "tip-row");
        var dot = el("i"); dot.style.background = colors[r];
        line.append(dot, el("em", null, row.label), el("strong", null, k + " of " + n + " · " + pct(k / n) + "  (95% CI " + pct(lo) + "–" + pct(hi) + ")"));
        tip.append(line);
      });
      // The readout opens on the side of the rule with more room.
      tip.style.left = x < 500 ? (x / 10 + 1) + "%" : "auto";
      tip.style.right = x < 500 ? "auto" : (100 - x / 10 + 1) + "%";
      tip.classList.add("is-open");
    };
    var fromPointer = function (event) {
      var box = svg.getBoundingClientRect();
      var vx = (event.clientX - box.left) / box.width * 1000;
      show(Math.max(0, Math.min(last, Math.round((vx - 52) / (922 / last)))));
    };
    svg.addEventListener("pointermove", function (event) { if (event.pointerType === "mouse") fromPointer(event); });
    svg.addEventListener("pointerdown", fromPointer);
    svg.addEventListener("pointerleave", function (event) { if (event.pointerType === "mouse" && document.activeElement !== svg) clear(); });
    svg.addEventListener("focus", function () { if (current === null) show(0); });
    svg.addEventListener("blur", clear);
    svg.addEventListener("keydown", function (event) {
      var step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[event.key];
      if (event.key === "Escape") { clear(); return; }
      if (!step) return;
      event.preventDefault();
      show(Math.max(0, Math.min(last, (current === null ? 0 : current + step))));
    });
    document.addEventListener("pointerdown", function (event) { if (!figure.contains(event.target) && current !== null) clear(); });
    var pin = function () { if (narrow.matches && current === null) show(last); };
    narrow.addEventListener("change", function () { if (narrow.matches) pin(); else clear(); });
    pin();
    // The readout names each model now, so the phone layout may hide the static legend.
    figure.classList.add("is-live");
  });
})();
