// Sends a Plausible event for each click that leaves the page or takes a step toward a customer.
// Plausible loads on production only; on a preview window.plausible is absent and nothing is sent.
// The goals and funnels in Plausible match these names: change a name here and there together.
(function () {
  var HOST_EVENTS = {
    "console.positronic.ro": "Console click",
    "phail.ai": "PhAIL click",
    "discord.gg": "Discord click",
  };

  function label(element) {
    return (element.getAttribute("aria-label") || element.textContent || "").replace(/\s+/g, " ").trim().slice(0, 80);
  }

  function eventFor(link) {
    var url;
    try {
      url = new URL(link.href, window.location.href);
    } catch (e) {
      return null;
    }
    var host = url.host.replace(/^www\./, "");
    if (HOST_EVENTS[host]) return { name: HOST_EVENTS[host], target: url.host + url.pathname };
    if (url.protocol.indexOf("http") === 0 && host !== window.location.host.replace(/^www\./, "")) {
      return { name: "Outbound click", target: url.host + url.pathname };
    }
    // A button (act) or a text link that is a call to action (act-link).
    if (link.classList.contains("act") || link.classList.contains("act-link")) return { name: "CTA click", target: url.pathname + url.hash };
    return null;
  }

  document.addEventListener("click", function (event) {
    if (!window.plausible || !event.target.closest) return;
    var link = event.target.closest("a[href]");
    if (!link) return;
    var found = eventFor(link);
    if (!found) return;
    window.plausible(found.name, {
      props: { label: label(link), target: found.target, page: window.location.pathname },
    });
  });
})();
