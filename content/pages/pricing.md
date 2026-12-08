Title: Robot evaluation pricing: pay as you go — Positronic
Slug: pricing
Template: platform
Description: See the rates for robot evaluation per episode and per minute, on real robots and in simulation. Pay as you go: no sales call, no upfront commitment.
Card_title: Pricing
Card_line: Pay as you go: no sales call, no upfront commitment

<section class="page-head"><h1>Pricing</h1><p class="hero-lede">Pay as you go, per episode and per minute. No sales call, no upfront commitment. Volume discounts for committed spend.</p><div class="actions"><a class="act act-primary" href="{APP_URL}/signin">Create an account</a><a class="act act-ghost" href="/contact">Talk to us</a></div><p class="pf-steps">Create a free account, add funds or apply for welcome credits, then submit your model.</p></section>

<section class="band close" id="rates"><div class="rail"><span class="label">Rates</span></div><div class="col"><div class="pf-length"><label for="pf-length">Episode length</label><input type="range" id="pf-length" min="30" max="600" step="30" value="120"><output for="pf-length" class="pf-length-value">2.0 min</output></div><table class="pf-rates"><colgroup><col><col class="pf-c-figure"><col class="pf-c-op"><col class="pf-c-figure"><col class="pf-c-op"><col class="pf-c-length"><col class="pf-c-op"><col class="pf-c-figure"></colgroup><thead><tr><th>Environment</th><th>Per episode</th><th class="pf-op">+</th><th>Per minute</th><th class="pf-op">×</th><th>Length</th><th class="pf-op">=</th><th>One episode</th></tr></thead><tbody>{PRICE_RATES}</tbody></table><p class="pf-example">{PRICE_EXAMPLE}</p><p class="pf-budget">{PRICE_BUDGET}</p><p>In a simulator, a minute is simulated time.</p></div></section>

<section class="band" id="welcome-credits"><div class="rail"><span class="label">Welcome credits</span></div><div class="col"><h2>Welcome credits: apply</h2><p>New teams can apply for welcome credits to run their first evaluations. Tell us what your team builds and on which robot or simulator. A person reviews each request and replies from {CONTACT_EMAIL}.</p><div class="actions"><a class="act act-primary" href="/contact?topic=welcome-credits">Apply for welcome credits</a></div></div></section>
