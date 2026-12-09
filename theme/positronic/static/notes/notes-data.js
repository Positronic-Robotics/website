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
  "now": "The menu reads How it works, Pricing, Docs, Blog, Contact, Log in / Sign up, and a button “Evaluate my model”. The logo opens the home page, so the menu has no Home item. The site has no About page: the method is on How it works, the founders' story on Home, and the founders and the backing on Contact. The old /about address opens Contact. The menu stays at the top while the visitor scrolls.",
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
  "now": "The “Keep in touch” sign-up for our news sits on top, in a lime-edged band, so a visitor sees it. Under it, one centred line holds every link: Discord, the PhAIL paper, GitHub, the blog, Contact, the privacy policy, the cookie settings, and our accounts on LinkedIn, X and YouTube."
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
  "now": "The first screen runs over a muted film of our robot arms in the lab, so a visitor sees real robots at once. The heading asks “Is your model a top model?”. The line under it: “Evaluate your physical AI model on real robots and in simulation. Get an independent, third-party score and in-depth, actionable data for future improvement.” One line in lime says why to trust it: “We run the public PhAIL leaderboard. We score each model in blind runs on real robot arms, and we train no models and sell no robots.” “PhAIL leaderboard” opens phail.ai, so the two sites send visitors to each other. The buttons are “Evaluate my model” and “See pricing”. Under them, the price from the live price list: “Pay as you go: from $0.08 an episode in simulation, $12 on a real robot.”"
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
  "id": "home-why",
  "pages": [
   "home"
  ],
  "target": "#why",
  "before": "The problem and our answer sit in two long bands on the home page: “The problem” and “How we solve it”.",
  "why": "A visitor reads two blocks of text before learning why the service exists, and the bands repeat the method that the evaluation page explains.",
  "now": "One short block, “Hype → Evidence” (“Hype” struck through), after what an evaluation includes and before the price line, so “Get your model evaluated” comes right after the customer logos. Every week brings a new model, a new demo, and a new claim. How well a model will actually perform in the real world is often a guess. This slows down model improvement and makes it hard for the industry to plan deployments. Then the founders’ story, signed by both: we met at Google, where evaluation is a full engineering discipline; physical AI doesn’t have one yet, so we’re building it. The method is public in the PhAIL paper, and the code is open source on GitHub."
 },
 {
  "id": "home-proof",
  "pages": [
   "home"
  ],
  "target": "#proof",
  "before": "The home page shows no real run and no results.",
  "why": "Every robot company shows a demo of its best run. Without proof, our claims read like theirs.",
  "now": "A proof block: “Get your model evaluated”, then “And submit it to our public leaderboard”, which opens the PhAIL entry page. One short video shows four models at the same task on one robot arm, side by side: Ai2 MolmoAct2, mimic FLUX-mimic-x, Physical Intelligence π0.5 and Runway Praxis-1. Its caption: “A demo shows the best run. We show every run, filmed at real speed.” Next to it are the PhAIL top five, under the title “Positronic Robotics, the makers of the PhAIL leaderboard”, and two links side by side in one font: “See the full leaderboard” and “Submit your model”. The submit link opens the PhAIL entry page, where a person reviews each entry, so no payment buys a place on the board. The top five update at each build."
 },
 {
  "id": "home-how",
  "pages": [
   "home"
  ],
  "target": "#how",
  "before": "“How it works” lists four steps: sign up, connect the model, choose where it runs, get the results.",
  "why": "The steps describe our process. A buyer wants to see what comes back.",
  "now": "“What does an evaluation include?” Under it: “Robot evaluation at scale becomes an API call.” Three tabs show a real report: Robot data (granular data on commercially relevant manipulation tasks: how far each episode got, and its time to success, the measure of the PhAIL paper), Score and Report. The video is in the proof block above, so the page plays one video. The headings on the home page are bigger."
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
  "now": "The page is “How it works” at positronic.ro/physical-ai-evaluation, and the old address forwards here. The first screen says “Physical AI evaluation, done properly”, then one short line, “Blind runs. Standardized tasks. Compare data, not demos.”, and “Our method” in three points, so it answers how and does not repeat the Home promise. Two buttons: “Evaluate my model” and “See a real report”. The search words “physical AI evaluation” stay in the heading and the Google title."
 },
 {
  "id": "eval-steps",
  "pages": [
   "evaluation"
  ],
  "target": "#method",
  "before": "Three long parts, Problem, Method and Protocol, each with a “Learn more” link.",
  "why": "A visitor reads a lot before learning what to send and what comes back. The problem read like a research paper, and the same method appeared in three places.",
  "now": "Under the short line, “Our method” says how, in three points: the same tasks for every model (the same objects and the same robot every time), the operator does not know the model (each episode goes to all models one after another, in random order), and scoring fixed in advance, with every run on video. The buttons under it are centred, as on the home page and on every button row of the page. Then two steps with pictures. Step 1, send your model: an endpoint or a container image, and the API is made for coding agents too, with a link to the docs. Step 2, we run it on real robot arms or in simulation, with a link to the list of robots and simulators just below. Step 3 is the in-depth data on each run, in four screens from a real run (two models, 20 tasks, 160 episodes), each in an app-window frame, with the episode replay first and full width; each screen opens in full size. A line offers custom evaluations: own tasks, own objects or a larger volume. The founders’ story moved to the home page."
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
  "id": "eval-end",
  "pages": [
   "evaluation"
  ],
  "target": "#start",
  "before": "The page ends with the contact form.",
  "why": "The only next step is a sales conversation.",
  "now": "The page ends on the open PhAIL board, under its own heading, “Open evaluation for the whole field”, so it does not repeat the first screen. We launched the PhAIL leaderboard, with Nebius and Toloka as partners, as an open, independent source of truth that helps teams decide what to deploy and levels the playing field. It names the companies the board ranks, OpenAI, Anthropic, NVIDIA, Physical Intelligence, Runway and mimic, each linked to its model on phail.ai, with the PhAIL paper and the code on GitHub. Then “Is your model a top model?”, the price line and two buttons: “Evaluate my model” and “Apply for welcome credits”."
 },
 {
  "id": "pricing-head",
  "pages": [
   "pricing"
  ],
  "target": "section.page-head .hero-lede",
  "before": "“Pay as you go, per episode and per minute. Volume discounts for committed spend.”, with the buttons “Sign up” and “Talk to us”.",
  "why": "“Sign up” does not say what the account is for. “Committed spend” sounds like a contract, and a buyer can fear a sales process before the first run.",
  "now": "The line reads “Pay as you go, per episode and per minute, with no sales call and no upfront commitment. For large volumes, talk to us about a discount.” Under it, three cards side by side: Welcome credits (apply), Pay as you go (create an account, add funds, submit the model) and Large volumes (talk to us)."
 },
 {
  "id": "pricing-examples",
  "pages": [
   "pricing"
  ],
  "target": "#rates .pf-example",
  "before": "The table gives a rate per episode and a rate per minute.",
  "why": "A buyer must do the arithmetic to plan a budget.",
  "now": "A calculator under the table: the visitor enters the number of episodes and picks a robot or a simulator, and sees the total at the chosen episode length. Two lines give the cost of one run on a real robot and of a whole evaluation of 100 episodes. The figures come from the live price list."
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
  "now": "One Contact page. Its first line: “Say hi! Reach out for custom evaluations—including high-volume requests—as well as partnerships or research. We’re also happy to share data and analysis with the press and media.” Beside the form: hi@positronic.ro and “Book a call”, then “Join Discord”, then a link to the news sign-up. On a phone, these come above the form. Under the form, a short row shows the two founders who answer, with a photo and one line each, and one line on the backing and our lab in the EU. That we train no models and sell no robots is said once, on Home. Every “Talk to us” button opens the page."
 }
];
// The summary for the founders at the top of the home page of the notes copy.
window.LAUNCH_SUMMARY = {
 "title": "The new positronic.ro",
 "lede": "The old site explained who we are. The new site sells evaluation: a visitor sees the method, a real report and the price, and starts an evaluation alone. Baselines are for the 30 days before the launch.",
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
   "expect": "How it works shows four screens of a real report, and the public PhAIL leaderboard shows where each ranked model stands.",
   "measure": "The share of How it works visitors who go on to check-out (Plausible)."
  },
  {
   "head": "The site is found for the words buyers search.",
   "why": "Almost every Google click came from a search for our name: fewer than 5 of 127 clicks in 28 days came from other words. Searches such as “robot policy validation” showed the site and got no clicks. A shared link showed only a small logo.",
   "expect": "Titles and descriptions use “robot evaluation” and “physical AI evaluation”, and each page has its own link picture for LinkedIn, X and Slack.",
   "measure": "Google clicks from searches without our name (Search Console). Baseline: fewer than 5 in 28 days."
  },
  {
   "head": "One clear story in fewer pages.",
   "why": "For labs, the evaluation page and About said the same things in our own words, so a visitor read the method three times and still had to look for the price.",
   "expect": "Five menu items: How it works, Pricing, Docs, Blog, Contact. The method reads in industry terms: standardized tasks, blind and randomized runs, scoring fixed in advance. For labs and About are merged into other pages, and their old addresses redirect.",
   "measure": "Home page bounce rate, the share of visitors who leave after one page (Plausible). Baseline: 53%."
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
