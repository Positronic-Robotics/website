// Slides and tabs: a track of pictures that shows one at a time. The dots or the tab
// buttons pick a picture, and the arrows, where a box has them, step through them. A
// tab with data-hash opens when the page address ends in that #hash.
(function () {
  document.querySelectorAll("[data-slides]").forEach(function (box) {
    var track = box.querySelector(".slides-track");
    var slides = Array.prototype.slice.call(track.children);
    var dots = Array.prototype.slice.call(box.querySelectorAll(".slides-dots button"));
    var prev = box.querySelector(".slides-prev");
    var next = box.querySelector(".slides-next");
    var current = 0;
    var tabs = dots.length && dots[0].getAttribute("role") === "tab";

    // Tabs: each tab names its panel, and only the panel on show is in the reading and focus order.
    if (tabs) {
      var base = box.id || "slides";
      dots.forEach(function (dot, i) {
        var slide = slides[i];
        dot.id = dot.id || base + "-tab-" + i;
        slide.id = slide.id || base + "-panel-" + i;
        dot.setAttribute("aria-controls", slide.id);
        slide.setAttribute("role", "tabpanel");
        slide.setAttribute("aria-labelledby", dot.id);
        dot.addEventListener("keydown", function (event) {
          var to = {ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: dots.length - 1}[event.key];
          if (to === undefined) return;
          event.preventDefault();
          show(to);
          dots[current].focus();
        });
      });
    }

    function show(index, smooth) {
      current = (index + slides.length) % slides.length;
      track.scrollTo({left: current * track.clientWidth, behavior: smooth === false ? "auto" : "smooth"});
      mark(current);
    }

    function mark(index) {
      dots.forEach(function (dot, i) {
        dot.setAttribute("aria-current", i === index ? "true" : "false");
        if (tabs) {
          dot.setAttribute("aria-selected", i === index ? "true" : "false");
          dot.tabIndex = i === index ? 0 : -1;
          slides[i].inert = i !== index;
        }
      });
    }

    function openHash() {
      dots.forEach(function (dot, i) { if (dot.dataset.hash && "#" + dot.dataset.hash === location.hash) { show(i, false); } });
    }

    if (prev) { prev.addEventListener("click", function () { show(current - 1); }); }
    if (next) { next.addEventListener("click", function () { show(current + 1); }); }
    dots.forEach(function (dot, i) { dot.addEventListener("click", function () { show(i); }); });

    // A swipe moves the track too, so the dots follow the slide in view.
    track.addEventListener("scroll", function () {
      var index = Math.round(track.scrollLeft / track.clientWidth);
      if (index !== current && index >= 0 && index < slides.length) { current = index; mark(index); }
    }, {passive: true});

    window.addEventListener("hashchange", openHash);
    mark(0);
    openHash();
  });
})();
