// The Pricing page slider: per episode + per minute × length = the cost of one episode, for each environment.
// The calculator under the table multiplies one episode of the chosen environment by the number of episodes.
(function () {
  var slider = document.getElementById("pf-length");
  if (!slider) return;

  // Minutes with one decimal, so every length has the same shape: 0.5 min, 2.0 min, 10.0 min.
  function length(seconds) {
    return (seconds / 60).toFixed(1) + " min";
  }

  function money(dollars) {
    return "$" + (dollars >= 1 ? dollars.toFixed(2).replace(/\.00$/, "") : Number(dollars.toPrecision(2)));
  }

  function update() {
    var seconds = Number(slider.value);
    document.querySelectorAll(".pf-length-value").forEach(function (el) { el.textContent = length(seconds); });
    document.querySelectorAll(".pf-rates tr[data-episode]").forEach(function (row) {
      var cost = Number(row.dataset.episode) + Number(row.dataset.minute) * seconds / 60;
      row.querySelector(".pf-total").textContent = money(cost);
    });
  }

  var calc = document.getElementById("calculator");
  var episodes = document.getElementById("pf-episodes");
  var env = document.getElementById("pf-env");
  var rows = Array.prototype.slice.call(document.querySelectorAll(".pf-rates tr[data-episode]"));
  if (calc && rows.length) {
    rows.forEach(function (row, i) {
      var option = document.createElement("option");
      option.value = String(i);
      option.textContent = row.cells[0].textContent;
      env.appendChild(option);
    });
    calc.hidden = false;
  }

  function total(dollars) {
    var cents = dollars < 100;
    return "$" + dollars.toLocaleString("en-US", { minimumFractionDigits: cents ? 2 : 0, maximumFractionDigits: cents ? 2 : 0 });
  }

  function updateCalc() {
    if (!calc || calc.hidden) return;
    var row = rows[Number(env.value)];
    var n = Math.max(0, Math.floor(Number(episodes.value) || 0));
    var one = Number(row.dataset.episode) + Number(row.dataset.minute) * Number(slider.value) / 60;
    calc.querySelector(".pf-calc-total b").textContent = total(one * n);
  }

  slider.addEventListener("input", function () { update(); updateCalc(); });
  if (calc) {
    episodes.addEventListener("input", updateCalc);
    env.addEventListener("change", updateCalc);
  }
  update();
  updateCalc();
})();
