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
  "change": "New close on every page: an “Evaluate my model” button, “No sales call, no upfront commitment.”, and “To talk to us, use the contact form or write to hi@positronic.ro”.",
  "why": "Every page ends with the next step and the promise that you can start alone. Your note of 7 Dec: the old line “For custom requests, large volumes or other questions” went, so the close does not repeat the Contact page topics."
 },
 {
  "id": "footer",
  "pages": [
   "*"
  ],
  "target": "footer.site-footer",
  "change": "New links in the footer: GitHub (our open-source tools), Discord and Blog. The menu stays short. The other social links (LinkedIn, X, YouTube) are a separate proposal: pull request #75.",
  "why": "Your notes of 7 Dec: GitHub, Discord and the blog in the footer, not in the menu."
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
  "change": "New heading: “The new standard for physical AI evaluation”. It was “Test your physical AI on real robots and in sim.”",
  "why": "Your pick of 7 Dec, until you choose the final headline. Other options: “Hype-free physical AI.”, “Real-robot evaluation for every team.”, “Know how your robot model performs before you deploy it.” The heading has no full stop, by your earlier rule for headings."
 },
 {
  "id": "home-lede",
  "pages": [
   "home"
  ],
  "target": "section.hero .hero-lede",
  "change": "New line: “Robots are everywhere. How well they will perform is still a guess. Test your model on real robots and in simulation, with a video and a score for every run.”",
  "why": "Your text of 7 Dec. “Real robots” and “simulation” stay in the line for search."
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
  "change": "One grey row of four logos under the buttons: Runway, Black Forest Labs, Nebius, mimic. No labels and no roles. Each logo opens the page where that company names us. The logos turn white when you point at them.",
  "why": "Your notes of 7 Dec: one subtle row, black and white, no “design partner” or “founding partner”. Black Forest Labs names us as the evaluator on its FLUX 3 Action page. We have no written OK from them for the logo. A mimic quote goes under this row when mimic sends one."
 },
 {
  "id": "home-mission",
  "pages": [
   "home"
  ],
  "target": "#why",
  "change": "New section “Why evaluate”, early on the page: “Hype” struck out, then “Evidence”; the line “Teams deploy robot AI models blind. We show how each model really performs on a real robot.”; and three links: PhAIL, our paper, our open-source tools on GitHub.",
  "why": "Your note of 7 Dec: the mission early, with proof that links out. No offer of a place on the leaderboard."
 },
 {
  "id": "home-claims",
  "pages": [
   "home"
  ],
  "target": "section.claims",
  "change": "Three short bold claims, with no heading: Real robots first, Blind runs, Independent. Each has one short line under it.",
  "why": "Your note of 7 Dec: “How we are different” as three claims that do not repeat “What you get”. They replace the line “Makers of the PhAIL leaderboard · Independent” under the logos, so no point shows twice."
 },
 {
  "id": "home-headings",
  "pages": [
   "home"
  ],
  "target": "#how h2",
  "change": "All section headings on the home page are bigger and bolder.",
  "why": "Your note of 7 Dec: stronger headings."
 },
 {
  "id": "home-how",
  "pages": [
   "home"
  ],
  "target": "#how",
  "change": "Section “How to evaluate”: one line on what you send and how you submit (command line tool, Python client or a coding agent), the tabs below, and a link to the full list on the Product page.",
  "why": "Section headings in a “Why evaluate” / “How to evaluate” style (your note, 7 Dec). Only the most important things, with no repeats."
 },
 {
  "id": "home-report",
  "pages": [
   "home"
  ],
  "target": "#report",
  "change": "“What you get” is now one row of tabs: Video, Robot data, Score, Report. A click shows one picture in one frame. “See a sample report” opens the Report tab. The long screens moved to the Product page.",
  "why": "Your note of 7 Dec: visual and compact. The screens are our own run: no customer name, no other client’s run."
 },
 {
  "id": "home-robots",
  "pages": [
   "home"
  ],
  "target": "#robots",
  "change": "New line: “Common manipulation tasks: tasks from the DROID dataset on the Franka arm, and the RoboLab and MolmoSpaces task sets in simulation.” It replaces “Tasks from real work”.",
  "why": "It names the true task sources."
 },
 {
  "id": "home-phail",
  "pages": [
   "home"
  ],
  "target": "#phail",
  "change": "PhAIL section: heading “We make PhAIL, the public leaderboard for physical AI”, what it ranks, “A model on PhAIL gets a public, independent check. Entries start on phail.ai, and a person reviews each one.”, the latest result with its chart, and “See the leaderboard”. No “Submit your model” button.",
  "why": "Your note of 7 Dec. This line is on the home page only: the Product page and the check-out make no leaderboard offer."
 },
 {
  "id": "home-phail-word",
  "pages": [
   "home"
  ],
  "target": "#phail h2",
  "change": "“Leaderboard” everywhere. The word “benchmark” is gone from the site text.",
  "why": "Your note of 7 Dec."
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
  "id": "home-community",
  "pages": [
   "home"
  ],
  "target": "#community",
  "change": "New last part before the close: “Join the community. People who build and test physical AI share results, tools and research.”, with “Join our Discord” and “Read the blog”.",
  "why": "Your note of 7 Dec. Discord and the blog also stay in the footer."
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
  "change": "New “Evaluate my model” opens the check-out. “Talk to us” opens Contact. “See the leaderboard” stays.",
  "why": "This page is the last step before the check-out."
 },
 {
  "id": "eval-standing",
  "pages": [
   "evaluation"
  ],
  "target": "section.standing .standing-cell:nth-child(2)",
  "change": "Under PhAIL: “Our public leaderboard”. It was “Our physical AI leaderboard”. Runway and Nebius are grey, with no “Design partner” or “Founding partner of PhAIL”.",
  "why": "One word for PhAIL on every page: leaderboard. Partner logos in grey with no roles, as on the home page (your notes, 7 Dec).",
  "after": "section.standing"
 },
 {
  "id": "eval-sections",
  "pages": [
   "evaluation"
  ],
  "target": "nav.section-links",
  "change": "New row of links to the three parts of this page and the price: The problem, How teams solve it, Results, Pricing.",
  "why": "A long page gets a row of section links (your notes, 7 Dec)."
 },
 {
  "id": "eval-problem",
  "pages": [
   "evaluation"
  ],
  "target": "#problem",
  "change": "Part 1, “Robot AI needs an independent test”: your text on the problem. The labels Problem, Method and Protocol are gone, and so is the long text on trials and statistics.",
  "why": "Your note of 7 Dec: three parts, less narration. Heading: “needs”, not “has no”, because PhAIL is one independent test."
 },
 {
  "id": "eval-solution",
  "pages": [
   "evaluation"
  ],
  "target": "#solution",
  "change": "Part 2, “How teams solve it with us”, in plain paragraphs: the same robot, objects and tasks for every model; the operator does not know which model runs; the scoring is fixed; every run is filmed. Then: built for coding agents, “a few prompts to get a model running”, and pay as you go, with a link to apply for welcome credits. “What you send, what comes back” is folded in.",
  "why": "Your note of 7 Dec: the method read dry. The text follows Vladimir’s post in pull request #71. The same method band on About is gone, so it shows in one place."
 },
 {
  "id": "eval-results",
  "pages": [
   "evaluation"
  ],
  "target": "#results",
  "change": "Part 3: the video, the robot data, the score and the report, as four screens in a 2 by 2 grid, and what teams use them for. The results go to you alone.",
  "why": "Your note of 7 Dec: the results, and what the team does with them. The long screens moved here from the home page."
 },
 {
  "id": "eval-pricing",
  "pages": [
   "evaluation"
  ],
  "target": "#start",
  "change": "The contact form at the end is gone. Now: “Start on your own and pay as you go”, “No sales call, no upfront commitment”, every way to submit, the check-out button, “See pricing” and “Apply for welcome credits”.",
  "why": "The price and the path to the check-out sit together. Your note of 7 Dec: offer welcome credits near “See pricing”."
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
  "id": "pricing-account",
  "pages": [
   "pricing"
  ],
  "target": "section.page-head .pf-steps",
  "change": "“Sign up” is now “Create an account”, with one line under it: “Create a free account, add funds or apply for welcome credits, then submit your model.”",
  "why": "Your note of 7 Dec: the button now says what the account is for."
 },
 {
  "id": "pricing-example",
  "pages": [
   "pricing"
  ],
  "target": "#rates .pf-example",
  "change": "New line under the table: “On a real robot, each run costs a fixed $6, plus $3 for each minute the robot works. A 2-minute run costs $12, a 3-minute run $15.” The figures come from the live price list.",
  "why": "Your note of 7 Dec: “+ $3 per minute” alone was not clear. The line names the real robot, because a simulator has other rates."
 },
 {
  "id": "pricing-credits",
  "pages": [
   "pricing"
  ],
  "target": "#welcome-credits",
  "change": "New part “Welcome credits: apply”. The button opens the contact form with the topic “Welcome credits” chosen. The form then asks what the team builds and on which robot or simulator. No amount shows.",
  "why": "Your note of 7 Dec. A person reviews each request and replies from hi@positronic.ro."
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
  "change": "New page positronic.ro/contact. Its first line: “Talk to us about large-volume or custom evaluations, advice on physical AI models based on our data, partnerships, research with universities, or press and media.”",
  "why": "Your note of 7 Dec. Today this address shows “page not found”."
 },
 {
  "id": "contact-topic",
  "pages": [
   "contact"
  ],
  "target": "#contact-topic",
  "change": "New list “What is it about?” with the same topics, plus “Welcome credits” and “Other”. “Welcome credits” adds two fields: what the team builds, and the robot or simulator.",
  "why": "Your note of 7 Dec. The topic arrives at hi@ at the top of the message."
 },
 {
  "id": "contact-heard",
  "pages": [
   "contact"
  ],
  "target": ".contact-heard",
  "change": "“How did you hear about us?” is now optional, with two new answers: “The PhAIL leaderboard” and “An event”.",
  "why": "Your note of 7 Dec. Until phail.ai pull request #213 is live, these two answers are saved as “Other”, with the answer kept."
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
  "Simulation",
  "a computer copy of a robot and its scene."
 ],
 [
  "Leaderboard",
  "a public ranking of models on the same tasks and scores. PhAIL is ours."
 ],
 [
  "Blind run",
  "the operator does not know which model runs."
 ]
];
