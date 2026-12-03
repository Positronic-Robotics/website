Title: Everything you need to know about physical intelligence evaluation
Date: 2026-12-03
Category: Blog
Slug: everything-about-physical-intelligence-evaluation
Author: Vladimir Yakunin
Image: media/four-months-work-lunch-poster.jpg
Header_image: no
Summary: Four months of physical intelligence evaluation at Positronic: why I joined, what makes an evaluation tool a good one, and why it’s hard.

(disclaimer: this post may contain naive 🐣, audacious 🤠, ignorant 🙈 and pretentious 🧐 statements. If you see one – please let me know, I want to calibrate)
{: .post-disclaimer }

I joined Positronic this August, here I’ll try to see why I did it, and how both me and Positronic have evolved since.

<a class="person-chip" href="https://www.linkedin.com/in/sergeyarkhangelskiy/"><img src="{static}/media/avatar-sergey.jpg" alt="" width="64" height="64">Sergey</a> approached me at the right moment: I’ve been vibe-coding at home for a few months and rapidly turned from the biggest LLM sceptic to Homer

<figure class="post-meme" style="max-width: 400px;">
  <video autoplay loop muted playsinline preload="auto" poster="{static}/media/four-months-work-lunch-poster.jpg" aria-label="Homer Simpson rings a bell and wears a sign that says: The end is near. The caption below says: me at every work lunch.">
    <source src="{static}/media/four-months-work-lunch.mp4" type="video/mp4">
  </video>
</figure>

I saw the superpowers I’m getting as a software engineer and how a big corporation environment is a bad place to spend my time.

So as I arrived I spent the first few weeks porting my home agentic environment to work on top of Positronic Slack (it used to work on top of Telegram to make the most of commute time: the 40 minutes a day I didn’t have my job and children duties). That’s when the main development dilemma hit us for the first time, I’ll put it in almost religious form here:

## INTELLIGENT DESIGN OR CHAOTIC EVOLUTION?

It was clear that my home-grown tool built to support a variety of hobby projects and to automate mundane family tasks, such as read through school emails, keep track of kids events and navigate friendly German bureaucracy, nicknamed Kuzya by my wife (she spent a sizeable chunk of time sending Kuzya voice messages about what it needs to do). All that is not the right solution for a serious development tool supporting even 2 co-founders, let alone a bigger mix of engineers and non-engineering teammates. So we spent some time arguing hard about the **perfect way to run an agentic-first business and software development**.

- It should be constantly self-improving.
- It should have a flexible access policy.
- It should keep a person in the loop precisely when a non-trivial fork appears and keep refining this definition.
- It should run in a tight harness of hooks preventing it from writing slop and keeping it up to the high standard engineering practices.
- It should automate everything, from support to business incorporation to sales funnel.

But I had a thing that I already built

<figure class="post-meme" style="max-width: 560px;">
  <video autoplay loop muted playsinline preload="auto" poster="{static}/media/four-months-accomplished-poster.jpg" aria-label="A man shows a small doll of himself and says: I mean look at what I’ve accomplished.">
    <source src="{static}/media/four-months-accomplished.mp4" type="video/mp4">
  </video>
</figure>

So the choice between intelligent design and chaotic evolution was made, and I suspect it’s the only possible one

<figure class="post-meme" style="max-width: 360px;">
  <img src="{static}/media/four-months-both.jpg" alt="A girl asks: Why don’t we have both? Then a crowd lifts her up and cheers.">
</figure>

We started somewhere, added a few things that seemed to bring the highest value at the moment and asked an agent to revisit in a week.

