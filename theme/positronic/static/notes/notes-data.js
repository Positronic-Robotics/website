// The review comments of the launch preview: what changes from positronic.ro, and why.
window.LAUNCH_NOTES = [
 {
  "id": "menu",
  "pages": [
   "*"
  ],
  "target": "nav[aria-label=\"Site\"]",
  "change": "Menu: Product, Pricing, Docs, About, Blog, Contact. “Product” replaces “For labs” and opens positronic.ro/physical-ai-evaluation; “Contact” is new. The menu stays at the top while you scroll.",
  "why": "The whole site is for labs. One evaluation page ranks better in Google than two. “Product” and a menu that stays in view, as on Scale and Foxglove (your notes, 7 Dec).",
  "after": "header.navbar",
  "strip": true
 },
 {
  "id": "bar-button",
  "pages": [
   "*"
  ],
  "target": ".navbar-app",
  "change": "New button “Evaluate my model”: it opens the Product page (on that page, the check-out). “Log in / Sign up” is now “Log in”.",
  "why": "The Product page explains the service, then ends with the check-out (your ruling, 3 Dec).",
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
  "change": "New heading. It was “Test your physical AI on real robots and in sim.” The heading has no full stop.",
  "why": "The first screen says what we sell, with the search word “evaluate” and “simulation” in full. Your note of 7 Dec: headings take no full stop. A small line above it asks “Is your model a top model?”."
 },
 {
  "id": "home-lede",
  "pages": [
   "home"
  ],
  "target": "section.hero .hero-lede",
  "change": "New line: real robots first (a Franka DROID arm or a two-arm YAM), then the RoboLab and MolmoSpaces simulators, and what you get. “Detailed report” opens the sample report below. It was “Your coding agent submits your model…”",
  "why": "Less text on top, real robots before simulation, and both robots we sell, not only the Franka arm (your notes, 7 Dec)."
 },
 {
  "id": "home-price",
  "pages": [
   "home"
  ],
  "target": "section.hero .hero-note",
  "change": "One small line under the buttons: from the cheapest episode price in simulation, no sales call, no upfront commitment, and “Talk to us”. The price comes from the live price list.",
  "why": "The price stays on the first screen, but as one small line under the buttons (your notes, 7 Dec). “No upfront commitment” is the accurate claim (your ruling, 3 Dec)."
 },
 {
  "id": "home-buttons",
  "pages": [
   "home"
  ],
  "target": "section.hero .actions",
  "change": "Two buttons: “Evaluate my model” (it was “Get started”) opens the Product page, and “See a sample report” opens the report below. “Talk to us” moves into the price line and opens Contact.",
  "why": "The order of Scale and Foxglove: heading, one line, two buttons (your notes, 7 Dec). The Product page answers questions before the check-out (your ruling, 3 Dec)."
 },
 {
  "id": "home-reel",
  "pages": [
   "home"
  ],
  "target": "section.reel figure",
  "change": "The dark loop of one run is now a 20-second race: four models do the same task on the same real arm, at real speed. Each time and rank shows when its run ends. The line under it: real robot, real speed (1x), no remote control.",
  "why": "A compact video with moving parts, real speed and the model names (your notes, 7 Dec). The runs and times come from phail.ai."
 },
 {
  "id": "home-panel",
  "pages": [
   "home"
  ],
  "target": "section.reel .toplist",
  "change": "New panel beside the video: the top five models of the PhAIL board, with % success, the human reference and “See the leaderboard”. It reads phail.ai at each build, so it shows the same numbers.",
  "why": "Proof on the first screen: results only, with no offer of a place on the board (your notes, 7 Dec)."
 },
 {
  "id": "home-refs",
  "pages": [
   "home"
  ],
  "target": "section.trusted .trusted-logos",
  "change": "The logo row moves up, under the buttons, into the first screen. “Trusted by” is now “Customers and partners”: Runway (design partner), mimic, and Nebius (founding partner of PhAIL).",
  "why": "Proof on the first screen (your notes, 7 Dec). Each company allows only these words. Runway: name and logo as design partner, no quote, no numbers."
 },
 {
  "id": "home-independent",
  "pages": [
   "home"
  ],
  "target": "section.trusted .trusted-independent",
  "change": "New line under the logos: “Makers of the PhAIL leaderboard · Independent: we train no models and we sell no robots.” The PhAIL line was under the logo in the menu bar.",
  "why": "You asked to move the PhAIL line into the proof row (your notes, 7 Dec) and to keep independence visible. Black Forest Labs stays off the row (your ruling, 7 Dec)."
 },
 {
  "id": "home-how",
  "pages": [
   "home"
  ],
  "target": "#how",
  "change": "“What you get” and “How it works” are now one short block: “You submit” and “You get”, then “No sales call, no upfront commitment. Built to work with coding agents.”",
  "why": "The page was too long (your note, 7 Dec). The coding-agent point stays, with no “self-serve” and no “pay-as-you-go model” in a heading."
 },
 {
  "id": "home-report",
  "pages": [
   "home"
  ],
  "target": "#report",
  "change": "The sample report is now a slideshow of four screens: report, successes, replay, one episode. Arrows and dots move it. The files are 164 KB in all.",
  "why": "Shorter and more visual, like a demo. The screens are our own GR00T run: no customer name, no email, no other client’s run."
 },
 {
  "id": "home-robots",
  "pages": [
   "home"
  ],
  "target": "#robots",
  "change": "New line: “Common manipulation tasks: tasks from the DROID dataset on the Franka arm, and the RoboLab and MolmoSpaces task sets in simulation.” It replaces “Tasks from real work”, and the section “How we are different” is gone.",
  "why": "It names the true task sources. Each point of “How we are different” is now in another section."
 },
 {
  "id": "home-phail",
  "pages": [
   "home"
  ],
  "target": "#phail",
  "change": "New PhAIL section: what it is, who it is for, the latest result (GPT-6.2 Astra first on DROID: Everyday tasks, 1 Dec) with its chart, and one link “See the leaderboard”. No “Submit your model”.",
  "why": "PhAIL proves we measure well, and the latest result shows it is active. A leaderboard entry starts only on phail.ai, and a person reviews it (founders, 3 Dec)."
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
  "why": "For labs is now part of the Product page. “Evals” is jargon; the path never uses it."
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
  "id": "eval-sections",
  "pages": [
   "evaluation"
  ],
  "target": "nav.section-links",
  "change": "New row of links to the sections of this page: For labs, Why it is hard, How it works, What you get, Pricing.",
  "why": "A long page gets a row of section links (your notes, 7 Dec)."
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
