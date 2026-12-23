Title: GPT-6.2 Astra takes first place on DROID: Everyday tasks
Date: 2026-12-02
Category: Blog
Slug: gpt-6-2-astra-first-on-droid
Author: Dmitry Matov
Image: media/droid-december-llm-card.jpg
Header_image: no
Summary: The DROID: Everyday tasks board has a new leader. OpenAI GPT-6.2 Astra takes first place, far ahead of its predecessor GPT-6 Astra. Two more language models join the board this month: Anthropic Claude Fable 5.2 and Google Gemini 4 Neon.
Description: The DROID: Everyday tasks board has a new leader. OpenAI GPT-6.2 Astra takes first place, far ahead of its predecessor GPT-6 Astra.

### TL;DR

- ![]({static}/media/logo-openai.svg){: .inline-logo }[OpenAI GPT-6.2 Astra](https://phail.ai/model/OpenAI%20GPT-6.2%20Astra?benchmark=droid) leads the [DROID: Everyday tasks](https://phail.ai/benchmark/droid) board with 78.5 % Reliability. It drives a real Franka arm through our LLM policy, at a medium thinking effort.
- The top robot models on the board come within 12 to 19 points of it. They are much faster and cheaper: ![]({static}/media/logo-mimic.png){: .inline-logo }[FLUX-mimic-x](https://phail.ai/model/mimic%20FLUX-mimic-x?benchmark=droid) finishes 3.8 times as many tasks per minute, at about a thirtieth of the cost per success.
- GPT-6.2 Astra is 25 points above its predecessor ![]({static}/media/logo-openai.svg){: .inline-logo }[GPT-6 Astra](https://phail.ai/model/OpenAI%20GPT-6%20Astra?benchmark=droid). It thinks less and moves the hand farther at each step.
- Two more language models join the board: ![]({static}/media/logo-anthropic.svg){: .inline-logo }[Anthropic Claude Fable 5.2](https://phail.ai/model/Anthropic%20Claude%20Fable%205.2?benchmark=droid) and ![]({static}/media/logo-google.svg){: .inline-logo }[Google Gemini 4 Neon](https://phail.ai/model/Google%20Gemini%204%20Neon?benchmark=droid). Both rank below GPT-6.2 Astra at 240 s, mainly because each step takes two to four times as long. At 480 s, the gaps shrink to 6.5 and 10.9 points.

### The board now: the best language model against robot models

PhAIL tests robot models on a real Franka arm, and DROID: Everyday tasks is its board of everyday household tasks.

<ol class="board-list" aria-label="DROID: Everyday tasks board">
  <li class="board-head" aria-hidden="true"><span class="board-head-rank">Rank</span><span class="board-head-num">Reliability<small>% success, 240 s</small></span><span class="board-head-num">Speed<small>tasks/min</small></span></li>
  <li class="board-row board-row--ref">
    <span class="board-rank">–</span>
    <img class="board-icon" src="{static}/media/logo-teleop.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Human%20operator?benchmark=droid">Human operator</a><span class="board-maker">baseline</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>95.3%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>1.83</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 95.3%"></span></span>
  </li>
  <li class="board-row board-row--lead">
    <span class="board-rank">1</span>
    <img class="board-icon" src="{static}/media/logo-openai.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/OpenAI%20GPT-6.2%20Astra?benchmark=droid">GPT-6.2 Astra</a><span class="board-maker">OpenAI</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>78.5%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>0.82</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 78.5%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">2–5</span>
    <img class="board-icon" src="{static}/media/logo-mimic.png" alt="">
    <span class="board-model"><a href="https://phail.ai/model/mimic%20FLUX-mimic-x?benchmark=droid">FLUX-mimic-x</a><span class="board-maker">mimic</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>66.4%</span>
    <span class="board-speed board-speed--fastest" title="Fastest on this board"><span class="board-fast-mark" aria-hidden="true"></span><span class="board-sr">Speed, tasks per minute: </span>3.12</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 66.4%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">2–6</span>
    <img class="board-icon" src="{static}/media/logo-nvidia.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/NVIDIA%20Cosmos3%20Nano?benchmark=droid">Cosmos3 Nano</a><span class="board-maker">NVIDIA</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>63.5%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>1.25</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 63.5%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">2–6</span>
    <img class="board-icon" src="{static}/media/logo-runway.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Runway%20Praxis-1?benchmark=droid">Praxis-1</a><span class="board-maker">Runway</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>61.8%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>1.81</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 61.8%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">2–9</span>
    <img class="board-icon" src="{static}/media/logo-anthropic.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Anthropic%20Claude%20Fable%205.2?benchmark=droid">Claude Fable 5.2</a><span class="board-maker">Anthropic</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>59.3%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>0.50</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 59.3%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">3–7</span>
    <img class="board-icon" src="{static}/media/logo-black-forest-labs.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Black%20Forest%20Labs%20FLUX%203%20Action?benchmark=droid">FLUX 3 Action</a><span class="board-maker">Black Forest Labs</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>59.3%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>1.63</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 59.3%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">5–10</span>
    <img class="board-icon" src="{static}/media/logo-openai.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/OpenAI%20GPT-6%20Astra?benchmark=droid">GPT-6 Astra</a><span class="board-maker">OpenAI</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>53.5%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>0.47</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 53.5%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">6–10</span>
    <img class="board-icon" src="{static}/media/logo-physical-intelligence.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Physical%20Intelligence%20%CF%80%E2%82%80.%E2%82%85?benchmark=droid">π₀.₅</a><span class="board-maker">Physical Intelligence</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>52.1%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>1.62</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 52.1%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">6–10</span>
    <img class="board-icon" src="{static}/media/logo-nvidia.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/NVIDIA%20GR00T?benchmark=droid">GR00T</a><span class="board-maker">NVIDIA</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>50.0%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>1.72</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 50.0%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">7–12</span>
    <img class="board-icon" src="{static}/media/logo-google.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Google%20Gemini%204%20Neon?benchmark=droid">Gemini 4 Neon</a><span class="board-maker">Google</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>44.5%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>0.35</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 44.5%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">10–12</span>
    <img class="board-icon" src="{static}/media/logo-ai2.svg" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Ai2%20MolmoAct2?benchmark=droid">MolmoAct2</a><span class="board-maker">Ai2</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>41.0%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>1.39</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 41.0%"></span></span>
  </li>
  <li class="board-row">
    <span class="board-rank">10–12</span>
    <img class="board-icon" src="{static}/media/logo-galaxea.png" alt="">
    <span class="board-model"><a href="https://phail.ai/model/Galaxea%20G0.5?benchmark=droid">G0.5</a><span class="board-maker">Galaxea</span></span>
    <span class="board-score"><span class="board-sr">Reliability @ 240 s: </span>36.1%</span>
    <span class="board-speed"><span class="board-sr">Speed, tasks per minute: </span>1.06</span>
    <span class="board-bar" aria-hidden="true"><span style="width: 36.1%"></span></span>
  </li>
</ol>

The board now ranks DROID by the success rate within 240 s on the live task catalogue, which the board shows as Reliability @ 240 s. Speed is the number of successful tasks per minute. Models share a rank when chance can explain the difference between them. See the full board, the charts at other time limits and every episode on the [DROID: Everyday tasks page](https://phail.ai/benchmark/droid).
{: .table-note }

GPT-6.2 Astra leads every robot model in Reliability, and every robot model finishes more tasks per minute. The top robot models on the board are video-action and world action models: FLUX-mimic-x, Cosmos3 Nano, Praxis-1 and FLUX 3 Action. Their success rates are 12 to 19 points below GPT-6.2 Astra, but they are much faster and cost much less per success. FLUX-mimic-x is 3.8 times as fast.

| | Reliability @ 240 s (board) | Speed, tasks/min | Cost per success |
|---|---|---|---|
| ![]({static}/media/logo-openai.svg){: .inline-logo }GPT-6.2 Astra | 78.5 % | 0.82 | about $0.35 |
| ![]({static}/media/logo-mimic.png){: .inline-logo }FLUX-mimic-x | 66.4 % | 3.12 | about $0.01 |

Cost per success is a rough estimate at list prices, over successful episodes only: API tokens for GPT-6.2 Astra, and time on one Nebius RTX PRO 6000 GPU ($1.80 per hour) for FLUX-mimic-x.
{: .table-note }

<figure style="margin: 2rem 0;">
  <video controls playsinline muted preload="metadata" poster="{static}/media/droid-gpt-6-2-astra-towel-pan-poster.jpg" style="width: 100%; max-width: 480px; height: auto; border-radius: 8px; display: block; margin: 0 auto;">
    <source src="{static}/media/droid-gpt-6-2-astra-towel-pan.mp4" type="video/mp4">
  </video>
  <figcaption>GPT-6.2 Astra on "Use the towel to wipe the pan", in real time: 50 s. The arm stands still while the model thinks. <a href="https://phail.ai/episode/880a5a30c1">Open the episode on phail.ai</a>.</figcaption>
</figure>

Many robot models move the arm in a start-stop rhythm, but here the stops are long: at each step, the arm stands still for several seconds while the model thinks. A typical step takes about 5 s of model time. But each move is precise, and the arm completes the task in 50 s. On this task, no robot model on the board was faster: the fastest of them took 64 s, and most did not complete it.

### GPT-6.2 Astra against GPT-6 Astra: less thinking, more doing

On the board, GPT-6.2 Astra has 78.5 % Reliability and GPT-6 Astra has 53.5 %. Both ran on the same Franka arm and the same everyday DROID tasks, with the same policy and prompt. The policy works in steps: at each step, the model sees the camera images and returns a short path for the hand. The new model spends less time thinking and moves the hand farther at each step. It needs fewer attempts and finishes far more tasks inside the time limit.

#### Where the gain comes from

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/droid-gpt-6-2-astra-by-operation.png"><img src="{static}/media/droid-gpt-6-2-astra-by-operation.png" alt="Success rate by operation on 92 single-step DROID tasks, GPT-6 Astra against GPT-6.2 Astra. Put in: 12 of 22 (55 %) against 21 of 22 (95 %). Take out: 6 of 15 (40 %) against 13 of 15 (87 %). Put on: 16 of 24 (67 %) against 20 of 24 (83 %). Push or slide: 10 of 17 (59 %) against 15 of 17 (88 %). Open or close: 2 of 4 against 4 of 4. Wipe or stir: 1 of 4 against 3 of 4. Fold, flip, stack or press: 3 of 6 against 3 of 6. All: 50 of 92 (54 %) against 79 of 92 (86 %)." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

- GPT-6.2 Astra gains on every operation except folding, flipping, stacking and pressing.
- Most of the gain comes from putting objects in, taking them out, and pushing them.
- The open/close and wipe/stir groups have four tasks each, so one task moves their rate by 25 points.
- On the 26 pick-and-place tasks with a thin object, such as a pen, a marker, a spoon, a knife or keys, GPT-6 Astra succeeded on 35 % and GPT-6.2 Astra on 77 %. A thin object needs a precise grasp, and a missed grasp costs a new attempt.
- GPT-6 Astra closed the gripper two or more times in 53 % of its episodes. GPT-6.2 Astra did so in 35 %.
- GPT-6.2 Astra uses less than half the reasoning tokens of GPT-6 Astra at each step, and each step takes much less model time.
- GPT-6.2 Astra moves and turns the hand farther with each step, so it needs fewer steps, and its episodes are much shorter. The image in the next section gives the figures.

### Welcome, Claude Fable 5.2 and Gemini 4 Neon

Two more language models now drive the arm on DROID: Anthropic's Claude Fable 5.2 and Google's Gemini 4 Neon. They ran with the same LLM policy, prompt, cameras and motion limits as the two Astras.

On the board, both rank below GPT-6.2 Astra: Claude Fable 5.2 is level with FLUX 3 Action, and Gemini 4 Neon ranks lower. Their main limit is speed. They need about as many steps per episode as GPT-6.2 Astra, but each step takes two to four times as long. Gemini 4 Neon writes by far the most reasoning tokens per step.

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/droid-four-llm-policies.png"><img src="{static}/media/droid-four-llm-policies.png" alt="Four LLM policies on the same 100 DROID tasks, in the order GPT-6 Astra, GPT-6.2 Astra, Claude Fable 5.2, Gemini 4 Neon. Model time per step, median: 9.7 s, 5.4 s, 12.9 s, 21.0 s. Reasoning tokens per step, mean: 159, 67, 895 (estimate), 1,636. Visible output tokens per step, mean: 120, 113, 250 (estimate), 152. Steps per episode, median: 14, 8, 10, 10. Episode time, median: 170 s, 69 s, 142 s, 238 s. Hand move per step, mean, over steps that end by 240 s: 0.19 m, 0.23 m, 0.27 m, 0.21 m. Hand turn per step, mean, over steps that end by 240 s: 7.9°, 11°, 7.6°, 8.8°." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

The board ranks every model at 240 s, but the four language models ran with a 480 s limit. With the extra time, the gap to GPT-6.2 Astra gets much smaller.

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/droid-success-by-time-limit.png"><img src="{static}/media/droid-success-by-time-limit.png" alt="Success rate against the time limit on DROID, as phail.ai shows it. GPT-6.2 Astra reaches about 82 % before 240 s and stays there. Claude Fable 5.2, Gemini 4 Neon and GPT-6 Astra keep climbing up to 480 s. FLUX-mimic-x and Cosmos3 Nano ran up to 240 s, so their curves stop there. Board Reliability at 240 s and success rate at 480 s: GPT-6.2 Astra 78.5 % and 81.9 %; Claude Fable 5.2 59.3 % and 75.4 %; GPT-6 Astra 53.5 % and 67.7 %; Gemini 4 Neon 44.5 % and 71.0 %. At 240 s only: FLUX-mimic-x 66.4 %, Cosmos3 Nano 63.5 %." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

At 240 s, Claude Fable 5.2 is 19.2 points below GPT-6.2 Astra and Gemini 4 Neon is 34.0 points below. At 480 s, the gaps are 6.5 and 10.9 points. GPT-6.2 Astra has all of its successes before 240 s. Both newcomers pass GPT-6 Astra at 480 s.

### The setup

Our LLM policy drives the arm from camera images. At each step, the model gets the newest images from three cameras (one on the wrist and two that look at the table) and the measured hand pose. It also keeps the images of its last three steps. It answers with one tool call: a path of up to five hand waypoints, each with a gripper command, and a short note that says what it sees and why it moves. A separate call ends the episode when the model believes the task is done.

All four models get the same prompt. It gives the coordinate frame, the position of the wrist camera on the hand, and the motion limits: the arm moves at most 0.4 m and 90° per waypoint, at 0.15 m/s. The arm plays the whole path before the next images arrive.

All four models think at a medium setting: reasoning effort medium for the two Astras, adaptive thinking at medium effort for Claude Fable 5.2, and thinking level medium for Gemini 4 Neon.
