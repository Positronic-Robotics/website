// The sample report slides: the arrows and the dots move the track one slide at a time.
(function () {
  document.querySelectorAll("[data-slides]").forEach(function (box) {
    var track = box.querySelector(".slides-track");
    var slides = Array.prototype.slice.call(track.children);
    var dots = Array.prototype.slice.call(box.querySelectorAll(".slides-dots button"));
    var current = 0;

    function show(index) {
      current = (index + slides.length) % slides.length;
      track.scrollTo({left: current * track.clientWidth, behavior: "smooth"});
      mark(current);
    }

    function mark(index) {
      dots.forEach(function (dot, i) { dot.setAttribute("aria-current", i === index ? "true" : "false"); });
    }

    box.querySelector(".slides-prev").addEventListener("click", function () { show(current - 1); });
    box.querySelector(".slides-next").addEventListener("click", function () { show(current + 1); });
    dots.forEach(function (dot, i) { dot.addEventListener("click", function () { show(i); }); });

    // A swipe moves the track too, so the dots follow the slide in view.
    track.addEventListener("scroll", function () {
      var index = Math.round(track.scrollLeft / track.clientWidth);
      if (index !== current && index >= 0 && index < slides.length) { current = index; mark(index); }
    }, {passive: true});

    mark(0);
  });
})();
