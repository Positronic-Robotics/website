Title: GPT-6.2 Astra takes first place on DROID: Everyday tasks
Date: 2026-12-01
Category: Blog
Slug: gpt-6-2-astra-first-on-droid
Author: Dmitry Matov
Image: media/droid-gpt-6-2-astra-card.jpg
Header_image: no
Summary: The DROID: Everyday tasks board has a new leader. OpenAI GPT-6.2 Astra takes first place, far ahead of its predecessor GPT-6 Astra. Two more language models join the board this month: Anthropic Claude Fable 5.2 and Google Gemini 4 Neon.

The [DROID: Everyday tasks](https://phail.ai/benchmark/droid) board has a new leader. ![]({static}/media/logo-openai.svg){: .inline-logo }[OpenAI GPT-6.2 Astra](https://phail.ai/model/OpenAI%20GPT-6.2%20Astra?benchmark=droid) takes first place, far ahead of its predecessor ![]({static}/media/logo-openai.svg){: .inline-logo }[GPT-6 Astra](https://phail.ai/model/OpenAI%20GPT-6%20Astra?benchmark=droid). Two more language models join the board this month: ![]({static}/media/logo-anthropic.svg){: .inline-logo }[Anthropic Claude Fable 5.2](https://phail.ai/model/Anthropic%20Claude%20Fable%205.2?benchmark=droid) and ![]({static}/media/logo-google.svg){: .inline-logo }[Google Gemini 4 Neon](https://phail.ai/model/Google%20Gemini%204%20Neon?benchmark=droid).

| | Reliability @ 240 s (board) | Success within 480 s |
|---|---|---|
| ![]({static}/media/logo-openai.svg){: .inline-logo }GPT-6.2 Astra | 78.5 % | 81 % |
| ![]({static}/media/logo-anthropic.svg){: .inline-logo }Claude Fable 5.2 | 59.3 % | 73 % |
| ![]({static}/media/logo-openai.svg){: .inline-logo }GPT-6 Astra | 53.5 % | 63 % |
| ![]({static}/media/logo-google.svg){: .inline-logo }Gemini 4 Neon | 44.5 % | 66 % |

The 240 s figures are the board's Reliability. The 480 s figures are the share of each model's board episodes that succeed within 480 s. All four models ran with a 480 s limit.
{: .table-note }

### GPT-6.2 Astra against GPT-6 Astra: less thinking, more doing

We put GPT-6.2 Astra on the same Franka arm and the same everyday DROID tasks as GPT-6 Astra. The new model spends less time thinking at each step and moves the hand farther with each decision. It needs fewer attempts and finishes far more tasks inside the time limit.

<figure style="margin: 2rem 0;">
  <video controls playsinline muted preload="metadata" poster="{static}/media/droid-gpt-6-2-astra-towel-pan-poster.jpg" style="width: 100%; max-width: 480px; height: auto; border-radius: 8px; display: block; margin: 0 auto;">
    <source src="{static}/media/droid-gpt-6-2-astra-towel-pan.mp4" type="video/mp4">
  </video>
  <figcaption>GPT-6.2 Astra: "Use the towel to wipe the pan", in real time. <a href="https://phail.ai/episode/880a5a30c1">Open the episode on phail.ai</a>.</figcaption>
</figure>

The arm still moves in a start-stop rhythm: it stops while the model thinks. But each move is precise, and the arm completes the task in 50 s. On this task, no robot model on the board was faster: the fastest of them took 64 s, and most did not complete it. Our human operator took 101 s.

#### Where the gain comes from

The chart below comes from a run of both models on the same 100 tasks, one episode per task.

<figure style="margin: 2rem 0;">
  <img src="{static}/media/droid-gpt-6-2-astra-by-operation.png" alt="Success rate by operation, GPT-6 Astra against GPT-6.2 Astra, on 92 single-step DROID tasks" style="width: 100%; height: auto; border-radius: 8px;">
</figure>

GPT-6.2 Astra gains on every operation except folding, flipping, stacking and pressing. Most of the gain comes from putting objects in, taking them out, and pushing them. The open/close and wipe/stir groups have four tasks each, so one task moves their rate by 25 points.

Thin objects such as pens, markers, spoons, knives and keys show the same pattern: 35 % for GPT-6 Astra and 77 % for GPT-6.2 Astra. A thin object needs a precise grasp, and a missed grasp costs a new attempt. GPT-6 Astra closed the gripper two or more times in 51 % of its episodes. GPT-6.2 Astra did so in 35 %.

#### Less thinking per step

GPT-6.2 Astra uses less than half the reasoning tokens of GPT-6 Astra per call. Each call takes much less time, image upload and our checks included.

#### More motion per step

GPT-6.2 Astra moves and turns the hand farther with each call than GPT-6 Astra. With longer moves, it needs fewer calls per episode.

#### Faster episodes, fewer tokens

Fewer and faster calls make much shorter episodes. With fewer calls, the model also reads about half as much input per episode.

### Welcome, Claude Fable 5.2 and Gemini 4 Neon

Two more language models now drive the arm on DROID: Anthropic's Claude Fable 5.2 and Google's Gemini 4 Neon. They ran with the same LLM policy, prompt, cameras and motion limits as the two Astras, with a medium thinking setting each.

On the board, Claude Fable 5.2 is level with FLUX 3 Action. Gemini 4 Neon ranks lower.

<figure style="margin: 2rem 0;">
  <img src="{static}/media/droid-four-llm-policies.png" alt="Four LLM policies on the same 100 DROID tasks, in the order GPT-6 Astra, GPT-6.2 Astra, Claude Fable 5.2, Gemini 4 Neon. Time per model call, median: 9.7 s, 5.4 s, 12.9 s, 21.0 s. Reasoning tokens per call, mean: 159, 67, 895, 1,636. Output tokens per call, mean, with reasoning: 279, 180, 1,145, 1,787. Model calls per episode, median: 14, 8, 10, 10. Episode time, median: 170 s, 69 s, 142 s, 238 s. Hand move per step, mean: 0.19 m, 0.23 m, 0.27 m, 0.21 m. Hand turn per step, mean: 7.9°, 11°, 7.6°, 8.8°." style="width: 100%; height: auto; border-radius: 8px;">
</figure>

Lime marks the lowest value in each of the first five rows. Output tokens include the reasoning tokens. Claude Fable 5.2's records hold no separate count of its thinking tokens, so its figure is its output tokens minus the tokenizer count of its visible reply. The hand rows count the move calls that end by 240 s; the other rows count all calls.
{: .table-note }

Both models ran with a 480 s limit per episode, as the two Astras did, and both finish more tasks in the extra time. GPT-6.2 Astra has all of its successes before 240 s, so the extra time does not change its rate.

<figure style="margin: 2rem 0;">
  <img src="{static}/media/droid-success-by-time-limit.png" alt="Success rate against the time limit on DROID. GPT-6.2 Astra reaches 81 % before 240 s and stays there. Claude Fable 5.2, Gemini 4 Neon and GPT-6 Astra keep climbing up to 480 s. FLUX-mimic-x and Cosmos3 Nano ran up to 240 s, so their curves stop there." style="width: 100%; height: auto; border-radius: 8px;">
</figure>

Gemini 4 Neon gains the most from the extra time: about a third of its successes came after 240 s. At 480 s both newcomers pass GPT-6 Astra, and neither reaches GPT-6.2 Astra.

The board ranks every model at 240 s. The other models on the board ran with a 240 s limit, so the 480 s results compare the four language models with each other only.

The two newcomers need about as many calls per episode as GPT-6.2 Astra, but each call takes longer. Gemini 4 Neon thinks the longest: it writes by far the most reasoning tokens per call.

### The setup

Our LLM policy drives the arm from camera images. At each call, the model gets the newest images and the measured hand pose. It returns a short path of hand waypoints with a gripper command for each, and a note that says what it sees.

### The board this month

<ol class="board-list" aria-label="DROID: Everyday tasks board">
  <li class="board-head" aria-hidden="true"><span class="board-head-rank">Rank</span><span class="board-head-num">Reliability<small>% success, 240 s</small></span><span class="board-head-num">Speed<small>tasks/min</small></span></li>
  <li class="board-row board-row--ref">
    <span class="board-rank">–</span>
    <img class="board-icon" src="{static}/media/logo-teleop.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Human%20operator?benchmark=droid">Human operator</a><span class="board-maker">baseline</span></span>
    <span class="board-score">95.3%</span>
    <span class="board-speed">1.83</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 95.3%"></span></span>
  </li>
  <li class="board-row board-row--lead">
    <span class="board-rank">1</span>
    <img class="board-icon" src="{static}/media/logo-openai.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/OpenAI%20GPT-6.2%20Astra?benchmark=droid">GPT-6.2 Astra</a><span class="board-maker">OpenAI</span></span>
    <span class="board-score">78.5%</span>
    <span class="board-speed">0.82</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 78.5%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">2–5</span>
    <img class="board-icon" src="{static}/media/logo-mimic.png" alt="">
    <span class="board-model"><a href="https://phail.ai/model/mimic%20FLUX-mimic-x?benchmark=droid">FLUX-mimic-x</a><span class="board-maker">mimic</span></span>
    <span class="board-score">66.4%</span>
    <span class="board-speed board-speed--fastest" title="Fastest on this board"><span class="board-fast-mark" aria-hidden="true"></span>3.12</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 66.4%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">2–6</span>
    <img class="board-icon" src="{static}/media/logo-nvidia.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/NVIDIA%20Cosmos3%20Nano?benchmark=droid">Cosmos3 Nano</a><span class="board-maker">NVIDIA</span></span>
    <span class="board-score">63.5%</span>
    <span class="board-speed">1.25</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 63.5%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">2–6</span>
    <img class="board-icon" src="{static}/media/logo-runway.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Runway%20Praxis-1?benchmark=droid">Praxis-1</a><span class="board-maker">Runway</span></span>
    <span class="board-score">61.8%</span>
    <span class="board-speed">1.81</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 61.8%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">2–9</span>
    <img class="board-icon" src="{static}/media/logo-anthropic.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Anthropic%20Claude%20Fable%205.2?benchmark=droid">Claude Fable 5.2</a><span class="board-maker">Anthropic</span></span>
    <span class="board-score">59.3%</span>
    <span class="board-speed">0.50</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 59.3%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">3–7</span>
    <img class="board-icon" src="{static}/media/logo-black-forest-labs.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Black%20Forest%20Labs%20FLUX%203%20Action?benchmark=droid">FLUX 3 Action</a><span class="board-maker">Black Forest Labs</span></span>
    <span class="board-score">59.3%</span>
    <span class="board-speed">1.63</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 59.3%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">5–10</span>
    <img class="board-icon" src="{static}/media/logo-openai.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/OpenAI%20GPT-6%20Astra?benchmark=droid">GPT-6 Astra</a><span class="board-maker">OpenAI</span></span>
    <span class="board-score">53.5%</span>
    <span class="board-speed">0.47</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 53.5%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">6–10</span>
    <img class="board-icon" src="{static}/media/logo-physical-intelligence.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Physical%20Intelligence%20%CF%80%E2%82%80.%E2%82%85?benchmark=droid">π₀.₅</a><span class="board-maker">Physical Intelligence</span></span>
    <span class="board-score">52.1%</span>
    <span class="board-speed">1.62</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 52.1%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">6–10</span>
    <img class="board-icon" src="{static}/media/logo-nvidia.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/NVIDIA%20GR00T?benchmark=droid">GR00T</a><span class="board-maker">NVIDIA</span></span>
    <span class="board-score">50.0%</span>
    <span class="board-speed">1.72</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 50.0%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">7–12</span>
    <img class="board-icon" src="{static}/media/logo-google.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Google%20Gemini%204%20Neon?benchmark=droid">Gemini 4 Neon</a><span class="board-maker">Google</span></span>
    <span class="board-score">44.5%</span>
    <span class="board-speed">0.35</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 44.5%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">10–12</span>
    <img class="board-icon" src="{static}/media/logo-ai2.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Ai2%20MolmoAct2?benchmark=droid">MolmoAct2</a><span class="board-maker">Ai2</span></span>
    <span class="board-score">41.0%</span>
    <span class="board-speed">1.39</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 41.0%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">10–12</span>
    <img class="board-icon" src="{static}/media/logo-galaxea.png" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Galaxea%20G0.5?benchmark=droid">G0.5</a><span class="board-maker">Galaxea</span></span>
    <span class="board-score">36.1%</span>
    <span class="board-speed">1.06</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 36.1%"></span></span>
  </li>
</ol>

The board now ranks DROID by the success rate within 240 s on the live task catalogue, which the board shows as Reliability @ 240 s. Speed is the number of successful tasks per minute. Models share a rank when chance can explain the difference between them. The human operator leads GPT-6.2 Astra by 17 points. See the full board, the charts at other time limits and every episode on the [DROID: Everyday tasks page](https://phail.ai/benchmark/droid).
