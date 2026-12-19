/* Fakhry Studio demo kit renderer. Reads window.SITE and builds the page. */
(function(){
var S=window.SITE,A=S.assets||'assets/',WA='971588563303';
var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
var D='٠١٢٣٤٥٦٧٨٩';
function ar(n){return String(n).replace(/\d/g,function(d){return D[d]})}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function $(s,r){return (r||document).querySelector(s)}
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
function img(i){return A+'s'+i+'.webp'}
var IC={
 menu:'<path d="M4 8h16M4 16h16"/>',x:'<path d="M6 6l12 12M18 6L6 18"/>',
 bag:'<path d="M5 8h14l-1.2 11.2a2 2 0 0 1-2 1.8H8.2a2 2 0 0 1-2-1.8L5 8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
 cal:'<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M4 10h16M9 3v4M15 3v4"/>',
 plus:'<path d="M12 5v14M5 12h14"/>',check:'<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 wa:'<path d="M20 11.6A8.4 8.4 0 0 1 7.6 19L4 20l1-3.5A8.4 8.4 0 1 1 20 11.6Z"/><path d="M9 9.2c.3 2.3 2.2 4.4 4.6 5l1.3-1.3 1.8.8-.3 1.6c-3.6.4-7.6-3.2-7.9-7l1.5-.5.9 1.7Z"/>',
 arrow:'<path d="M19 12H5M11 6l-6 6 6 6"/>'};
function ico(n){return '<svg class="i" viewBox="0 0 24 24" aria-hidden="true">'+IC[n]+'</svg>'}
var mode=S.mode||'shop',isCart=(mode==='shop'||mode==='menu');
var L={shop:{add:'أضف للسلة',cart:'سلتك',go:'اطلب على واتساب',btn:'السلة',empty:'سلتك فاضية'},
 menu:{add:'أضف للطلب',cart:'طلبك',go:'أرسل الطلب على واتساب',btn:'الطلب',empty:'ما اخترت شي للحين'},
 book:{add:'احجز',cart:'احجز موعدك',go:'أكد الحجز على واتساب',btn:'احجز'},
 rent:{add:'احجز',cart:'احجز',go:'أكد الحجز على واتساب',btn:'احجز'}}[mode];
var cur=S.cur||'درهم';
var H=S.hero||{};
function words(t,cls){return t.split(' ').map(function(w){return '<span class="w"><span>'+esc(w)+'</span></span>'}).join(' ')}
function tagWords(t){return t.split(' ').map(function(w){var a=w.indexOf('*')>-1;w=w.replace(/\*/g,'');return '<span class="wd'+(a?' ac':'')+'">'+esc(w)+'</span>'}).join(' ')}
var items=S.cat.items.map(function(it,i){it.id=i;return it});
var navs=[['#story',S.story.nav||'قصتنا'],['#cat',S.cat.nav||'المنتجات'],['#gal',S.gal.nav||'المعرض'],['#faq','أسئلة'],['#visit','تواصل']];
var waText='هلا '+S.ar+'، شفت موقعكم وحاب أستفسر.';
function wa(t){return 'https://wa.me/'+WA+'?text='+encodeURIComponent(t)}

var heroMedia='<div class="hm"><video src="'+A+'v1.mp4" poster="'+A+'v1.webp" autoplay muted loop playsinline preload="auto"></video></div>';
var heroText='<div class="ht"><span class="eyebrow" style="color:inherit;opacity:.85">'+esc(H.eb||S.kind)+'</span><h1 class="h" style="margin-top:14px">'+words(H.h)+'</h1><p>'+esc(H.p)+'</p><div class="hb"><a class="btn pri" href="#cat">'+esc(H.cta||'تصفح')+'</a><a class="btn gho" href="'+wa(waText)+'" target="_blank" rel="noopener">'+ico('wa')+'واتساب</a></div>'+(H.chips?'<div class="chips">'+H.chips.map(function(c){return '<span>'+esc(c)+'</span>'}).join('')+'</div>':'')+'</div>';
var heroV=H.v||'frame';
var hero='<section class="hero '+heroV+'" id="top" aria-label="'+esc(S.ar)+'"><div class="hs">'+heroMedia+(heroV==='type'?'<div class="ko" aria-hidden="true"><b>'+esc(H.ko||S.ar)+'</b></div><p class="tcap">'+esc(H.cap||'انزل تحت')+'</p>':'')+heroText+'<div class="scue" aria-hidden="true"><i></i>انزل</div></div></section>';

var mq='<div class="mq" aria-hidden="true"><div class="tr">'+[0,1].map(function(){return S.marquee.map(function(m){return '<span>'+esc(m)+'</span>'}).join('')}).join('')+'</div></div>';

var st=S.story;
var story='<section class="story" id="story"><div class="wrap sh rv" style="padding-top:clamp(72px,12vw,140px);margin-bottom:0"><span class="eyebrow">'+esc(st.eb)+'</span><h2 class="h">'+esc(st.h)+'</h2></div><div class="sg"><div class="smw"><div class="sm">'+st.steps.map(function(s,i){return '<img src="'+img(s[2]||i+2)+'" alt="'+esc(s[0])+'"'+(i===0?' class="on"':'')+' loading="lazy" style="object-position:'+(s[3]||'50% 50%')+'">'}).join('')+'<span class="num">'+ar(1)+' / '+ar(st.steps.length)+'</span></div></div><div class="steps">'+st.steps.map(function(s,i){return '<div class="step'+(i===0?' on':'')+'" data-i="'+i+'"><span class="n">'+ar('0'+(i+1))+'</span><h3 class="h">'+esc(s[0])+'</h3><p>'+esc(s[1])+'</p></div>'}).join('')+'</div></div></section>';

var c=S.cat;
var tabs=['الكل'].concat(c.tabs||[]);
function card(it){
 var btn=isCart?'<button class="add" type="button" data-add="'+it.id+'" aria-label="'+L.add+': '+esc(it.n)+'">'+ico('plus')+'</button>':'<button class="add wide" type="button" data-book="'+it.id+'">'+L.add+'</button>';
 return '<article class="card rv" data-c="'+esc(it.c||'')+'"><div class="im"><img loading="lazy" src="'+img(it.i)+'" alt="'+esc(it.n)+'" style="object-position:'+(it.pos||'50% 50%')+';transform:scale('+(it.z||1)+')">'+(it.b?'<span class="bd">'+esc(it.b)+'</span>':'')+'</div><div class="tx"><h3>'+esc(it.n)+'</h3><p class="ds">'+esc(it.d)+'</p><div class="ft"><span class="pr">'+(it.from?'<small style="margin:0 0 0 3px">من</small>':'')+ar(it.p)+'<small>'+cur+(it.u?' '+esc(it.u):'')+'</small></span>'+btn+'</div></div></article>'}
var cat='<section class="sec" id="cat"><div class="wrap"><div class="sh rv"><span class="eyebrow">'+esc(c.eb)+'</span><h2 class="h">'+esc(c.h)+'</h2><p>'+esc(c.p)+'</p></div>'+(c.tabs?'<div class="tabs" role="group" aria-label="الأقسام">'+tabs.map(function(t,i){return '<button class="tab" type="button" data-t="'+(i?esc(t):'')+'" aria-pressed="'+(i===0)+'">'+esc(t)+'</button>'}).join('')+'</div>':'')+'<div class="grid" id="grid">'+items.map(card).join('')+'</div></div></section>';

var tag='<section class="tag"><div class="wrap"><p id="tagp">'+tagWords(S.tag)+'</p></div></section>';

var b=S.band;
var band='<section class="vb" id="band"><div class="vm"><video src="'+A+'v2.mp4" poster="'+A+'v2.webp" muted loop playsinline preload="metadata"></video></div><div class="vt wrap"><h2 class="h">'+esc(b.h)+'</h2><div class="facts">'+b.facts.map(function(f){return '<div><b>'+esc(f[0])+'</b><span>'+esc(f[1])+'</span></div>'}).join('')+'</div></div></section>';

var g=S.gal,gi=g.imgs||[5,6,1,3,4];
var gal='<section class="hg" id="gal"><div class="hgs"><div class="hgh"><h2 class="h">'+esc(g.h)+'</h2><span class="pg">اسحب للأسفل ←</span></div><div class="hgt">'+gi.map(function(n,i){return '<figure><img loading="lazy" src="'+img(n)+'" alt="'+esc(g.caps[i]||S.ar)+'"><figcaption>'+esc(g.caps[i]||'')+'</figcaption></figure>'}).join('')+'</div></div></section>';

var rev='<section class="sec"><div class="wrap"><div class="sh rv"><span class="eyebrow">آراء الزبائن</span><h2 class="h">'+esc(S.revH||'شو قالوا عنا')+'</h2></div><div class="rvw">'+S.rev.map(function(r){return '<figure class="rc rv"><span class="st" aria-label="٥ نجوم">★★★★★</span><q>'+esc(r[0])+'</q><figcaption class="who"><span class="av">'+esc(r[1].charAt(0))+'</span><span>'+esc(r[1])+'<small>'+esc(r[2])+'</small></span></figcaption></figure>'}).join('')+'</div><p class="note">آراء تجريبية لغرض العرض.</p></div></section>';

var faq='<section class="sec" id="faq" style="padding-top:0"><div class="wrap"><div class="sh rv"><span class="eyebrow">أسئلة</span><h2 class="h">كل اللي تبي تعرفه</h2></div><div class="fq">'+S.faq.map(function(f,i){return '<details'+(i===0?' open':'')+'><summary>'+esc(f[0])+'<i>'+ico('plus')+'</i></summary><p>'+esc(f[1])+'</p></details>'}).join('')+'</div></div></section>';

var ct=S.cta;
var cta='<section id="visit"><div class="cta rv"><img loading="lazy" src="'+img(ct.i||1)+'" alt=""><div class="ci"><h2 class="h">'+esc(ct.h)+'</h2><p>'+esc(ct.p)+'</p><div class="hb" style="margin:0"><a class="btn pri" href="'+wa(waText)+'" target="_blank" rel="noopener">'+ico('wa')+esc(ct.btn||'كلمنا على واتساب')+'</a></div><div class="info">'+ct.info.map(function(x){return '<div><b>'+esc(x[0])+'</b>'+esc(x[1])+'</div>'}).join('')+'</div></div></div></section>';

var ftr='<footer class="ftr"><div class="big">'+esc(S.ar)+'</div><div class="row"><span>'+esc(S.ar)+' · '+esc(S.kind)+' · '+esc(S.area||'دبي')+'</span><span>ديمو من تصميم <a href="'+wa('هلا Fakhry Studio، شفت ديمو '+S.ar+' وأبي موقع مثله.')+'" target="_blank" rel="noopener">Fakhry Studio</a> · الأسماء والأسعار للعرض فقط</span></div></footer>';

var hd='<header class="hd" id="hd"><a class="logo" href="#top" aria-label="'+esc(S.ar)+'"><b>'+esc(S.ar)+'</b><small class="lat">'+esc(S.en)+'</small></a><nav class="nav" aria-label="القائمة">'+navs.map(function(n){return '<a href="'+n[0]+'">'+esc(n[1])+'</a>'}).join('')+'</nav><div class="hact"><a class="btn pri hcta" href="#cat">'+esc(H.cta||'تصفح')+'</a><button class="ib" type="button" id="ob" aria-label="'+L.btn+'">'+ico(isCart?'bag':'cal')+'<span class="ct" id="ct">٠</span></button><button class="ib mb" type="button" id="mbtn" aria-label="افتح القائمة" aria-expanded="false">'+ico('menu')+'</button></div></header>';
var mm='<div class="mm" id="mm" role="dialog" aria-label="القائمة" aria-hidden="true"><button class="ib x" type="button" id="mx" aria-label="سكر القائمة">'+ico('x')+'</button>'+navs.map(function(n,i){return '<a href="'+n[0]+'" style="transition-delay:'+(i*60)+'ms">'+esc(n[1])+'</a>'}).join('')+'<p class="mfo">'+esc(S.area||'دبي')+' · '+esc(S.cta.info[1]?S.cta.info[1][1]:'')+'</p></div>';
var mbar='<div class="mbar" id="mbar"><a class="btn pri" href="#cat">'+esc(H.cta||'تصفح')+'</a><a class="btn gho" href="'+wa(waText)+'" target="_blank" rel="noopener" aria-label="واتساب">'+ico('wa')+'</a></div>';
var dw='<div class="ov" id="ov"></div><aside class="dw" id="dw" role="dialog" aria-modal="true" aria-labelledby="dwt" aria-hidden="true"><div class="dh"><h3 id="dwt">'+L.cart+'</h3><button class="ib" type="button" id="dwx" aria-label="سكر">'+ico('x')+'</button></div><div class="db" id="dwb"></div><div class="df" id="dwf"></div></aside><div class="toast" id="toast" role="status" aria-live="polite"></div>';
var ld='<div class="ld" id="ld" aria-hidden="true"><div class="nm"><span>'+esc(S.ar)+'</span></div><div class="bar"><i></i></div><span class="lt lat">'+esc(S.en)+'</span></div>';

var LY=S.layout||'cinema';
function priceH(it){return '<span class="pr">'+(it.from?'<small style="margin:0 0 0 3px">من</small>':'')+ar(it.p)+'<small>'+cur+(it.u?' '+esc(it.u):'')+'</small></span>'}
function actH(it,cls){return isCart?'<button class="btn pri '+(cls||'')+'" type="button" data-add="'+it.id+'">'+ico('plus')+L.add+'</button>':'<button class="btn pri '+(cls||'')+'" type="button" data-book="'+it.id+'">'+L.add+'</button>'}
function tabsH(cls){return c.tabs?'<div class="tabs '+(cls||'')+'" role="group" aria-label="الأقسام">'+tabs.map(function(t,i){return '<button class="tab" type="button" data-t="'+(i?esc(t):'')+'" aria-pressed="'+(i===0)+'">'+esc(t)+'</button>'}).join('')+'</div>':''}
var heroCta='<div class="hb"><a class="btn pri" href="#cat">'+esc(H.cta||'تصفح')+'</a><a class="btn gho" href="'+wa(waText)+'" target="_blank" rel="noopener">'+ico('wa')+'واتساب</a></div>';
var vid1='<video src="'+A+'v1.mp4" poster="'+A+'v1.webp" autoplay muted loop playsinline preload="auto"></video>';
var body;
if(LY==='stories'){
 var sh='<section class="sx" id="top"><div class="sxm">'+vid1+'</div><div class="sxt wrap"><span class="eyebrow">'+esc(H.eb||S.kind)+'</span><h1 class="h">'+words(H.h)+'</h1><p>'+esc(H.p)+'</p>'+heroCta+'</div><div class="sxbars" aria-hidden="true">'+items.slice(0,6).map(function(){return '<i></i>'}).join('')+'</div></section>';
 var feed='<section id="cat" class="feed"><div class="fhd wrap"><span class="eyebrow">'+esc(c.eb)+'</span><h2 class="h">'+esc(c.h)+'</h2><p>'+esc(c.p)+'</p>'+tabsH('fl')+'</div><div class="slides" id="grid">'+items.map(function(it,i){return '<article class="slide card" data-c="'+esc(it.c||'')+'"><div class="si"><img loading="lazy" src="'+img(it.i)+'" alt="'+esc(it.n)+'" style="object-position:'+(it.pos||'50% 50%')+'"></div><span class="sn">'+ar(i+1<10?'0'+(i+1):i+1)+' / '+ar(items.length<10?'0'+items.length:items.length)+'</span><div class="sc2">'+(it.b?'<span class="bd">'+esc(it.b)+'</span>':'')+'<h3 class="h">'+esc(it.n)+'</h3><p>'+esc(it.d)+'</p><div class="sf">'+priceH(it)+actH(it)+'</div></div></article>'}).join('')+'</div></section>';
 body=sh+mq+feed+tag+rev+faq+cta;
}else if(LY==='editorial'){
 var mast='<section class="ed" id="top"><div class="wrap"><div class="edl"><span>'+esc(S.kind)+'</span><span>'+esc(S.area||'دبي')+'</span></div><h1 class="edn">'+esc(S.ar)+'</h1><div class="edg"><figure class="edv">'+vid1+'<figcaption>'+esc(H.eb||S.kind)+'</figcaption></figure><div class="edi"><h2 class="h">'+esc(H.h)+'</h2><p class="dc">'+esc(H.p)+'</p>'+heroCta+'</div></div></div></section>';
 var idx='<section class="sec" id="cat"><div class="wrap"><div class="ixh"><h2 class="h">'+esc(c.h)+'</h2><p>'+esc(c.p)+'</p></div>'+tabsH('ul')+'<ol class="ix" id="grid">'+items.map(function(it,i){return '<li class="card rv" data-c="'+esc(it.c||'')+'"><span class="ixn">'+ar(i+1<10?'0'+(i+1):i+1)+'</span><img loading="lazy" src="'+img(it.i)+'" alt="'+esc(it.n)+'" style="object-position:'+(it.pos||'50% 50%')+'"><div class="ixt"><h3>'+esc(it.n)+(it.b?' <em>'+esc(it.b)+'</em>':'')+'</h3><p>'+esc(it.d)+'</p></div><div class="ixp">'+priceH(it)+(isCart?'<button class="add" type="button" data-add="'+it.id+'" aria-label="'+L.add+': '+esc(it.n)+'">'+ico('plus')+'</button>':'<button class="add wide" type="button" data-book="'+it.id+'">'+L.add+'</button>')+'</div></li>'}).join('')+'</ol></div></section>';
 var spreads='<section class="sec" id="story"><div class="wrap"><span class="eyebrow">'+esc(st.eb)+'</span><h2 class="h" style="margin-bottom:40px">'+esc(st.h)+'</h2>'+st.steps.map(function(s,i){return '<div class="spr rv"><figure><img loading="lazy" src="'+img(s[2]||i+2)+'" alt="'+esc(s[0])+'"></figure><div><b class="big">'+ar(i+1)+'</b><h3 class="h">'+esc(s[0])+'</h3><p>'+esc(s[1])+'</p></div></div>'}).join('')+'</div></section>';
 var mas='<section class="sec" id="gal" style="padding-top:0"><div class="wrap"><h2 class="h" style="margin-bottom:24px">'+esc(g.h)+'</h2><div class="mas">'+gi.map(function(n,i){return '<figure class="rv"><img loading="lazy" src="'+img(n)+'" alt="'+esc(g.caps[i]||S.ar)+'"><figcaption>'+esc(g.caps[i]||'')+'</figcaption></figure>'}).join('')+'</div></div></section>';
 body=mast+idx+tag+spreads+mas+rev+faq+cta;
}else if(LY==='showroom'){
 var srh='<section class="sr" id="top"><div class="srm">'+vid1+'</div><div class="srt wrap"><span class="eyebrow">'+esc(H.eb||S.kind)+'</span><h1 class="h">'+words(H.h)+'</h1><p>'+esc(H.p)+'</p>'+heroCta+'</div><div class="srbar wrap">'+b.facts.map(function(f){return '<div><b>'+esc(f[0])+'</b><span>'+esc(f[1])+'</span></div>'}).join('')+'</div></section>';
 var fleet='<section class="sec" id="cat"><div class="wrap"><div class="flh"><div><span class="eyebrow">'+esc(c.eb)+'</span><h2 class="h">'+esc(c.h)+'</h2></div><div class="arw"><button class="ib" type="button" id="fp" aria-label="السابق">'+ico('arrow')+'</button><button class="ib" type="button" id="fn" aria-label="التالي" style="transform:scaleX(-1)">'+ico('arrow')+'</button></div></div><p class="flp">'+esc(c.p)+'</p>'+tabsH('seg')+'</div><div class="fl" id="grid">'+items.map(function(it){return '<article class="fc card" data-c="'+esc(it.c||'')+'"><div class="fim"><img loading="lazy" src="'+img(it.i)+'" alt="'+esc(it.n)+'" style="object-position:'+(it.pos||'50% 50%')+';transform:scale('+(it.z||1)+')">'+(it.b?'<span class="bd">'+esc(it.b)+'</span>':'')+'</div><div class="fx"><h3 class="h">'+esc(it.n)+'</h3><ul class="spec">'+it.d.split(/[،,]/).map(function(x){return '<li>'+esc(x.trim())+'</li>'}).join('')+'</ul><div class="sf">'+priceH(it)+actH(it)+'</div></div></article>'}).join('')+'</div></section>';
 var how='<section class="sec" id="story" style="padding-top:0"><div class="wrap"><span class="eyebrow">'+esc(st.eb)+'</span><h2 class="h" style="margin-bottom:32px">'+esc(st.h)+'</h2><ol class="how">'+st.steps.map(function(s,i){return '<li class="rv"><img loading="lazy" src="'+img(s[2]||i+2)+'" alt=""><b>'+ar(i+1)+'</b><h3>'+esc(s[0])+'</h3><p>'+esc(s[1])+'</p></li>'}).join('')+'</ol></div></section>';
 var trio='<section class="sec" id="gal" style="padding-top:0"><div class="wrap"><h2 class="h" style="margin-bottom:24px">'+esc(g.h)+'</h2><div class="trio">'+gi.slice(0,3).map(function(n,i){return '<figure class="rv"><img loading="lazy" src="'+img(n)+'" alt="'+esc(g.caps[i]||S.ar)+'"><figcaption>'+esc(g.caps[i]||'')+'</figcaption></figure>'}).join('')+'</div></div></section>';
 body=srh+fleet+how+tag+band+trio+rev+faq+cta;
}else if(LY==='app'){
 var tabT=c.tabs||[];
 var aph='<section class="ap" id="top"><div class="wrap"><p class="hi">'+esc(S.area||'دبي')+' · '+esc(S.cta.info[1]?S.cta.info[1][1]:'')+'</p><h1 class="h">'+esc(H.h)+'</h1><div class="apc">'+vid1+'<div class="apo"><span>'+esc(H.eb||S.kind)+'</span><a class="btn pri" href="#cat">'+esc(H.cta||'تصفح')+'</a></div></div><p class="apd">'+esc(H.p)+'</p>'+(H.chips?'<div class="chips">'+H.chips.map(function(x){return '<span>'+ico('check')+esc(x)+'</span>'}).join('')+'</div>':'')+'</div></section>';
 var tiles=tabT.length?'<section class="sec tl"><div class="wrap"><h2 class="h">الأقسام</h2><div class="tiles">'+tabT.map(function(t){var f=items.filter(function(x){return x.c===t})[0]||items[0];return '<button class="tile tab" type="button" data-t="'+esc(t)+'" aria-pressed="false"><img loading="lazy" src="'+img(f.i)+'" alt=""><span>'+esc(t)+'</span></button>'}).join('')+'</div></div></section>':'';
 var pop='<section class="sec pp"><div class="wrap"><h2 class="h">الأكثر طلباً</h2></div><div class="pops">'+items.filter(function(x){return x.b}).concat(items).slice(0,5).map(function(it){return '<article class="pc"><img loading="lazy" src="'+img(it.i)+'" alt="'+esc(it.n)+'" style="object-position:'+(it.pos||'50% 50%')+'"><div><h3>'+esc(it.n)+'</h3>'+priceH(it)+'</div></article>'}).join('')+'</div></section>';
 var list='<section class="sec" id="cat"><div class="wrap"><div class="sh"><h2 class="h">'+esc(c.h)+'</h2><p>'+esc(c.p)+'</p></div>'+tabsH('pill')+'<div class="rows" id="grid">'+items.map(function(it){return '<article class="row card" data-c="'+esc(it.c||'')+'"><img loading="lazy" src="'+img(it.i)+'" alt="'+esc(it.n)+'" style="object-position:'+(it.pos||'50% 50%')+'"><div class="rt"><h3>'+esc(it.n)+(it.b?' <em>'+esc(it.b)+'</em>':'')+'</h3><p>'+esc(it.d)+'</p>'+priceH(it)+'</div>'+(isCart?'<button class="add" type="button" data-add="'+it.id+'" aria-label="'+L.add+': '+esc(it.n)+'">'+ico('plus')+'</button>':'<button class="add wide" type="button" data-book="'+it.id+'">'+L.add+'</button>')+'</article>'}).join('')+'</div></div></section>';
 var score='<section class="sec" style="padding-top:0"><div class="wrap"><div class="score"><div><b>٤٫٩</b><span class="st">★★★★★</span><small>تقييم تجريبي</small></div><div class="bars">'+[92,6,2,0,0].map(function(v,i){return '<p><span>'+ar(5-i)+'</span><i><s style="width:'+v+'%"></s></i></p>'}).join('')+'</div></div></div></section>';
 body=aph+tiles+pop+list+score+rev+faq+cta;
 mbar='<nav class="mbar tb on" id="mbar" aria-label="تنقل سريع"><a href="#top">'+ico('menu')+'<span>الرئيسية</span></a><a href="#cat">'+ico(isCart?'bag':'cal')+'<span>'+esc(c.nav||'الخدمات')+'</span></a><a href="#faq">'+ico('check')+'<span>أسئلة</span></a><a href="'+wa(waText)+'" target="_blank" rel="noopener">'+ico('wa')+'<span>واتساب</span></a></nav>';
}else{body=hero+mq+story+cat+tag+band+gal+rev+faq+cta}
document.documentElement.classList.add('l-'+LY);
document.body.insertAdjacentHTML('afterbegin','<a class="skip" href="#cat">انتقل للمحتوى</a>'+ld+hd+mm+'<main>'+body+'</main>'+ftr+mbar+dw);


/* loader */
var html=document.documentElement,ldEl=$('#ld'),t0=Date.now(),hv=$('main video');
function done(){if(html.classList.contains('ready'))return;var w=Math.max(0,1100-(Date.now()-t0));setTimeout(function(){html.classList.add('ready');ldEl.classList.add('out');setTimeout(function(){ldEl.remove()},1100)},w)}
if(RM){ldEl.remove();html.classList.add('ready')}else{hv.addEventListener('loadeddata',done);setTimeout(done,2400)}

/* scroll engine */
var hero_=$('.hero')||$('.sr'),band_=$('#band'),hg=$('#gal'),hgt=$('.hgt'),hdEl=$('#hd'),mb=$('#mbar'),lastY=0,tick=false,dx=0;
function sizeGal(){if(!hg||!hgt)return;dx=Math.max(0,hgt.scrollWidth-innerWidth);hg.style.height='calc(100svh + '+dx+'px)';hgt.style.setProperty('--dx',dx+'px')}
function clamp(v){return v<0?0:v>1?1:v}
function frame(){
 tick=false;var y=scrollY,vh=innerHeight;
 var HH=hero_?hero_.offsetHeight:vh;if(hero_){var hp=clamp(y/(HH-vh));hero_.style.setProperty('--p',hp.toFixed(4))}
 if(band_){var r=band_.getBoundingClientRect();band_.style.setProperty('--p',clamp((vh-r.top)/(vh+r.height)).toFixed(4))}
 if(hg&&hgt){var g=hg.getBoundingClientRect();hg.style.setProperty('--p',clamp(-g.top/Math.max(1,dx)).toFixed(4))}
 hdEl.classList.toggle('sc',y>HH*.55);
 hdEl.classList.toggle('hide',y>lastY+4&&y>vh&&!document.body.classList.contains('lock'));
 if(y<lastY-4)hdEl.classList.remove('hide');
 if(LY!=='app')mb.classList.toggle('on',y>vh*.9);
 lastY=y;
}
function onS(){if(!tick){tick=true;requestAnimationFrame(frame)}}
addEventListener('scroll',onS,{passive:true});
addEventListener('resize',function(){sizeGal();onS()});
addEventListener('load',function(){sizeGal();onS()});
sizeGal();frame();

/* observers */
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
function obs(){$$('.rv:not(.in)').forEach(function(e,i){e.style.transitionDelay=(e.classList.contains('card')?(i%4)*60:0)+'ms';io.observe(e)})}
obs();
var sImgs=$$('.sm img'),num=$('.sm .num');
var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var i=+e.target.dataset.i;$$('.step').forEach(function(s){s.classList.toggle('on',s===e.target)});sImgs.forEach(function(m,k){m.classList.toggle('on',k<=i)});if(num)num.textContent=ar(i+1)+' / '+ar(sImgs.length)}})},{rootMargin:innerWidth<960?'-72% 0px -18% 0px':'-45% 0px -45% 0px'});
$$('.step').forEach(function(s){so.observe(s)});
var wo=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');wo.unobserve(e.target)}})},{rootMargin:'0px 0px -38% 0px'});
$$('.tag .wd').forEach(function(w,i){wo.observe(w)});
var vo=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(){})}else v.pause()})},{threshold:.05});
$$('video').forEach(function(v){vo.observe(v)});

