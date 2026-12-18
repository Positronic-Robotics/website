Title: 142 teams, one real robot: JL_W wins the Physical AI Competition
Date: 2026-12-18 17:30
Category: Blog
Slug: physical-ai-competition-winners
Author: Positronic Team
Summary: JL_W has won the Nebius × Positronic Physical AI Competition. Of 142 teams, 14 reached the real-robot finale. Five finished too close to separate.
Image: media/competition-results-numbers.png
Header_image: no

JL_W has won the [Nebius × Positronic Physical AI Competition](https://competition.phail.ai/?utm_source=positronic-blog&utm_medium=referral&utm_campaign=competition-results-2026-12&utm_content=company), with LSD taking second and Mario Gemoll third. Out of 142 teams that entered, 14 reached the finale on a [Franka](https://franka.de) robot arm in our lab. There, five teams finished too close to separate, so the tie-break in our rules decided the top three: the Total in a final simulation run on tasks not previously published.

- **1st — JL_W:** 127 of 180 episodes on the robot (70.6%), final simulation Total 0.551 *(Prize: $10,000 in Nebius GPU credits and $2,000 in Positronic evaluation credits)*
- **2nd — LSD:** 125 of 180 episodes on the robot (69.4%), final simulation Total 0.527 *(Prize: $5,000 in Nebius GPU credits and $1,000 in Positronic evaluation credits)*
- **3rd — Mario Gemoll:** 123 of 178 episodes on the robot (69.1%), final simulation Total 0.505 *(Prize: $2,500 in Nebius GPU credits and $500 in Positronic evaluation credits)*

<figure style="margin: 2rem 0;">
  <video controls playsinline muted preload="metadata" poster="{static}/media/competition-results-jl-w-run.png" style="width: 100%; height: auto; border-radius: 8px;">
    <source src="{static}/media/competition-results-jl-w-run.mp4" type="video/mp4">
  </video>
  <figcaption>JL_W’s model on the real robot, in real time.</figcaption>
</figure>

**[All 14 finalists and their real-robot results](https://competition.phail.ai/?utm_source=positronic-blog&utm_medium=referral&utm_campaign=competition-results-2026-12&utm_content=company)**, in final order, as successful episodes out of all episodes on the robot. The last eight teams went out in earlier rounds, so they ran fewer episodes.

1. JL_W: 127 of 180 (70.6%)
2. LSD: 125 of 180 (69.4%)
3. Mario Gemoll: 123 of 178 (69.1%)
4. RoboPerst: 130 of 177 (73.4%)
5. t: 124 of 177 (70.1%)
6. ratec: 111 of 177 (62.7%)
7. Sim XR: 45 of 76 (59.2%)
8. IComeForFood: 31 of 53 (58.5%)
9. Lev Kozlov: 30 of 52 (57.7%)
10. Chans: 29 of 53 (54.7%)
11. NovaFox: 28 of 53 (52.8%)
12. Natural Intelligence: 23 of 53 (43.4%)
13. syouya_tobita: 14 of 41 (34.1%)
14. jlamperez: 0 of 12 (0%)

Here is how they got there.

## Why we ran this competition

Physical AI is moving fast, yet testing a policy on a real robot is still slow and expensive—so there is little public evidence on how models currently in development will behave in the physical world. Together with [Nebius](https://nebius.com), we launched this competition to see how community models stacked up against the ones we had benchmarked ourselves, and to give teams direct access to real hardware. 142 teams signed up to try.

The same goal drives [PhAIL](https://phail.ai/?utm_source=positronic-blog&utm_medium=referral&utm_campaign=competition-results-2026-12&utm_content=company), our Physical AI Leaderboard: an independent, standardized benchmark for robot policies across both simulation and real hardware, with results and run videos open to everyone. Over the past few months, we’ve added leading models to PhAIL—including [GPT-6.3 Astra](https://phail.ai/model/OpenAI%20GPT-6.3%20Astra?utm_source=positronic-blog&utm_medium=referral&utm_campaign=competition-results-2026-12&utm_content=company) from OpenAI, [FLUX-mimic-x](https://phail.ai/model/mimic%20FLUX-mimic-x?utm_source=positronic-blog&utm_medium=referral&utm_campaign=competition-results-2026-12&utm_content=company) from mimic, and [π0.5](https://phail.ai/model/Physical%20Intelligence%20%CF%80%E2%82%80.%E2%82%85?benchmark=pick-and-place-droid-v1.0&utm_source=positronic-blog&utm_medium=referral&utm_campaign=competition-results-2026-12&utm_content=company) from Physical Intelligence—and studied how they perform on a real arm.

<figure style="margin: 2rem 0;">
  <a href="{static}/media/competition-results-numbers.png"><img src="{static}/media/competition-results-numbers.png" alt="The competition in numbers. 142 teams signed up. 70 teams sent us their models. More than 1,700 models submitted. More than 450,000 simulated episodes. 2 simulators: MolmoSpaces and RoboLab. 28 teams beat the best public model, π0.5. 14 finalists ran on a real robot arm. 1,462 episodes on the real robot. 7 weeks of competition. 3 winners. $25,000 in prizes. 6 open-source write-ups so far. Numbers at the close of entries, 13 Dec 2026. Robot numbers: the finale, from 14 Dec." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

## From simulation to a real robot

<figure style="margin: 2rem 0;">
  <a href="{static}/media/competition-results-four-steps.png"><img src="{static}/media/competition-results-four-steps.png" alt="The competition in four steps. 1: Seven weeks in simulation. The leading teams beat every public model we ran for comparison. 2: First test on the real robot. Success rate on the real robot: teams’ models 2.6%, public models 42%. 3: A simulation closer to our lab. Tasks in a simulated copy of our lab, and a stricter success check. 4: The finale on the real robot. Tasks not previously published picked 14 finalists. Did the top teams in simulation also win?" style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

For seven weeks, teams submitted policies to two simulators—Ai2’s [MolmoSpaces](https://github.com/allenai/molmospaces) and NVIDIA’s [RoboLab](https://research.nvidia.com/labs/srl/projects/robolab)—with every score posted on a [public leaderboard](https://competition.phail.ai/?utm_source=positronic-blog&utm_medium=referral&utm_campaign=competition-results-2026-12&utm_content=company#leaderboard) alongside public baselines. By early November, 18 teams had surpassed every baseline on our board.

Then, we ran a test—we put the top 10 teams’ models onto our robot arm for tabletop manipulation tasks. The physical world told a very different story: together, those models succeeded only on 7 of 270 episodes, while public models completed 21 of 50 on the same tasks.

Because high simulation scores didn’t reliably predict how a model would handle real hardware, we updated the evaluation in late November: we added tasks in simulated environments modeled on our lab, and in MolmoSpaces we tightened the success criteria—requiring the check to hold for a full second rather than counting it the instant it passed.

Teams kept iterating right up until submissions closed on December 13, with the lead at the top of the simulation board changing along the way.

## The finale: did simulation leaders win on the real robot?

Round by round, the robot narrowed 14 finalists down to six. Of those six, ratec had the best final simulation score, but the robot ruled it out of the top three. The other five—JL_W, LSD, Mario Gemoll, RoboPerst and t—finished between 69.1% and 73.4% success over more than 170 episodes each, too close for the robot to rank. So our tie-break applied. We ran the final simulation tasks again several times for each of the five and combined the results across all runs into one Total: JL_W (0.551), LSD (0.527) and Mario Gemoll (0.505). The robot picked the five; simulation set their order.

Before moving to hardware, we added a check for overfitting: a policy can ace familiar tasks and still fail on new ones. Once submissions closed, we ran the top entries on previously unpublished, held-out tasks to pick the 14 finalists for the real robot.

The finale ran from December 14 to 18 in rounds. Each finalist’s model went onto the robot in its exact submitted form. Every remaining team tackled the full task set each round, and teams were eliminated once they could no longer finish in the top three. Scores were based on task success rate, with a two-minute time limit per episode. Our rules, published in September, break a tie on the robot by the better Total in the final simulation run. In total, 1,462 episodes on the robot counted toward the results.

We’re now digging into the full competition dataset and plan to publish our findings in January.

## Built on Nebius

Every simulation run in the competition—more than 1,700 submissions from 70 teams, and more than 450,000 episodes, or about 7,000 hours of simulated robot time—ran on [Nebius AI Cloud](https://nebius.com/ai-cloud) GPUs. That made it possible for any team, from a solo student to a research lab, to test at zero cost.

## What comes next: prizes, certificates, and open-source write-ups

We’ll email each prize winner with next steps. All prizes—$25,000 in total across the competition, including mid-season and write-up awards—are paid in credits.

Every member of the 14 finalist teams will get a certificate.

Teams are already sharing how they built their policies—you can read [the entries so far](https://competition.phail.ai/?utm_source=positronic-blog&utm_medium=referral&utm_campaign=competition-results-2026-12&utm_content=company#writeups). Submissions for the Best Open-Source Write-Up prize remain open until December 20 at 23:59 UTC for any team with a scored entry, with the winner announced during the week of January 11.

Congratulations to JL_W, LSD, and Mario Gemoll, to all 14 finalists, and to every team that pushed its model forward until the final bell. And thank you to our partners at Nebius for powering every run.

Curious how today’s top robot models perform on real hardware? Check out the PhAIL leaderboard at [phail.ai](https://phail.ai/?utm_source=positronic-blog&utm_medium=referral&utm_campaign=competition-results-2026-12&utm_content=company).

Building or evaluating your own robot policy? Run it on a real robot with us at [positronic.ro/physical-ai-evaluation](https://positronic.ro/physical-ai-evaluation).
