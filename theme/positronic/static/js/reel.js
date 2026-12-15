// Play the run video when it comes near the screen, and keep it playing.
// It loads nothing before that (preload="none"), so on a phone the first-screen film gets the whole link.
// A browser may refuse a play() call, and Chrome stops a video it judges off screen, so the script asks again.
(function () {
  var video = document.querySelector(".reel video, .proof video");
  if (!video) return;
  var near = !window.IntersectionObserver;

  function play() {
    if (!near || !video.paused) return;
    var started = video.play();
    if (started && started.catch) started.catch(function () {});
  }

  document.addEventListener("visibilitychange", play);
  window.addEventListener("pageshow", play);
  video.addEventListener("canplay", play);

  if (window.IntersectionObserver) {
    new IntersectionObserver(function (entries) {
      near = entries.some(function (e) { return e.isIntersecting; });
      play();
    }, {rootMargin: "400px 0px", threshold: 0}).observe(video);
  } else {
    play();
  }
})();
