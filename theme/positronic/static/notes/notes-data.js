// The review comments of the launch preview: what changes from positronic.ro, and why.
window.LAUNCH_NOTES = [
 {
  "id": "maker",
  "pages": [
   "*"
  ],
  "target": ".navbar-maker",
  "change": "New line under the logo: “Makers of the PhAIL leaderboard”, linked to phail.ai.",
  "why": "A credential on every page. It offers nothing to buy or join.",
  "after": "header.navbar",
  "strip": true
 },
 {
  "id": "menu",
  "pages": [
   "*"
  ],
  "target": "nav[aria-label=\"Site\"]",
  "change": "Menu: Evaluation, Pricing, Docs, About, Blog, Contact. “Evaluation” replaces “For labs”; “Contact” is new.",
  "why": "The whole site is for labs. One evaluation page ranks better in Google than two.",
  "after": "header.navbar",
  "strip": true
 },
 {
  "id": "bar-button",
  "pages": [
   "*"
  ],
  "target": ".navbar-app",
  "change": "New button “Evaluate my model”: it opens the Evaluation page (on that page, the check-out). “Log in / Sign up” is now “Log in”.",
  "why": "The Evaluation page explains the service, then ends with the check-out (your ruling, 3 Dec).",
  "after": "header.navbar",
  "strip": true
 },
 {
  "id": "close",
  "pages": [
   "*"
  ],
  "target": "section.page-cta",
  "change": "New close on every page: an “Evaluate my model” button, “No sales call, no upfront commitment.”, and a line for custom requests and large volumes.",
  "why": "Every page ends with the next step and the promise that you can start alone. A buyer with custom needs finds the contact (your ruling, 3 Dec: “no sales call, no upfront commitment” on every page)."
 },
 {
  "id": "footer",
  "pages": [
   "*"
  ],
  "target": "footer.site-footer",
  "change": "No change. The social links (LinkedIn, X, YouTube, GitHub) are a separate proposal: pull request #75.",
  "why": "You can review the two proposals apart."
 },
 {
  "id": "link-cards",
  "pages": [
   "*"
  ],
  "target": ".ln-bar",
  "change": "Each page has its own Google title, description and link picture for LinkedIn, X and Slack.",
  "why": "Today a positronic.ro link shows only the small square icon. You approved this on 3 Dec.",
  "after": ".ln-bar",
  "strip": true
 },
 {
  "id": "home-title",
  "pages": [
   "home"
  ],
  "target": ".ln-bar",
  "change": "Page title (browser tab and Google) was “…test your physical AI on real robots and in sim”. Now: “Robot evaluation on real robots and in simulation — Positronic”.",
  "why": "Search words: in Google Trends, “robot evaluation” scores 31 and “physical AI evaluation” 12–19. We say “evaluation” for what we sell.",
  "after": ".ln-bar",
  "strip": true
 },
 {
  "id": "home-h1",
  "pages": [
   "home"
  ],
  "target": "section.hero h1",
  "change": "New heading. It was “Test your physical AI on real robots and in sim.”",
  "why": "The first screen says what we sell, with the search word “evaluate” and “simulation” in full."
 },
 {
  "id": "home-lede",
  "pages": [
   "home"
  ],
  "target": "section.hero .hero-lede",
  "change": "New line: a pay-as-you-go platform, two simulators and a real Franka arm (a common lab robot), and what you get. It was “Your coding agent submits your model…”",
  "why": "The old line read as if you need a coding agent. The new one says what you buy and get."
 },
 {
  "id": "home-price",
  "pages": [
   "home"
  ],
  "target": "section.hero .hero-note",
  "change": "New price line: from $0.08 an episode in simulation, no sales call, no upfront commitment. The price comes from the live price list.",
  "why": "Pay-as-you-go evaluation is the launch. “No upfront commitment” is the accurate claim (your ruling, 3 Dec)."
 },
 {
  "id": "home-buttons",
  "pages": [
   "home"
  ],
  "target": "section.hero .actions",
  "change": "“Get started” is now “Evaluate my model”; it opens the Evaluation page. “Talk to us” opens the Contact page.",
  "why": "The name says what happens next. The Evaluation page answers questions before the check-out (your ruling, 3 Dec)."
 },
 {
  "id": "home-reel",
  "pages": [
   "home"
  ],
  "target": "section.reel",
  "change": "The dark loop of one run is now an 18-second reel: a real Franka arm, runs of nine models, a report.",
  "why": "Brighter, and it shows what we sell: real robots, a video of every run, a report."
 },
 {
  "id": "home-refs",
  "pages": [
   "home"
  ],
  "target": "section.trusted .trusted-refs",
  "change": "New line: “Referenced by Black Forest Labs and Runway”. Each name links to its page that names us.",
  "why": "Two known AI companies wrote about our evaluation. A visitor can check it in one click."
 },
 {
  "id": "home-bfl",
  "pages": [
   "home"
  ],
  "target": "section.trusted .trusted-quote",
  "change": "New quote from the Black Forest Labs FLUX 3 Action page: “independent third-party evaluations”.",
  "why": "An outside company calls our work independent, in its own words."
 },
 {
  "id": "home-mimic",
  "pages": [
   "home"
  ],
  "target": "section.testimonial .quote-empty",
  "change": "New slot for a quote from mimic, marked “placeholder, not yet asked”.",
  "why": "We will ask mimic for a quote. Nobody has asked yet, so we write no words for mimic.",
  "after": "section.testimonial"
 },
 {
  "id": "home-get",
  "pages": [
   "home"
  ],
  "target": "#what-you-get",
  "change": "New section “What you get”: video, robot data, a score, a report, status and cost. The cost line now names the email at the start and the end of each run.",
  "why": "A buyer sees what the money buys, not only a video."
 },
 {
  "id": "home-report",
  "pages": [
   "home"
  ],
  "target": "#report",
  "change": "New section “What you get after a run”: three screens of our own run on the Franka arm (two GR00T versions, 160 episodes): the report, the list of episodes and one episode with every camera and the robot data. Below them, a chart of how far each episode got.",
  "why": "You asked to show what customers get (3 Dec). The pictures are our own run, not a customer's. A run's link expires after 7 days, so the page shows pictures, not a link."
 },
 {
  "id": "home-how",
  "pages": [
   "home"
  ],
  "target": "ol.howto",
  "change": "Step 3 is now “Submit”: with our command line tool, its Python client or a coding agent. It was “Choose where it runs”.",
  "why": "The old page named only a coding agent. Now it names every way to submit."
 },
 {
  "id": "home-different",
  "pages": [
   "home"
  ],
  "target": "#different",
  "change": "New section “How we are different”, moved from About. Top three: real robots and simulation; commercially relevant tasks; detailed reports with video.",
  "why": "Your notes of 3 Dec: front and center, in this order. No “score for each stage”: the product does not confirm it yet."
 },
 {
  "id": "home-commitment",
  "pages": [
   "home"
  ],
  "target": "#different .cards-lower .card",
  "change": "It was “…no sales call and no commitment”. Now: “…no upfront commitment”.",
  "why": "The accurate claim: volume discounts need committed spend (your ruling, 3 Dec)."
 },
 {
  "id": "home-phail",
  "pages": [
   "home"
  ],
  "target": "#phail",
  "change": "New PhAIL section: what it is, who it is for, one link “See the leaderboard”. No “Submit your model”.",
  "why": "PhAIL proves we measure well. A leaderboard entry starts only on phail.ai, and a person reviews it (founders, 3 Dec)."
 },
 {
  "id": "home-phail-word",
  "pages": [
   "home"
  ],
  "target": "#phail h2",
  "change": "The heading says “benchmark”. The draft said “leaderboard”.",
  "why": "Word rule: “benchmark” in a heading that names the test."
 },
 {
  "id": "home-latest",
  "pages": [
   "home"
  ],
  "target": "#latest",
  "change": "New row: the three newest blog posts, with picture, date and title. It updates by itself.",
  "why": "A visitor sees an active company and finds the news."
 },
 {
  "id": "home-labs-box",
  "pages": [
   "home"
  ],
  "target": "section.page-cta",
  "change": "The box “Running evals at scale? For labs” is gone.",
  "why": "For labs is now part of the Evaluation page. “Evals” is jargon; the path never uses it."
 },
 {
  "id": "eval-address",
  "pages": [
   "evaluation"
  ],
  "target": ".ln-bar",
  "change": "For labs (positronic.ro/labs) is now this page, positronic.ro/physical-ai-evaluation. The old address sends visitors here.",
  "why": "In 90 days Google showed /labs 89 times, with no click. One page on one topic ranks better than two.",
  "after": ".ln-bar",
  "strip": true
 },
 {
  "id": "eval-title",
  "pages": [
   "evaluation"
  ],
  "target": ".ln-bar",
  "change": "Page title (browser tab and Google): “Physical AI evaluation: why and how to evaluate robot models”.",
  "why": "The search “physical AI evaluation” goes to this page. “Physical AI benchmark” and “robotics leaderboard” go to phail.ai.",
  "after": ".ln-bar",
  "strip": true
 },
 {
  "id": "eval-heading",
  "pages": [
   "evaluation"
  ],
  "target": "section.page-head h1",
  "change": "New heading. It was “The new standard of Physical AI evaluation”.",
  "why": "It carries the search words and says the question that the page answers."
 },
 {
  "id": "eval-lede",
  "pages": [
   "evaluation"
  ],
  "target": "section.page-head .hero-lede",
  "change": "The line now says “on our real robots and in simulation”. It was “your policy on our robots”.",
  "why": "We now sell simulation too. Real robots first; “simulation” in full. (A policy is the AI model that controls a robot.)"
 },
 {
  "id": "eval-buttons",
  "pages": [
   "evaluation"
  ],
  "target": "section.page-head .actions",
  "change": "New “Evaluate my model” opens the check-out. “Talk to us” opens Contact. “See the leaderboard” is now “See the benchmark”.",
  "why": "This page is the last step before the check-out. “Benchmark” is our word for what we measure."
 },
 {
  "id": "eval-standing",
  "pages": [
   "evaluation"
  ],
  "target": "section.standing .standing-cell:nth-child(2)",
  "change": "Under PhAIL: “Our public benchmark”. It was “Our physical AI leaderboard”.",
  "why": "Word rule: “benchmark” for what we measure.",
  "after": "section.standing"
 },
 {
  "id": "eval-for-labs",
  "pages": [
   "evaluation"
  ],
  "target": "#for-labs",
  "change": "New section “Robot policy evaluation for labs”: the For labs content moves here.",
  "why": "A lab reads one page, from the problem to the price."
 },
 {
  "id": "eval-cards",
  "pages": [
   "evaluation"
  ],
  "target": "#for-labs + .cards",
  "change": "The three cards open sections on this page, not the About page.",
  "why": "The visitor stays on the path to the check-out."
 },
 {
  "id": "eval-problem",
  "pages": [
   "evaluation"
  ],
  "target": "#problem",
  "change": "New section “Why physical AI evaluation is hard”. “Not simulation” is gone from the list of what does not count.",
  "why": "It answers the “why” of the title. We now sell simulation, so we do not dismiss it."
 },
 {
  "id": "eval-method",
  "pages": [
   "evaluation"
  ],
  "target": "#method",
  "change": "New section “How we evaluate robot models”: blind runs, fixed scoring, video, independence.",
  "why": "It answers the “how” of the title. (Blind: the operator does not know which model runs.)"
 },
 {
  "id": "eval-protocol",
  "pages": [
   "evaluation"
  ],
  "target": "#protocol",
  "change": "New section “What you send, what comes back”.",
  "why": "A buyer sees what they give and get before they pay."
 },
 {
  "id": "eval-pricing",
  "pages": [
   "evaluation"
  ],
  "target": "#start",
  "change": "The contact form at the end is gone. Now: “Start on your own and pay as you go”, “No sales call, no upfront commitment”, every way to submit (command line tool, Python client or coding agent), and the check-out button.",
  "why": "The price and the path to the check-out sit together. Before, no page showed both. A coding agent is one way to submit, not the only one."
 },
 {
  "id": "pricing-commitment",
  "pages": [
   "pricing"
  ],
  "target": "section.page-head .hero-lede",
  "change": "New in the price line: “No sales call, no upfront commitment.”",
  "why": "Your ruling, 3 Dec: this line on every page of the path. Volume discounts still need committed spend, so the line says “upfront”."
 },
 {
  "id": "pricing-talk",
  "pages": [
   "pricing"
  ],
  "target": "section.page-head .actions",
  "change": "“Talk to us” opens the Contact page. It opened the form on For labs.",
  "why": "One Contact page holds the one form."
 },
 {
  "id": "contact-page",
  "pages": [
   "contact"
  ],
  "target": "section.page-head",
  "change": "New page positronic.ro/contact. Today this address shows “page not found”.",
  "why": "A short address works in bios and posts. You approved this content on 3 Dec."
 },
 {
  "id": "contact-form",
  "pages": [
   "contact"
  ],
  "target": ".contact-block",
  "change": "The one contact form moves here, with hi@positronic.ro and “Book a call” next to it.",
  "why": "Every “Talk to us” button opens this page."
 },
 {
  "id": "contact-links",
  "pages": [
   "contact"
  ],
  "target": ".footer-links",
  "change": "The links to PhAIL, GitHub, Discord, the blog, LinkedIn and X move here with the form.",
  "why": "Every channel to reach us is in one place."
 }
];
window.LAUNCH_TERMS = [
 [
  "Check-out",
  "the console page where a buyer signs in, adds funds and sends a model."
 ],
 [
  "Episode",
  "one try of a model at one task, 2 minutes by default."
 ],
 [
  "Benchmark",
  "fixed tasks and scores that compare models. PhAIL is ours."
 ],
 [
  "Simulation",
  "a computer copy of a robot and its scene."
 ]
];
