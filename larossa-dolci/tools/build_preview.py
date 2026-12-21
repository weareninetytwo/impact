#!/usr/bin/env python3
"""Builds the static design preview (preview/) from the same CSS + JS + copy as the Shopify theme."""
import shutil, os, json
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'preview'); shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'/img')
for f in os.listdir(ROOT+'/web/img'): shutil.copy(ROOT+'/web/img/'+f,OUT+'/img/'+f)
for f in ('doily.svg','wordmark-red.svg','wordmark-white.svg'): shutil.copy(ROOT+'/theme/assets/'+f,OUT+'/img/'+f)
shutil.copy(ROOT+'/theme/assets/larossa.css',OUT+'/larossa.css')
open(OUT+'/vercel.json','w').write(json.dumps({"headers":[{"source":"/(.*)","headers":[{"key":"X-Robots-Tag","value":"noindex, nofollow"}]}],"cleanUrls":True}))

FLAVORS=[("Brenda’s Biscotti","Soft texture family recipe. Includes almonds.",True),
("Butter (Vanilla / Chocolate)","Light, delicate Italian-style cookies available in vanilla or chocolate.",False),
("Cantucci","Traditional twice-baked biscuits made with almonds or chocolate, or without gluten.",False),
("Vanilla Twists","Plain vanilla cookie dusted with powdered sugar. Pairs best with coffee.",False),
("Sesame","Light and crisp exterior with a rich nutty flavor. A simple, old-world classic.",False),
("Lemon","Soft cookie infused with bright lemon flavor and finished with glaze.",False),
("Pizzelles","Classic Italian wafer made from a generations-old recipe.",False),
("Chocolate Meatballs","Soft, rich chocolate cookies finished with a delicate sweet glaze. Our family’s take on this Italian-American classic.",False)]
PRODUCTS=[
 dict(id="boxes",title="Signature Cookie Boxes",desc="A collection of our favorite Italian cookies, handcrafted using cherished family recipes. Perfect for Sunday dinners, sharing with loved ones or enjoying along side a cup of coffee.",
  variants=[("Little La Rossa (1 dozen)",18),("The Sunday Dinner Box (2 dozen)",34),("The Classic Box (3 dozen)",48),("Mangia, Mangia! (4 dozen)",64)]),
 dict(id="trays",title="Party Trays",desc="Beautifully arranged assortments of our signature cookies, made for gathering around the table. Perfect for holidays, birthdays, showers and life’s special celebrations!",
  variants=[("Small (serves 10–15)",40),("Medium (serves 20–25)",55),("Large (serves 30–40)",75),("Grande (serves 45–65)",100)]),
 dict(id="gifts",title="Gift Boxes",desc="Thoughtfully packaged and filled with a little taste of nostalgia. Our signature gift boxes are a sweet way to celebrate, express gratitude or share a piece of Italian tradition with someone you love.",
  variants=[("The Piccolo Box (6 cookies)",10),("Little La Rossa Gift Box (1 dozen)",20),("The Grande Gift Box (2 dozen)",36)]),
]
EVENTS_DESC="Bring a touch of Italian-American tradition to your celebration with our handcrafted cookies. From beautifully arranged tables, to thoughtful guest favors, we help make your special occasion sweeter!"
LID='<img class="doily-lid" src="img/doily.svg" alt=""><img class="lid-mark" src="img/wordmark-red.svg" alt=""><span class="tag">Photo coming soon</span>'
SEAL='''<div class="seal" aria-hidden="true"><svg viewBox="0 0 200 200"><circle class="disc" cx="100" cy="100" r="98"/><circle cx="100" cy="100" r="92" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="1"/>
<defs><path id="sp" d="M100,100 m-72,0 a72,72 0 1,1 144,0 a72,72 0 1,1 -144,0"/></defs>
<g class="ring"><text class="r" textLength="440" lengthAdjust="spacing"><textPath href="#sp">Baked to order ✦ Pickup only ✦ 7–10 days notice ✦</textPath></text></g>
<text class="c" x="100" y="112" text-anchor="middle">Mangia!</text></svg></div>'''
ORN='<i class="orn"></i>'
TICK=''.join(f'<span>{n.split(" (")[0]}</span>{ORN}' for n,_,_ in FLAVORS)
TICKER=f'<div class="ticker" aria-hidden="true"><div class="track">{TICK}{TICK}</div></div>'

