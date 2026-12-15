(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };

  // mobile nav
  var t = $('[data-menu-toggle]'), n = $('[data-nav]');
  if (t && n) t.addEventListener('click', function () {
    var o = n.classList.toggle('open'); t.setAttribute('aria-expanded', o);
  });

  // join checked favorites into one line-item property
  $$('form[data-flavor-form]').forEach(function (f) {
    f.addEventListener('submit', function () {
      var out = $('[data-flavor-out]', f);
      out.value = $$('[data-flavor]:checked', f).map(function (c) { return c.value; }).join(', ');
      if (!out.value) out.disabled = true; // empty property would otherwise show on the order
    });
  });

  // pickup date: at least 7 days out (checked in the browser; Mandy confirms the final day by email)
  var pd = $('#pdate'), cf = $('#cart-form');
  if (pd && cf) {
    var d = new Date(); d.setDate(d.getDate() + (+pd.dataset.minDays || 7));
    var iso = new Date(d.getTime() - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
    pd.min = iso;
    cf.addEventListener('submit', function (e) {
      var s = e.submitter; if (s && s.name === 'update') return; // allow qty changes without pickup info
      var bad = !pd.value || pd.value < pd.min;
      $('#derr').classList.toggle('on', bad);
      if (bad) { e.preventDefault(); pd.focus(); return; }
      if (!cf.reportValidity()) e.preventDefault();
    });
  }
})();
