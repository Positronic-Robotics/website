Title: GPT-6.3 Astra on DROID: a small step up from GPT-6.2 Astra
Date: 2026-12-14
Category: Blog
Slug: gpt-6-3-astra-on-droid
Author: Dmitry Matov
Image: media/droid-gpt-6-3-astra-card.jpg
Header_image: no
Summary: OpenAI GPT-6.3 Astra joins the DROID: Everyday tasks board at 83.9 % Reliability, 2.4 points above GPT-6.2 Astra, and both share rank 1–2. Its calls are faster, but it makes more of them.
Description: OpenAI GPT-6.3 Astra joins the DROID: Everyday tasks board at 83.9 % Reliability, 2.4 points above GPT-6.2 Astra, and both share rank 1–2.

*The board numbers in this post are from 14 December 2026. We keep adding new results, so see the [live DROID board](https://phail.ai/benchmark/droid) for the latest numbers.*

### TL;DR

- **Reliability:** ![]({static}/media/logo-openai.svg){: .inline-logo }[OpenAI GPT-6.3 Astra](https://phail.ai/model/OpenAI%20GPT-6.3%20Astra?benchmark=droid) has 83.9 % on the [DROID: Everyday tasks](https://phail.ai/benchmark/droid) board and shares rank 1–2 with ![]({static}/media/logo-openai.svg){: .inline-logo }[GPT-6.2 Astra](https://phail.ai/model/OpenAI%20GPT-6.2%20Astra?benchmark=droid) at 81.5 %. Chance can explain the gap of 2.4 points.
- **Speed:** 0.61 successful tasks per minute, against 0.73 for GPT-6.2 Astra, 1.83 for our human operator and 2.91 for ![]({static}/media/logo-mimic.png){: .inline-logo }[FLUX-mimic-x](https://phail.ai/model/mimic%20FLUX-mimic-x?benchmark=droid). The arm waits for the model for 72 % of the episode time.
- **Calls:** each call is faster (median 5.6 s against 7.8 s), but GPT-6.3 Astra makes more calls (14.3 against 10.9 per episode).
- **Cost:** about $0.50 per success at list prices, against about $0.37 for GPT-6.2 Astra. The price per token is the same; GPT-6.3 Astra makes more calls and sends more input.
- **Tasks:** GPT-6.3 Astra is better at putting things in or on (95 % against 90 %) and taking things out (64 % against 55 %), and worse at pushing or sliding (70 % against 95 %).

### Task type comparison

We ran both models on the same 150 tasks, one episode each, on one Franka arm. They used the same LLM policy, prompt, cameras and motion limits, at a medium reasoning effort.

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/droid-gpt-6-3-astra-by-operation.png"><img src="{static}/media/droid-gpt-6-3-astra-by-operation.png" alt="Success rate by operation on 150 DROID tasks from two runs, 147 of them with a final label for both models, GPT-6.2 Astra against GPT-6.3 Astra, success by 240 s, final labels. Put in or on: 52 of 58 (90 %) against 55 of 58 (95 %). Take out or off: 12 of 22 (55 %) against 14 of 22 (64 %). Push or slide: 19 of 20 (95 %) against 14 of 20 (70 %). Open, close or switch: 9 of 11 against 8 of 11. Wipe or stir: 4 of 7 against 4 of 7. Fold, flip, stack or turn: 5 of 12 (42 %) against 5 of 12 (42 %). Two or more steps: 14 of 17 (82 %) against 13 of 17 (76 %). All: 115 of 147 (78 %) against 113 of 147 (77 %)." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

- Both models are weakest at folding, flipping, stacking and turning: 5 of 12 tasks each.
- Neither model succeeded on 19 tasks, among them "Flip the cup over", "Fold the towel" and "Unfold the shirt".

### A hard task that GPT-6.3 Astra unlocked

<figure style="margin: 2rem 0;">
  <video controls playsinline muted preload="metadata" poster="{static}/media/droid-gpt-6-3-astra-shirt-from-bag-poster.jpg" style="width: 100%; height: auto; border-radius: 8px; display: block; margin: 0 auto;">
    <source src="{static}/media/droid-gpt-6-3-astra-shirt-from-bag.mp4" type="video/mp4">
  </video>
  <figcaption>GPT-6.3 Astra on "Pick the shirt from the bag and place it on the table": a success in 1:44. The video plays the model's thinking 5 times faster; the clock shows real time. <a href="https://phail.ai/benchmark/droid?episode=1adbc985c6">Open the episode on phail.ai</a>.</figcaption>
</figure>

This is the first success of a model on this task. The board has 17 episodes of it. Before GPT-6.3 Astra, only our human operator succeeded. 9 other models failed it 15 times, GPT-6.2 Astra twice among them.

### Technical differences from GPT-6.2 Astra

| Measure | GPT-6.3 Astra | GPT-6.2 Astra |
|---|---|---|
| Call time, median | 5.6 s | 7.8 s |
| Call time, p90 | 7.8 s | 13.5 s |
| First call, median | 4.7 s | 9.8 s |
| Calls per episode | 14.3 | 10.9 |
| Hand path per move | 0.14 m | 0.20 m |
| Reasoning tokens per call | 27 | 64 |
| Arm waits for the model | 72 % | 75 % |
| Cost per success (list price) | about $0.50 | about $0.37 |

Call data from both runs, 150 episodes per model. Calls per episode and reasoning tokens are means; the hand path is a median. The wait is the share of episode time from each observation to the model's answer. Cost per success is a rough estimate at list prices, over successful episodes only: API tokens, both runs.
{: .table-note }