def head(title,hero_bg=False):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{title} — La Rossa Dolci</title>
<script>document.documentElement.className+=' js'</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="larossa.css"></head><body>
<div class="demo-bar"><b>Design preview</b> · Shopify build in progress · prices and photos pending Mandy’s confirmation</div>
<div class="announce">Pickup only · Greece or Pittsford · Please order 7–10 days ahead</div>
<header>
<div class="masthead" data-masthead><div class="wrap">
 <div class="side">Pickup only<span class="script">Greece · Pittsford</span></div>
 <a class="logo" href="home.html" aria-label="La Rossa Dolci home"><img src="img/wordmark-red.svg" alt="La Rossa Dolci" width="291" height="104"></a>
 <div class="side r"><a href="tel:5857327135">Call or text<span class="script">585.732.7135</span></a></div>
</div></div>
<div class="navbar" data-navbar><div class="wrap">
 <button class="menu-toggle" aria-expanded="false" data-menu-toggle>Menu</button>
 <a class="logo-mini" href="home.html" aria-label="Home" style="justify-self:start"><img class="mini-logo" src="img/wordmark-red.svg" alt="La Rossa Dolci" width="95" height="34"></a>
 <nav class="nav" aria-label="Main" data-nav><button class="nav-close" data-nav-close>Close</button>
  <a href="shop.html">Shop</a>{ORN}<a href="home.html#menu">Il Menù</a>{ORN}<a href="home.html#story">Our Story</a>{ORN}<a href="home.html#how">How to order</a>{ORN}<a href="home.html#events">Weddings &amp; Events</a></nav>
 <a class="order-pill" href="cart.html"><span class="lbl">Your order</span><span class="cart-count" id="cc">0</span></a>
</div></div></header>'''
def foot():
    return f'''<footer class="site-footer" id="contact"><div class="sign"><div class="wrap"><p class="big">Grazie &amp; buon appetito</p><p class="rule" style="margin-top:14px"><i></i></p><p style="margin:14px 0 0;font-size:22px">From our family table to yours.</p></div></div>
<div class="wrap"><div class="cols">
<div><img class="fl" src="img/wordmark-red.svg" alt="La Rossa Dolci" width="257" height="92"><p>Traditional homemade Italian-American cookies. Mother-daughter owned.</p></div>
<div><h4>Pickup</h4><p>Pickup only, in <b>Greece</b> or <b>Pittsford</b>, New York. We confirm your day, time and location by email.</p><p>Please order 7–10 days ahead.</p></div>
<div><h4>Special orders</h4><ul><li>Call or text <a href="tel:5857327135">585.732.7135</a></li><li><a href="https://instagram.com/larossadolci">@LaRossaDolci</a></li><li><a href="mailto:acarpitella@outlook.com">acarpitella@outlook.com</a></li></ul></div>
</div><div class="fine">© 2026 La Rossa Dolci · Made with love in Western New York</div></div></footer>
<script src="preview.js"></script></body></html>'''
def card(p):
    lo=min(v[1] for v in p['variants'])
    return f'''<a class="card reveal" href="shop.html#{p['id']}"><div class="boxlid">{LID}</div><div class="body"><h3>{p['title']}</h3><p>{p['desc']}</p><span class="price">From ${lo}</span></div></a>'''

# ---------- home
menu=''.join(f'<div class="menu-item">{"<span class=stamp>Fan favorite</span><br>" if f else ""}<h3>{n}</h3><p>{d}</p></div>' for n,d,f in FLAVORS)
home=head('Traditional homemade Italian-American cookies')+f'''
<section class="hero"><div class="wrap"><div class="reveal">
<span class="oval">Fatti in casa · Homemade</span>
<h1 class="tagline">From our family table to yours</h1>
<p class="lede">Traditional homemade Italian-American cookies, baked with love from Nonna’s kitchen.</p>
<div class="cta"><a class="btn" href="shop.html">Order cookies</a><a class="btn ghost" href="#story">Meet Nonna</a></div></div>
<div class="plate"><img class="doily" src="img/doily.svg" alt=""><img class="badge" src="img/badge.png" alt="La Rossa Dolci — Grandma Brenda, “Red”" width="594" height="580">{SEAL}</div></div></section>
<div class="scallop-bottom" style="margin-top:-1px"></div>
{TICKER}

