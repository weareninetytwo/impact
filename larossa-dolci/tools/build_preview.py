#!/usr/bin/env python3
"""Builds the static design preview (preview/) from the same CSS + copy as the Shopify theme."""
import shutil, os, json
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'preview'); shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'/img')
for f in os.listdir(ROOT+'/web/img'): shutil.copy(ROOT+'/web/img/'+f,OUT+'/img/'+f)
shutil.copy(ROOT+'/theme/assets/larossa.css',OUT+'/larossa.css')
shutil.copy(ROOT+'/brand/logos/la-rossa-dolci-wordmark-red.svg',OUT+'/img/wordmark-red.svg')
shutil.copy(ROOT+'/brand/logos/la-rossa-dolci-wordmark-white.svg',OUT+'/img/wordmark-white.svg')
json.dump({"X-Robots-Tag":"noindex"},open(OUT+'/.keep','w'))
os.remove(OUT+'/.keep')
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
  variants=[("Little La Rossa","1 dozen",18),("The Sunday Dinner Box","2 dozen",34),("The Classic Box","3 dozen",48),("Mangia, Mangia!","4 dozen",64)],flav=True),
 dict(id="trays",title="Party Trays",desc="Beautifully arranged assortments of our signature cookies, made for gathering around the table. Perfect for holidays, birthdays, showers and life’s special celebrations!",
  variants=[("Small","serves 10–15",40),("Medium","serves 20–25",55),("Large","serves 30–40",75),("Grande","serves 45–65",100)],flav=True),
 dict(id="gifts",title="Gift Boxes",desc="Thoughtfully packaged and filled with a little taste of nostalgia. Our signature gift boxes are a sweet way to celebrate, express gratitude or share a piece of Italian tradition with someone you love.",
  variants=[("The Piccolo Box","6 cookies",10),("Little La Rossa Gift Box","1 dozen",20),("The Grande Gift Box","2 dozen",36)],flav=True),
]
EVENTS_DESC="Bring a touch of Italian-American tradition to your celebration with our handcrafted cookies. From beautifully arranged tables, to thoughtful guest favors, we help make your special occasion sweeter!"

def head(title,active):
    nav=lambda h,t,k:f'<a href="{h}"{" style=\"color:#C4091A\"" if active==k else ""}>{t}</a>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{title} — La Rossa Dolci</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="larossa.css"></head><body>
<div class="demo-bar"><b>Design preview</b> · Shopify build in progress · prices and photos pending Mandy’s confirmation</div>
<div class="announce">Pickup only · Greece or Pittsford · Please order 7–10 days ahead</div>
<header class="site-header"><div class="wrap">
<button class="menu-toggle" aria-expanded="false" onclick="var n=document.querySelector('.nav');n.classList.toggle('open')">Menu</button>
<nav class="nav" style="grid-column:1;grid-row:1">{nav('shop.html','Shop','shop')}{nav('home.html#story','Our Story','story')}{nav('home.html#events','Weddings &amp; Events','ev')}{nav('home.html#contact','Contact','c')}</nav>
<a class="logo" href="home.html" aria-label="La Rossa Dolci home"><img src="img/wordmark-red.svg" alt="La Rossa Dolci"></a>
<div class="hdr-right"><a href="cart.html"><span class="lbl">Your order</span><span class="cart-count" id="cc">0</span></a></div>
</div></header>'''
def foot():
    return '''<footer class="site-footer" id="contact"><div class="wrap"><div class="cols">
