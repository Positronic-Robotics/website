Title: GPT-6.3 Astra on DROID: Everyday tasks, task by task against GPT-6.2 Astra
Date: 2026-12-13
Category: Blog
Slug: gpt-6-3-astra-on-droid
Author: Dmitry Matov
Status: draft
Image: media/droid-gpt-6-3-astra-card.jpg
Header_image: no
Summary: OpenAI GPT-6.3 Astra joins the DROID: Everyday tasks board at {{astra63_rel}} % Reliability. We ran it beside GPT-6.2 Astra on the same 125 tasks: it finished 9 more tasks within 240 s, and it finished them faster.

### TL;DR

- ![]({static}/media/logo-openai.svg){: .inline-logo }[OpenAI GPT-6.3 Astra](https://phail.ai/model/OpenAI%20GPT-6.3%20Astra?benchmark=droid) {{astra63_rank_text}} on the [DROID: Everyday tasks](https://phail.ai/benchmark/droid) board, with {{astra63_rel}} % Reliability. That is {{gap_points}} points above ![]({static}/media/logo-openai.svg){: .inline-logo }[GPT-6.2 Astra](https://phail.ai/model/OpenAI%20GPT-6.2%20Astra?benchmark=droid).
- We ran the two models on the same 125 tasks, one episode each, on one arm. GPT-6.3 Astra succeeded within 240 s on 100 tasks, GPT-6.2 Astra on 91. On 17 tasks, only the new model succeeded. On 8 tasks, only the old model succeeded.
- On the 83 tasks that both models finished, GPT-6.3 Astra took a median of 80 s, and GPT-6.2 Astra 101 s. Our human operator is still much faster: on the 94 tasks that both GPT-6.3 Astra and the human finished, a median of 31 s against 83 s.

### The board now

| Model | Reliability | Speed |
|---|---|---|
| <img src="{static}/media/logo-teleop.svg" alt="" style="height: 1.2em; width: 1.2em; object-fit: contain; vertical-align: middle; margin-right: 0.5em;">[Human operator](https://phail.ai/model/Human%20operator?benchmark=droid) | {{human_rel}} | {{human_speed}} |
| <img src="{static}/media/logo-openai.svg" alt="" style="height: 1.2em; width: 1.2em; object-fit: contain; vertical-align: middle; margin-right: 0.5em;">[OpenAI GPT-6.3 Astra](https://phail.ai/model/OpenAI%20GPT-6.3%20Astra?benchmark=droid) | **{{astra63_rel}}** | {{astra63_speed}} |
| <img src="{static}/media/logo-openai.svg" alt="" style="height: 1.2em; width: 1.2em; object-fit: contain; vertical-align: middle; margin-right: 0.5em;">[OpenAI GPT-6.2 Astra](https://phail.ai/model/OpenAI%20GPT-6.2%20Astra?benchmark=droid) | {{astra62_rel}} | {{astra62_speed}} |
| <img src="{static}/media/logo-mimic.png" alt="" style="height: 1.2em; width: 1.2em; object-fit: contain; vertical-align: middle; margin-right: 0.5em;">[mimic FLUX-mimic-x](https://phail.ai/model/mimic%20FLUX-mimic-x?benchmark=droid) | {{flux_mimic_x_rel}} | **{{flux_mimic_x_speed}}** |

Reliability is the success rate within 240 s, the board limit. Speed is successful tasks per minute. FLUX-mimic-x is the highest robot model on the board. The gap between the two Astras is {{gap_se}} standard errors. See every model and episode on the [DROID: Everyday tasks page](https://phail.ai/benchmark/droid).
{: .table-note }

### The same tasks, side by side

GPT-6.2 Astra is already on the board, from runs in November. For this update, we ran it again, beside GPT-6.3 Astra. Both models ran on the same Franka arm and the same 125 tasks, with one episode for each task, in one run on 12 and 13 December. In most cases, a task ran on the two models one after the other. They used the same LLM policy, prompt, cameras and motion limits, and a medium reasoning effort. GPT-6.2 Astra used the same code and settings as in November.

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/droid-gpt-6-3-astra-by-operation.png"><img src="{static}/media/droid-gpt-6-3-astra-by-operation.png" alt="Success rate by operation on 125 DROID tasks, GPT-6.2 Astra against GPT-6.3 Astra, success by 240 s. Put in or on: 41 of 47 (87 %) against 44 of 47 (94 %). Take out or off: 9 of 16 (56 %) against 12 of 16 (75 %). Push or slide: 13 of 15 (87 %) against 12 of 15 (80 %). Open, close or switch: 8 of 11 against 8 of 11. Wipe or stir: 5 of 7 against 5 of 7. Fold, flip, stack or turn: 4 of 12 (33 %) against 5 of 12 (42 %). Two or more steps: 11 of 17 (65 %) against 14 of 17 (82 %). All: 91 of 125 (73 %) against 100 of 125 (80 %)." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

- Most of the gain comes from three groups: putting objects in or on, taking them out, and tasks with two or more steps.
- Some tasks that only GPT-6.3 Astra finished: "Fold the shirt", "Stack the cups", "Put the screwdriver in the drawer and close it", and "Pick the shirt from the bag and place it on the table".
- Some tasks that only GPT-6.2 Astra finished: "Move the box to the left", "Turn on the extension cable", and "Remove the lid from the bottle and put it on the table".
- 25 tasks split the two models, and 17 of them went to GPT-6.3 Astra. With one episode per task, this split alone does not prove a gap: a split this uneven, in either direction, comes by chance about one time in nine.

### Faster, but the arm still waits

<figure style="margin: 2rem 0;">
  <video controls playsinline muted preload="metadata" poster="{static}/media/droid-gpt-6-3-astra-marker-box-poster.jpg" style="width: 100%; max-width: 480px; height: auto; border-radius: 8px; display: block; margin: 0 auto;">
    <source src="{static}/media/droid-gpt-6-3-astra-marker-box.mp4" type="video/mp4">
  </video>
  <figcaption>GPT-6.3 Astra on "Remove the marker from the cup and put it on the box", in real time: 74 s. GPT-6.2 Astra took 219 s on the same task. <a href="https://phail.ai/episode/cd9ad2bd4c">Open the episode on phail.ai</a>.</figcaption>
</figure>

On the 83 tasks that both models finished, GPT-6.3 Astra was faster on 61. Its median time to a success was 80 s, against 101 s for GPT-6.2 Astra. It finished 15 tasks in less than 60 s; GPT-6.2 Astra finished 9.

The new model makes more moves, and each move is shorter. GPT-6.3 Astra calls the model 14.8 times in a mean episode, and GPT-6.2 Astra 11.3 times. The median hand path of one call is 0.14 m for GPT-6.3 Astra and 0.20 m for GPT-6.2 Astra. Each call is faster: the median call takes 5.7 s against 8.0 s, and 90 % of calls finish within 7.8 s against 13.8 s. In both models, the call time follows the number of reasoning tokens, not the size of the input. GPT-6.3 Astra writes 27 reasoning tokens per call on average, and GPT-6.2 Astra 65. The two models ran through different API providers, and the call time includes the provider. Between 8 and 11 December, the first call of GPT-6.2 Astra on its provider became 2 to 6 s slower in one step, with the same reasoning per call, so part of the gap in call time comes from the provider and not from the model.

The arm still stands still while the model thinks: for 73 % of a typical GPT-6.3 Astra episode. The longest wait in an episode is 9 s for GPT-6.3 Astra and 14 s for GPT-6.2 Astra, as a median over episodes. The single longest call of the run took 24.6 s for GPT-6.3 Astra and 31.9 s for GPT-6.2 Astra.

Our human operator drives the same arm with a teleoperation rig. On the 94 tasks that both GPT-6.3 Astra and the human finished, the human took a median of 31 s, and GPT-6.3 Astra 83 s. GPT-6.3 Astra was faster than the human on 7 of these tasks.

### How the episodes fail

GPT-6.3 Astra failed 24 episodes. In 14 of them, the model ended the episode as complete, and the operator judged it a failure. In these episodes, the lid is still face up, the lid is back on the box, the towel is still folded, or the cup is still in the hand. GPT-6.2 Astra fails the same way: 18 of its 34 episodes that did not succeed within 240 s ended like this.

Neither model succeeded on 17 tasks. 7 of them ask the hand to flip, fold, unfold or turn a thing: flip the plate, flip the cup, fold the towel, unfold the shirt, unfold the towel, turn the lid over, and "Put the marker in the shirt, fold the shirt then put it in the box". In the table above, this is the weakest group for both models.

GPT-6.3 Astra had one safety stop: the arm pushed into the drawer unit. GPT-6.2 Astra had three: twice the arm hit a camera beside the table, and once it pushed hard into the table beside a drawer. GPT-6.3 Astra had no timeouts, and GPT-6.2 Astra had four. In this run, each episode had a limit of 480 s, and the board counts a success only within 240 s.

### GPT-6.2 Astra ran again

One episode per task is a noisy measure. GPT-6.2 Astra shares 47 tasks with one of its November runs, with the same code and prompt. On 15 of them, its outcome changed: 8 tasks went from failure to success, and 7 from success to failure. The board now uses all GPT-6.2 Astra episodes, so its score moved from 78.5 % to {{astra62_rel}} %. The two models in this post ran in the same run, so a change from one month to the next does not enter their comparison.

### How we checked the labels

The operator gives a verdict at the end of each episode. An AI labeller then reviews the video of each episode. The two agreed on 205 of 246 episodes. We watched the video of {{labels_checked}} episodes where they disagreed: the AI labeller was right on {{labels_ai_right}}, the operator on {{labels_operator_right}}, and {{labels_unclear}} stay unclear. {{labels_board_use}}
