(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };

  // mobile menu (full-screen overlay)
  var t = $('[data-menu-toggle]'), n = $('[data-nav]');
  function setMenu(o) { if (!n) return; n.classList.toggle('open', o); if (t) t.setAttribute('aria-expanded', o); document.body.style.overflow = o ? 'hidden' : ''; }
  if (t && n) {
    t.addEventListener('click', function () { setMenu(!n.classList.contains('open')); });
    $$('a,[data-nav-close]', n).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  }

  // sticky nav grows a small logo once the masthead scrolls away
  var nb = $('[data-navbar]'), mh = $('[data-masthead]');
  if (nb && mh && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (e) { nb.classList.toggle('stuck', !e[0].isIntersecting); }).observe(mh);
  }

  // gentle reveal on scroll (everything stays visible if this never runs)
  var rv = $$('.reveal');
  if ('IntersectionObserver' in window && rv.length) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    rv.forEach(function (el) { io.observe(el); });
  } else { rv.forEach(function (el) { el.classList.add('in'); }); }

  // join checked favorites into one line-item property
  $$('form[data-flavor-form]').forEach(function (f) {
    f.addEventListener('submit', function () {
      var out = $('[data-flavor-out]', f);
      out.value = $$('[data-flavor]:checked', f).map(function (c) { return c.value; }).join(', ');
      if (!out.value) out.disabled = true;
    });
  });

  // pickup date: at least 7 days out (checked in the browser; Mandy confirms the final day by email)
  var pd = $('#pdate'), cf = $('#cart-form');
  if (pd && cf) {
    var d = new Date(); d.setDate(d.getDate() + (+pd.dataset.minDays || 7));
    var iso = new Date(d.getTime() - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
    pd.min = iso;
    cf.addEventListener('submit', function (e) {
      var s = e.submitter; if (s && s.name === 'update') return;
      var bad = !pd.value || pd.value < pd.min;
      $('#derr').classList.toggle('on', bad);
      if (bad) { e.preventDefault(); pd.focus(); return; }
      if (!cf.reportValidity()) e.preventDefault();
    });
  }

  // cart: changing a quantity updates the order right away
  var cf2 = $('#cart-form');
  if (cf2 && cf2.requestSubmit) {
    $$('.cart-line input[type=number]', cf2).forEach(function (q) {
      q.addEventListener('change', function () { cf2.requestSubmit($('[name=update]', cf2)); });
    });
  }
})();
