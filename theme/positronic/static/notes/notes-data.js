// The review notes of the launch preview: for each part, what positronic.ro shows today, why it is not good, and what the new version does.
window.LAUNCH_NOTES = [
 {
  "id": "menu",
  "pages": [
   "*"
  ],
  "target": "nav[aria-label=\"Site\"]",
  "before": "The menu reads Pricing, Docs, For labs, About, Blog, Log in / Sign up.",
  "why": "“For labs” led to a sales talk, and no button started an evaluation. A company that deploys robots had no page, and the public leaderboard, our strongest proof, was not in the menu.",
  "now": "The menu reads For labs, For industry, Pricing, Docs, Leaderboard and Contact, with “Log in / Sign up” and the button “Evaluate my model” on the right. For labs explains how an evaluation works. For industry is a new page for companies that deploy robots. Leaderboard opens phail.ai in a new tab, so the visitor keeps positronic.ro open. The logo opens the home page, the blog is in the footer, and the old /about address opens Contact. The menu stays at the top while the visitor scrolls.",
  "after": "header.navbar",
  "strip": true
 },
 {
  "id": "mobile-menu",
  "pages": [
   "*"
  ],
  "target": "nav[aria-label=\"Site\"]",
  "before": "On a phone, every menu link sits in a second row under the logo, with no menu button.",
  "why": "With more items, the row wraps over several lines and pushes the first screen down. A visitor on a phone sees links before the offer.",
  "now": "On a phone and a small tablet, the bar shows the logo, “Evaluate my model” and a menu button. The button opens the full menu over the page, and a tap on a link, a second tap on the button or the Escape key closes it. With a keyboard, Tab goes from the button into the menu. Without JavaScript the menu stays open under the bar, so every link still works.",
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
   "pricing",
   "contact",
   "other"
  ],
  "target": "section.page-cta",
  "before": "A page ends with the text and no next step.",
  "why": "A visitor who has read the page has to look for what to do next.",
  "now": "Pricing, Contact, Docs and the blog end with an “Evaluate my model” button and “No sales call, no upfront commitment.” Except on Contact itself, the contact form and hi@positronic.ro are one line below. On every page, “Evaluate my model” opens the check-out, and its text stays readable when a visitor points at it, taps it or reaches it with the Tab key."
 },
 {
  "id": "footer",
  "pages": [
   "*"
  ],
  "target": "footer.site-footer",
  "before": "The footer has only the PhAIL paper, the privacy policy and the cookie settings.",
  "why": "Discord, GitHub, the blog and our social accounts are hard to find. Google and AI assistants cannot connect the site to our accounts.",
  "now": "The “Keep in touch” sign-up for our news sits on top, in a lime-edged band, so a visitor sees it. Under it, the links stand in three groups: the blog, the PhAIL paper and GitHub; our accounts on LinkedIn and X, and Discord; Contact, the privacy policy and the cookie settings. On a phone, the groups are three short rows, so the footer stays small."
 },
 {
  "id": "home-newbar",
  "pages": [
   "home"
  ],
  "target": ".newbar",
  "before": "The home page has no announcement bar.",
  "why": "On launch day, a visitor must see at once that pay-as-you-go evaluation is live. A dark bar blends into the page.",
  "now": "A thin dark bar under the menu, in the ruler pattern of the header, says “New: pay-as-you-go evaluation is live · See pricing”, with only the word “New:” in lime. It shows on every page except Pricing, where it would point to itself. After the launch, it shows the newest blog post."
 },
 {
  "id": "home-hero",
  "pages": [
   "home"
  ],
  "target": "section.hero h1",
  "before": "The first screen says “Test your physical AI on real robots and in sim”, with the buttons “Get started” and “Talk to us”.",
  "why": "It does not show a real robot, does not say why to trust the result, and the price is far down the page. “Talk to us” beside the main button pulls buyers toward a sales talk.",
  "now": "The first screen runs over a muted film of our robot arms in the lab, so a visitor sees real robots at once. The heading asks “Is your model a top model?”. The line under it: “Evaluate your physical AI model on real robots and in simulation. Get an independent score and actionable data to iterate faster and deploy with confidence.” The buttons are “Evaluate my model” and “See pricing”. Under them, the price from the live price list: “Pay as you go: from $0.08 an episode in simulation, $12 on a real robot.” The first screen sells the evaluation only; the public leaderboard comes lower, as proof. On a phone the film is a lighter version, 0.6 MB in place of 1.0 MB, so it starts sooner on a slow mobile link."
 },
 {
  "id": "home-trust",
  "pages": [
   "home"
  ],
  "target": "section.trusted .trusted-logos",
  "before": "A “Trusted by” row of logos, then the full Runway quote.",
  "why": "A visitor cannot check what the logos mean, who builds the service, or whether the result is independent. A row of logos reads as a list of customers and partners.",
  "now": "One grey row of three logos of customers and partners: Runway, Nebius, mimic. Each logo opens the page where that company names us. Then the full Runway quote. The founders and their background are on the Contact page. The row sits close under the first screen."
 },
 {
  "id": "home-doors",
  "pages": [
   "home"
  ],
  "target": "#doors",
  "before": "Every button on the home page leads to the offer for teams that build models. A company that deploys robots finds nothing for its question.",
  "why": "Two kinds of buyers visit: teams that build a model and want a score, and companies that must choose a model to deploy. One path for both loses the second group.",
  "now": "“Why evaluation matters” heads two doors under the logos. Each door states “The problem”, then “Our solution”. “Building a model?”: a lab needs data on every checkpoint before release, and an in-house loop is expensive: robots, operators, scene resets and time taken from research. Our answer: a coding agent sends each checkpoint to our platform, we run it in simulation and on real robots, and the lab pays as it goes, only for the episodes it runs. “Deploying robots?”: a company must know which model fits its tasks before it deploys, and testing models alone is slow and costly. Our answer: an independent evaluation is the first step to a successful deployment; we test the models it considers on its own tasks and objects and recommend one, based on the data. Each door has one button (“Evaluate my model”, “Talk to us”) at the foot of the card, so the two buttons line up, and a link to its page."
 },
 {
  "id": "home-proof",
  "pages": [
   "home"
  ],
  "target": "#proof",
  "before": "The home page shows no real run and no results.",
  "why": "Every robot company shows a demo of its best run. Without proof, our claims read like theirs, and a bare leaderboard link does not say what it proves.",
  "now": "After “What you get” and just before the close, a block “A fair comparison, in the open”: on PhAIL, our open leaderboard, models are tested blind under the same conditions (the same task, the same robot, a random order, and an operator who does not know which model runs), and every result is published. The proof comes last before the ask, as on most product pages. One short video shows four models at the same task on one robot arm: Ai2 MolmoAct2, mimic FLUX-mimic-x, Physical Intelligence π0.5 and Runway Praxis-1. Under it: “We have already run more than 10,000 episodes of 15 models, with detailed data on each. Compare the models on PhAIL ↗”. The count comes from the phail.ai data, checked again on 11 December 2026: 10,571 model episodes on its four boards (real robot 4,121 and pick-and-place 990, RoboLab 3,240 and MolmoSpaces 2,879 in simulation), not counting 659 human-operator episodes; 15 models in all. The video loads only when the visitor scrolls near it. The block closes with a short note signed by both founders: they met at Google, where evaluation is a full engineering discipline, and they are building it for physical AI."
 },
 {
  "id": "home-why",
  "pages": [
   "home"
  ],
  "target": "#why",
  "before": "“How it works” lists four steps: sign up, connect the model, choose where it runs, get the results.",
  "why": "The steps describe our process. A buyer wants to know why to evaluate at all and what comes back, and report screenshots are too small to read on a phone.",
  "now": "“What you get from each evaluation”, in text, right after the doors. It speaks to both doors: a team that builds a model and a company that chooses one get the same report for each model. The cost of in-house testing and the pay-as-you-go price are said once, in the doors and the first screen, so this block does not repeat them. Three short cards: the success rate and successes per minute of robot time (compare models and checkpoints by one number), where the model fails, stage by stage (replay any episode from all its cameras and find the step to fix first) and the robot data (what the robot saw and did at each moment). For labs shows a drawn report of a real run and one real episode screen."
 },
 {
  "id": "home-price",
  "pages": [
   "home"
  ],
  "target": "#price",
  "before": "The page ends with four robot and simulator cards with prices, a “See pricing” link and a box “Running evals at scale? For labs”.",
  "why": "Many blocks and no single next step. The “For labs” box sends buyers into a sales talk.",
  "now": "One line, “Welcome credits for new teams.”, and one “Evaluate my model” button. The prices are in the first screen, and the robot list moves to Pricing."
 },
 {
  "id": "eval-page",
  "pages": [
   "evaluation"
  ],
  "target": "section.page-head h1",
  "before": "The page is “For labs” at positronic.ro/labs. Its heading is “The new standard of Physical AI evaluation”, with “Talk to us” as the main button.",
  "why": "In 90 days Google showed /labs 89 times, with no click. The page reads like a sales pitch for large labs.",
  "now": "The page is “For labs” in the menu, at positronic.ro/physical-ai-evaluation, and the old /labs address forwards here. The first screen says “Physical AI evaluation is now an API call”: a lab runs an evaluation the way it calls any other API. One short line says what the lab gets: “The evaluation API for labs: send your model, choose the robots and the scenes, and get a score plus the camera views and robot data of each episode. Self-service and agent-native, so your coding agent can run it too.” Two buttons: “Evaluate my model” and “See report data”. The search words “physical AI evaluation” stay in the heading and the Google title, and the Google description now names the API."
 },
 {
  "id": "eval-steps",
  "pages": [
   "evaluation"
  ],
  "target": "section.flow",
  "before": "Three long parts, Problem, Method and Protocol, each with a “Learn more” link.",
  "why": "A visitor reads a lot before learning what to send and what comes back. The problem read like a research paper, and the same method appeared in three places.",
  "now": "The page follows the order of an evaluation, the same order as its first line. Step 1, send your model: an endpoint or a container image, sent with one command, with a link to the docs. Step 2, choose the robots and the scenes: real robots or simulation, randomized scenes or each parameter set by the lab. Here the page gives the main reason in Vladimir’s blog post for a lab to use an outside evaluator: we run the robots and reset the scenes, so the lab’s team stays on research. A link leads to the list of robots and simulators just below, which also says that simulation runs many more episodes at a lower price. Step 3, the data, is the real report below."
 },
 {
  "id": "eval-support",
  "pages": [
   "evaluation"
  ],
  "target": "#support",
  "before": "The page named no robot, simulator or task. The robot cards were on Home, with prices only.",
  "why": "A lab decides first whether we run its robot and its kind of task. A page that names them answers that at once, and the names are the words a lab searches for.",
  "now": "A block “Robots, simulators and tasks” after the two steps, in a light frame so the steps 1-2-3 still read as one sequence, names what a customer can pick, with the tasks of each: the Franka FR3 in the DROID setup (tabletop tasks with everyday objects, and pick-and-place), the two-arm YAM, RoboLab on NVIDIA Isaac Lab (120 tasks in three categories) and MolmoSpaces (pick, pick-and-place, open and close tasks in household scenes). The names come from the live price list and the platform’s catalogue of evaluations. A link goes to the prices on Pricing."
 },
 {
  "id": "eval-setup",
  "pages": [
   "evaluation"
  ],
  "target": "section.flow li.flow-step:nth-child(2) h2",
  "before": "The page names no choice of scenes. Its Method part lists how we score: the same tasks for every model, an operator who does not know the model, and scoring fixed in advance.",
  "why": "A lab that tests its own model wants to control the conditions of the test. How we hide a model from the operator matters on a public leaderboard, not in a private evaluation, so it did not help the sale.",
  "now": "The choice of scenes is step 2 of the numbered steps, “Choose the robots and the scenes”: randomized scenes, with different camera positions and clutter, or each parameter set by the lab. The method block, its paper link and the blind-run claims are gone from the page. The agent-native line is said once, in the first lines of the page, and the report says “Your results stay private to your team”."
 },
 {
  "id": "eval-report",
  "pages": [
   "evaluation"
  ],
  "target": "#results",
  "before": "The page describes a report in words and shows none.",
  "why": "A buyer has to trust our words to know what an evaluation returns.",
  "now": "Step 3 shows a report drawn from our own real run on a Franka arm: two models, 20 tasks, 160 episodes. The drawing gives the run at a glance (84 successes in 160 episodes, with a bar for 57 fails, 9 timeouts and 10 safety stops), the score of each model (60% and 45%, with successes per minute of robot time) and three rows of the episode list, each with how far the episode got and how long it took. It is crisp at every screen size, where screenshots of the console had small text on a phone. Under it, one real screen of an episode replay stays: every camera and the robot data step by step, because a lab buyer wants to see that the replay and the data are real. Above them, a short list names what the report measures: the success rate of each model, successes per minute of robot time, how each episode ended, how far it got and how long it took, and the camera views with the robot data, step by step. Above that, a chart from our Robo House talk shows how far each episode got for five public models on a Franka arm (September 2026, about 38 episodes each); on a computer a pointer or the arrow keys show the counts at each stage, and on a phone the chart shows the counts of the last stage, and “See the full talk” opens the deck. A line offers custom evaluations: own tasks, own objects or a larger volume."
 },
 {
  "id": "eval-end",
  "pages": [
   "evaluation"
  ],
  "target": "#start",
  "before": "The page ends with the contact form.",
  "why": "The only next step is a sales conversation.",
  "now": "The page ends on “Is your model a top model?”, the price line and two buttons: “Evaluate my model” and “Apply for welcome credits”."
 },
 {
  "id": "industry-page",
  "pages": [
   "industry"
  ],
  "target": "#top h1",
  "before": "The site has no page for a company that deploys robots. Every page speaks to teams that build models.",
  "why": "A company that must choose a model to deploy is a buyer of evaluations too, often of large custom ones, and it finds no offer and no reason to write to us.",
  "now": "A For industry page at positronic.ro/robot-deployment. It opens on the founders’ “Hype → Evidence” line as its heading, and the line under it says why a company that deploys robots needs evidence: “Physical AI moves fast: every week brings a new model, a new demo and a new claim. How well a model will work on your robots is often a guess. Don’t deploy on a guess: know which model works on your own tasks first.” One button, “Talk to us”, opens the contact form with the new topic “Robot deployment”. The page has its own Google title, description and link picture, which keep the search words “robot deployment” and “physical AI model”."
 },
 {
  "id": "industry-do",
  "pages": [
   "industry"
  ],
  "target": "#what-we-do",
  "before": "Our services for deployments are not described anywhere on the site.",
  "why": "A buyer cannot see what we would do for them.",
  "now": "“What we do”, in three points in one row: custom evaluations with a recommendation (we test and compare the models the company considers on its own tasks and objects, and recommend the one to deploy, with the evidence); independent results (blind runs; we train no models and sell no robots); evidence to show the team: camera replays and robot data, with the tasks and results confidential."
 },
 {
  "id": "industry-why",
  "pages": [
   "industry"
  ],
  "target": "#why",
  "before": "The founders’ “Hype → Evidence” text is on the home page, before the price.",
  "why": "Its point, that a deployment cannot be planned on demos, speaks most to companies that deploy robots, so it opens their page. The founders’ story tells a buyer who stands behind the results, which matters on Home too.",
  "now": "The “Hype → Evidence” line now opens the page. The founders’ own story follows “What we do”, under “Why we built Positronic”: they met at Google, where evaluation is a full engineering discipline, and they are building it for physical AI, with the PhAIL paper and the code on GitHub, signed by both founders. A short version of it also closes the proof block on the home page. The page ends on “Tell us about your robots, your tasks and the models you consider.” and “Talk to us”."
 },
 {
  "id": "pricing-head",
  "pages": [
   "pricing"
  ],
  "target": "section.page-head .hero-lede",
  "before": "“Pay as you go, per episode and per minute. Volume discounts for committed spend.”, with the buttons “Sign up” and “Talk to us”.",
  "why": "“Sign up” does not say what the account is for. “Committed spend” sounds like a contract, and a buyer can fear a sales process before the first run.",
  "now": "The line reads “Pay only for the episodes you run.” Under it, three cards side by side: Welcome credits (apply), Pay as you go (create an account, add funds, submit the model) and Large volumes (talk to us). No sales call and no upfront commitment are said once, at the end of the page."
 },
 {
  "id": "pricing-examples",
  "pages": [
   "pricing"
  ],
  "target": "#rates .pf-note",
  "before": "The table gives a rate per episode and a rate per minute.",
  "why": "A buyer must do the arithmetic to plan a budget.",
  "now": "A calculator under the table: the visitor enters the number of episodes and picks a robot or a simulator, and sees the total at the chosen episode length. The figures come from the live price list. Under it, one short footnote; the worked examples are gone, because the calculator shows the same totals."
 },
 {
  "id": "pricing-phone",
  "pages": [
   "pricing"
  ],
  "target": "#rates",
  "before": "On a phone, the section label kept its own column, and the rates, the calculator and the cards got a strip about a third of the screen wide. Contact and Docs had the same squeeze.",
  "why": "A buyer on a phone could not read the prices or use the calculator.",
  "now": "On a phone, the label sits above its section, and the rates, the calculator and the cards use the full width of the screen. The same fix applies on Contact and Docs."
 },
 {
  "id": "pricing-credits",
  "pages": [
   "pricing"
  ],
  "target": "#plans .plan",
  "before": "The site gives no way to ask for welcome credits.",
  "why": "A new team that wants to try first has no path to start.",
  "now": "The first Pricing card offers welcome credits. Its button opens the contact form with the topic chosen. A person reviews each request."
 },
 {
  "id": "contact",
  "pages": [
   "contact"
  ],
  "target": "section.page-head",
  "before": "positronic.ro/contact shows “page not found”. The only form is at the bottom of For labs.",
  "why": "A visitor with a partnership, press or volume question has no clear place to write, and our Discord community is hard to find. Nothing shows who answers.",
  "now": "One Contact page. Its first line: “Say hi! Ask about custom or high-volume evaluations, partnerships, research or press.” Beside the form: hi@positronic.ro and “Book a call”, then “Join Discord”, then a link to the news sign-up. On a phone, these come above the form. Under the form, a short row shows the two founders who answer, with a photo and one line each, and one line on the backing and our lab in the EU. That we train no models and sell no robots is said once, on For industry. Every “Talk to us” button opens the page."
 }
];
// The summary for the founders at the top of the home page of the notes copy.
window.LAUNCH_SUMMARY = {
 "title": "The new positronic.ro",
 "lede": "The old site explained who we are. The new site sells evaluation: a visitor sees what an evaluation measures, a real report and the price, and starts an evaluation alone. Baselines are for the 30 days before the launch.",
 "items": [
  {
   "head": "A visitor starts an evaluation alone, with no sales call.",
   "why": "The old site had no button that started an evaluation. “For labs” led to a sales talk, and the price was on one page only. Buyers who want to try a model first had no way in.",
   "expect": "An “Evaluate my model” button on every page, the price on the first screen, three ways to start on Pricing (welcome credits, pay as you go, large volumes) and a cost calculator.",
   "measure": "Clicks from the site to check-out (Plausible). Baseline: 43 clicks from 863 visitors."
  },
  {
   "head": "The buyer sees a real result before paying.",
   "why": "The old site described a report but showed none. A buyer had to trust our words to know what an evaluation returns.",
   "expect": "For labs shows a report drawn from a real run and one real episode screen, and the home page links the public PhAIL leaderboard, with the replays and data of its runs.",
   "measure": "The share of For labs visitors who go on to check-out (Plausible)."
  },
  {
   "head": "The site is found for the words buyers search.",
   "why": "Almost every Google click came from a search for our name: fewer than 5 of 127 clicks in 28 days came from other words. Searches such as “robot policy validation” showed the site and got no clicks. A shared link showed only a small logo.",
   "expect": "Titles and descriptions use “robot evaluation” and “physical AI evaluation”, and each page has its own link picture for LinkedIn, X and Slack.",
   "measure": "Google clicks from searches without our name (Search Console). Baseline: fewer than 5 in 28 days."
  },
  {
   "head": "One clear story in fewer pages.",
   "why": "For labs, the evaluation page and About said the same things in our own words, so a visitor read the method three times and still had to look for the price. The home page also asked visitors to submit models to our leaderboard, which read as the offer.",
   "expect": "The menu names the two buyers and the proof: For labs, For industry, Pricing, Docs, Leaderboard, Contact. The home page sells evaluation and shows PhAIL once, as proof. The labs page says what a lab sets and gets: the robots, the scenes and the measures of the report.",
   "measure": "Home page bounce rate, the share of visitors who leave after one page (Plausible). Baseline: 53%."
  },
  {
   "head": "A company that deploys robots has its own path.",
   "why": "The old site spoke only to teams that build models. A company that must choose a model to deploy found no offer and no contact topic.",
   "expect": "A door on the home page and a For industry page: custom evaluations on the company’s own tasks, advice on which model to deploy, and a “Robot deployment” topic on the contact form.",
   "measure": "Visits to the For industry page and contact forms with the topic “Robot deployment” (Plausible). Baseline: 0, the page is new."
  },
  {
   "head": "Every reason to talk to us has one Contact page.",
   "why": "The old site had few contact topics, no way to ask for welcome credits, and no face behind the company.",
   "expect": "One form for welcome credits, custom and large-volume evaluations, partnerships, research and press, with hi@positronic.ro, a call booking link and the two founders.",
   "measure": "Contact forms sent (Plausible “Lead”), and welcome-credit requests among them. Baseline: 3 forms."
  }
 ]
};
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
