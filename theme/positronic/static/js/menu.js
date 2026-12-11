// Opens and closes the menu panel on a narrow screen. Without this script the menu stays open.
(function () {
  var header = document.querySelector(".navbar");
  var toggle = header && header.querySelector(".navbar-toggle");
  if (!toggle) return;
  function setOpen(open) {
    header.classList.toggle("menu-open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  }
  toggle.addEventListener("click", function () {
    setOpen(toggle.getAttribute("aria-expanded") !== "true");
  });
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && header.classList.contains("menu-open")) {
      setOpen(false);
      toggle.focus();
    }
  });
  header.addEventListener("focusout", function (event) {
    if (header.classList.contains("menu-open") && !header.contains(event.relatedTarget)) setOpen(false);
  });
  header.querySelector("#site-menu").addEventListener("click", function (event) {
    if (event.target.closest("a")) setOpen(false);
  });
})();
