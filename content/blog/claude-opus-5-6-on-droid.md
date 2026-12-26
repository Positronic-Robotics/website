Title: Claude Opus 5.6 on DROID: close to GPT-6.3 Astra, if you give it time
Date: 2026-12-23
Category: Blog
Slug: claude-opus-5-6-on-droid
Author: Dmitry Matov
Image: media/droid-claude-opus-5-6-card.jpg
Header_image: no
Summary: Claude Opus 5.6 runs a real robot arm on the DROID: Everyday tasks board. With 8 minutes per task it comes close to GPT-6.3 Astra and passes Claude Fable 5.2. With the board's 4 minutes it falls far behind Astra.
Description: Claude Opus 5.6 runs a real robot arm. With 8 minutes per task it comes close to GPT-6.3 Astra. With the board's 4 minutes it falls far behind.

*The board numbers in this post are from 23 December 2026. We keep adding new results, so see the [live DROID board](https://phail.ai/benchmark/droid) for the latest numbers.*

### TL;DR

- **At the 4-minute board limit:** ![]({static}/media/logo-anthropic.svg){: .inline-logo }[Claude Opus 5.6](https://phail.ai/model/Anthropic%20Claude%20Opus%205.6?benchmark=droid) has **64.4 %** Reliability on the [DROID: Everyday tasks](https://phail.ai/benchmark/droid) board. That is level with ![]({static}/media/logo-anthropic.svg){: .inline-logo }[Claude Fable 5.2](https://phail.ai/model/Anthropic%20Claude%20Fable%205.2?benchmark=droid) at **61.7 %**, and far behind ![]({static}/media/logo-openai.svg){: .inline-logo }[GPT-6.3 Astra](https://phail.ai/model/OpenAI%20GPT-6.3%20Astra?benchmark=droid) at **84.0 %**.
- **With 8 minutes:** Opus 5.6 rises to **83.4 %**. Fable 5.2 reaches **73.4 %** and Astra **84.5 %**. Chance can explain the gap between Opus and Astra.
- **Task types:** Astra is better at putting things in or on, above all pens into cups. Opus 5.6 is better at taking things out, pushing, and wiping and stirring. On tasks with two or more steps it is level with Astra and ahead of the other LLMs.
- **Behaviour:** Opus 5.6 takes one step, then looks at the result. Fable 5.2 plans further ahead: it closes the gripper and lifts in one plan in **78 %** of its grasps, against **16 %** for Opus 5.6.
- **Speed:** **0.40** successful tasks per minute, against **0.50** for Fable 5.2 and **0.61** for Astra. The arm waits for Opus 5.6 for **90 %** of the episode time. Its median success takes **3.1** minutes, against **2.1** for Fable 5.2 and **1.4** for Astra.
- **Cost:** **$0.86** per success at list prices, against **$0.94** for Fable 5.2 and **$0.51** for Astra.

### Opus 5.6 needs more time

<figure style="margin: 2rem auto;">
  <a href="{static}/media/droid-claude-opus-5-6-by-time.png"><img src="{static}/media/droid-claude-opus-5-6-by-time.png" alt="Reliability on DROID: Everyday tasks by the time allowed per task, from 0 to 8 minutes. Smoothed curves. At 2 minutes: GPT-6.3 Astra 69.5 %, Claude Fable 5.2 35.3 %, Claude Opus 5.6 22.8 %, Gemini 4 Neon 5.4 %. At the board limit of 4 minutes: 84.0 %, 61.7 %, 64.4 % and 43.3 %. At 8 minutes: 84.5 %, 73.4 %, 83.4 % and 66.5 %." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

The board counts a success within 4 minutes. We let the LLMs run for up to 8 minutes, to see what more time gives them.

- **Astra** is almost done at 3 minutes. The last 4 minutes add less than one point.
- **Opus 5.6** starts slowest. It passes Fable 5.2 a little after 3 minutes and gains 19 points between 4 and 8 minutes.
- **Gemini 4 Neon** gains the most from more time: 43 % at 4 minutes and 67 % at 8 minutes. It stays last of the four.

### Which tasks make the difference

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/droid-claude-opus-5-6-by-task-type.png"><img src="{static}/media/droid-claude-opus-5-6-by-task-type.png" alt="Success within 8 minutes by task type on 106 DROID tasks, one episode per model and task, Claude Opus 5.6 against GPT-6.3 Astra. Put in or on: 33 of 43 (77 %) against 41 of 43 (95 %). Take out or off: 8 of 11 against 5 of 11. Push or slide: 12 of 15 against 10 of 15. Open, close or switch: 7 of 9 against 7 of 9. Wipe or stir: 5 of 6 against 3 of 6. Fold, flip, stack or turn: 3 of 8 against 4 of 8. Two or more steps: 11 of 14 against 11 of 14. All: 79 of 106 (75 %) against 81 of 106 (76 %)." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

- **Astra is better at putting things in or on:** 95 % against 77 %. The weak spot of Opus 5.6 is a pen, a marker or a spoon that goes into a cup, a glass or a mug: it succeeded in 4 of 9 of these tasks, Astra in 8. All five failures ran out of time.
- **Opus 5.6 is better at taking things out or off** (73 % against 45 %), **pushing and sliding** (80 % against 67 %), **and wiping and stirring** (83 % against 50 %). These groups have 6 to 15 tasks each, so the gaps can still change.
- **Tasks with two or more steps:** 79 % for both models. The next section has more on these.
- **Against Fable 5.2:** Opus 5.6 is ahead on the tasks they share, with 79 % against 60 %. Its first grasp holds more often: 90 % against 61 %.

### Tasks with several steps

A task with several steps is harder for most models: one bad grasp in the middle spoils the rest. Opus 5.6 loses nothing on them.

| Success within 8 minutes | Two or more steps | All other tasks |
|---|---|---|
| Claude Opus 5.6 | **79 %** | 77 % |
| GPT-6.3 Astra | 76 % | 78 % |
| GPT-6.2 Astra | 58 % | 82 % |
| GPT-6 Astra | 39 % | 68 % |
| Gemini 4 Neon | 38 % | 69 % |
| Claude Fable 5.2 | 12 % | 78 % |

Each model on its own episodes, 8 to 33 of them with two or more steps, so the tasks differ in part. On the 14 tasks that both ran, Opus 5.6 and GPT-6.3 Astra finished 11 each.
{: .table-note }

### One step, then a look

Each model writes a short note with every move. Opus 5.6 and Fable 5.2 work in different ways.

- **Opus 5.6 takes one step and reads the result.** It closes the gripper, looks, and lifts in the next call. Only 16 % of its grasps close and lift in one plan, against 78 % for Fable 5.2 and 61 % for Astra.
- **Opus 5.6 uses what the arm feels.** 16 % of its notes speak of contact, or of a hand that stalled or stopped short, against 4 % for each of the other two. One example: "Descent stalled near z 0.095, so fingertips are probably at the table".
- **Fable 5.2 relies more on the images.** 32 % of its notes name a camera or a view, against 18 % for Opus 5.6. It plans the whole grasp at once, and finds out afterwards if it missed.
- **Both Claude models work with numbers.** 38 % of the notes of Opus 5.6 and 35 % of those of Fable 5.2 give a measured value. Astra writes one in 2 % of its notes.

The gripper closes on nothing in 56 % of the grasps of Fable 5.2, against 15 % for Opus 5.6 and 6 % for Astra. Planning the whole grasp at once is not the reason: GPT-6.2 Astra does it even more often than Fable 5.2 and rarely misses.

The video shows both Claude models on "Put the pen in the storage box". Opus 5.6 missed the pen once. It then took three more looks to line up, closed again and had the pen in the box after 4:45. Fable 5.2 tried again sooner, with at most two looks in between. It missed 8 times and ran out of time at 8 minutes. GPT-6.3 Astra did the same task in 55 seconds.

<figure style="margin: 2rem 0;">
  <video controls playsinline muted preload="metadata" poster="{static}/media/droid-claude-opus-5-6-pen-in-box-poster.jpg" style="width: 100%; height: auto; border-radius: 8px; display: block; margin: 0 auto;">
    <source src="{static}/media/droid-claude-opus-5-6-pen-in-box.mp4" type="video/mp4">
  </video>
  <figcaption>"Put the pen in the storage box", played 12 times faster; the clocks show real time. A miss is a grasp that closes without the pen or loses it before the box. The objects on the table differ between the two episodes.</figcaption>
</figure>

### Why it is slow

| Measure | Opus 5.6 | Fable 5.2 | GPT-6.3 Astra |
|---|---|---|---|
| Call time, median | 9.3 s | 12.9 s | 5.7 s |
| Call time, p90 | 24.9 s | 25.5 s | 7.8 s |
| First call, median | 16.1 s | 22.0 s | 4.8 s |
| Calls per episode | 18.6 | 12.0 | 14.8 |
| Hand path per move | 0.10 m | 0.23 m | 0.14 m |
| Output tokens per call | 1,158 | 1,146 | 140 |
| Reasoning tokens per call | 910 | 900 | 27 |
| Arm waits for the model | 90 % | 86 % | 72 % |
| Said "done" without a success | 8 % | 7 % | 28 % |
| Cost per success (list price) | $0.86 | $0.94 | $0.51 |

Calls per episode and tokens are means; the hand path is a median. The wait is the share of episode time from each observation to the model's answer. The shares of notes in the section above come from word searches and are approximate. Reasoning tokens of the two Claude models are estimates: total output minus the visible part. Cost per success is a rough estimate at list prices, over successful episodes only.
{: .table-note }

- **Opus 5.6 moves in small steps and looks again.** One of its calls is faster than a call of Fable 5.2, but it makes half as many calls again.
- **A few long calls take most of the time.** Calls over 15 s are 29 % of its calls and 59 % of its waiting time.
- **It rarely stops too early.** When Opus 5.6 says that the task is done, it is right 92 % of the time. Astra is right 72 % of the time.

### The setup

Our LLM policy drives the arm from camera images. At each step, the model gets the newest images from three cameras (one on the wrist and two that look at the table) and the measured hand pose. It also keeps the images of its last three steps. It answers with one tool call: a path of up to five hand waypoints, each with a gripper command, and a short note that says what it sees and why it moves. A separate call ends the episode when the model believes the task is done.

All three models get the same prompt. It gives the coordinate frame, the position of the wrist camera on the hand, and the motion limits: the arm moves at most 0.4 m and 90° per waypoint, at 0.15 m/s. The arm plays the whole path before the next images arrive.

All three models think at a medium setting: adaptive thinking at medium effort for the two Claude models, and reasoning effort medium for Astra.