<div><img class="fl" src="img/wordmark-red.svg" alt="La Rossa Dolci"><p class="script" style="font-size:30px;margin:0 0 6px">From our family table to yours</p><p>Traditional homemade Italian-American cookies.</p></div>
<div><h4>Pickup</h4><p>Pickup only, in <b>Greece</b> or <b>Pittsford</b>, New York. We confirm your day, time and location by email.</p><p>Please order 7–10 days ahead.</p></div>
<div><h4>Special orders</h4><ul><li>Call or text <a href="tel:5857327135">585.732.7135</a></li><li><a href="https://instagram.com/larossadolci">@LaRossaDolci</a></li><li><a href="mailto:acarpitella@outlook.com">acarpitella@outlook.com</a></li></ul></div>
</div><div class="fine">© 2026 La Rossa Dolci · Mother-daughter owned · Made with love in Western New York</div></div></footer>
<script src="preview.js"></script></body></html>'''
def card(p):
    lo=min(v[2] for v in p['variants'])
    return f'''<a class="card" href="shop.html#{p['id']}"><div class="ph"><img class="soon" src="img/wordmark-red.svg" alt=""><span class="tag">Photo coming soon</span></div><div class="body"><h3>{p['title']}</h3><p>{p['desc']}</p><span class="price">From ${lo}</span></div></a>'''

# ---------- index
menu=''.join(f'<div class="menu-item"><h3>{n}{"<span class=fav>Fan favorite</span>" if f else ""}</h3><p>{d}</p></div>' for n,d,f in FLAVORS)
index=head('Traditional homemade Italian-American cookies','')+f'''
<section class="hero"><div class="wrap"><div>
<p class="eyebrow">La Rossa Dolci · Western New York</p>
<h1 class="tagline">From our family table to yours</h1>
<p class="lede">Traditional homemade Italian-American cookies, baked with love from Nonna’s kitchen.</p>
<div class="cta"><a class="btn" href="shop.html">Order cookies</a><a class="btn ghost" href="#story">Our story</a></div></div>
<div class="hero-art"><img class="badge" src="img/badge.png" alt="La Rossa Dolci — Grandma Brenda, “Red”"></div></div></section>
<div class="scallop-bottom" style="background:radial-gradient(circle at 10px 0,#FDEAE6 9px,transparent 9.5px) 0 0/20px 14px repeat-x"></div>

<section class="band"><div class="wrap"><div class="sec-head"><p class="eyebrow">Shop</p><h2>Boxes, trays &amp; gifts</h2><p>Mix and match everything in one order, then choose your pickup day.</p></div>
<div class="cards">{''.join(card(p) for p in PRODUCTS)}
<a class="card" href="#events"><div class="ph"><img class="soon" src="img/wordmark-red.svg" alt=""><span class="tag">Photo coming soon</span></div><div class="body"><h3>Weddings &amp; Special Events</h3><p>{EVENTS_DESC}</p><span class="price">Inquire</span></div></a></div></div></section>

<section class="band" style="background:var(--blush)"><div class="wrap"><div class="sec-head"><p class="eyebrow">The cookies</p><h2>Our menu</h2><p>Each one a family recipe, baked in small batches.</p></div>
<div class="menu-list">{menu}</div><p class="menu-foot">Call or text for special orders: <a href="tel:5857327135"><b>585.732.7135</b></a></p></div></section>

<section class="band story" id="story"><div class="wrap"><div class="collage">
<figure class="photo" style="margin:0"><img src="img/01-grandma-rolling-dough-kitchen.jpg" alt="Grandma Brenda rolling dough in her kitchen" loading="lazy"><figcaption>Nonna’s kitchen</figcaption></figure>
<figure class="photo" style="margin:0"><img src="img/03-grandma-italian-flag-apron.jpg" alt="Grandma Brenda in her Italian-flag apron" loading="lazy"><figcaption>“Red”</figcaption></figure>
<figure class="photo wide" style="margin:0"><img src="img/02-family-kitchen-table-bw.jpg" alt="The family around the kitchen table" loading="lazy"><figcaption>Around the family table</figcaption></figure></div>
<div><p class="eyebrow">Our story</p><h2>Named for Grandma Brenda</h2>
<p>La Rossa Dolci is a mother-daughter owned Italian-American cookie business named in honor of our beloved Grandma Brenda, affectionately known as “Red” for her signature red hair and remembered for her famous homemade biscotti.</p>
<p>Named in her honor, La Rossa Dolci celebrates the traditional homemade cookies of Nonna’s kitchen and the connection to our heritage through food. Rooted in family recipes and baked with love, our signature cookie boxes, trays and gifts are made to bring a little nostalgia and familiar taste of home to your table.</p>
<blockquote>From our family table to yours</blockquote></div></div></section>

