// The contact form: post it without leaving the page, and say what happened.
(function () {
  // phail.ai stores the lead; the visitor's browser posts there, so its hourly limit counts the visitor.
  var LEADS_URL = "https://phail.ai/api/interest";
  var form = document.getElementById("contact-form");
  if (!form) return;

  var status = form.querySelector(".contact-status");
  var button = form.querySelector("button[type=submit]");
  var heardBoxes = form.querySelectorAll("input[name=heard_from]");
  var heardOther = form.querySelector("input[name=heard_from][value=other]");
  var heardDetail = form.elements.heard_from_detail;
  var topic = form.elements.topic;
  var credits = form.querySelector(".contact-credits");
  var WELCOME_CREDITS = "welcome-credits";

  // "Welcome credits" asks what the team builds and on which robot or simulator.
  function showCredits() {
    var asked = topic.value === WELCOME_CREDITS;
    credits.hidden = !asked;
    form.elements.builds.required = asked;
    form.elements.robot.required = asked;
  }
  topic.addEventListener("change", showCredits);

  // A link such as /contact?topic=welcome-credits opens the form on that topic.
  var linked = new URLSearchParams(window.location.search).get("topic");
  if (linked && topic.querySelector("option[value='" + linked.replace(/[^a-z-]/g, "") + "']")) {
    topic.value = linked;
  }
  showCredits();

  // The lead keeps the topic and the welcome-credits answers in its note, above the message, as it keeps a link.
  function noteWithTopic() {
    var lines = [];
    if (topic.value) lines.push("Topic: " + topic.options[topic.selectedIndex].text);
    if (topic.value === WELCOME_CREDITS) {
      lines.push("What the team builds: " + form.elements.builds.value.trim());
      lines.push("Robot or simulator: " + form.elements.robot.value.trim());
    }
    var note = form.elements.note.value.trim();
    return lines.join("\n") + (lines.length && note ? "\n\n" : "") + note;
  }

  heardOther.addEventListener("change", function () {
    heardDetail.hidden = !heardOther.checked;
  });

  // The ticked answers, in the order the form lists them.
  function heardFrom() {
    return Array.prototype.filter
      .call(heardBoxes, function (box) {
        return box.checked;
      })
      .map(function (box) {
        return box.value;
      });
  }

  function say(text, ok) {
    status.textContent = text;
    status.classList.toggle("is-error", ok === false);
  }

  // base.html loads attribution.js ahead of every page script.
  var arrival = window.positronicArrival;

  // Both trackers autocapture the submit EVENT, which counts an attempt that the
  // API can still refuse. Name the ones that reached us.
  function lead(method, chosenTopic, heard) {
    var props = arrival.sources();
    props.method = method;
    if (chosenTopic) props.topic = chosenTopic;
    if (heard && heard.length) props.heard_from = heard.join(",");
    if (window.plausible) window.plausible("Lead", { props: props });
    if (window.gtag) window.gtag("event", "generate_lead", props);
  }

  var booking = document.querySelector(".contact-direct a[href*='calendar.notion.so']");
  if (booking) {
    booking.addEventListener("click", function () {
      lead("book_a_call", topic.value);
    });
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var email = form.elements.email.value.trim();
    if (email.indexOf("@") < 0 || email.indexOf(".") < 0) {
      say("That address does not look right.", false);
      return;
    }
    var heard = heardFrom();
    var detail = heardOther.checked ? heardDetail.value.trim() : "";
    button.disabled = true;
    say("Sending…");

    var body = arrival.fields();
    body.email = email;
    body.note = noteWithTopic();
    body.company = form.elements.company.value;
    body.heard_from = heard;
    body.heard_from_detail = detail;
    body.source = "positronic-home";
    body.page = window.location.pathname;
    // form.reset() clears the topic, so keep the one this lead was sent with.
    var sentTopic = topic.value;
    fetch(LEADS_URL, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify(body),
    })
      .then(function (response) {
        if (!response.ok) throw new Error(response.status);
        form.reset();
        heardDetail.hidden = true;
        showCredits();
        say("Got it. We answer within a day.");
        lead("contact_form", sentTopic, heard);
      })
      .catch(function () {
        say("That did not go through. Write to hi@positronic.ro.", false);
      })
      .finally(function () {
        button.disabled = false;
      });
  });
})();
