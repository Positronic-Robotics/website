// Review comments for the launch preview: a numbered note next to each changed part of the page.
// Wide screen: notes in a right margin column. Narrow screen: each note sits under its part.
// A strip note always sits in the flow under its part, on every screen.
(function () {
  var NOTES = window.LAUNCH_NOTES;
  if (!NOTES) return;
  var SIDE_MIN_WIDTH = 1264;
  var HIDDEN_KEY = 'launch-notes-hidden';
  var root = document.documentElement;

  var path = window.location.pathname.replace(/\/+$/, '').replace(/\.html$/, '');
  var PAGES = { '': 'home', '/index': 'home', '/physical-ai-evaluation': 'evaluation', '/pricing': 'pricing', '/contact': 'contact', '/robot-deployment': 'industry' };
  var page = PAGES[path] || 'other';

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text) node.textContent = text;
    return node;
  }

  function line(label, text, cls) {
    var p = el('p', cls || 'ln-line');
    p.appendChild(el('b', null, label + ' '));
    p.appendChild(document.createTextNode(text));
    return p;
  }

  var bar = el('div', 'ln-bar');
  var barMain = el('div', 'ln-bar-main');
  var barText = el('p', 'ln-bar-text');
  var toggle = el('button', 'ln-toggle');
  toggle.type = 'button';
  barMain.appendChild(barText);
  barMain.appendChild(toggle);
  bar.appendChild(barMain);
  var terms = el('p', 'ln-terms');
  (window.LAUNCH_TERMS || []).forEach(function (term) {
    var span = el('span', 'ln-term');
    span.appendChild(el('b', null, term[0] + ':'));
    span.appendChild(document.createTextNode(' ' + term[1]));
    terms.appendChild(span);
  });
  bar.appendChild(terms);
  document.body.insertBefore(bar, document.body.firstChild);

  // The founder summary: on the home page under the bar, elsewhere a link to it.
  var SUMMARY = window.LAUNCH_SUMMARY;
  var barEnd = bar;
  if (SUMMARY && page === 'home') {
    var summary = el('section', 'ln-summary');
    summary.id = 'ln-summary';
    summary.appendChild(el('h2', 'ln-summary-title', SUMMARY.title));
    summary.appendChild(el('p', 'ln-summary-lede', SUMMARY.lede));
    var list = el('ol', 'ln-summary-list');
    SUMMARY.items.forEach(function (item) {
      var li = el('li');
      li.appendChild(el('h3', null, item.head));
      li.appendChild(line('Why:', item.why));
      li.appendChild(line('What the site does now:', item.expect));
      li.appendChild(line('How we measure it:', item.measure));
      list.appendChild(li);
    });
    summary.appendChild(list);
    bar.parentNode.insertBefore(summary, bar.nextSibling);
    barEnd = summary;
  }

  var items = [];
  NOTES.forEach(function (note, order) {
    if (note.pages.indexOf('*') < 0 && note.pages.indexOf(page) < 0) return;
    var target = document.querySelector(note.target);
    if (!target) { console.warn('launch notes: no element for', note.id, note.target); return; }
    var after = note.after ? document.querySelector(note.after) : target;
    items.push({ note: note, order: order, target: target, after: after || target, pageLevel: target === bar });
  });
  if (!items.length) { bar.remove(); return; }

  // Number the notes from the top of the page down.
  items.sort(function (a, b) {
    if (a.target === b.target) return a.order - b.order;
    return a.target.compareDocumentPosition(b.target) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1;
  });

  barText.appendChild(el('b', null, 'Launch preview with comments. '));
  barText.appendChild(document.createTextNode(items.length + ' numbered comments on this page say what positronic.ro shows today, why it is not good, and what the new version does. Nothing here is live.'));
  if (SUMMARY && page !== 'home') {
    var back = el('a', 'ln-summary-link', 'Summary of the new site');
    back.href = '/#ln-summary';
    barText.appendChild(document.createTextNode(' '));
    barText.appendChild(back);
  }

  var column = el('div', 'ln-col');
  column.setAttribute('aria-label', 'Review comments');
  var badges = el('div', 'ln-badges');
  var strips = new Map();
  var perTarget = new Map();

  items.forEach(function (item, i) {
    var n = String(i + 1);
    var box = el('aside', 'ln-note');
    box.id = 'ln-note-' + n;
    box.appendChild(el('span', 'ln-num', n));
    box.appendChild(line('Before:', item.note.before));
    box.appendChild(line('Why it was not good:', item.note.why));
    box.appendChild(line('Now:', item.note.now));
    item.box = box;
    if (item.note.strip) {
      var strip = strips.get(item.after);
      if (!strip) {
        strip = el('div', 'ln-strip');
        var stripAfter = item.after === bar ? barEnd : item.after;
        stripAfter.parentNode.insertBefore(strip, stripAfter.nextSibling);
        strips.set(item.after, strip);
      }
      strip.appendChild(box);
    }
    if (item.pageLevel) return;
    var badge = el('a', 'ln-badge', n);
    badge.href = '#ln-note-' + n;
    badge.setAttribute('aria-label', 'Comment ' + n);
    var stack = perTarget.get(item.target) || 0;
    perTarget.set(item.target, stack + 1);
    item.badge = badge;
    item.stack = stack;
    item.target.classList.add('ln-target');
    [box, badge].forEach(function (node) {
      node.addEventListener('mouseenter', function () { item.target.classList.add('ln-hot'); box.classList.add('ln-hot'); });
      node.addEventListener('mouseleave', function () { item.target.classList.remove('ln-hot'); box.classList.remove('ln-hot'); });
    });
    badges.appendChild(badge);
  });
  document.body.appendChild(column);
  document.body.appendChild(badges);

  function hidden() { return root.classList.contains('ln-off'); }

  function placeBadges() {
    items.forEach(function (item) {
      if (!item.badge) return;
      var rect = item.target.getBoundingClientRect();
      item.badge.style.top = (rect.top + window.scrollY + item.stack * 24) + 'px';
      item.badge.style.left = Math.max(rect.left + window.scrollX - 26, 2) + 'px';
    });
  }

  function placeSide() {
    var bottom = 0;
    var colTop = column.getBoundingClientRect().top + window.scrollY;
    items.forEach(function (item) {
      if (item.note.strip) return;
      if (item.box.parentNode !== column) column.appendChild(item.box);
      var rect = item.target.getBoundingClientRect();
      var top = Math.max(rect.top + window.scrollY - colTop, bottom);
      item.box.style.top = top + 'px';
      bottom = top + item.box.offsetHeight + 8;
    });
    placeBadges();
  }

  function placeInline() {
    var lastAfter = new Map();
    items.forEach(function (item) {
      if (item.note.strip) return;
      var anchor = lastAfter.get(item.after) || item.after;
      anchor.parentNode.insertBefore(item.box, anchor.nextSibling);
      item.box.style.top = '';
      lastAfter.set(item.after, item.box);
    });
  }

  function layout() {
    var side = window.innerWidth >= SIDE_MIN_WIDTH;
    root.classList.toggle('ln-side', side);
    root.classList.toggle('ln-inline', !side);
    if (hidden()) return;
    if (side) placeSide(); else placeInline();
  }

  function setHidden(off) {
    root.classList.toggle('ln-off', off);
    toggle.textContent = off ? 'Show comments' : 'Hide comments';
    try { if (off) localStorage.setItem(HIDDEN_KEY, '1'); else localStorage.removeItem(HIDDEN_KEY); } catch (e) {}
    layout();
  }

  toggle.addEventListener('click', function () { setHidden(!hidden()); });
  var off = false;
  try { off = localStorage.getItem(HIDDEN_KEY) === '1'; } catch (e) {}
  root.classList.add('ln-on');
  setHidden(off);

  var timer = null;
  function later() { clearTimeout(timer); timer = setTimeout(layout, 120); }
  window.addEventListener('resize', later);
  window.addEventListener('load', layout);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout);
  [400, 1200, 3000].forEach(function (ms) { setTimeout(layout, ms); });
  document.querySelectorAll('img, video').forEach(function (media) {
    media.addEventListener('load', later);
    media.addEventListener('loadedmetadata', later);
  });
})();
