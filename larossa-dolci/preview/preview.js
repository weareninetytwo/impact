(function(){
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
})();