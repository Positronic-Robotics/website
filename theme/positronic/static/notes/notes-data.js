// The review comments of the launch preview: what changes from positronic.ro, and why.
window.LAUNCH_NOTES = [
 {
  "id": "menu",
  "pages": [
   "*"
  ],
  "target": "nav[aria-label=\"Site\"]",
  "change": "Menu: How it works, Pricing, Docs, Team, Blog, Contact. “How it works” replaces “For labs” and opens positronic.ro/physical-ai-evaluation. “Team” replaces “About” and opens the same page as before. “Contact” is new. The menu stays at the top while you scroll.",
  "why": "Your notes of 7 Dec. The whole site is for labs, and one evaluation page ranks better in Google than two. The About page keeps its address, so old links still work.",
  "after": "header.navbar",
  "strip": true
 },
 {
  "id": "bar-button",
  "pages": [
   "*"
  ],
  "target": ".navbar-app",
  "change": "New button “Evaluate my model”: it opens the How it works page (on that page, the check-out). “Log in / Sign up” is now “Log in”.",
  "why": "The How it works page explains the service, then ends with the check-out (your ruling, 3 Dec).",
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
  "id": "home-newbar",
  "pages": [
   "home"
  ],
  "target": ".newbar",
  "change": "New thin bar at the very top: “New: <title of the newest blog post> · Read more”. It changes by itself with each new post.",
  "why": "Your note of 7 Dec, 20:37. It replaces the “Latest” row lower on the page."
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
  "change": "New line: “Robots seem to be everywhere, or soon will be. How well they will perform is still a guess. Test your model on real robots and in simulation, with a video and a result for every run.”",
  "why": "Your text of 7 Dec (20:16). “Real robots” and “simulation” stay in the line for search."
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
  "change": "Two buttons: “Evaluate my model” (it was “Get started”) opens the How it works page, and “See a sample report” opens the report below. “Talk to us” moves into the price line and opens Contact.",
  "why": "The order of Scale and Foxglove: heading, one line, two buttons (your notes, 7 Dec). The How it works page answers questions before the check-out (your ruling, 3 Dec)."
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
  "change": "Panel beside the video: “From PhAIL, the public leaderboard we run”, the top five models with “% success in 4 min”, the human reference, then “Physical AI labs can submit their model to PhAIL. Entries start on phail.ai, and a person reviews each one.” and “See the leaderboard”. It reads phail.ai at each build, so it shows the same numbers.",
  "why": "Your notes of 7 Dec. “4 min” is the PhAIL rule: a run counts as a success only when the robot finishes the task within 240 seconds. No “Submit” button, and no link from a place on the board to a paid evaluation (the founders’ rule of 3 Dec). The panel stays beside the video on a laptop screen. On this notes page the side list makes the page narrower, so the video and panel sit a little lower here than on the real site."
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
  "id": "home-team",
  "pages": [
   "home"
  ],
  "target": "section.trusted .trusted-team",
  "change": "New line under the logos: “Built by engineers from Google Search, Snowflake and Farfetch”. It opens the Team page.",
  "why": "Your note of 7 Dec (20:16). The bios on the Team page stay as they are. The investors wait for your answer to D280."
 },
 {
  "id": "home-mission",
  "pages": [
   "home"
  ],
  "target": "#problem",
  "change": "Part “The problem”: “Hype” struck out, then “Evidence”, and “A demo shows the best run. We show every run, on a real robot.” The label “Why Positronic” is gone.",
  "why": "Your note of 7 Dec, 20:37: the page tells the problem first, then how we solve it."
 },
 {
  "id": "home-solve",
  "pages": [
   "home"
  ],
  "target": "#solve",
  "change": "New part “How we solve it”: three short lines. Real robots first: simulation when you need scale. Blind runs: the scoring is fixed before the first run. Independent: we train no models and we sell no robots.",
  "why": "Your note of 7 Dec, 20:37. The row with PhAIL, the paper and open source moved to the end of the page."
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
  "change": "Part “What you get”, heading “Send your model. See how it performs.”: one line on what you send and how you submit, then four tabs.",
  "why": "Your note of 7 Dec, 20:37: this part comes after the problem and the solution."
 },
 {
  "id": "home-report",
  "pages": [
   "home"
  ],
  "target": "#report",
  "change": "Tabs Video, Robot data, Score, Report. The Video tab plays a real episode: Runway Praxis-1 puts the banana on the plate, at real speed. The other tabs show screens of a real report.",
  "why": "Your note of 7 Dec, 20:37: a real video in the first tab."
 },
 {
  "id": "home-robots",
  "pages": [
   "home"
  ],
  "target": "#robots",
  "change": "New line: “Common manipulation tasks: tasks from the DROID dataset on the Franka arm, and the RoboLab and MolmoSpaces task sets in simulation.” It replaces “Tasks from real work”. The part is lower on the page and more compact: four columns in one row.",
  "why": "It names the true task sources."
 },
 {
  "id": "home-phail",
  "pages": [
   "home"
  ],
  "target": "#phail",
  "change": "PhAIL is one short block: “PhAIL is our public leaderboard. Your own evaluation is private: the results go to you alone.” and “See the leaderboard”. The progress graph is gone.",
  "why": "Your note of 7 Dec, 20:37. The How it works page has the same block."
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
  "id": "home-community",
  "pages": [
   "home"
  ],
  "target": "#community",
  "change": "Last part: “Join the community”, then three cards side by side: Discord, Our paper and Open source. Under them: “Read the blog”.",
  "why": "Your note of 7 Dec, 20:37: the paper and open source go next to the Discord community."
 },
 {
  "id": "home-labs-box",
  "pages": [
   "home"
  ],
  "target": "section.page-cta",
  "change": "The box “Running evals at scale? For labs” is gone.",
  "why": "For labs is now part of the How it works page. “Evals” is jargon; the path never uses it."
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
  "id": "eval-quote",
  "pages": [
   "evaluation"
  ],
  "target": "section.lead-quote",
  "change": "The Runway quote (Andy Chen) is now larger and the first thing under the heading.",
  "why": "Your note of 7 Dec, 20:37."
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
  "change": "Part 1, “Physical AI needs an independent test”: your text on the problem. The labels Problem, Method and Protocol are gone, and so is the long text on trials and statistics.",
  "why": "Your note of 7 Dec: three parts, less narration. Heading: “needs”, not “has no”, because PhAIL is one independent test. Your note of 7 Dec, 20:37: “robot AI” is now “physical AI” in 3 places on this page. “Robot model” and “your model” stay."
 },
 {
  "id": "eval-solution",
  "pages": [
   "evaluation"
  ],
  "target": "#solution",
  "change": "Part 2, “How teams solve it with us”, in plain paragraphs: the same robot, objects and tasks for every model; the operator does not know which model runs; the scoring is fixed; every run is filmed. Then pay as you go, with a link to apply for welcome credits. “What you send, what comes back” is folded in.",
  "why": "Your note of 7 Dec: the method read dry. The text follows Vladimir’s post in pull request #71. The same method band on About is gone, so it shows in one place. Your note of 20:58: the line “built for coding agents” is gone, because the service is built for people. A coding agent stays only as one way to submit, next to the command line tool and the Python client."
 },
 {
  "id": "eval-results",
  "pages": [
   "evaluation"
  ],
  "target": "#results",
  "change": "Part 3, “What you get”, opens with: “PhAIL is our public leaderboard. Your own evaluation is private: the results go to you alone.” Then the video, the robot data, the score and the report, as four screens, and what teams use them for.",
  "why": "Your note of 7 Dec: the results, and what the team does with them. The long screens moved here from the home page. Your note of 20:58: the heading was “What you get and how you use it”. Now it is “What you get”, because each team decides how it uses the results."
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
 },
 {
  "id": "casing",
  "pages": [
   "home"
  ],
  "target": "section.hero h1",
  "change": "“physical AI” is in lower case inside a sentence and in headings. A capital stays at the start of a sentence and in a name: “PhAIL – the Physical AI Leaderboard”, “the Nebius × Positronic Physical AI Competition”.",
  "why": "Your note of 7 Dec (20:16). On the site pages, the one change was the Team page heading. Blog posts keep the title case of their headlines. A test now stops a capital inside a sentence."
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