<section class="band" id="shop"><div class="wrap"><div class="sec-head reveal"><span class="script">I nostri dolci</span><p class="eyebrow">Shop</p><p>Mix and match everything in one order, then choose your pickup day.</p></div>
<div class="cards">{''.join(card(p) for p in PRODUCTS)}
<a class="card reveal" href="#events"><div class="boxlid">{LID}</div><div class="body"><h3>Weddings &amp; Special Events</h3><p>{EVENTS_DESC}</p><span class="price">Inquire</span></div></a></div></div></section>

<section class="menu-sec" id="menu"><div class="wrap"><div class="label reveal"><i class="corner tl"></i><i class="corner tr"></i><i class="corner bl"></i><i class="corner br"></i>
<div class="script big">Il Nostro Menù</div><div class="sub">Our cookies · baked in small batches</div>
<div class="menu-list">{menu}</div><p class="foot">Call or text for special orders: <a href="tel:5857327135"><b>585.732.7135</b></a></p></div></div></section>

<section class="band album" id="story"><div class="wrap"><div class="scrap reveal">
<figure class="snap s1"><img src="img/01-grandma-rolling-dough-kitchen.jpg" alt="Grandma Brenda rolling dough in her kitchen" loading="lazy" width="700" height="700"><figcaption>Nonna’s kitchen</figcaption></figure>
<figure class="snap s2"><img src="img/03-grandma-italian-flag-apron.jpg" alt="Grandma Brenda in her Italian-flag apron" loading="lazy" width="700" height="875"><figcaption>“Red”</figcaption></figure>
<figure class="snap s3"><img src="img/02-family-kitchen-table-bw.jpg" alt="The family around the kitchen table" loading="lazy" width="800" height="600"><figcaption>Around the family table</figcaption></figure>
<figure class="snap s4"><img src="img/06-portrait-seated-woman.jpg" alt="A seated family portrait" loading="lazy" width="600" height="800"><figcaption>Ricordi</figcaption></figure>
<figure class="snap s5"><img src="img/04-mom-and-two-girls.jpg" alt="Mom with two girls in the family kitchen" loading="lazy" width="750" height="500"><figcaption>La famiglia</figcaption></figure></div>
<div class="copy reveal"><span class="oval">La nostra storia</span><h2>Named for Grandma Brenda</h2>
<p>La Rossa Dolci is a mother-daughter owned Italian-American cookie business named in honor of our beloved Grandma Brenda, affectionately known as “Red” for her signature red hair and remembered for her famous homemade biscotti.</p>
<p>Named in her honor, La Rossa Dolci celebrates the traditional homemade cookies of Nonna’s kitchen and the connection to our heritage through food. Rooted in family recipes and baked with love, our signature cookie boxes, trays and gifts are made to bring a little nostalgia and familiar taste of home to your table.</p>
<blockquote>From our family table to yours</blockquote></div></div></section>

<section class="how" id="how"><div class="wrap"><div class="ticket reveal"><div class="sec-head" style="margin-bottom:0"><span class="script">Come ordinare</span><p class="eyebrow">How to order</p></div>
<div class="steps"><div class="step"><h3>Build your order</h3><p>Mix boxes, trays and gifts in one cart.</p></div>
<div class="step"><h3>Pick your day</h3><p>Choose a pickup day, morning or evening, and Greece or Pittsford.</p></div>
<div class="step"><h3>We confirm</h3><p>You’ll get an email confirming your day, time and location.</p></div>
<div class="step"><h3>Pick up &amp; enjoy</h3><p>Pay by card or Apple Pay online, or cash at pickup.</p></div></div>
<p class="notice"><b>Pickup only.</b> We bake to order and need <b>7–10 days’ notice</b>. Need something sooner or something special? Call or text <a href="tel:5857327135">585.732.7135</a>.</p></div></div></section>

