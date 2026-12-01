Title: GPT-6.2 Astra takes first place on DROID: Everyday tasks
Date: 2026-12-01
Category: Blog
Slug: gpt-6-2-astra-first-on-droid
Author: Positronic Team
Image: media/droid-gpt-6-2-astra-card.jpg
Header_image: no
Summary: The DROID: Everyday tasks board has a new leader. OpenAI GPT-6.2 Astra completes 78.5 % of tasks within 240 s, up from 53.5 % for GPT-6 Astra. Two more language models join the board this month: Anthropic Claude Fable 5.2 and Google Gemini 4 Neon.

The [DROID: Everyday tasks](https://phail.ai/benchmark/droid) board has a new leader. [OpenAI GPT-6.2 Astra](https://phail.ai/model/OpenAI%20GPT-6.2%20Astra?benchmark=droid) completes 78.5 % of tasks within 240 s, up from 53.5 % for [GPT-6 Astra](https://phail.ai/model/OpenAI%20GPT-6%20Astra?benchmark=droid). Two more language models join the board this month: [Anthropic Claude Fable 5.2](https://phail.ai/model/Anthropic%20Claude%20Fable%205.2?benchmark=droid) and [Google Gemini 4 Neon](https://phail.ai/model/Google%20Gemini%204%20Neon?benchmark=droid).

### GPT-6.2 Astra against GPT-6 Astra

We put GPT-6.2 Astra on the same Franka arm and the same everyday DROID tasks as GPT-6 Astra. The new model spends less time thinking at each step and moves the hand farther with each decision. It needs fewer attempts and finishes far more tasks inside the time limit.

#### The setup

Our LLM policy drives the arm from camera images. At each call, the model gets the newest images and the measured hand pose. It returns a short path of hand waypoints with a gripper command for each, and a note that says what it sees.

We changed one thing: the model. Both models ran with the same code, the same prompt, the same motion limits and medium reasoning effort. A human judged every episode. The board scores every episode at the PhAIL time limit of 240 s, and so does this section unless it says otherwise.

#### Results

| DROID board, success within 240 s | GPT-6 Astra | GPT-6.2 Astra |
|---|---|---|
| Success rate | 53.5 % ± 5.3 | 78.5 % ± 7.2 |
| Rank | 5–10 | 1 |

The ranges are 95 % ranges. GPT-6.2 Astra is the only model on the board with a rank of its own.

More time does not close the gap. To compare the two models task by task, each model ran one episode on each of the same 100 tasks. GPT-6 Astra succeeded on 52 of them within 240 s and on 64 within 480 s. GPT-6.2 Astra succeeded on 81 within both limits: every one of its successes came inside 240 s.

#### Where the gain comes from

The figures below come from that task-by-task run. They cover the 92 single-step tasks, grouped by the operation that the task asks for. Success rates are within 240 s.

<figure style="margin: 2rem 0;">
  <img src="{static}/media/droid-gpt-6-2-astra-by-operation.png" alt="Success rate by operation, GPT-6 Astra against GPT-6.2 Astra, on 92 single-step DROID tasks" style="width: 100%; height: auto; border-radius: 8px;">
</figure>

| Operation | Tasks | GPT-6 Astra | GPT-6.2 Astra | Difference, points |
|---|---|---|---|---|
| Put in | 22 | 55 % | 95 % | +41 |
| Take out | 15 | 40 % | 87 % | +47 |
| Put on | 24 | 67 % | 83 % | +17 |
| Push / slide | 17 | 59 % | 88 % | +29 |
| Open / close | 4 | 50 % | 100 % | +50 |
| Wipe / stir | 4 | 25 % | 75 % | +50 |
| Fold, flip, stack, press | 6 | 50 % | 50 % | 0 |
| All single-step tasks | 92 | 54 % | 86 % | +32 |

GPT-6.2 Astra gains on every operation except folding, flipping, stacking and pressing. Most of the gain comes from putting objects in, taking them out, and pushing them. The open/close and wipe/stir groups have four tasks each, so one task moves their rate by 25 points.

Thin objects such as pens, markers, spoons, knives and keys show the same pattern: 35 % for GPT-6 Astra and 77 % for GPT-6.2 Astra. A thin object needs a precise grasp, and a missed grasp costs a new attempt. GPT-6 Astra closed the gripper two or more times in 51 % of its episodes. GPT-6.2 Astra did so in 35 %.

#### Less thinking per step

| Per call | GPT-6 Astra | GPT-6.2 Astra |
|---|---|---|
| Reasoning tokens, mean | 165 | 66 |
| Visible output tokens, mean | 117 | 113 |
| Time, median | 9.8 s | 5.4 s |

GPT-6.2 Astra uses less than half the reasoning tokens per call and writes about as much visible text. Each call takes about 45 % less time, image upload and our checks included.

#### More motion per step

GPT-6.2 Astra moves the hand 0.23 m per call on average, against 0.19 m, and it turns the hand about 40 % more. Our motion limits clip under 2 % of calls for both models, so the longer moves are the model's own choice.

With longer moves, it needs fewer calls: the median episode took 8 calls against 14. On the tasks that both models solved, it took 8 calls against 11.

#### Faster episodes, fewer tokens

Fewer and faster calls make shorter episodes. The median episode took 69 s against 170 s. On the tasks that both models solved, it took 60 s against 111 s, so the speed gain holds on equal work.

Each call adds to the history that the model reads at the next call. With fewer calls, the input per episode fell by about a quarter, from 97k to 73k tokens on average.

### Welcome, Claude Fable 5.2 and Gemini 4 Neon

Two more language models now drive the arm on DROID: Anthropic's Claude Fable 5.2 and Google's Gemini 4 Neon. They ran with the same LLM policy, prompt, cameras and motion limits as the two Astras, with a medium thinking setting each. Because their calls take longer, they got a longer timeout per call (150 s against 75 s) and a larger call budget (60 against 40); no episode used more than 30 calls.

On the board, Claude Fable 5.2 completes 59.3 % ± 8.6 of tasks within 240 s, level with FLUX 3 Action, and its rank range is 2–9. Gemini 4 Neon completes 44.5 % ± 8.7, with a rank range of 7–12. Each of them has run 100 tasks so far; GPT-6 Astra has more episodes from earlier rounds.

Both models ran with a 480 s limit per episode, as the two Astras did, and both finish more tasks in the extra time. On the same 100 tasks that the Astra comparison used:

| Successes out of 100 | Within 240 s | Within 480 s |
|---|---|---|
| GPT-6.2 Astra | 81 | 81 |
| Claude Fable 5.2 | 61 | 73 |
| Gemini 4 Neon | 43 | 66 |
| GPT-6 Astra | 52 | 64 |

With the longer limit, the gap to GPT-6.2 Astra shrinks from 20 tasks to 8 for Claude Fable 5.2 and from 38 to 15 for Gemini 4 Neon. Neon gains the most from the time: 23 of its 66 successes came after 240 s, and half of its successes took longer than 200 s. At 480 s both newcomers pass GPT-6 Astra's 64, and neither reaches GPT-6.2 Astra: it still solves 17 tasks that Claude Fable 5.2 misses (Fable solves 9 that it misses), and 22 that Gemini 4 Neon misses (Neon solves 7 that it misses).

The board ranks every model at 240 s. The other models on the board ran with a 240 s limit, so these 480 s numbers compare the four language models with each other only.

The two newcomers need about as many calls as GPT-6.2 Astra, but each call takes longer. Gemini 4 Neon thinks the longest: about 1,600 reasoning tokens per call, against 67 for GPT-6.2 Astra.

| Same 100 tasks, 1 episode each | GPT-6.2 Astra | Claude Fable 5.2 | GPT-6 Astra | Gemini 4 Neon |
|---|---|---|---|---|
| Time per model call, median | 5.4 s | 12.9 s | 9.7 s | 21.0 s |
| Model calls per episode, median | 8 | 10 | 14 | 10 |
| Output tokens per call, mean | 180 | 1,145 | 279 | 1,787 |
| Reasoning tokens per call, mean | 67 | — | 159 | 1,636 |
| Input tokens per episode, mean | 81k | 127k | 163k | 307k |
| Time to the first move, median | 6.6 s | 22.0 s | 11.8 s | 27.7 s |
| Episodes that end before 240 s | 95 | 73 | 67 | 51 |
| Episodes that reach the 480 s cap | 0 | 12 | 8 | 23 |

The records do not hold Claude Fable 5.2's reasoning tokens apart from its other output.

### The board this month

| Rank | Model | Success within 240 s |
|---|---|---|
| 1 | OpenAI GPT-6.2 Astra | 78.5 % |
| 2–5 | mimic FLUX-mimic-x | 66.4 % |
| 2–6 | NVIDIA Cosmos3 Nano | 63.5 % |
| 2–6 | Runway Praxis-1 | 61.8 % |
| 2–9 | Anthropic Claude Fable 5.2 | 59.3 % |
| 3–7 | Black Forest Labs FLUX 3 Action | 59.3 % |
| 5–10 | OpenAI GPT-6 Astra | 53.5 % |
| 6–10 | Physical Intelligence π₀.₅ | 52.1 % |
| 6–10 | NVIDIA GR00T | 50.0 % |
| 7–12 | Google Gemini 4 Neon | 44.5 % |
| 10–12 | Ai2 MolmoAct2 | 41.0 % |
| 10–12 | Galaxea G0.5 | 36.1 % |
| | Human operator (baseline) | 95.3 % |

The board now ranks DROID by the success rate within 240 s on the live task catalogue, which the board shows as Reliability @ 240 s. Models share a rank when chance can explain the difference between them. The human operator leads GPT-6.2 Astra by 17 points. See the full board, the charts at other time limits and every episode on the [DROID: Everyday tasks page](https://phail.ai/benchmark/droid).
