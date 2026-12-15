// A button over the film behind the heading pauses and plays it. A reader who asks for reduced motion sees the poster and no button.
(function () {
  var video = document.querySelector(".hero-film");
  if (!video || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var pause = '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" focusable="false"><path d="M4 3h3v10H4zM9 3h3v10H9z" fill="currentColor"/></svg>';
  var play = '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" focusable="false"><path d="M4 2.5v11l9-5.5z" fill="currentColor"/></svg>';
  var button = document.createElement("button");
  button.type = "button";
  button.className = "hero-film-toggle";
  function mark() {
    var paused = video.paused;
    button.innerHTML = paused ? play : pause;
    button.setAttribute("aria-label", paused ? "Play the background film" : "Pause the background film");
    button.setAttribute("aria-pressed", paused ? "true" : "false");
  }
  button.addEventListener("click", function () {
    if (video.paused) { var p = video.play(); if (p && p.catch) p.catch(function () {}); } else { video.pause(); }
  });
  video.addEventListener("play", mark);
  video.addEventListener("pause", mark);
  mark();
  video.parentNode.appendChild(button);
})();
