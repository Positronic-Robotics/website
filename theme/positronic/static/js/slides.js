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

    function show(index, smooth) {
      current = (index + slides.length) % slides.length;
      track.scrollTo({left: current * track.clientWidth, behavior: smooth === false ? "auto" : "smooth"});
      mark(current);
    }

    function mark(index) {
      dots.forEach(function (dot, i) {
        dot.setAttribute("aria-current", i === index ? "true" : "false");
        if (dot.getAttribute("role") === "tab") { dot.setAttribute("aria-selected", i === index ? "true" : "false"); }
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
