Title: GPT-6.2 Astra takes first place on DROID: Everyday tasks
Date: 2026-12-01
Category: Blog
Slug: gpt-6-2-astra-first-on-droid
Author: Positronic Team
Image: media/droid-gpt-6-2-astra-card.jpg
Header_image: no
Summary: The DROID: Everyday tasks board has a new leader. OpenAI GPT-6.2 Astra completes 78.5 % of tasks within 240 s, up from 53.5 % for GPT-6 Astra. Two more language models join the board this month: Anthropic Claude Fable 5.2 and Google Gemini 4 Neon.

The [DROID: Everyday tasks](https://phail.ai/benchmark/droid) board has a new leader. ![]({static}/media/logo-openai.svg){: .inline-logo }[OpenAI GPT-6.2 Astra](https://phail.ai/model/OpenAI%20GPT-6.2%20Astra?benchmark=droid) completes 78.5 % of tasks within 240 s, up from 53.5 % for ![]({static}/media/logo-openai.svg){: .inline-logo }[GPT-6 Astra](https://phail.ai/model/OpenAI%20GPT-6%20Astra?benchmark=droid). Two more language models join the board this month: ![]({static}/media/logo-anthropic.svg){: .inline-logo }[Anthropic Claude Fable 5.2](https://phail.ai/model/Anthropic%20Claude%20Fable%205.2?benchmark=droid) and ![]({static}/media/logo-google.svg){: .inline-logo }[Google Gemini 4 Neon](https://phail.ai/model/Google%20Gemini%204%20Neon?benchmark=droid).

### GPT-6.2 Astra against GPT-6 Astra: less thinking, more doing

We put GPT-6.2 Astra on the same Franka arm and the same everyday DROID tasks as GPT-6 Astra. The new model spends less time thinking at each step and moves the hand farther with each decision. It needs fewer attempts and finishes far more tasks inside the time limit.

#### Results

| DROID board, success within 240 s | GPT-6 Astra | GPT-6.2 Astra |
|---|---|---|
| Success rate | 53.5 % ± 5.3 | 78.5 % ± 7.2 |
| Rank | 5–10 | 1 |

On the same 100 tasks with a 480 s limit, GPT-6 Astra succeeds on 64 % and GPT-6.2 Astra on 81 %.

#### Where the gain comes from

The figures below come from the run on those 100 tasks.

<figure style="margin: 2rem 0;">
  <img src="{static}/media/droid-gpt-6-2-astra-by-operation.png" alt="Success rate by operation, GPT-6 Astra against GPT-6.2 Astra, on 92 single-step DROID tasks" style="width: 100%; height: auto; border-radius: 8px;">
</figure>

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

Two more language models now drive the arm on DROID: Anthropic's Claude Fable 5.2 and Google's Gemini 4 Neon. They ran with the same LLM policy, prompt, cameras and motion limits as the two Astras, with a medium thinking setting each. Because their calls take longer, they got a longer timeout per call and a larger call budget.

On the board, Claude Fable 5.2 completes 59.3 % of tasks within 240 s, level with FLUX 3 Action. Gemini 4 Neon completes 44.5 %. Each of them has run 100 tasks so far.

Both models ran with a 480 s limit per episode, as the two Astras did, and both finish more tasks in the extra time. On the same 100 tasks, Claude Fable 5.2 goes from 61 to 73 successes and Gemini 4 Neon from 43 to 66, while GPT-6.2 Astra stays at 81.

<figure style="margin: 2rem 0;">
  <img src="{static}/media/droid-success-by-time-limit.png" alt="Success rate against the time limit on DROID. GPT-6.2 Astra reaches 81 % before 240 s and stays there. Claude Fable 5.2, Gemini 4 Neon and GPT-6 Astra keep climbing up to 480 s. FLUX-mimic-x and Cosmos3 Nano ran up to 240 s, so their curves stop there." style="width: 100%; height: auto; border-radius: 8px;">
</figure>

Neon gains the most from the time: 23 of its 66 successes came after 240 s. At 480 s both newcomers pass GPT-6 Astra, and neither reaches GPT-6.2 Astra.

The board ranks every model at 240 s. The other models on the board ran with a 240 s limit, so these 480 s numbers compare the four language models with each other only.

The two newcomers need about as many calls as GPT-6.2 Astra, but each call takes longer: a median of 12.9 s for Claude Fable 5.2 and 21.0 s for Gemini 4 Neon, against 5.4 s. Gemini 4 Neon thinks the longest: about 1,600 reasoning tokens per call, against 67 for GPT-6.2 Astra.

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

### The setup

Our LLM policy drives the arm from camera images. At each call, the model gets the newest images and the measured hand pose. It returns a short path of hand waypoints with a gripper command for each, and a note that says what it sees.

We changed one thing: the model. Both Astra models ran with the same code, the same prompt, the same motion limits and medium reasoning effort. A human judged every episode. The board scores every episode at the PhAIL time limit of 240 s, and so does this post unless it says otherwise.
