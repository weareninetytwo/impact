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
})();

(function(){
var K='lrd_cart',$=function(s,r){return(r||document).querySelector(s)},$$=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
function get(){try{return JSON.parse(localStorage.getItem(K))||[]}catch(e){return[]}}
function set(c){try{localStorage.setItem(K,JSON.stringify(c))}catch(e){}count()}
function count(){var n=get().reduce(function(a,l){return a+l.qty},0),e=$('#cc');if(e)e.textContent=n}
count();
$$('[data-add]').forEach(function(b){b.addEventListener('click',function(){
 var id=b.dataset.add,P=window.PRODUCTS[id],i=+($('input[name=v-'+id+']:checked').value),v=P.variants[i];
 var fl=$$('input[name=fl-'+id+']:checked').map(function(x){return x.value}).join(', ');
 var c=get();c.push({t:P.title,n:v.name,p:v.price,qty:Math.max(1,+$('#q-'+id).value||1),fl:fl,note:$('#n-'+id).value});set(c);
 b.textContent='Added ✓';setTimeout(function(){b.textContent='Add to order'},1400)})});
var L=$('#lines');
if(L){var esc=function(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')};
 var render=function(){var c=get(),t=0;L.innerHTML=c.length?'':'<p>Your order is empty. <a href="shop.html">Browse the cookies</a>.</p>';
 c.forEach(function(l,i){t+=l.p*l.qty;var d=document.createElement('div');d.className='cart-line';
  d.innerHTML='<div><div class="nm">'+esc(l.n)+'</div><div class="meta">'+esc(l.t)+(l.fl?'<br>Favorites: '+esc(l.fl):'')+(l.note?'<br>Notes: '+esc(l.note):'')+'</div><button class="rm" data-i="'+i+'">Remove</button></div><input type="number" min="1" value="'+l.qty+'" data-q="'+i+'" aria-label="Quantity"><div class="nm">$'+(l.p*l.qty)+'</div>';L.appendChild(d)});
 $('#sub').textContent='$'+t;
 $$('.rm',L).forEach(function(b){b.onclick=function(){var c=get();c.splice(+b.dataset.i,1);set(c);render()}});
 $$('[data-q]',L).forEach(function(q){q.onchange=function(){var c=get();c[+q.dataset.q].qty=Math.max(1,+q.value||1);set(c);render()}})};render();
 var pd=$('#pdate'),min=new Date();min.setDate(min.getDate()+7);var iso=function(d){return new Date(d.getTime()-d.getTimezoneOffset()*6e4).toISOString().slice(0,10)};
 pd.min=iso(min);
 $('#go').addEventListener('click',function(){var ok=pd.value&&pd.value>=pd.min;$('#derr').classList.toggle('on',!ok);if(!ok){pd.focus();return}if(!$('#pform').reportValidity())return;$('#go').textContent='In the live store this opens secure checkout'})}
})();