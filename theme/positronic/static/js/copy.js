// A Copy button puts the text of the element that its data-copy names on the clipboard.
// Where the clipboard refuses, the button selects the text, so the reader can copy it by hand.
(function () {
  function select(source) {
    var range = window.getSelection();
    range.removeAllRanges();
    range.selectAllChildren(source);
  }
  document.querySelectorAll("[data-copy]").forEach(function (button) {
    var source = document.getElementById(button.getAttribute("data-copy"));
    if (!source) return;
    button.addEventListener("click", function () {
      var write = navigator.clipboard ? navigator.clipboard.writeText(source.textContent) : Promise.reject();
      write.then(function () {
        button.textContent = "Copied";
        setTimeout(function () { button.textContent = "Copy"; }, 2000);
      }, function () { select(source); });
    });
  });
})();