<div class="scallop-top-red" style="background-color:var(--blush);height:16px"></div>
<section class="events" id="events"><img class="lace" src="img/doily.svg" alt=""><div class="wrap"><div class="reveal"><p class="eyebrow">Weddings &amp; special events</p><p class="big">Make your celebration sweeter</p><p>{EVENTS_DESC}</p></div>
<div class="callbox reveal"><small>Let’s plan it together</small><a class="btn white" href="tel:5857327135">Call or text 585.732.7135</a><p style="margin:16px 0 0;font-size:19px">or email <a style="color:#fff" href="mailto:acarpitella@outlook.com">acarpitella@outlook.com</a></p></div></div></section>
'''+foot()
open(OUT+'/home.html','w').write(home)

# ---------- shop
def prodsec(p):
    opts=''.join(f'<label class="opt"><span class="l"><input type="radio" name="v-{p["id"]}" value="{i}" {"checked" if i==0 else ""}><span class="n">{n}</span></span><span class="pr">${pr}</span></label>' for i,(n,pr) in enumerate(p['variants']))
    fl=''.join(f'<label><input type="checkbox" name="fl-{p["id"]}" value="{n}">{n.split(" (")[0]}</label>' for n,_,_ in FLAVORS)
    return f'''<section class="prod" id="{p['id']}"><div class="wrap"><div class="boxlid reveal">{LID}</div>
<div class="reveal"><h2>{p['title']}</h2><p>{p['desc']}</p>
<div class="opts" role="radiogroup" aria-label="Size">{opts}</div>
<fieldset class="flav"><legend>Your favorites (optional)</legend><div class="grid">{fl}</div></fieldset>
<div class="field"><label class="t" for="n-{p['id']}">Notes</label><textarea id="n-{p['id']}" placeholder="e.g. vanilla butter cookies, almond cantucci, allergies"></textarea><p class="help">We’ll balance the assortment around your picks.</p></div>
<div class="qty"><input type="number" min="1" value="1" id="q-{p['id']}" aria-label="Quantity"><button class="btn" data-add="{p['id']}">Add to order</button></div></div></div></section>'''
PJ=json.dumps({p['id']:{'title':p['title'],'variants':[{'name':n,'price':pr} for n,pr in p['variants']]} for p in PRODUCTS})
shop=head('Shop')+f'''<section class="page-head"><p class="eyebrow">Shop</p><h1>Boxes, trays &amp; gifts</h1><p>Add as many as you like to one order, then choose your pickup day. Pickup only, with 7–10 days’ notice.</p></section>
<div class="scallop-bottom"></div>
{''.join(prodsec(p) for p in PRODUCTS)}
<section class="events" style="padding:80px 0"><div class="wrap"><div><p class="big">Weddings &amp; special events</p><p>{EVENTS_DESC}</p></div><div class="callbox"><small>Let’s plan it together</small><a class="btn white" href="tel:5857327135">Call or text 585.732.7135</a></div></div></section>
<script>window.PRODUCTS={PJ};</script>'''+foot()
open(OUT+'/shop.html','w').write(shop)

# ---------- cart
cart=head('Your order')+'''<section class="page-head"><p class="eyebrow">Your order</p><h1>Almost there</h1><p>Review your order, then tell us when and where you’d like to pick it up.</p></section>
<div class="scallop-bottom"></div>
<div class="wrap"><div class="cart-grid"><div id="lines"></div>
<form class="panel" id="pform" onsubmit="return false"><h3>Pickup details</h3>
<div class="field"><label class="t" for="pdate">Preferred pickup day</label><input type="date" id="pdate" required><p class="help">We need 7–10 days’ notice. We’ll confirm the exact day by email.</p><p class="err" id="derr">Please choose a day at least 7 days from today.</p></div>
<div class="field"><span class="t">Morning or evening</span><div class="radios"><label><input type="radio" name="win" value="Morning" required>Morning</label><label><input type="radio" name="win" value="Evening">Evening</label></div></div>
<div class="field"><span class="t">Pickup location</span><div class="radios"><label><input type="radio" name="loc" value="Greece" required>Greece</label><label><input type="radio" name="loc" value="Pittsford">Pittsford</label></div><p class="help">Pickup only. We’ll email the exact address with your confirmation.</p></div>
<div class="field"><label class="t" for="onote">Anything else?</label><textarea id="onote" placeholder="Occasion, allergies, questions"></textarea></div>
<div class="total-row"><span>Subtotal</span><span id="sub">$0</span></div><p class="help">Pay by card or Apple Pay at checkout. Cash at pickup is available, just ask.</p>
<button class="btn" id="go" style="width:100%;margin:10px 0 16px">Checkout (preview only)</button></form></div></div>'''+foot()
open(OUT+'/cart.html','w').write(cart)

common=open(ROOT+'/theme/assets/larossa.js').read()
cartjs='''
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
})();'''
open(OUT+'/preview.js','w').write(common+cartjs)
print('built',sorted(os.listdir(OUT)))
