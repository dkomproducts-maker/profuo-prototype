/* Small behaviours for the Profuo prototype. No dependencies, no data is saved. */
(function () {
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const params = new URLSearchParams(location.search);

  function toast(text) {
    const t = $('#toast');
    if (!t) return;
    t.textContent = text;
    t.classList.add('show');
    setTimeout(() => t.classList.remove('show'), 1400);
  }

  function go(where) {
    if (where === 'back') history.length > 1 ? history.back() : (location.href = 'Home.html');
    else if (where) location.href = where;
  }

  // segmented control: shows the blocks marked data-when="<value>"
  function setSeg(seg, val) {
    $$('button', seg).forEach((b) => b.classList.toggle('on', b.dataset.val === val));
    $$('[data-when]').forEach((el) => { el.hidden = el.dataset.when !== val; });
    const save = $('#save');
    if (save && seg.dataset.seg === 'kind') save.textContent = val === 'income' ? save.dataset.labelIncome : save.dataset.labelExpense;
  }

  document.addEventListener('click', (ev) => {
    const t = ev.target.closest('button, a, [data-close]');
    if (!t) return;
    if (t.dataset.open) { const s = document.getElementById(t.dataset.open); if (s) s.hidden = false; return; }
    if (t.hasAttribute('data-close')) { t.closest('.sheet-wrap').hidden = true; return; }
    const seg = t.closest('.seg');
    if (seg && t.dataset.val) { setSeg(seg, t.dataset.val); return; }
    const single = t.closest('.chips[data-single]');
    if (single && t.classList.contains('chip')) { $$('.chip', single).forEach((c) => c.classList.toggle('on', c === t)); return; }
    if (t.classList.contains('toggle')) {
      const on = !t.classList.contains('on');
      t.classList.toggle('on', on); t.setAttribute('aria-pressed', on); return;
    }
    const pick = t.closest('[data-pick]');
    if (pick && t.classList.contains('field')) {
      $$('.field', pick).forEach((f) => f.classList.toggle('picked', f === t));
      const wrap = t.closest('.sheet-wrap');
      if (wrap) { const p = $('.period'); if (p) p.textContent = $('b', t).textContent + ' ▾'; wrap.hidden = true; }
      else $$('.field', pick).forEach((f) => { const s = $('span', f); if (s) s.textContent = f === t ? '✓' : ''; });
      return;
    }
    if (t.dataset.toast) { toast(t.dataset.toast); if (t.dataset.go) setTimeout(() => go(t.dataset.go), 800); }
  });

  // deep links used by the prototype: Entry.html?type=income, Pay.html?kind=advance
  const kind = $('.seg[data-seg="kind"]');
  if (kind && params.get('type') === 'income') setSeg(kind, 'income');
  const pay = $('.seg[data-seg="paykind"]');
  if (pay && params.get('kind') === 'advance') setSeg(pay, 'advance');
})();