/* tabs */
$$('.tab').forEach(function(b){b.addEventListener('click',function(){var t=b.dataset.t;$$('.tab').forEach(function(x){x.setAttribute('aria-pressed',x===b)});$$('#grid .card').forEach(function(cd){cd.style.display=(!t||cd.dataset.c===t)?'':'none'})})});

/* menu */
var mmEl=$('#mm'),mbtn=$('#mbtn');
function menu(on){mmEl.classList.toggle('on',on);mmEl.setAttribute('aria-hidden',!on);mbtn.setAttribute('aria-expanded',on);document.body.classList.toggle('lock',on);if(on)$('#mx').focus()}
mbtn.addEventListener('click',function(){menu(true)});$('#mx').addEventListener('click',function(){menu(false)});
$$('#mm a').forEach(function(a){a.addEventListener('click',function(){menu(false)})});

/* cart / booking */
var KEY='fs-'+S.slug,cart={};try{cart=JSON.parse(localStorage.getItem(KEY))||{}}catch(e){}
var dwEl=$('#dw'),ov=$('#ov'),dwb=$('#dwb'),dwf=$('#dwf'),ctEl=$('#ct'),toastT;
function save(){try{localStorage.setItem(KEY,JSON.stringify(cart))}catch(e){}}
function count(){var n=0;for(var k in cart)n+=cart[k];ctEl.textContent=ar(n);ctEl.classList.toggle('on',n>0)}
function toast(t){var el=$('#toast');el.textContent=t;el.classList.add('on');clearTimeout(toastT);toastT=setTimeout(function(){el.classList.remove('on')},1800)}
var lastFocus;
function open(){lastFocus=document.activeElement;dwEl.classList.add('on');ov.classList.add('on');dwEl.setAttribute('aria-hidden','false');document.body.classList.add('lock');setTimeout(function(){$('#dwx').focus()},50)}
function close(){dwEl.classList.remove('on');ov.classList.remove('on');dwEl.setAttribute('aria-hidden','true');document.body.classList.remove('lock');if(lastFocus)lastFocus.focus()}
$('#dwx').addEventListener('click',close);ov.addEventListener('click',close);
addEventListener('keydown',function(e){if(e.key==='Escape'){close();menu(false)}});
function renderCart(){
 $('#dwt').textContent=L.cart;
 var ks=Object.keys(cart).filter(function(k){return cart[k]>0}),tot=0;
 if(!ks.length){dwb.innerHTML='<div class="empty">'+ico(isCart?'bag':'cal')+'<p>'+L.empty+'</p><a class="btn gho" href="#cat" id="eb">تصفح '+esc(S.cat.nav||'المنتجات')+'</a></div>';dwf.innerHTML='';$('#eb').addEventListener('click',close);return}
 dwb.innerHTML=ks.map(function(k){var it=items[k];tot+=it.p*cart[k];return '<div class="li"><img src="'+img(it.i)+'" alt=""><div><h4>'+esc(it.n)+'</h4><small>'+ar(it.p)+' '+cur+'</small></div><div class="qty"><button type="button" data-q="'+k+'" data-d="-1" aria-label="أقل">−</button><span>'+ar(cart[k])+'</span><button type="button" data-q="'+k+'" data-d="1" aria-label="زيادة">+</button></div></div>'}).join('');
 dwf.innerHTML='<div class="tot"><span>المجموع</span><span>'+ar(tot)+' '+cur+'</span></div><p style="font-size:12px;color:var(--mut)">'+esc(S.ship||'التوصيل يتحدد حسب منطقتك.')+'</p><a class="btn pri" id="go" target="_blank" rel="noopener">'+ico('wa')+L.go+'</a>';
 var msg='هلا '+S.ar+'، أبي أطلب:\n'+ks.map(function(k){return '• '+items[k].n+' × '+cart[k]}).join('\n')+'\nالمجموع: '+tot+' '+cur;
 $('#go').href=wa(msg);
}
dwb.addEventListener('click',function(e){var q=e.target.closest('[data-q]');if(!q)return;var k=q.dataset.q;cart[k]=Math.max(0,(cart[k]||0)+(+q.dataset.d));if(!cart[k])delete cart[k];save();count();renderCart()});
function days(){var o=[],nm=['الأحد','الإثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت'],d=new Date();for(var i=0;i<10;i++){var x=new Date(d.getFullYear(),d.getMonth(),d.getDate()+i);o.push([i===0?'اليوم':i===1?'باجر':nm[x.getDay()],x.getDate(),x.getMonth()+1])}return o}
function renderBook(id){
 var it=items[id],sel={d:null,t:null,n:mode==='rent'?(S.minDays||1):1};
 $('#dwt').textContent=L.cart;
 var ds=days(),slots=S.slots||['١٠:٠٠ ص','١٢:٠٠ م','٤:٠٠ م','٦:٠٠ م','٨:٠٠ م'];
 dwb.innerHTML='<div class="sel"><img src="'+img(it.i)+'" alt=""><div><h4 style="font-size:15px">'+esc(it.n)+'</h4><small style="color:var(--mut)">'+ar(it.p)+' '+cur+(it.u?' '+esc(it.u):'')+'</small></div></div>'+
 '<div class="fld"><span>'+(mode==='rent'?'تاريخ الاستلام':'اليوم')+'</span><div class="opts" id="od">'+ds.map(function(d,i){return '<button type="button" class="opt" data-i="'+i+'" aria-pressed="false">'+d[0]+'<b>'+ar(d[1])+'/'+ar(d[2])+'</b></button>'}).join('')+'</div></div>'+
 (mode==='rent'?'<div class="fld"><span>'+esc(S.unitLabel||'كم يوم؟')+'</span><div class="qty" style="align-self:flex-start"><button type="button" id="nm" aria-label="أقل">−</button><span id="nv">'+ar(sel.n)+'</span><button type="button" id="np" aria-label="زيادة">+</button></div></div>':
 '<div class="fld"><span>الوقت</span><div class="opts" id="ot">'+slots.map(function(s,i){return '<button type="button" class="opt" data-i="'+i+'" aria-pressed="false"><b>'+esc(s)+'</b></button>'}).join('')+'</div></div>')+
 '<label class="fld"><span>اسمك</span><input class="inp" id="bn" autocomplete="name" placeholder="مثال: سارة"></label><p class="err" id="be" role="alert"></p>';
 function tot(){return it.p*(mode==='rent'?sel.n:1)}
 dwf.innerHTML='<div class="tot"><span>'+(mode==='rent'?'المجموع':'السعر')+'</span><span id="bt">'+ar(tot())+' '+cur+'</span></div><button class="btn pri" type="button" id="bgo">'+ico('wa')+L.go+'</button>';
 $('#od').addEventListener('click',function(e){var o=e.target.closest('.opt');if(!o)return;sel.d=+o.dataset.i;$$('#od .opt').forEach(function(x){x.setAttribute('aria-pressed',x===o)})});
 if($('#ot'))$('#ot').addEventListener('click',function(e){var o=e.target.closest('.opt');if(!o)return;sel.t=+o.dataset.i;$$('#ot .opt').forEach(function(x){x.setAttribute('aria-pressed',x===o)})});
 if($('#nm')){var mx=S.maxDays||14,mn=S.minDays||1;$('#nm').addEventListener('click',function(){sel.n=Math.max(mn,sel.n-1);$('#nv').textContent=ar(sel.n);$('#bt').textContent=ar(tot())+' '+cur});$('#np').addEventListener('click',function(){sel.n=Math.min(mx,sel.n+1);$('#nv').textContent=ar(sel.n);$('#bt').textContent=ar(tot())+' '+cur})}
 $('#bgo').addEventListener('click',function(){var n=$('#bn').value.trim(),er=$('#be');
  if(sel.d===null){er.textContent='اختر اليوم أول.';return}
  if(mode!=='rent'&&sel.t===null){er.textContent='اختر الوقت.';return}
  if(n.length<2){er.textContent='اكتب اسمك عشان نأكد الحجز.';$('#bn').focus();return}
  er.textContent='';var d=ds[sel.d];
  var msg='هلا '+S.ar+'، أبي أحجز: '+it.n+'\nاليوم: '+d[0]+' '+d[1]+'/'+d[2]+(mode==='rent'?'\n'+(S.unitWord||'عدد الأيام')+': '+sel.n:'\nالوقت: '+slots[sel.t])+'\nالاسم: '+n+'\nالسعر: '+tot()+' '+cur;
  window.open(wa(msg),'_blank','noopener');toast('فتحنا لك الواتساب، أرسل الرسالة وبنأكد لك.')});
}
document.addEventListener('click',function(e){
 var a=e.target.closest('[data-add]');
 if(a){var k=a.dataset.add;cart[k]=(cart[k]||0)+1;save();count();a.classList.add('ok');a.innerHTML=ico('check');setTimeout(function(){a.classList.remove('ok');a.innerHTML=ico('plus')},1200);toast('انضاف: '+items[k].n);return}
 var bk=e.target.closest('[data-book]');
 if(bk){renderBook(+bk.dataset.book);open();return}
});
$('#ob').addEventListener('click',function(){if(isCart){renderCart()}else{renderBook(S.featured||0)}open()});
count();
})();
