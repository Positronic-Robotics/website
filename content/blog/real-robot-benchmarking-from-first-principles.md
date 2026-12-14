Title: How PhAIL Ranks Robot Models Fairly When the Lab Never Stays the Same
Date: 2026-12-14 19:00
Category: Blog
Slug: real-robot-benchmarking-from-first-principles
Author: Positronic Team
Image: media/phail-principles-card.jpg
Header_image: no
Summary: On a real robot, the lab changes every day. Our new paper shows how PhAIL ranks robot models fairly in such a lab. A new model joins the board, and the old models do not run again. The paper also reports what 3,800 real runs on 289 tasks show.

On a real robot, the lab never stays the same. The light changes during the day. An operator puts the cup a few centimetres from where it stood last week. The gripper pads wear. A result from last month and a result from today come from different conditions.

Our new paper, [*PhAIL: Real-Robot Policy Benchmarking from First Principles*](https://arxiv.org/abs/2612.16633), shows how [PhAIL](https://phail.ai/benchmark/droid), our physical AI leaderboard, ranks robot models fairly in such a lab. A new model joins the board, and the old models do not run again. The paper also reports what we learned from 3,800 real runs on 289 tasks. On the [project page](https://phail-ai.github.io/principles/), you can step through the board as it grows and watch the runs.

### Three common methods, and where they break

**A fixed task list.** Every model runs every task on the list, and the result is a clear success rate. But a new task on the list means that every old model must run again. So labs keep the list short, often 5 to 25 tasks, and a short list misses most of what a robot must do.

**A pairwise arena.** Two models run on the same scene. If one passes and the other fails, the first model wins the match. The arena turns the wins into an Elo score, the same type of rating that ranks chess players. In our robot logs, about 75 % of pairs tie: both models pass, or both fail. An arena drops these ties. An Elo score also moves when new models join the pool, and it is not a success rate. You cannot compare it with the success rate of a person.

**A plain average.** Each model runs the tasks that the day allows, and you average its results. A model that got easy tasks in clean morning light then looks stronger than a model that got cloth folding under afternoon glare.

### How PhAIL ranks models

**Blind batches.** An operator sets up one task on the table. Then several models, typically two to seven, run on it one after the other, in random order. We call this group of runs a batch. The operator does not know which model runs.

**A model with three parts.** PhAIL explains each pass or fail with three numbers:

- the **skill** of the model,
- the **difficulty** of the task,
- the **conditions** of the batch: the light, the prop placement and the gripper wear on that setup.

All models in a batch share the same conditions, so PhAIL can tell a weak model from a hard setup. The method comes from educational testing, where people call it the Rasch model: the ability of a student and the difficulty of a question explain each right or wrong answer. The three numbers add up on a log-odds scale. Log-odds is a way to write a probability so that you can add and subtract skills and difficulties. On our robots, the conditions of a batch alone can move a 50 % pass rate by about 18 points up or down.

**One success rate per model, with a range.** From the three numbers, PhAIL calculates a success rate for each model on all tasks that have runs on the board. This includes the tasks that the model itself never ran. Each rate comes with a 95 % confidence interval: the range that contains the true rate with 95 % confidence.

**Ties are not wasted.** When all models in a batch pass, or all fail, the result still shows how hard the task is. PhAIL keeps these runs. In a simulation test with known true rates, an arena needed twice as many runs per model (153 against 75) to rank the models as well as PhAIL.

**Anchors.** A new model first runs alone on a few known tasks. Then the scheduler runs it in batches with one or two anchors. An anchor is a fast model that is already on the board. The anchor sees the same conditions as the new model, so its result shows how hard today's setup is. The old models do not run again. When we added the 300 newest runs to the board, the rates of the ten earlier models moved by 0.11 points or less.

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/phail-principles-grid.png"><img src="{static}/media/phail-principles-grid.png" alt="A grid with one row for each model (Teleop, Astra 6.2, FLUX-mimic-x, Praxis-1, pi 0.5, Galaxea and a New LLM) and one column for each task. Most cells are empty. A green tick is a pass and a red cross is a fail. In the next column, two fast anchors, marked A, run with the new LLM, marked with a question mark. The results go to the calibrated Rasch fit, and the scheduler picks the next task and models." style="width: 100%; height: auto; border-radius: 8px;"></a>
  <figcaption>From Fig. 1 of the paper. Each row is a model and each column is a task; most cells stay empty. PhAIL keeps the ties. The Rasch fit is the model with three parts (Eq. 1). The scheduler (Eq. 2) picks the next task and models: here, two fast anchors (A) with a new LLM (?).</figcaption>
</figure>

**A scheduler for lab time.** Before each setup, the scheduler picks the task and the group of models that give the most information per minute of lab time. It knows how long each model takes. A large language model (LLM) stops to think before it moves, so it is slow. The LLMs on the board need 154 to 206 seconds per episode, resets included. The fast robot models need 35 to 81 seconds. So for a slow LLM, the scheduler adds two fast anchors and never a second slow LLM.

We tested each part of the method first in simulation, where the true success rates are known: about 10,000 runs of nine models on the 120 tasks of RoboLab, a simulated benchmark. When four new models joined a board in simulation, the scheduler reached in 120 minutes of lab time the accuracy that random batches reached in 240 minutes. On our recorded robot batches, 800 runs in the order of the scheduler gave a smaller error than 1,200 runs in random order.

### What 3,800 real runs show

From September to December 2026, we ran and graded 3,788 episodes on Franka FR3 arms in the DROID setup, on 1,029 table setups. Each of the 289 tasks uses the exact words of an instruction from DROID, a public dataset of robot demonstrations. "Put the marker in the bag" is one of them. Each episode has a limit of 4 minutes. The board in the paper has 13 systems:

- 4 vision-language-action models (VLAs): robot models that take camera images and a text instruction and give arm motions,
- 4 video and world-action models: robot models built on a model that learned from video how a scene changes,
- 4 LLMs, zero-shot. Zero-shot means that the model had no robot training. It gets the camera images and the arm position through its standard API, and it gives the next arm positions,
- human teleoperation: a trained person controls the same arm from a distance.

### The findings

- **People** complete 95.6 % of the tasks.
- **GPT-6.2 Astra**, zero-shot, leads all models at 81.1 % (95 % confidence interval: 74.1 to 88.0 %).
- **Video and world-action models** complete 60.6 to 68.3 % of the tasks, and standard VLAs complete 36.6 to 51.7 %. The video and world-action models lead in every skill family: pick and place, push and rotate, thin objects such as pens and keys, cloth, and drawers and doors.
- **Tasks with two or three steps** are the hardest for every model. In these tasks, a robot stacks cups, or opens a drawer, puts an item in and closes it. People complete 76.9 % of them, and every model completes 37 % or less. The board has only 25 of these tasks, so their ranges are wide.
- **Simulators rank the models differently from the real robot.** Kendall tau measures how alike two rankings are: 1.0 means the same order, and 0 means no relation. Between the public simulator boards and the real robot, tau is 0.42. With 10 runs per task in simulation, it is 0.50. When the simulator pauses its clock while a model thinks, tau is 0.56 to 0.67. [A robot loses time while it thinks]({filename}/blog/what-a-robot-loses-while-it-thinks.md), and a paused clock hides that loss.
- **About 100 runs place a new model.** GPT-6.2 Astra, Claude Fable 5.2 and Gemini 4 Neon joined last, with 100 runs each. Each of them has no runs on 62 % of the live tasks. The anchors still put them on the same scale as the robot models, which have 200 to 522 runs each.

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/phail-principles-board.png"><img src="{static}/media/phail-principles-board.png" alt="Success rate within 240 seconds on the DROID board, with 95 % confidence intervals, from the paper's snapshot. Human teleop 95.6 %. GPT-6.2 Astra 81.1 %. FLUX-mimic-x 68.3 %. Cosmos3 Nano 64.5 %. Praxis-1 63.0 %. Claude Fable 5.2 60.9 %. FLUX 3 Action 60.6 %. GPT-6 Astra 52.3 %. pi 0.5 51.7 %. GR00T N1.7 50.0 %. Gemini 4 Neon 42.9 %. MolmoAct2 41.5 %. Galaxea G0.5 36.6 %." style="width: 100%; height: auto; border-radius: 8px;"></a>
  <figcaption>From Fig. 1 of the paper: the success rate of each system within 4 minutes on 266 tested DROID tasks, with its 95 % confidence interval. Grey is human teleoperation, orange the LLMs, blue the video and world-action models, yellow the VLAs.</figcaption>
</figure>

The numbers in this post come from the snapshot of the board in the paper. The [live board](https://phail.ai/benchmark/droid) grows with new runs and new models. Since the snapshot, [GPT-6.3 Astra](https://phail.ai/model/OpenAI%20GPT-6.3%20Astra?benchmark=droid) joined it at 83.9 %. [Our post on GPT-6.3 Astra]({filename}/blog/gpt-6-3-astra-on-droid.md) compares it with GPT-6.2 Astra.

### Put your model on the board

A lab can put its own model on the same board. Send the model files (an open-weights checkpoint) or the address of a hosted model (a policy endpoint) through [phail.ai](https://phail.ai/eval), or write to [hi@phail.ai](mailto:hi@phail.ai). The scheduler runs your model with anchors, so it joins the board with no new runs of the other models.

- Read the paper: [arXiv:2612.16633](https://arxiv.org/abs/2612.16633)
- Step through the board and watch the runs: [the project page](https://phail-ai.github.io/principles/)
- See the live results: [phail.ai](https://phail.ai/benchmark/droid)
- Submit a model: [phail.ai/eval](https://phail.ai/eval)
- Read the post by Sergey Arkhangelskiy, the first author: [on X](https://x.com/s_arkhangelskiy/status/2132504487071736265)
