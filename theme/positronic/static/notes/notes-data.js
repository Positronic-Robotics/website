// The review comments of the launch preview: what changes from positronic.ro, and why.
window.LAUNCH_NOTES = [
 {
  "id": "menu",
  "pages": [
   "*"
  ],
  "target": "nav[aria-label=\"Site\"]",
  "change": "Menu: How it works, Pricing, Docs, Blog, Contact, then Log in and “Evaluate my model”. “How it works” replaces “For labs”. “Team” moves to the footer. “Contact” is new. The menu stays at the top while you scroll.",
  "why": "Your note of 21:10. Docs stays in the menu: our buyers are engineers, and they read the docs before they pay. Modal and Roboflow also keep Docs in the menu. Modal, Roboflow and Voxel51 have no Team item in the top menu. The Team page keeps its address, and the home line “Built by engineers…” opens it. Papers get no menu item: the PhAIL paper is in the footer.",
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
  "change": "New close on every page except the home page and the How it works page: an “Evaluate my model” button, “No sales call, no upfront commitment.”, and “To talk to us, use the contact form or write to hi@positronic.ro”.",
  "why": "Every page ends with the next step and the promise that you can start alone. Your note of 7 Dec: the old line “For custom requests, large volumes or other questions” went, so the close does not repeat the Contact page topics."
 },
 {
  "id": "footer",
  "pages": [
   "*"
  ],
  "target": "footer.site-footer",
  "change": "Footer links: Discord, PhAIL paper, GitHub, Blog, Contact, Team, Privacy policy, Cookie settings. New: a row with our accounts on LinkedIn, X, YouTube, GitHub and Discord.",
  "why": "Your plan of 21:13: Discord, paper, GitHub, blog and contact in the footer. Team comes here from the menu (your note of 21:10). The account row (open question D8) helps Google and AI assistants connect the site to our accounts. Remove it if you do not want it."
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
  "change": "The thin bar at the top now says “New: pay as you go evaluation is live · See pricing” and opens the Pricing page. After the launch, one setting turns it back into the newest blog post.",
  "why": "Your plan of 21:13: on launch day the bar announces the launch."
 },
 {
  "id": "home-makers",
  "pages": [
   "home"
  ],
  "target": "section.hero .hero-makers",
  "change": "New small line above the heading: “From the makers of PhAIL, the public physical AI leaderboard”. It opens phail.ai.",
  "why": "Your note of 8 Dec. PhAIL is proof that a visitor can check, so it goes first, above the question. The menu stays clean."
 },
 {
  "id": "home-h1",
  "pages": [
   "home"
  ],
  "target": "section.hero h1",
  "change": "Block 1, what it is. Heading: “Is your model a top model?”. Under it: “The new standard for physical AI evaluation”, then one sentence: “Test your robot model on real robots and in simulation. See every run, with a video and a score.”",
  "why": "Your plan of 21:13. “Robots seem to be everywhere…” now opens the How it works page."
 },
 {
  "id": "home-buttons",
  "pages": [
   "home"
  ],
  "target": "section.hero .actions",
  "change": "Two buttons: “Evaluate my model” opens the How it works page, and “See a sample report” goes down to the report tabs. The small price line under the buttons is gone.",
  "why": "Block 1 ends with the next step. The price comes once, in block 5."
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
  "change": "Block 2, why trust it. Under the logos: “Built by engineers from Google Search, Snowflake and Farfetch”. It opens the Team page.",
  "why": "Your note of 7 Dec (20:16) and your plan of 21:13. The investors stay on the Team page only, as they are now."
 },
 {
  "id": "home-quote",
  "pages": [
   "home"
  ],
  "target": "section.trusted .quote-home",
  "change": "One line from the Runway quote, with “Andy Chen, Head of Robotics, Runway”. It is the first sentence of the full quote on the How it works page.",
  "why": "Your ruling D281 a: “yes quotes definitely on the home page”. A customer’s own words build more trust than our own claims."
 },
 {
  "id": "home-proof",
  "pages": [
   "home"
  ],
  "target": "#proof",
  "change": "Block 3, the proof. Heading: “A demo shows the best run. We show every run.” On the left a real run plays: Runway Praxis-1 puts the banana on the plate. On the right: the PhAIL top five. Under them, three short lines: Real robots (simulation for scale), Blind runs (scoring fixed before the run), Independent (we train no models).",
  "why": "Your plan of 21:13: “The problem” and “How we solve it” become one proof block. Your note of 20:37: the video and the leaderboard side by side. The short words under each of the three lines are mine. Change them freely."
 },
 {
  "id": "home-panel",
  "pages": [
   "home"
  ],
  "target": "#proof .toplist",
  "change": "The panel is short now: “PhAIL, our public leaderboard”, the task and “% success in 4 min”, the top five, the human row, and one link: “See the full leaderboard”. The submit line and the date are gone.",
  "why": "Your note of 21:13: the panel was too wordy. It reads phail.ai at each build, so the numbers stay current. It makes no offer to submit to PhAIL: a visitor here buys an evaluation."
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
  "change": "Block 4, what you get: “Send your model. See how it performs.”, the four tabs, and one line: “Results usually the same day.” The paragraph is gone.",
  "why": "Your plan of 21:13: no paragraph."
 },
 {
  "id": "home-report",
  "pages": [
   "home"
  ],
  "target": "#report",
  "change": "Tabs Video, Robot data, Score, Report. The Video tab plays a second real run: FLUX-mimic-x puts the fork on the plate. The other three tabs show clean screens of a real report, all the same shape.",
  "why": "Your note of 20:37: a real video in the first tab. The banana run already plays in block 3, so the tab shows another run. With one shape, the frame keeps one height when you switch tabs. I took the operator’s run name out of the screens."
 },
 {
  "id": "home-price",
  "pages": [
   "home"
  ],
  "target": "#price",
  "change": "Block 5, the price: “Pay as you go: from $0.08 an episode in simulation, $12 on a real robot. Welcome credits for new teams.”, then “Evaluate my model”. “Welcome credits” opens the Pricing page. The close band with a second “Evaluate my model” button is gone from this page.",
  "why": "Your plan of 21:13. The two prices come from the live price list at each build, so they stay correct. Your last note: one button, next to the price."
 },
 {
  "id": "home-removed",
  "pages": [
   "home"
  ],
  "target": "#price",
  "change": "Gone from the home page: “Robots and simulators” (it is on Pricing), the community cards (Discord, the paper and GitHub are in the footer), the separate PhAIL block, and the box “Running evals at scale? For labs”.",
  "why": "Your plan of 21:13: each block answers one question of the visitor, so the rest goes."
 },
 {
  "id": "home-phail-word",
  "pages": [
   "home"
  ],
  "target": "#proof .toplist",
  "change": "“Leaderboard” everywhere. The word “benchmark” is gone from the site text.",
  "why": "Your note of 7 Dec."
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
  "change": "New intro under the heading: “Robots seem to be everywhere, or soon will be. How well they will perform is still a guess.” The buttons and the logo row under the heading are gone.",
  "why": "Your plan of 21:13: this line moves here from the home page. The Google title and description stay as they were."
 },
 {
  "id": "eval-steps",
  "pages": [
   "evaluation"
  ],
  "target": "section.flow",
  "change": "Three steps, each with a picture. 1 Send your model: an endpoint you serve or a container image. 2 We run it on real robots or in simulation: the same tasks for every model, every run blind and filmed. 3 You get the video, the robot data, the score and the report, usually the same day.",
  "why": "Your plan of 21:13. The steps replace the long parts “Physical AI needs an independent test” and “How teams solve it with us”. No picture shows “sending” a model, so step 1 shows a real run. Tell me if you want another picture."
 },
 {
  "id": "eval-trust",
  "pages": [
   "evaluation"
  ],
  "target": "#trust",
  "change": "“Why you can trust it”, in three lines: we train no models and sell no robots; the scoring is fixed before the first run; the method is public, with links to the PhAIL paper and GitHub.",
  "why": "Your plan of 21:13. The paper and GitHub show the method. The page makes no offer to submit to PhAIL (the self check-out rule)."
 },
 {
  "id": "eval-quote",
  "pages": [
   "evaluation"
  ],
  "target": "section.page-quote",
  "change": "The full Runway quote (Andy Chen) now comes after the trust lines, just before the price.",
  "why": "Your plan of 21:13: the quote, then the price line and the buttons."
 },
 {
  "id": "eval-pricing",
  "pages": [
   "evaluation"
  ],
  "target": "#start",
  "change": "The page ends with the price line “Pay as you go: from $0.08 an episode in simulation, $12 on a real robot. Welcome credits for new teams.” and two buttons: “Evaluate my model” and “Apply for welcome credits”. The close band with a second “Evaluate my model” button is gone from this page.",
  "why": "Your plan of 21:13. It is the same line as on the home page, from the same live price list. Your last note: one button, next to the price."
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
  "id": "pricing-budget",
  "pages": [
   "pricing"
  ],
  "target": "#rates .pf-budget",
  "change": "New line under the table: “A whole evaluation of 100 episodes of 2 minutes costs $1,200 on a real robot, $16 in MolmoSpaces and $135 in RoboLab, with the model on our servers.” The figures come from the live price list.",
  "why": "Open question D278. A buyer plans a budget for a whole evaluation, not for one episode. Foxglove and Roboflow show the cost of a whole job in the same way."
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
