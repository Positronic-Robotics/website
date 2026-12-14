Title: GPT-6.3 Astra on DROID: Everyday tasks, task by task against GPT-6.2 Astra
Date: 2026-12-13
Category: Blog
Slug: gpt-6-3-astra-on-droid
Author: Dmitry Matov
Status: draft
Image: media/droid-gpt-6-3-astra-card.jpg
Header_image: no
Summary: OpenAI GPT-6.3 Astra joins the DROID: Everyday tasks board at 83.9 % Reliability. It shares rank 1–2 with GPT-6.2 Astra, at 81.5 %. We ran the two models on the same 150 tasks. GPT-6.3 Astra answers each call faster, but it makes more calls.

### TL;DR

- ![]({static}/media/logo-openai.svg){: .inline-logo }[OpenAI GPT-6.3 Astra](https://phail.ai/model/OpenAI%20GPT-6.3%20Astra?benchmark=droid) has 83.9 % Reliability on the [DROID: Everyday tasks](https://phail.ai/benchmark/droid) board. It shares rank 1–2 with ![]({static}/media/logo-openai.svg){: .inline-logo }[GPT-6.2 Astra](https://phail.ai/model/OpenAI%20GPT-6.2%20Astra?benchmark=droid), at 81.5 %. Chance can explain the gap of 2.4 points. GPT-6.3 Astra answers each call faster, but it makes more calls. Its Speed on the board is 0.61 tasks per minute, and the Speed of GPT-6.2 Astra is 0.73.
- We ran the two models on the same 150 tasks, one episode each, on one arm. On the 147 tasks with a final label for both models, GPT-6.3 Astra succeeded within 240 s on 113 tasks, and GPT-6.2 Astra on 115. On 13 tasks, only the new model succeeded. On 15 tasks, only the old model succeeded.
- On the 100 tasks that both models finished, GPT-6.3 Astra took a median of 82 s, and GPT-6.2 Astra 88 s. Our human operator is still much faster: on the 106 tasks that both GPT-6.3 Astra and the human finished, a median of 28 s against 82 s.

### The board now

| Model | Reliability | Speed |
|---|---|---|
| <img src="{static}/media/logo-teleop.svg" alt="" style="height: 1.2em; width: 1.2em; object-fit: contain; vertical-align: middle; margin-right: 0.5em;">[Human operator](https://phail.ai/model/Human%20operator?benchmark=droid) | 95.4 | 1.83 |
| <img src="{static}/media/logo-openai.svg" alt="" style="height: 1.2em; width: 1.2em; object-fit: contain; vertical-align: middle; margin-right: 0.5em;">[OpenAI GPT-6.3 Astra](https://phail.ai/model/OpenAI%20GPT-6.3%20Astra?benchmark=droid) | **83.9** | 0.61 |
| <img src="{static}/media/logo-openai.svg" alt="" style="height: 1.2em; width: 1.2em; object-fit: contain; vertical-align: middle; margin-right: 0.5em;">[OpenAI GPT-6.2 Astra](https://phail.ai/model/OpenAI%20GPT-6.2%20Astra?benchmark=droid) | 81.5 | 0.73 |
| <img src="{static}/media/logo-mimic.png" alt="" style="height: 1.2em; width: 1.2em; object-fit: contain; vertical-align: middle; margin-right: 0.5em;">[mimic FLUX-mimic-x](https://phail.ai/model/mimic%20FLUX-mimic-x?benchmark=droid) | 70.2 | **2.91** |

Reliability is the success rate within 240 s, the board limit. Speed is successful tasks per minute. FLUX-mimic-x is the highest robot model on the board. GPT-6.3 Astra is 2.4 points above GPT-6.2 Astra. The standard error of this gap is 2.8 points, so both rank 1–2. See every model and episode on the [DROID: Everyday tasks page](https://phail.ai/benchmark/droid).
{: .table-note }

### The same tasks, side by side

GPT-6.2 Astra is already on the board, from runs in November and early December. For this update, we ran it again, beside GPT-6.3 Astra. Both models ran on the same Franka arm and the same 150 tasks, with one episode for each task, in two runs: 125 tasks on 12 and 13 December, and 25 more tasks on 13 December. In most cases, a task ran on the two models one after the other. They used the same LLM policy, prompt, cameras and motion limits, and a medium reasoning effort. GPT-6.2 Astra used the same code and settings as in November. 4 episodes of the second run have only an AI label so far, so the board leaves them out. GPT-6.3 Astra has 149 tasks on the board, and GPT-6.2 Astra 147 tasks from these runs. The comparison below uses the 147 tasks where both models have a final label.

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/droid-gpt-6-3-astra-by-operation.png"><img src="{static}/media/droid-gpt-6-3-astra-by-operation.png" alt="Success rate by operation on 147 DROID tasks from two runs, GPT-6.2 Astra against GPT-6.3 Astra, success by 240 s, final labels. Put in or on: 52 of 58 (90 %) against 55 of 58 (95 %). Take out or off: 12 of 22 (55 %) against 14 of 22 (64 %). Push or slide: 19 of 20 (95 %) against 14 of 20 (70 %). Open, close or switch: 9 of 11 against 8 of 11. Wipe or stir: 4 of 7 against 4 of 7. Fold, flip, stack or turn: 5 of 12 (42 %) against 5 of 12 (42 %). Two or more steps: 14 of 17 (82 %) against 13 of 17 (76 %). All: 115 of 147 (78 %) against 113 of 147 (77 %)." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

- GPT-6.3 Astra succeeded more often on tasks that put an object in or on a thing, and on tasks that take an object out or off. GPT-6.2 Astra succeeded more often on tasks that push or slide an object.
- Some tasks that only GPT-6.3 Astra finished: "Fold the shirt", "Stack the cups", "Use the sponge to wipe the surface", and "Pick the shirt from the bag and place it on the table".
- Some tasks that only GPT-6.2 Astra finished: "Move the box to the left", "Turn on the extension cable", and "Open the bottom drawer".
- 28 tasks split the two models: 13 went to GPT-6.3 Astra and 15 to GPT-6.2 Astra. With one episode per task, chance alone often gives a split like this (exact two-sided McNemar test, p = 0.85).

### Faster calls, more calls

<figure style="margin: 2rem 0;">
  <video controls playsinline muted preload="metadata" poster="{static}/media/droid-gpt-6-3-astra-marker-box-poster.jpg" style="width: 100%; max-width: 480px; height: auto; border-radius: 8px; display: block; margin: 0 auto;">
    <source src="{static}/media/droid-gpt-6-3-astra-marker-box.mp4" type="video/mp4">
  </video>
  <figcaption>GPT-6.3 Astra on "Remove the marker from the cup and put it on the box", in real time: 74 s. GPT-6.2 Astra took 219 s on the same task. <a href="https://phail.ai/episode/cd9ad2bd4c">Open the episode on phail.ai</a>.</figcaption>
</figure>

On the 100 tasks that both models finished, GPT-6.3 Astra was faster on 70. Its median time to a success was 82 s, against 88 s for GPT-6.2 Astra. It finished 18 tasks in less than 60 s; GPT-6.2 Astra finished 16.

The new model makes more moves, and each move is shorter. Our call-level data covers the first 125 tasks. In these tasks, GPT-6.3 Astra calls the model 14.8 times in a mean episode, and GPT-6.2 Astra 11.3 times. The median hand path of one call is 0.14 m for GPT-6.3 Astra and 0.20 m for GPT-6.2 Astra. Each call is faster: the median call takes 5.7 s against 8.0 s, and 90 % of calls finish within 7.8 s against 13.8 s. In both models, the call time grows with the number of reasoning tokens. GPT-6.3 Astra writes 27 reasoning tokens per call on average, and GPT-6.2 Astra 65. The two models ran through different API providers, and the call time includes the provider. Between 8 and 11 December, the first call of GPT-6.2 Astra on its provider became 2 to 6 s slower in one step, with the same reasoning per call, so part of the gap in call time comes from the provider.

On the board, the Speed of GPT-6.2 Astra is higher: 0.73 tasks per minute against 0.61. 218 of its 365 episodes on the board come from runs between 25 November and 5 December, before its provider became slower, and their Speed is 0.85. Its 147 episodes from the December runs have a Speed of 0.60, and GPT-6.3 Astra has 0.61.

The arm still stands still while the model thinks: for 73 % of a typical GPT-6.3 Astra episode. The longest wait in an episode is 9 s for GPT-6.3 Astra and 14 s for GPT-6.2 Astra, as a median over episodes. In the first 125 tasks, the single longest call took 24.6 s for GPT-6.3 Astra and 31.9 s for GPT-6.2 Astra.

Our human operator drives the same arm with a teleoperation rig. On the 106 tasks that both GPT-6.3 Astra and the human finished, the human took a median of 28 s, and GPT-6.3 Astra 82 s. GPT-6.3 Astra was faster than the human on 7 of these tasks.

### How the episodes fail

GPT-6.3 Astra failed 33 episodes. In 22 of them, the model ended the episode as complete, but the task was not done. In these episodes, the lid is still face up, the lid is back on the box, the towel is still folded, or the cup is still in the hand. GPT-6.2 Astra fails the same way: 19 of its 31 failed episodes ended like this.

Neither model succeeded on 19 tasks. 7 of them ask the hand to flip, fold, unfold or turn a thing: flip the plate, flip the cup, fold the towel, unfold the shirt, unfold the towel, turn the lid over, and "Put the marker in the shirt, fold the shirt then put it in the box". In the table above, this is the weakest group for both models.

GPT-6.3 Astra had one safety stop: the arm pushed into the drawer unit. GPT-6.2 Astra had three: twice the arm hit a camera beside the table, and once it pushed hard into the table beside a drawer. GPT-6.3 Astra had no timeouts. GPT-6.2 Astra had one, on "Stack the cups". In both runs, each episode had a limit of 480 s, and the board counts a success only within 240 s.

### GPT-6.2 Astra ran again

One episode per task is a noisy measure. GPT-6.2 Astra shares 53 tasks with one of its November runs, with the same code and prompt. On 17 of them, its outcome changed: 9 tasks went from failure to success, and 8 from success to failure. The two December runs repeated 37 of the 45 tasks that GPT-6.2 Astra had failed on the board, and it succeeded on 27 of them. The board counts every judged episode, so a repeat adds to the earlier result, and the board score of GPT-6.2 Astra went from 78.0 % to 81.5 %. The two models in this post ran side by side in the same runs, so a change from one month to the next does not enter their comparison.

### How we checked the labels

The operator gives a verdict at the end of each episode. An AI labeller then reviews the video of each episode. The two agreed on 243 of 289 episodes. In the first 125 tasks, we watched the video of the 41 episodes where they disagreed, and of 3 more where a second person and the AI labeller disagreed. Of these 44, the AI labeller was right on 18, the person on 19, and 7 stay unclear. For the final labels, a person watched the disputed episodes and decided each one by our written labeling rules. In the 25 added tasks, the two disagreed on 5 episodes; we checked their video frames against the same rules, and all 5 are failures. The final labels change success or failure on 17 of the 296 episodes: 10 of GPT-6.2 Astra and 7 of GPT-6.3 Astra. The board and all counts in this post use the final labels.
