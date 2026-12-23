Title: Claude Opus 5.6 on DROID: close to GPT-6.3 Astra, if you give it time
Date: 2026-12-23
Category: Blog
Slug: claude-opus-5-6-on-droid
Author: Dmitry Matov
Image: media/droid-claude-opus-5-6-card.jpg
Header_image: no
Summary: Claude Opus 5.6 runs a real robot arm on the DROID: Everyday tasks board. With 8 minutes per task it comes close to GPT-6.3 Astra and passes Claude Fable 5.2. With the board's 4 minutes it falls far behind Astra.

### TL;DR

- **At the 240 s board limit:** ![]({static}/media/logo-anthropic.svg){: .inline-logo }Claude Opus 5.6 has 63.5 % Reliability on the [DROID: Everyday tasks](https://phail.ai/benchmark/droid) board. That is level with ![]({static}/media/logo-anthropic.svg){: .inline-logo }[Claude Fable 5.2](https://phail.ai/model/Anthropic%20Claude%20Fable%205.2?benchmark=droid) at 61.7 %, and far behind ![]({static}/media/logo-openai.svg){: .inline-logo }[GPT-6.3 Astra](https://phail.ai/model/OpenAI%20GPT-6.3%20Astra?benchmark=droid) at 83.9 %.
- **With 480 s:** Opus 5.6 rises to 81.7 %. Fable 5.2 reaches 73.3 % and Astra 84.5 %. Chance can explain the gap between Opus and Astra.
- **Task types:** Astra's lead comes from putting things in or on. On all other tasks together, Opus 5.6 succeeded on 43 of 59 and Astra on 36.
- **A first for an LLM:** Opus 5.6 is the first LLM on the board to succeed on "Move the can backwards".
- **Speed:** 0.39 successful tasks per minute, against 0.50 for Fable 5.2 and 0.61 for Astra. The arm waits for Opus 5.6 for 90 % of the episode time. Its median success takes 188 s, against 126 s for Fable 5.2 and 85 s for Astra.
- **Cost:** about $0.87 per success at list prices, against about $0.94 for Fable 5.2 and $0.51 for Astra.

### Four minutes or eight

The board counts a success within 240 s. We let the LLMs run for up to 480 s, so we can also see what each one does with more time.

| Same tasks, successes | Within 240 s | Within 480 s |
|---|---|---|
| Opus 5.6 / GPT-6.3 Astra (101 tasks) | 47 / 76 | 74 / 77 |
| Opus 5.6 / Fable 5.2 (41 tasks) | 18 / 21 | 32 / 25 |

Astra gains one task from the extra time. Opus 5.6 gains 27. Half of the tasks that it misses at the board limit, it finishes later.

### Which tasks make the difference

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/droid-claude-opus-5-6-by-task-type.png"><img src="{static}/media/droid-claude-opus-5-6-by-task-type.png" alt="Success within 480 s by task type on 101 DROID tasks, one episode per model and task, Claude Opus 5.6 against GPT-6.3 Astra. Put in or on: 31 of 42 (74 %) against 41 of 42 (98 %). Take out or off: 8 of 11 against 5 of 11. Push or slide: 10 of 13 against 8 of 13. Open, close or switch: 6 of 8 against 6 of 8. Wipe or stir: 5 of 6 against 3 of 6. Fold, flip, stack or turn: 3 of 8 against 4 of 8. Two or more steps: 11 of 13 against 10 of 13. All: 74 of 101 (73 %) against 77 of 101 (76 %)." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

**Astra leads at putting things in or on.** It succeeded on 41 of these 42 tasks and Opus 5.6 on 31. The other groups are small, and none of them separates the two models on its own.

**Opus 5.6 struggles to put pens into cups.** Nine of the 42 tasks put a pen, a marker or a spoon into a cup, a glass or a mug. Opus 5.6 succeeded on 3 of the 9, Astra on 8. All six Opus failures ran out of time. The model has to pick up a pen that lies flat, turn it upright and lower it into a narrow opening. On "marker in the glass", Opus 5.6 held the marker after 2 minutes and spent the next 6 lining it up above the glass. On "marker in cup", it dropped the marker twice on the way.

**Tasks with several steps go well.** Opus 5.6 succeeded on 11 of 13 tasks such as "open the drawer, put the cup in and close it", against 10 for Astra. Only 2 of its 11 successes came within 240 s.

**Against Fable 5.2, no task type stands out.** The two models share only 41 tasks. Opus 5.6 is ahead on putting things in or on (15 against 11 of 19) and on wiping and stirring (4 against 2 of 4). The first grasp explains part of it: when Opus 5.6 picks something up, its first grasp holds in 58 of 65 episodes, against 35 of 57 for Fable 5.2.

### A task that Opus 5.6 unlocked for LLMs

<figure style="margin: 2rem 0;">
  <video controls playsinline muted preload="metadata" poster="{static}/media/droid-claude-opus-5-6-can-backwards-poster.jpg" style="width: 100%; height: auto; border-radius: 8px; display: block; margin: 0 auto;">
    <source src="{static}/media/droid-claude-opus-5-6-can-backwards.mp4" type="video/mp4">
  </video>
  <figcaption>Claude Opus 5.6 on "Move the can backwards": a success in 3:02. The video plays the model's thinking 5 times faster; the clock shows real time.</figcaption>
</figure>

The can stands close to the wall and is about as wide as the open gripper. Opus 5.6 decided not to grasp it. It closed the fingers, lowered them into the gap between the can and the wall, and pulled the can more than 20 cm towards the robot. In its own words: "The can looks about as wide as the gripper opening, so I plan to hook behind it and drag it."

Three GPT models had failed this task in four episodes, GPT-6.3 Astra among them. Fable 5.2 has not tried it. It is not new for robot models: FLUX-mimic-x, FLUX3-action and Praxis had each succeeded once, and so had our human operator. We found no task that Opus 5.6 is the first of all models to solve.

### One step, then a look

Each model writes a short note with every move. Opus 5.6 and Fable 5.2 work in different ways.

- **Opus 5.6 takes one step and reads the result.** It closes the gripper, looks, and lifts in the next call. Only 16 % of its grasps close and lift in one plan, against 78 % for Fable 5.2 and 61 % for Astra.
- **Opus 5.6 uses what the arm feels.** 17 % of its notes speak of contact, or of a hand that stalled or stopped short, against 4 % for each of the other two. One example: "Descent stalled near z 0.095, so fingertips are probably at the table".
- **Fable 5.2 relies more on the images.** 32 % of its notes name a camera or a view, against 18 % for Opus 5.6. It plans the whole grasp at once, and finds out afterwards if it missed.
- **Both Claude models work with numbers.** 38 % of the notes of Opus 5.6 and 35 % of those of Fable 5.2 give a measured value. Astra writes one in 2 % of its notes.

The gripper closes on nothing in 56 % of the grasps of Fable 5.2, against 16 % for Opus 5.6 and 6 % for Astra. Planning the whole grasp at once is not the reason: GPT-6.2 Astra does it even more often than Fable 5.2 and rarely misses.

### Why it is slow

| Measure | Opus 5.6 | Fable 5.2 | GPT-6.3 Astra |
|---|---|---|---|
| Call time, median | 9.3 s | 12.9 s | 5.7 s |
| Call time, p90 | 24.9 s | 25.5 s | 7.8 s |
| First call, median | 16.5 s | 22.0 s | 4.8 s |
| Calls per episode | 18.7 | 12.0 | 14.8 |
| Hand path per move | 0.10 m | 0.23 m | 0.14 m |
| Output tokens per call | 1,157 | 1,146 | 140 |
| Reasoning tokens per call | about 910 | about 900 | 27 |
| Arm waits for the model | 90 % | 86 % | 72 % |
| Said "done" without a success | 6 of 69 | 4 of 58 | 18 of 64 |
| Cost per success (list price) | about $0.87 | about $0.94 | about $0.51 |

Calls per episode and tokens are means; the hand path is a median. The wait is the share of episode time from each observation to the model's answer. The shares of notes in the section above come from word searches and are approximate. Reasoning tokens of the two Claude models are estimates: total output minus the visible part. Cost per success is a rough estimate at list prices, over successful episodes only.
{: .table-note }

- **Opus 5.6 moves in small steps and looks again.** One of its calls is faster than a call of Fable 5.2, but it makes half as many calls again.
- **A few long calls take most of the time.** Calls over 15 s are 29 % of its calls and 58 % of its waiting time.
- **It rarely stops too early.** When Opus 5.6 says that the task is done, it is right 63 times out of 69. Astra is right 46 times out of 64.

If no Opus call took longer than Astra's median call, we estimate that the same moves would finish about 85 of 114 tasks within 240 s, not 58.

### How we ran it

All three models used the same LLM policy, cameras and motion limits on Franka arms, with one episode per task. The runs differ in arm control and in tasks:

- **Arm control:** Opus 5.6 ran with a softer arm control (impedance) than the other two. All three hands stop about 2 cm from the target, but with Opus 5.6 the hand stays about 1 cm too high, and with the other two it does not. So some of its notes on contact, and some of its extra calls, may come from our setup.
- **Tasks:** the models ran on different days and on partly different tasks. The comparisons above use shared tasks where we say so. The table of measures uses all episodes of each model.
