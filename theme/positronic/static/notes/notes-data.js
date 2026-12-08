// The review notes of the launch preview: for each part, what positronic.ro shows today, why it is not good, and what the new version does.
window.LAUNCH_NOTES = [
 {
  "id": "menu",
  "pages": [
   "*"
  ],
  "target": "nav[aria-label=\"Site\"]",
  "before": "The menu reads Pricing, Docs, For labs, About, Blog, Log in / Sign up.",
  "why": "“For labs” does not say what we sell, and it points buyers to a sales talk. No button starts an evaluation, and no page is for contact.",
  "now": "The menu reads How it works, Pricing, Docs, Blog, Contact, Log in, and a button “Evaluate my model”. The logo opens the home page, so the menu has no Home item. About moves to the footer. The menu stays at the top while the visitor scrolls.",
  "after": "header.navbar",
  "strip": true
 },
 {
  "id": "search",
  "pages": [
   "*"
  ],
  "target": ".ln-bar",
  "before": "The home page and For labs share one Google description. A positronic.ro link on LinkedIn, X or Slack shows only the small logo. The home title says “test your physical AI on real robots and in sim”.",
  "why": "A shared link with no picture gets fewer clicks. People search for “robot evaluation” and “physical AI evaluation”, and the titles do not use these words.",
  "now": "Each page has its own Google title, description and link picture. The home title is “Robot evaluation on real robots and in simulation”.",
  "after": ".ln-bar",
  "strip": true
 },
 {
  "id": "close",
  "pages": [
   "*"
  ],
  "target": "section.page-cta",
  "before": "A page ends with the text and no next step.",
  "why": "A visitor who has read the page has to look for what to do next.",
  "now": "Each page ends with an “Evaluate my model” button and “No sales call, no upfront commitment.” The contact form and hi@positronic.ro are one line below."
 },
 {
  "id": "footer",
  "pages": [
   "*"
  ],
  "target": "footer.site-footer",
  "before": "The footer has only the PhAIL paper, the privacy policy and the cookie settings.",
  "why": "Discord, GitHub, the blog and our social accounts are hard to find. Google and AI assistants cannot connect the site to our accounts.",
  "now": "The footer links Discord, the PhAIL paper, GitHub, the blog, Contact, About, and a row of our accounts on LinkedIn, X, YouTube, GitHub and Discord."
 },
 {
  "id": "home-newbar",
  "pages": [
   "home"
  ],
  "target": ".newbar",
  "before": "The home page has no announcement bar.",
  "why": "On launch day, a visitor must see at once that pay-as-you-go evaluation is live. A dark bar blends into the page.",
  "now": "A thin lime bar at the top says “New: pay as you go evaluation is live · See pricing”. After the launch, it shows the newest blog post."
 },
 {
  "id": "home-hero",
  "pages": [
   "home"
  ],
  "target": "section.hero h1",
  "before": "The first screen says “Test your physical AI on real robots and in sim”, with the buttons “Get started” and “Talk to us”.",
  "why": "It says what we do, but not why a visitor should trust the result, and the price is far down the page. “Talk to us” beside the main button pulls buyers toward a sales talk.",
  "now": "The heading asks “Is your model a top model?”. One sentence follows: “Evaluate your physical AI model on real robots and in simulation. Get an independent, third-party result, usually the same day, and see what to improve.” The buttons are “Evaluate my model” and “See pricing”. Under them, the price from the live price list: “Pay as you go: from $0.08 an episode in simulation, $12 on a real robot.”"
 },
 {
  "id": "home-trust",
  "pages": [
   "home"
  ],
  "target": "section.trusted .trusted-logos",
  "before": "A “Trusted by” row of logos, then the full Runway quote.",
  "why": "A visitor cannot check what the logos mean, who builds the service, or whether the result is independent.",
  "now": "One grey row of four logos: Runway, Black Forest Labs, Nebius, mimic. Each logo opens the page where that company names us. Under it: “Built by engineers from Google Search, Snowflake and Farfetch”, which opens the About page, and “Independent, transparent and open source”, where “open source” opens our evaluation code on GitHub. Then the full Runway quote."
 },
 {
  "id": "home-proof",
  "pages": [
   "home"
  ],
  "target": "#proof",
  "before": "The home page shows no real run and no results.",
  "why": "Every robot company shows a demo of its best run. Without proof, our claims read like theirs.",
  "now": "A proof block: “A demo shows the best run. We show every run.” A short video shows four models at the same task on one robot arm, side by side, each with its time and its place. Next to it are the PhAIL top five, under the title “From the makers of PhAIL, the public physical AI leaderboard”. They update at each build. Three short lines: real robots, blind runs, independent."
 },
 {
  "id": "home-how",
  "pages": [
   "home"
  ],
  "target": "#how",
  "before": "“How it works” lists four steps: sign up, connect the model, choose where it runs, get the results.",
  "why": "The steps describe our process. A buyer wants to see what comes back.",
  "now": "“Send your model. See how it performs.” Four tabs show a real report: Video, Robot data, Score, Report. One line: “Results usually the same day.” The headings on the home page are bigger."
 },
 {
  "id": "home-price",
  "pages": [
   "home"
  ],
  "target": "#price",
  "before": "The page ends with four robot and simulator cards with prices, a “See pricing” link and a box “Running evals at scale? For labs”.",
  "why": "Many blocks and no single next step. The “For labs” box sends buyers into a sales talk.",
  "now": "One line, “Pay per episode, with no sales call. Welcome credits for new teams.”, and one “Evaluate my model” button. The prices are in the first screen, and the robot list moves to Pricing."
 },
 {
  "id": "eval-page",
  "pages": [
   "evaluation"
  ],
  "target": "section.page-head h1",
  "before": "The page is “For labs” at positronic.ro/labs. Its heading is “The new standard of Physical AI evaluation”, with “Talk to us” as the main button.",
  "why": "In 90 days Google showed /labs 89 times, with no click. The page reads like a sales pitch for large labs.",
  "now": "The page is “How it works” at positronic.ro/physical-ai-evaluation, and the old address forwards here. The heading uses the search words: “Why physical AI models need evaluation on real robots and in simulation”."
 },
 {
  "id": "eval-steps",
  "pages": [
   "evaluation"
  ],
  "target": "section.flow",
  "before": "Three long parts, Problem, Method and Protocol, each with a “Learn more” link.",
  "why": "A visitor reads a lot before learning what to send and what comes back.",
  "now": "Three steps with pictures: send your model, we run it, you get the results. Then “Why you can trust it” in three lines, with links to the PhAIL paper and GitHub."
 },
 {
  "id": "eval-end",
  "pages": [
   "evaluation"
  ],
  "target": "#start",
  "before": "The page ends with the contact form.",
  "why": "The only next step is a sales conversation.",
  "now": "The page ends with the full Runway quote, the price line and two buttons: “Evaluate my model” and “Apply for welcome credits”."
 },
 {
  "id": "pricing-head",
  "pages": [
   "pricing"
  ],
  "target": "section.page-head .hero-lede",
  "before": "“Pay as you go, per episode and per minute. Volume discounts for committed spend.”, with the buttons “Sign up” and “Talk to us”.",
  "why": "“Sign up” does not say what the account is for. A buyer can fear a sales process before the first run.",
  "now": "The line adds “No sales call, no upfront commitment.” “Create an account” comes with one line: create a free account, add funds or apply for welcome credits, then submit the model. “Talk to us” opens the Contact page."
 },
 {
  "id": "pricing-examples",
  "pages": [
   "pricing"
  ],
  "target": "#rates .pf-example",
  "before": "The table gives a rate per episode and a rate per minute.",
  "why": "A buyer must do the arithmetic to plan a budget.",
  "now": "Two lines under the table give the cost of one run on a real robot and of a whole evaluation of 100 episodes. The figures come from the live price list."
 },
 {
  "id": "pricing-credits",
  "pages": [
   "pricing"
  ],
  "target": "#welcome-credits",
  "before": "The site gives no way to ask for welcome credits.",
  "why": "A new team that wants to try first has no path to start.",
  "now": "A “Welcome credits: apply” part. Its button opens the contact form with the topic chosen. A person reviews each request."
 },
 {
  "id": "contact",
  "pages": [
   "contact"
  ],
  "target": "section.page-head",
  "before": "positronic.ro/contact shows “page not found”. The only form is at the bottom of For labs.",
  "why": "A visitor with a partnership, press or volume question has no clear place to write.",
  "now": "One Contact page: the form with a “What is it about?” list, hi@positronic.ro, “Book a call”, and all our links. Every “Talk to us” button opens it."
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