<section class="band" style="background:var(--blush)"><div class="wrap"><div class="sec-head"><p class="eyebrow">How it works</p><h2>Ordering, simply</h2></div>
<div class="steps"><div class="step"><h3>Build your order</h3><p>Mix boxes, trays and gifts in one cart.</p></div>
<div class="step"><h3>Pick your day</h3><p>Choose a pickup day, morning or evening, and Greece or Pittsford.</p></div>
<div class="step"><h3>We confirm</h3><p>You’ll get an email confirming your day, time and location.</p></div>
<div class="step"><h3>Pick up &amp; enjoy</h3><p>Pay by card or Apple Pay online, or cash at pickup.</p></div></div>
<p class="notice"><b>Pickup only.</b> We bake to order and need <b>7–10 days’ notice</b>. Need something sooner or something special? Call or text <a href="tel:5857327135">585.732.7135</a>.</p></div></section>

<section class="band events" id="events"><div class="wrap"><div><p class="eyebrow">Weddings &amp; special events</p><h2>Make your celebration sweeter</h2><p>{EVENTS_DESC}</p></div>
<div><a class="btn" href="tel:5857327135">Call or text 585.732.7135</a><p style="margin-top:14px;font-size:18px">or email <a style="color:#fff" href="mailto:acarpitella@outlook.com">acarpitella@outlook.com</a></p></div></div></section>
'''+foot()
open(OUT+'/home.html','w').write(index)

# ---------- shop
def prodsec(p):
    opts=''.join(f'<label class="opt"><span class="l"><input type="radio" name="v-{p["id"]}" value="{i}" {"checked" if i==0 else ""}><span class="n">{n}</span><span class="d">{d}</span></span><span class="pr">${pr}</span></label>' for i,(n,d,pr) in enumerate(p['variants']))
    fl=''.join(f'<label><input type="checkbox" name="fl-{p["id"]}" value="{n}">{n}</label>' for n,_,_ in FLAVORS)
    return f'''<section class="prod" id="{p['id']}"><div class="wrap"><div class="ph"><img class="soon" src="img/wordmark-red.svg" alt=""><span class="tag">Photo coming soon</span></div>