It blew up immediately: the hooks dispatching 12 subagents for each commit to check if the diff upholds the [12 engineering rules](https://github.com/Positronic-Robotics/positronic/blob/main/CODE_RULES.md) finished the Claude Code weekly quota in a few hours. The learning? I came up with my job title: Claude Tokens Obliterator.

## What about robotics and evaluation?

<figure class="post-meme" style="max-width: 560px;">
  <img src="{static}/media/four-months-franka-drivers.jpg" alt="A dog in safety glasses at a lab bench. The text says: I have no idea what I’m doing. The caption below says: me fixing Franka drivers.">
</figure>

Our goal though is not to set up agents, but to **accelerate the robotics progress**. I realize a couple of engineers with little robotics background are not going to solve robotics once and for all, but we have a fair shot at one small aspect of it. So I consider my job to **tell better physical AI models from worse ones and generate some revenue as we go**. Now with 4 months in robotics behind me I know everything about it and I’ll share my wisdom with you right here:

**IT’S HARD**
{: .post-shout }

Thanks for coming to my TED-talk

<figure class="post-meme" style="max-width: 480px;">
  <video autoplay loop muted playsinline preload="auto" poster="{static}/media/four-months-mic-drop-poster.jpg" aria-label="Barack Obama at a podium drops the microphone.">
    <source src="{static}/media/four-months-mic-drop.mp4" type="video/mp4">
  </video>
</figure>

### Money first: is anyone willing to pay for it? Is it enough to support a business?

We know that people are willing to pay for it, for different reasons.

**Foundation model builders**:

[Runway](https://runway.com) is a great example of a company entering the pack of leading foundation model providers.

They need to **iterate quickly and get a signal on what works and how well**. Many companies build a full evaluation loop in-house, but we (and Runway) believe both options are viable: as a specialized vendor **we can bring a working solution immediately**, so researchers can focus on what they do best: research, not on scaling operations, fixing camera mounts and resetting scenes.

We also provide [open source robot control middleware](https://github.com/Positronic-Robotics/positronic) that saves a lot of time on **bootstrapping boring engineering**, such as passing signals and commands around, handling the collected data, teleoperation, validation in simulation, drivers for popular embodiments etc.

Even for companies handling evaluation in house for their core tasks external evaluation is still helpful. [Mimic](https://www.mimicrobotics.com/) validates **how their model generalizes to embodiments and tasks they don’t normally focus on**. The best models are increasingly generalist and it’s not practical for their developers to have every possible embodiment and tasks set up in-house, but they are very much interested in how well they perform in a variety of environments.

**Neighbors in the robotics field that need to validate or showcase their approaches**:
{: #neighbors-in-robotics-field }

- Data collection and generation companies need to prove their data is helpful in increasing model’s performance
- deployment/integration companies need to assess which model fits their use case best or how well this or that finetune performs
- Real-to-sim tools need to validate how well they can reproduce a variety of scenes
- Inference solutions need to showcase how faster inference affects physical AI performance.

These are some examples that we’ve seen so far, but our core belief, which grows less and less controversial, is that robotics AI is now on the brink of a dramatic leap that would vastly increase the scope and variety of practical robotics applications and with them the number of players in the field and demand for evaluation.

## What makes an evaluation tool a good one?

I don’t know. Some ideas are:

- [Decisive](#decisive)
- [Easy-to-use](#easy-to-use)
- [Fast](#fast)
- [Cheap](#cheap)
- [Versatile](#versatile)

Let me focus on each of those

### Decisive

No one wants the outcome of evaluation to be “we don’t know”. Real world is messy and has every confound you can think of: network, lighting, hardware, operators, labels, inference, objects you manipulate – nothing is consistent and the level of noise is high. We have to balance between two mutually-exclusive properties: reproducibility and generalization. Finding that a model mastered moving a wooden spoon placed squarely in a transparent IKEA container to another black IKEA container is very important, but discovering that moving a wrist camera by 2mm or rolling out at night time with less light coming through the window or adding to the scene a ping pong ball turns your model into a soup of helpless bits shouldn’t ambush you at a demo stand during earnings call. So for the second time the answer to the INTELLIGENT DESIGN VS CHAOTIC EVOLUTION question is BOTH.

We try our best to control for [known confounds](https://www.linkedin.com/feed/update/urn:li:activity:7531007714915917825/) when it’s important and embrace natural and human randomness elsewhere: we underspecify scene setup instructions in most tasks; randomize scene clutter, source and target positions, camera positioning to name a few.

But when we compare multiple models, we make sure they are getting the same treatment: operator doesn’t know which one is serving now, one episode is served for all models in random order consecutively.

As a result we are reasonably confident the final result reflects the model’s performance in a variety of conditions and compares models fairly.

It comes at a cost of high noise, so we need to be mindful about tightening the confidence intervals. Some obvious tricks are:

- More detailed outcomes (shout out to Runway who proposed and co-designed this approach): in addition to success rate we label intermediate states, such as reach, touch, control, reaching target with their timing. It allows telling policies apart even if binary successes are not helpful: by how much they advance and how fast
- More targeted rollouts: in multiple models ranking you often only care about the top few, so as soon as we know clear outsiders we focus more on the important ones
- We discriminate! Not only models, but also tasks. Some of them are better than others in telling models apart and we can track this and overweight more discriminative ones
- Last, but not least, more rollouts. Works every time, and that’s where engineering and consistency beats brilliance and field knowledge.

More rollouts is the key, and the second thing after setting up Kuzya (we had to rename him to Puzya for Positronic) was to automate and streamline rollouts. We started with manual rollouts for every customer request and after a few iterations we had a semi-automated system with both agents and humans in the loop, that picked up a free-form client’s rollout request from a chat message and pushed it to the operator and back to the client automatically in most cases on an engineer’s nod.

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/four-months-robot-minutes.png"><img src="{static}/media/four-months-robot-minutes.png" alt="Real-robot rollout minutes per week, July to September, with no scale. The weekly bars stay low through July, jump about sixfold in the last week of July, climb again in late August and stay high through September. The title says: Find where I joined the company." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

### Easy-to-use

I’ll get back to the agentic development topic for a second: I’m sure that the fraction of human involvement in all intellectual work will rapidly decrease in the very near future, but the level of decisions humans will keep making will get much higher. Agents will take care of everything, where you just have to follow the runbook and humans will get involved only when the direction needs to be adjusted or non-trivial choices need to be made.

As we’ve seen in software development, agents paired with CLI tools such as compilers and automated tests allowing them to quickly validate and course-correct are able to build pretty complex software almost independently.

In physical AI this closed-loop agentic development needs an equivalent of automated testing, which is precisely the evaluation.

With that in mind, my big goal is to build agent-first API to radically simplify and speed up physical AI development. We build all our tools for agents, so you won’t have to solve CAPTCHAs and keep Playwright-controlled Chrome tabs around to let your agent do the job.

Our clients say it takes a few prompts to get their architecture working on our stack and I would love to hear what slows you or your agent down.

Here is how our client’s rollouts changed after we provided them with [self-checkout API]({filename}/pages/docs.md) instead of pinging us in Slack for new rollouts:

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/four-months-client-minutes.png"><img src="{static}/media/four-months-client-minutes.png" alt="Real-robot rollout minutes per week for one client, July to the end of November, with no scale. The bars stay low through July, jump in the last week of July and hold that level through mid-September, then drop, with two empty weeks around the start of October. A vertical line marks the client's first self-checkout request in late October; the two biggest weeks come right after it. The bars fall back to the October level in mid-November, and the last week of November is the third biggest week." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

Now you can [pay via credit card and run a bunch of rollouts](https://console.positronic.ro/start) on both simulation and real robots without ever talking to us. It’s pretty new and we never announced it properly, but we already see customers using it for [reasons](#neighbors-in-robotics-field) we totally didn’t have in mind when we rolled this out.

<figure class="post-meme" style="max-width: 480px;">
  <img src="{static}/media/four-months-sales-call.jpg" alt="Dwight Schrute from The Office, with the text: This could’ve been an email. The caption below says: me after every sales call.">
</figure>

I personally hate b2b sales process, when you need to fill out some obscure form for a sales manager to reach out to you (or not) and then spend hours on a generic presentation and negotiations, that could be an email (or an .md file). But I totally love talking to our customers, so you can use our platform both ways: buy credits and send rollouts without ever learning who we are and [talk to us]({filename}/pages/labs.md#talk) and get a white glove treatment for your precise needs.

### Fast

This is one of the reasons I believe dedicated evaluation has a fundamental advantage over in-house.

A short derail: we are running a physical AI [competition](https://competition.phail.ai) together with [Nebius]({filename}/blog/nebius-positronic-physical-ai-competition.md). There we rank models on a mix of [Robolab](https://research.nvidia.com/labs/srl/projects/robolab) and [MolmoSpaces](https://github.com/allenai/molmospaces) simulated tasks and will rank the top 10 finalists on a real robot. One of the problems we faced when rolling out Robolab is the speed: it’s multiple times slower than real time. Simply running 120 [DROID](https://droid-dataset.github.io/) episodes there takes circa 24 hours. Thanks to [Nebius](https://nebius.com) support we were able to throw some GPU at the cost, but waiting for 24 hours for participants is a terrible option. So we approached it the same way as we approach real robot rollouts: we throw all the episodes we need to run into a queue as independent tasks and have a number of “work stations” pulling tasks from that queue and processing them.

<details markdown="1">
<summary>How (not) to run an evaluation platform</summary>

Another instance of intelligent design vs chaotic evolution hit us hard here. We had a very vague idea of what the final system should look like (and I’m sure it will keep changing going forward). We had manually executed real robot rollouts and we knew we wanted to support simulations for the competition and the leaderboard too. So we started two completely independent paths:

- automate the existing hand-rolled rollouts by simply removing the “meat proxy”. No external APIs, no databases, a process on a dev VM monitoring requests and calling commands on the rig as a human had called them the week before. It kept evolving over time and grew a persistence layer and a shared-file API between processes on the rig and on the “coordinator” machine.
- build a system that accepts an external API request from a competition participant, starts cloud GPU(s) as needed, runs a pre-defined simulation eval once, saves and returns the outcome to the participant.

Both paths used an eval as a unit of work because that’s how we were thinking of it and that’s what was directly supported by the underlying systems.

We realized that real robot rollouts will eventually need an external API too, but the initial implementation was still competition-centric.

Scaling real robots was more urgent, so we rebuilt that process around the task queue and “work station” abstractions: a work station pulls the tasks for its embodiment and returns them when done. But the queue still lived on a dev VM and had no external API, while the competition external API lived on a proper server and had its own queue of simulation evals.

Then the competition started and for the first MolmoSpaces round it worked reasonably well – we could afford to bring up a pair of sim+policy GPUs for each submission and let it finish. 2 hours is not ideal, but acceptable.

<figure class="post-meme" style="max-width: 480px;">
  <img src="{static}/media/four-months-two-hours.jpg" alt="The caption above says: 2 hours per submission. A Chernobyl plant engineer in a white cap looks on calmly. The caption below says: Not great, not terrible.">
</figure>

So we focused on migrating real robot evals to the same platform API and ended up in a state where the same frontend was served by one sim backend for competition requests and by the dev VM for real robot ones.

Suddenly, as it always happens, the Robolab stage of the competition came around. Despite going for a much smaller task set, we had 6+ hours per submission and it was obvious sim needed proper scaling too. So we re-implemented the way we were calling simulations to support single-episode units of work and migrated both real and sim requests to the same queue while serving live requests the old way. The bonus challenge was to learn how to dynamically scale and dispatch policy GPUs supporting all those sim stations eager to churn through the tasks. We had a bunch of GPUs, but mostly pre-emptible ones, so the whole thing had to be resilient to any element disappearing with no notice.

<figure class="post-meme" style="max-width: 480px;">
  <video autoplay loop muted playsinline preload="auto" poster="{static}/media/four-months-bold-strategy-poster.jpg" aria-label="The caption above says: Re-implementing platform during a competition. Two dodgeball commentators at their desk. The text says: That’s a bold strategy, Cotton. Let’s see if it pays off for him.">
    <source src="{static}/media/four-months-bold-strategy.mp4" type="video/mp4">
  </video>
</figure>

Everyone has a testing environment, some also have a separate prod environment. Not us. (Kidding, <a class="person-chip" href="https://www.linkedin.com/in/sashasobol/"><img src="{static}/media/avatar-sasha.jpg" alt="" width="64" height="64">Sasha</a> implemented staging by that time. It helped us prevent a bunch of outages, but sadly not all of them.) That was not a pleasant or relaxed week for me.

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/four-months-competition-latency.png"><img src="{static}/media/four-months-competition-latency.png" alt="Hours from submit to score for each competition submission, November 10 to December 1, on a log scale. The daily median stays near 2 hours while submissions are MolmoSpaces only, jumps to 7 to 9 hours when stage 2 adds RoboLab on November 16, spikes again on November 26, and settles back near 2 hours by December 1." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

To add insult to injury, we changed the set of tasks and the way we score them in both simulations because after the first stage ended we realized stock tasks push participants away from reasonable real robot performance.

I’m still chasing down the remains of retired systems in the codebase, but now I believe we are in a reasonable and somewhat consistent shape.

</details>

Now, we can decrease the latency for a participant’s submission to an almost arbitrarily low number (the bottleneck becomes the starting time of server(s) with their policy) by throwing more Robolab stations at it.

<figure class="post-meme" style="max-width: 560px;">
  <video autoplay loop muted playsinline preload="auto" poster="{static}/media/four-months-latency-poster.jpg" aria-label="The caption above says: me bringing evaluation latency from &gt;6hrs to &lt;1hr. Simon Pegg grins with wide, excited eyes.">
    <source src="{static}/media/four-months-latency.mp4" type="video/mp4">
  </video>
</figure>

<figure style="margin: 2rem auto; max-width: 600px;">
  <a href="{static}/media/four-months-sim-minutes.png"><img src="{static}/media/four-months-sim-minutes.png" alt="Simulated minutes per day from October 10 to December 2, split into MolmoSpaces and RoboLab. MolmoSpaces starts in late October. RoboLab joins in mid-November. Simulation now runs about 12,000 minutes a day." style="width: 100%; height: auto; border-radius: 8px;"></a>
</figure>

The same approach works for the real robot rollouts, and the bigger your scale, the lower the latency you can achieve for each rollout batch. Here’s where in-house evaluation is fundamentally disadvantaged: it makes little sense to scale your operations for the highest peak in a relatively rare and inconsistent rollouts stream, much more likely you’ll settle for average weekly/monthly volume. So the biggest evals, usually when they are the most urgent, will have to wait for the longest time.

Throughput aside, latency is also important: you don’t want to wait for our operator to come for her shift in Cyprus working hours if you are in San Francisco. You want your agent to do as many iterations as possible during your working hours, when you can steer it. So thanks to <a class="person-chip" href="https://www.linkedin.com/in/cooperas/"><img src="{static}/media/avatar-anastasia.jpg" alt="" width="64" height="64">Anastasia</a> and a small crowd of operators and labelers she brought in in less than a week, we now operate 24/7 with very few interruptions.

<details markdown="1">
<summary>Nitty-gritty: what else it took to run 24/7 and still sleep sometimes</summary>

More operators means somebody starts an episode at 4 am. Then the robot refuses to move at 4 am, and until recently the fix needed an engineer, usually me, usually asleep. So for each failure we hit, the system now fixes it by itself, gives the operator a way to fix it, or tells the operator exactly what to do:

- **A safety reflex that never lets go.** After a bump, the Franka arm locks itself and refuses every move, even after it reports that all is clear, so one bump used to stop a whole run. The driver now clears that lock before it sends a move. ([positronic#761](https://github.com/Positronic-Robotics/positronic/pull/761))
- **One reset button.** Added a button in operator’s interface to reset the faulty drivers preventing rollouts. That by itself turned out to be not enough, probably because of my amazing UX design skills. Some operators didn’t notice that button or it didn’t appear to them it’s time to try it, so I added a friendly direct chat message nag 5 minutes after something is suspiciously stuck. ([platform#808](https://github.com/Positronic-Robotics/platform/pull/808), [platform#2833](https://github.com/Positronic-Robotics/platform/pull/2833), [platform#1602](https://github.com/Positronic-Robotics/platform/pull/1602), [platform#1603](https://github.com/Positronic-Robotics/platform/pull/1603))

<figure class="post-meme" style="max-width: 400px;">
  <video autoplay loop muted playsinline preload="auto" poster="{static}/media/four-months-off-and-on-poster.jpg" aria-label="Roy from The IT Crowd answers the phone: Have you tried turning it off and on again?">
    <source src="{static}/media/four-months-off-and-on.mp4" type="video/mp4">
  </video>
</figure>

- **When a reset is not enough.** Some arm faults survive a plain reset. The driver then runs the arm's full start-up check again, and for the few states that only a restart of the arm's control box clears, it restarts the box once. It does that only when the operator asks for it, because a restart takes minutes. ([positronic#883](https://github.com/Positronic-Robotics/positronic/pull/883), [positronic#888](https://github.com/Positronic-Robotics/positronic/pull/888), [positronic#1023](https://github.com/Positronic-Robotics/positronic/pull/1023), [positronic#1195](https://github.com/Positronic-Robotics/positronic/pull/1195))
- **Steps that need a human at the robot.** Sometimes the arm wants a person at the robot to bring one joint back into its range by hand. The operator's screen now shows the steps for that. It used to show an error and block the reset until the end of the run. ([platform#1096](https://github.com/Positronic-Robotics/platform/pull/1096))
- **The arm won't go home.** When the gripper is pressed into the table, the arm's collision reflex refuses the move back to its home position, and the operator used to see only that the command went out. Now the screen says why the move failed and tells the operator to lift the arm a little and try again. ([platform#2212](https://github.com/Positronic-Robotics/platform/pull/2212))
- **The control box drops off the network.** The reset reaches the box over that same network, so pressing the button did nothing. After about a minute with no answer from the box, the screen tells the operator to switch the box off and on. ([platform#2229](https://github.com/Positronic-Robotics/platform/pull/2229))
- **Our own software crashes.** The program that runs episodes on the rig restarts by itself, up to three times a run, keeps what the crashed copy recorded, and counts the lost attempt as our error, not as a failure of the model. A crash also used to leave the arm's brakes open until someone restarted its control box; the rig now does that restart itself, which locks the brakes and moves nothing. ([platform#1286](https://github.com/Positronic-Robotics/platform/pull/1286), [platform#1257](https://github.com/Positronic-Robotics/platform/pull/1257), [platform#3758](https://github.com/Positronic-Robotics/platform/pull/3758), [platform#2214](https://github.com/Positronic-Robotics/platform/pull/2214))
- **Grippers.** When the gripper's USB adapter dropped off, every episode failed at once and recorded nothing, until the whole request ran out of retries. Now the rig starts no episode and tells the operator to check the gripper's USB cable. The driver also catches a gripper that jams shut while it reports that all is fine, and the rig re-activates a faulted gripper between episodes by itself. ([platform#1844](https://github.com/Positronic-Robotics/platform/pull/1844), [positronic#1197](https://github.com/Positronic-Robotics/positronic/pull/1197), [platform#2184](https://github.com/Positronic-Robotics/platform/pull/2184))
- **Cameras.** The rig resets a camera that hangs on USB, and a camera that sends near-black frames with no error becomes a fault after 5 seconds instead of a dark recording. The reset now restarts only a camera that sends nothing (restarting all of them once froze a healthy one for over five minutes), and the message tells the operator which camera to re-plug, left or right. ([platform#544](https://github.com/Positronic-Robotics/platform/pull/544), [positronic#1192](https://github.com/Positronic-Robotics/positronic/pull/1192), [platform#4671](https://github.com/Positronic-Robotics/platform/pull/4671), [platform#4672](https://github.com/Positronic-Robotics/platform/pull/4672))
- **Two-arm rig motors.** On the YAM rig, the motor control loop can stop in silence and keep reporting its last reading, so the driver took a dead arm for a resting one. Now that counts as a lost arm: the rig starts no episode, and the next reset restarts the motors and moves the arm to its start pose. ([positronic#1277](https://github.com/Positronic-Robotics/positronic/pull/1277), [positronic#1294](https://github.com/Positronic-Robotics/positronic/pull/1294), [platform#2814](https://github.com/Positronic-Robotics/platform/pull/2814))
- **Wi-Fi.** The YAM rig's Wi-Fi card fails in two ways, and the first time, the rig stayed offline for 25 hours until a person restarted it. A watchdog now resets the card and its driver, with no restart of the computer. ([platform#1316](https://github.com/Positronic-Robotics/platform/pull/1316), [platform#1370](https://github.com/Positronic-Robotics/platform/pull/1370))
- **A model server stops answering.** Our clients serve their models from their own servers. If such a server does not answer a check just before an episode, the episode goes back to the queue and the operator gets the next one. Before, the rig called the dead server for 15 minutes, and then the queue stopped the whole rig. ([platform#3401](https://github.com/Positronic-Robotics/platform/pull/3401))

That covered the failures we could name. To polish the rest, I asked our newest addition in California, <a class="person-chip" href="https://www.linkedin.com/in/sashasobol/"><img src="{static}/media/avatar-sasha.jpg" alt="" width="64" height="64">Sasha</a>, to look after rollouts while the mafia sleeps, and he immediately introduced an on-call agent. It reads the operators' and labelers' group chats, answers there, and pages one of us only when a message sits unanswered. It now resolves the majority of what is left: mostly questions from operators, but some hardware and software hiccups too. ([os@431ee72](https://github.com/Positronic-Robotics/os/commit/431ee72abfd382f12f759d289f9c21fa96c7e00c), [posi-config@ae405f0](https://github.com/Positronic-Robotics/posi-config/commit/ae405f0c1a29012404d78a8c1b40712d4af94508), [posi-config@705d90a](https://github.com/Positronic-Robotics/posi-config/commit/705d90a52a86211b2ac176251ec49b2bc7ca6f29))

</details>

### Cheap

It’s not cheap, that’s all I have to say about that.
{: .post-pullquote }

<figure class="post-meme" style="max-width: 560px;">
  <img src="{static}/media/four-months-gripper-price.jpg" alt="Forrest Gump in army uniform speaks into many microphones at a rally. The caption below says: me learning the price of a robotiq gripper.">
</figure>

There are ways to save on costs though that we found helpful or that would have been helpful, had we done it right in the first place:

- Built-in collision protection: cheapest repair is the one you don’t have to do
- Consulting robot makers about modifications in advance: you’d be surprised to learn that following the most widespread research setup manual voids your robot’s warranty
- Set up operator’s environment so they can operate multiple robots simultaneously
- Minimize downtime: batch same scene rollouts for fewer scene resets, optimize physical lab rollout and operators’ software for faster resets, speed up software updates, pre-warm and work around slow or unavailable policy servers, build resilience layers in drivers
- Automate labeling (shoutout to <a class="person-chip" href="https://www.linkedin.com/in/sashasobol/"><img src="{static}/media/avatar-sasha.jpg" alt="" width="64" height="64">Sasha</a>)
- Pack multiple policies into one GPU
- Be friends with robot makers and cloud providers or with their friends
- Build smooth remote teleop and tap cheaper labor markets (shoutout to <a class="person-chip" href="https://www.linkedin.com/in/dmitrymatov/"><img src="{static}/media/avatar-dima.jpg" alt="" width="64" height="64">Dima</a>)

For simulation specifically parallel scene clones execution scales really well on [Isaac Sim](https://developer.nvidia.com/isaac/sim): you can move 10 clones of a scene almost for the price of one. Again, you can only leverage that at a certain scale.

### Versatile

This is one of the scarier parts. Real applications are very diverse, both task- and embodiment-wise. We are only helpful if we can measure what you care about, not what is convenient to measure or what we have sitting around. As any other challenge, it can kill us or become our advantage if we find a way to manage it.

<figure class="post-meme" style="max-width: 500px;">
  <img src="{static}/media/four-months-everywhere.jpg" alt="The caption above says: Robots. Buzz Lightyear puts an arm around a worried Woody and points into the distance. The caption below says: they are everywhere!">
</figure>

I believe that this requirement creates space for multiple players in the field that complement each other. No two evaluation shops will do identical scenes, embodiments, protocols etc. We already see a variety of amazing and diverse players in the field, which was empty just a year ago, and there will be more. There will be more niches than a few players can fill and truly universal cross-embodiment models will be able to combine evaluations from multiple sources to get a comprehensive picture.

We do aim to provide tools to set up your evaluation or deployment quickly, both open source and secret sauce, and we are happy to chat about collaborations.

## What’s next?

Wow, you got to the end, thank you! After all we’ve been through together you can as well add [me](https://x.com/vladposi) on [socials](https://www.linkedin.com/in/vladimir-yakunin-3685a42b/) or [email](mailto:v@positronic.ro) what made you keep reading.

As for myself, I’ll try to keep up with the amazing team we have now. Some ideas that are flying around in no particular order without any viability filter:

- Build perfect Real2Sim and use it during real rollouts to look into the future and make better decisions
- Build a great YAM benchmark
- Build a platform for deployments with on demand DAgger and teleop operators
- Spin off a side business of selling agentic frameworks (we now have at least 2 more completely different versions of Puzya around)
- Build a true cross-embodiment benchmark with commercially-applicable tasks
- Support MuJoCo 4.1 and simulated copy of our lab tasks
- Support user-defined tasks, scenes and embodiments in simulation, run on demand simulations much faster and cheaper than anyone else
- Re-implement everything in Rust
- Support [ASPIRE](https://github.com/NVlabs/ASPIRE)-like framework and interactive live-code agent-in-the-loop rollouts
- Support more sensors, more robots, more prompt modalities
- Hold another competition for both individual enthusiasts and labs and companies
