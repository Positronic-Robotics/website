// The looping clips in a post. A reader who asks for reduced motion gets the poster. A
// click, Enter or Space on a clip pauses it, and the next one plays it again.
(function () {
  var clips = document.querySelectorAll(".post-meme video");
  if (!clips.length) return;
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  Array.prototype.forEach.call(clips, function (video) {
    if (reduced) {
      video.removeAttribute("autoplay");
      video.pause();
      video.currentTime = 0;
    }
    video.tabIndex = 0;
    video.setAttribute("role", "button");
    video.setAttribute("aria-label", video.getAttribute("aria-label") + " Press to play or pause.");
    function toggle() {
      if (video.paused) {
        var p = video.play();
        if (p && p.catch) p.catch(function () {});
      } else {
        video.pause();
      }
    }
    video.addEventListener("click", toggle);
    video.addEventListener("keydown", function (event) {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        toggle();
      }
    });
  });
})();