<div><h2>{p['title']}</h2><p>{p['desc']}</p>
<div class="opts" role="radiogroup" aria-label="Size">{opts}</div>
<fieldset class="flav"><legend>Your favorites (optional)</legend><div class="grid">{fl}</div></fieldset>
<div class="field"><label class="t" for="n-{p['id']}">Notes</label><textarea id="n-{p['id']}" placeholder="e.g. vanilla butter cookies, almond cantucci, allergies"></textarea><p class="help">We’ll balance the assortment around your picks.</p></div>
<div class="qty"><input type="number" min="1" value="1" id="q-{p['id']}" aria-label="Quantity"><button class="btn" data-add="{p['id']}">Add to order</button></div></div></div></section>'''
PJ=json.dumps({p['id']:{'title':p['title'],'variants':[{'name':n,'desc':d,'price':pr} for n,d,pr in p['variants']]} for p in PRODUCTS})
shop=head('Shop','shop')+f'''<section class="page-head"><p class="eyebrow">Shop</p><h1>Boxes, trays &amp; gifts</h1><p>Add as many as you like to one order, then choose your pickup day. Pickup only, with 7–10 days’ notice.</p></section>
{''.join(prodsec(p) for p in PRODUCTS)}
<section class="band center"><div class="wrap"><h2>Weddings &amp; special events</h2><p style="max-width:620px;margin:0 auto 1.2em">{EVENTS_DESC}</p><a class="btn" href="tel:5857327135">Call or text 585.732.7135</a></div></section>
<script>window.PRODUCTS={PJ};</script>'''+foot()
open(OUT+'/shop.html','w').write(shop)

# ---------- cart
cart=head('Your order','')+'''<section class="page-head"><p class="eyebrow">Your order</p><h1>Almost there</h1><p>Review your order, then tell us when and where you’d like to pick it up.</p></section>
<div class="wrap"><div class="cart-grid"><div id="lines"></div>
<form class="panel" id="pform" onsubmit="return false"><h3>Pickup details</h3>
<div class="field"><label class="t" for="pdate">Preferred pickup day</label><input type="date" id="pdate" required><p class="help">We need 7–10 days’ notice. We’ll confirm the exact day by email.</p><p class="err" id="derr">Please choose a day at least 7 days from today.</p></div>
<div class="field"><span class="label t" style="display:block;font-size:13px;letter-spacing:.2em;text-transform:uppercase;font-weight:700;color:var(--red);margin-bottom:6px">Morning or evening</span><div class="radios"><label><input type="radio" name="win" value="Morning" required>Morning</label><label><input type="radio" name="win" value="Evening">Evening</label></div></div>
<div class="field"><span class="label t" style="display:block;font-size:13px;letter-spacing:.2em;text-transform:uppercase;font-weight:700;color:var(--red);margin-bottom:6px">Pickup location</span><div class="radios"><label><input type="radio" name="loc" value="Greece" required>Greece</label><label><input type="radio" name="loc" value="Pittsford">Pittsford</label></div><p class="help">Pickup only. We’ll email the exact address with your confirmation.</p></div>
<div class="field"><label class="t" for="onote">Anything else?</label><textarea id="onote" placeholder="Occasion, allergies, questions"></textarea></div>
<div class="total-row"><span>Subtotal</span><span id="sub">$0</span></div><p class="help">Pay by card or Apple Pay at checkout. Cash at pickup is available, just ask.</p>
<button class="btn" id="go" style="width:100%;margin:10px 0 16px">Checkout (preview only)</button></form></div></div>'''+foot()
open(OUT+'/cart.html','w').write(cart)

js='''(function(){
var K='lrd_cart',$=function(s,r){return(r||document).querySelector(s)},$$=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
function get(){try{return JSON.parse(localStorage.getItem(K))||[]}catch(e){return[]}}
function set(c){try{localStorage.setItem(K,JSON.stringify(c))}catch(e){}count()}
function count(){var n=get().reduce(function(a,l){return a+l.qty},0),e=$('#cc');if(e)e.textContent=n}
count();
$$('[data-add]').forEach(function(b){b.addEventListener('click',function(){
 var id=b.dataset.add,P=window.PRODUCTS[id],i=+($('input[name=v-'+id+']:checked').value),v=P.variants[i];
 var fl=$$('input[name=fl-'+id+']:checked').map(function(x){return x.value}).join(', ');
 var c=get();c.push({t:P.title,n:v.name,d:v.desc,p:v.price,qty:Math.max(1,+$('#q-'+id).value||1),fl:fl,note:$('#n-'+id).value});set(c);
 b.textContent='Added ✓';setTimeout(function(){b.textContent='Add to order'},1400)})});
var L=$('#lines');
if(L){var render=function(){var c=get(),t=0;L.innerHTML=c.length?'':'<p>Your order is empty. <a href="shop.html">Browse the cookies</a>.</p>';
 c.forEach(function(l,i){t+=l.p*l.qty;var d=document.createElement('div');d.className='cart-line';
  d.innerHTML='<div><div class="nm">'+l.n+'</div><div class="meta">'+l.t+' · '+l.d+(l.fl?'<br>Favorites: '+l.fl:'')+(l.note?'<br>Notes: '+l.note.replace(/</g,'&lt;'):'')+'</div><button class="rm" data-i="'+i+'">Remove</button></div><input type="number" min="1" value="'+l.qty+'" data-q="'+i+'" aria-label="Quantity"><div class="nm">$'+(l.p*l.qty)+'</div>';L.appendChild(d)});
 $('#sub').textContent='$'+t;
 $$('.rm',L).forEach(function(b){b.onclick=function(){var c=get();c.splice(+b.dataset.i,1);set(c);render()}});
 $$('[data-q]',L).forEach(function(q){q.onchange=function(){var c=get();c[+q.dataset.q].qty=Math.max(1,+q.value||1);set(c);render()}})};render();
 var pd=$('#pdate'),min=new Date();min.setDate(min.getDate()+7);var iso=function(d){return new Date(d.getTime()-d.getTimezoneOffset()*6e4).toISOString().slice(0,10)};
 pd.min=iso(min);
 $('#go').addEventListener('click',function(){var ok=pd.value&&pd.value>=pd.min;$('#derr').classList.toggle('on',!ok);if(!ok){pd.focus();return}if(!$('#pform').reportValidity())return;alert('Preview only: in the live Shopify store this button goes to secure checkout.')})}
})();'''
open(OUT+'/preview.js','w').write(js)
print('built',os.listdir(OUT))
