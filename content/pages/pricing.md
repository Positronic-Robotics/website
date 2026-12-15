Title: Robot evaluation pricing: pay as you go — Positronic
Slug: pricing
Template: platform
Description: See the rates for robot evaluation per episode and per minute, on real robots and in simulation. Pay as you go: no sales call, no upfront commitment.
Card_title: Pricing
Card_line: Pay as you go: no sales call, no upfront commitment

<section class="page-head"><h1>Pricing</h1><p class="hero-lede">Pay only for the episodes you run.</p></section>

<section class="plans" id="plans" aria-label="Ways to start"><div class="plan plan-main"><h2>Pay as you go</h2><p>Per episode and per minute, at the rates below. Create a free account, add funds, then submit your model.</p><a class="act act-primary" href="{APP_URL}/signin">Create an account</a></div><div class="plan"><h2>Large volumes</h2><p>A discount for large volumes, and custom evaluations on your own tasks.</p><a class="act act-ghost" href="/contact">Talk to us</a></div></section>

<section class="band close" id="rates"><div class="rail"><h2 class="label">Rates</h2></div><div class="col"><div class="pf-length"><label for="pf-length">Episode length</label><input type="range" id="pf-length" min="30" max="600" step="30" value="120"><output for="pf-length" class="pf-length-value">2.0 min</output></div><table class="pf-rates"><colgroup><col><col class="pf-c-figure"><col class="pf-c-op"><col class="pf-c-figure"><col class="pf-c-op"><col class="pf-c-length"><col class="pf-c-op"><col class="pf-c-figure"></colgroup><thead><tr><th>Environment</th><th>Per episode</th><th class="pf-op">+</th><th>Per minute</th><th class="pf-op">×</th><th>Length</th><th class="pf-op">=</th><th>One episode</th></tr></thead><tbody>{PRICE_RATES}</tbody></table><div class="pf-calc" id="calculator" hidden><p class="pf-calc-title">Cost of your evaluation</p><label for="pf-episodes">Episodes</label><input type="number" id="pf-episodes" min="1" max="100000" step="1" value="10" inputmode="numeric"><label for="pf-env">in</label><select id="pf-env"></select><p class="pf-calc-total" aria-live="polite">Total: <b></b> <span>at <span class="pf-length-value">2.0 min</span> per episode</span></p></div><p class="pf-note">In a simulator, a minute is simulated time.</p></div></section>

<section class="band" id="welcome-credits"><div class="rail"><h2 class="label">Welcome credits</h2></div><div class="col"><p>For new teams, to run the first evaluations. A person reviews each request and replies from {CONTACT_EMAIL}. <a href="/contact?topic=welcome-credits">Apply for credits</a>.</p></div></section>
