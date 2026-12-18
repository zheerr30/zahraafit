(function(){if(window.__zfxJS)return;window.__zfxJS=1;
function go(){
if(document.querySelector('.zfx .zh-w')){try{
(function(){
  /* rotating headline */
  var ws=[].slice.call(document.querySelectorAll('.zh-w')),i=0,t;
  function step(){
    ws.forEach(function(w){w.classList.remove('on','strike');});
    var prev=ws[(i+ws.length-1)%ws.length]; prev.classList.add('off');
    setTimeout(function(){prev.classList.remove('off');},450);
    var w=ws[i]; w.classList.add('on'); if(!w.classList.contains('zh-final')) w.classList.add('strike');
    var last=w.classList.contains('zh-final'); i=(i+1)%ws.length;
    t=setTimeout(step,last?3800:1500);
  }
  step();
  })();
}catch(e){console.error('zfx',e)}}
if(document.querySelector('.zfx .mb-stage')){try{
(function(){
  var D=[{"n": "الأرداف", "t": "أرداف أقوى وأشد، وثبات أكثر للحوض والظهر", "e": ["هيب ثرست", "سكوات", "لانجز"]}, {"n": "البطن", "t": "بطن مشدود وجذع ثابت يحمي ظهرك", "e": ["بلانك", "رفع الرجلين", "كرنش"]}, {"n": "الظهر", "t": "ظهر أقوى وقوام أعدل وأكتاف للخلف", "e": ["سحب أمامي", "تجديف", "فيس بول"]}, {"n": "الأكتاف", "t": "أكتاف أعرض ومظهر متناسق من فوق", "e": ["رفرفة جانبية", "ضغط الكتف", "رفرفة خلفية"]}, {"n": "الصدر", "t": "صدر أقوى ودفع أسهل في الحياة اليومية", "e": ["ضغط بنش", "ضغط أرضي", "تفتيح دمبل"]}, {"n": "الفخذ الأمامي", "t": "أرجل أقوى للمشي والدرج والجري", "e": ["سكوات", "دفع الأرجل", "لانجز"]}, {"n": "الفخذ الخلفي", "t": "توازن بين الأمام والخلف وحماية للركبة", "e": ["رفعة رومانية", "ثني الركبة", "جسر"]}, {"n": "الباي", "t": "ذراع أقوى ومشدودة من الأمام", "e": ["ثني دمبل", "ثني مطرقة", "ثني بالكيبل"]}, {"n": "التراي", "t": "شد خلف الذراع", "e": ["تمديد فوق الرأس", "دفع كيبل", "ديبس"]}, {"n": "السمانة", "t": "ساق متناسقة وثبات للكاحل", "e": ["رفع الكعب واقف", "رفع الكعب جالس", "قفز الحبل"]}];
  var V=["back", "front", "back", "front", "front", "front", "back", "front", "back", "back"];
  var imgs=[].slice.call(document.querySelectorAll('.mb-img')),chips=[].slice.call(document.querySelectorAll('.mb-chip')),sp=[].slice.call(document.querySelectorAll('.mb-sp'));
  var N=sp.length,H=N/2,card=document.getElementById('mb-card'),cur=-1,auto=true,timer,face=0,busy=null,shown=-1;
  var stg=document.querySelector('.mb-stage');
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function frame(f){sp.forEach(function(m,k){m.classList.toggle('on',k===f%N)});}
  function showImg(i){imgs.forEach(function(m){m.classList.toggle('on',+m.dataset.i===i)});shown=i;}
  function spin(from,to,ms,done){
    clearTimeout(busy);stg.classList.add('spinning');showImg(-1);var steps=to-from,k=0,dt=ms/Math.max(1,steps);
    (function st(){frame(from+k);if(k<steps){k++;busy=setTimeout(st,dt);}else{busy=null;stg.classList.remove('spinning');done&&done();}})();
  }
  function card_(i){
    var d=D[i];
    document.getElementById('mb-name').textContent=d.n;
    document.getElementById('mb-txt').textContent=d.t;
    document.getElementById('mb-ex').innerHTML=d.e.map(function(x){return '<span>'+x+'</span>';}).join('');
    card.classList.remove('flip');void card.offsetWidth;card.classList.add('flip');
  }
  function sel(i,user){
    if(user){auto=false;clearInterval(timer);var h=document.querySelector('.mb-hint');if(h)h.style.opacity=0;}
    if(i===cur)return; cur=i;
    chips.forEach(function(c){c.classList.toggle('on',+c.dataset.i===i);});
    card_(i);
    var c=chips[i]; if(c&&user!==undefined){var p=c.parentNode;p.scrollTo({left:c.offsetLeft-p.clientWidth/2+c.clientWidth/2,behavior:'smooth'});}
    var want=V[i]==='back'?H:0;
    if(want===face&&!busy){frame(face);showImg(i);return;}
    if(reduce){face=want;frame(face);showImg(i);return;}
    var from=face===0?0:H; face=want;
    spin(from,from+H,520,function(){if(cur===i){showImg(i);setTimeout(function(){if(shown===i)frame(-1)},220);}});
  }
  chips.forEach(function(c){c.addEventListener('click',function(){sel(+c.dataset.i,true);});});
  frame(0);card_(1);
  function start(){
    if(reduce){sel(1);timer=setInterval(function(){if(auto)sel((cur+1)%D.length,false);},2800);return;}
    spin(0,N,1500,function(){face=0;sel(1);timer=setInterval(function(){if(auto)sel((cur+1)%D.length,false);},3000);});
  }
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();start();}},{threshold:.5});io.observe(stg);}else start();
})();

}catch(e){console.error('zfx',e)}}
if(document.querySelector('#zfx-A')){try{(function(){
if(window.__zfxRT) return; window.__zfxRT=1;
var AR='٠١٢٣٤٥٦٧٨٩'; function ar(n){return String(n).replace(/[0-9]/g,function(d){return AR[d]})}
function $(q,r){return (r||document).querySelector(q)}
function $$(q,r){return [].slice.call((r||document).querySelectorAll(q))}
var W=window, DE=document.documentElement;

/* full-width blocks inside the theme container */
function bleed(){
  var vw=DE.clientWidth;
  $$('.zfx.blk').forEach(function(el){
    el.style.width='';el.style.right='';
    var r=el.getBoundingClientRect();
    if(Math.abs(r.width-vw)>2){el.style.width=vw+'px';el.style.right=(r.right-vw)+'px';}
  });
}

/* fixed layer: progress + buy bar moved to <body> so theme transforms can't break position:fixed */
var layer=document.createElement('div'); layer.className='zfx zfx-layer'; layer.setAttribute('dir','rtl');
var prog=document.createElement('div'); prog.className='zfx-prog'; prog.innerHTML='<i></i>';
layer.appendChild(prog);
var bar=$('#buybar'); if(bar) layer.appendChild(bar);
document.body.appendChild(layer);
var pbar=prog.firstChild;


/* image fallback: if the CDN drops an image, load it straight from GitHub */
var JD=/https:\/\/cdn\.jsdelivr\.net\/gh\/zheerr30\/zahraafit@([0-9a-f]+)\//;
function zfFix(img){ if(!img||img.__zfx) return; var m=(img.getAttribute('src')||'').match(JD); if(!m) return; img.__zfx=1; img.src=img.getAttribute('src').replace(JD,'https://raw.githubusercontent.com/zheerr30/zahraafit/'+m[1]+'/'); }
document.addEventListener('error',function(e){ var t=e.target; if(t&&t.tagName==='IMG'&&t.closest&&t.closest('.zfx')) zfFix(t); },true);
function zfScan(){ $$('.zfx img').forEach(function(i){ if(i.complete&&i.naturalWidth===0&&i.getAttribute('loading')!=='lazy') zfFix(i); }); }
zfScan(); setTimeout(zfScan,2500); W.addEventListener('load',zfScan);
/* deferred images: muscle-section frames load only when the visitor nears that section */
(function(){ var L=$$('.zfx img[data-zsrc]'); if(!L.length) return;
  function load(){ L.forEach(function(i){ var u=i.getAttribute('data-zsrc'); if(u){ i.removeAttribute('data-zsrc'); i.src=u; } }); L=[]; }
  var t=$('#zfx-A .mbody'); if(!t||!('IntersectionObserver' in W)){ load(); return; }
  var io=new IntersectionObserver(function(es){ for(var k=0;k<es.length;k++){ if(es[k].isIntersecting){ io.disconnect(); load(); return; } } },{rootMargin:'1500px 0px'});
  io.observe(t);
})();
/* manifesto */
var mf=$('#zmf'), inn=mf&&$('.mf-in',mf), ls=mf?$$('.mf-l',mf):[], nn=mf&&$('[data-mfn]',mf), nosticky=false;
function mfSize(){ if(!mf||nosticky) return; var H=W.innerHeight; mf.style.height=(H*3.2)+'px'; inn.style.height=H+'px'; }
function mfFallback(){
  nosticky=true; mf.classList.add('nosticky'); mf.style.height=''; inn.style.cssText=''; 
  if(nn) nn.style.display='none';
}
var mfNative=false;
(function(){
  if(!mf||!(W.CSS&&CSS.supports&&CSS.supports('overflow-x','clip'))) return;
  [DE,document.body].forEach(function(e){ if(/hidden/.test(getComputedStyle(e).overflowX)) e.style.setProperty('overflow-x','clip','important'); });
  var ok=true, e=mf.parentElement;
  while(e){ var cs=getComputedStyle(e); if(/hidden|auto|scroll/.test(cs.overflowX+' '+cs.overflowY)){ ok=false; break; } e=e.parentElement; }
  mfNative=ok;
})();
function mfPin(off){
  if(mfNative){ var t=inn.style; if(t.position!=='sticky'){ t.position='sticky'; t.top='0'; t.transform=''; t.left=''; t.right=''; t.width=''; t.bottom=''; } return; }
  var st=inn.style; st.position='absolute'; st.left='0'; st.right='0'; st.width='auto'; st.bottom='auto';
  st.top='0'; st.transform='translate3d(0,'+off+'px,0)';
}
var hero=$('#zfx-A .zh');
function calcEl(){return document.getElementById('zf-calc')}
function tick(){
  var max=DE.scrollHeight-W.innerHeight, y=W.pageYOffset||DE.scrollTop;
  pbar.style.width=(max>0?Math.min(100,y/max*100):0)+'%';
  if(mf){
    var H=W.innerHeight, r=mf.getBoundingClientRect(), span=mf.offsetHeight-H;
    if(!nosticky){
      mfPin(Math.round(Math.min(Math.max(-r.top,0),Math.max(span,0))));
      if(mfNative&&r.top<-60&&r.bottom>H+60){ var it=inn.getBoundingClientRect().top; if(Math.abs(it)>30){ mfNative=false; mfPin(Math.round(Math.min(Math.max(-r.top,0),Math.max(span,0)))); } }
    }
    var p, k;
    if(!nosticky){ p=Math.min(1,Math.max(0,-r.top/span)); k=Math.min(ls.length,Math.floor(p*ls.length*1.15+(p>0.02?1:0))); }
    else { k=0; ls.forEach(function(l,i){ if(l.getBoundingClientRect().top<H*0.62) k=i+1; }); p=k/ls.length; }
    ls.forEach(function(l,i){l.classList.toggle('on',i<k)});
    if(nn&&!nosticky) nn.textContent=ar('0'+Math.max(1,k))+' / '+ar('04');
    inn.style.setProperty('--g',0.4+p*1.1);
  }
  if(bar){
    var c=calcEl(), past=hero?hero.getBoundingClientRect().bottom<40:y>500, inCalc=false;
    if(c){var cr=c.getBoundingClientRect(); inCalc=cr.top<W.innerHeight-80&&cr.bottom>80;}
    bar.classList.toggle('on',past&&!inCalc);
  }
}

/* reveal on scroll */
var secs=$$('.zfx.blk .sec').filter(function(x){return !x.matches('.zh,.statsec,.mf,.mbody')});
secs.forEach(function(x){x.classList.add('rv')});
$$('.zfx .rq,.zfx .opt').forEach(function(c,k){c.style.transitionDelay=(k%6*80)+'ms'});
secs.forEach(function(x){$$('.stat,.feat,.hs,.sq',x).forEach(function(c,k){c.style.transitionDelay=(k*90)+'ms'})});
if('IntersectionObserver' in W){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
  secs.forEach(function(x){io.observe(x)});
}else secs.forEach(function(x){x.classList.add('in')});


/* reliable in-page jumps: correct after lazy content shifts the layout */
function zfOff(){var o=0,seen=[];[0.25,0.5,0.75].forEach(function(fx){(document.elementsFromPoint?document.elementsFromPoint(W.innerWidth*fx,4):[]).forEach(function(e){for(var n=e;n&&n!==document.body&&n!==DE;n=n.parentElement){if(seen.indexOf(n)>=0)break;seen.push(n);if(n.closest('.zfx,.zfx-layer'))break;var cs=getComputedStyle(n);if(cs.position==='fixed'||cs.position==='sticky'){var r=n.getBoundingClientRect();if(r.top<=2&&r.bottom>o&&r.bottom<W.innerHeight*0.3)o=r.bottom}}})});return Math.round(o)+12}
function zfGo(el){
  function y(){return el.getBoundingClientRect().top+(W.pageYOffset||DE.scrollTop)-zfOff()}
  W.scrollTo({top:y(),behavior:'smooth'});
  [700,1300,2200].forEach(function(t){setTimeout(function(){var d=el.getBoundingClientRect().top-zfOff();if(Math.abs(d)>30)W.scrollTo({top:y(),behavior:t<2000?'smooth':'auto'})},t)});
}
W.zfGo=zfGo;
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.zfx a[href^="#zf"]');if(!a)return;var g=document.getElementById(a.getAttribute('href').slice(1));if(!g)return;e.preventDefault();e.stopPropagation();zfGo(g)},true);
/* teasers */
var T=[['#zfx-A .mbody','افحص قوامك بكاميرا جوالك','#zfx-B'],['#zfx-E .soft','احسب سعراتك وشوف جدولك المناسب','#zf-calc'],['#zf-calc','شوف شكل أسبوعك يوم بيوم','#zfx-F .zfs']];
var tio='IntersectionObserver' in W?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');tio.unobserve(e.target)}})},{threshold:.6}):null;
function addTeasers(){
  T.forEach(function(t){var host=$(t[0]), tgt=$(t[2]); if(!host||!tgt||host.__tz) return; host.__tz=1;
    var d=document.createElement('div'); d.className='tz'; d.innerHTML='<span>↓</span> تحت: '+t[1];
    d.addEventListener('click',function(){var g=$(t[2]); if(g) zfGo(g)});
    var wrap=host.id==='zf-calc'?(function(){var w=document.createElement('div');w.className='zfx';w.style.textAlign='center';w.style.paddingBottom='26px';host.appendChild(w);return w})():host;
    wrap.appendChild(d); if(tio) tio.observe(d); else d.classList.add('in');
  });
}
if(hero){hero.style.position='relative';var c=document.createElement('div');c.className='hcue';c.innerHTML='انزل تحت<b></b>';hero.appendChild(c);}

var raf=0;
function onScroll(){ if(raf) return; raf=requestAnimationFrame(function(){raf=0;tick()}); }
function all(){ bleed(); mfSize(); tick(); }
all(); addTeasers();
W.addEventListener('scroll',onScroll,{passive:true});
W.addEventListener('resize',all);
W.addEventListener('load',function(){all();addTeasers();});
setTimeout(function(){all();addTeasers();},1500);
})();

}catch(e){console.error('zfx',e)}}
if(document.querySelector('#zfx-F .zfs')){try{
(function(){
var R=document.querySelector('#zfx-F .zfs'), D={"3": [{"t": "دفع", "k": "push", "m": ["صدر", "أكتاف", "تراي", "بطن"]}, {"t": "سحب", "k": "pull3", "m": ["ظهر", "باي", "بطن"]}, {"t": "أرجل", "k": "legs", "m": ["فخذ أمامي", "فخذ خلفي", "أرداف", "ضامة", "سمانة"]}], "4": [{"t": "دفع", "k": "push", "m": ["صدر", "أكتاف", "تراي", "بطن"]}, {"t": "سحب", "k": "pull", "m": ["ظهر", "باي", "سمانة"]}, {"t": "أرجل", "k": "legs", "m": ["فخذ أمامي", "فخذ خلفي", "أرداف", "ضامة", "سمانة"]}, {"t": "علوي شامل", "k": "upper", "m": ["صدر", "ظهر", "أكتاف", "باي", "تراي", "بطن"]}], "5": [{"t": "دفع", "k": "push", "m": ["صدر", "أكتاف", "تراي", "بطن"]}, {"t": "سحب", "k": "pull", "m": ["ظهر", "باي", "سمانة"]}, {"t": "أرجل", "k": "legs", "m": ["فخذ أمامي", "فخذ خلفي", "أرداف", "ضامة", "سمانة"]}, {"t": "دفع", "k": "push", "m": ["صدر", "أكتاف", "تراي", "بطن"]}, {"t": "سحب + أرجل", "k": "pulllegs5", "m": ["ظهر", "باي", "فخذ أمامي", "أرداف", "ضامة"]}]}, I={"push": {"f": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img01.webp", "b": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img02.webp"}, "pull3": {"f": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img03.webp", "b": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img04.webp"}, "pull": {"f": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img05.webp", "b": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img06.webp"}, "legs": {"f": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img07.webp", "b": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img08.webp"}, "upper": {"f": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img09.webp", "b": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img10.webp"}, "pulllegs5": {"f": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img11.webp", "b": "https://cdn.jsdelivr.net/gh/zheerr30/zahraafit@e04ba8cb8d89c9dbecd5da2b70b1f025dfbd7184/store-assets/hp/img12.webp"}};
var AR=['١','٢','٣','٤','٥'], WD=['سبت','أحد','اثنين','ثلاثاء','أربعاء','خميس','جمعة'];
var PAT={3:[0,2,4],4:[0,1,3,4],5:[0,1,2,4,5]};
function draw(n){
  R.querySelectorAll('.s-tab[data-n]').forEach(function(t){t.classList.toggle('on',+t.dataset.n===n)});
  var p=PAT[n],di=0;
  R.querySelector('[data-week]').innerHTML=WD.map(function(w,i){var on=p.indexOf(i)>-1;return '<div class="s-d'+(on?' t':'')+'">'+w+'<br>'+(on?D[n][di++].t.split(' ')[0]:'راحة')+'</div>'}).join('');
  R.querySelector('[data-rail]').innerHTML=D[n].map(function(d,i){return '<div class="s-card" style="animation-delay:'+i*90+'ms"><div class="s-top"><b>'+d.t+'</b><span>اليوم '+AR[i]+'</span></div><div class="s-bodies"><img src="'+I[d.k].f+'" alt=""><img src="'+I[d.k].b+'" alt=""></div><div class="s-tags">'+d.m.map(function(m){return '<i>'+m+'</i>'}).join('')+'</div></div>'}).join('');
  R.querySelector('[data-rail]').scrollLeft=0;
}
R.addEventListener('click',function(e){var t=e.target.closest('.s-tab');if(!t)return;if(t.dataset.n)draw(+t.dataset.n);if(t.dataset.p){R.querySelectorAll('.s-st .s-tab').forEach(function(x){x.classList.toggle('on',x===t)});R.querySelectorAll('.s-pane').forEach(function(x){x.classList.toggle('on',x.dataset.pane===t.dataset.p)})}});
window.zfSplitDays=function(n){draw(n)};
draw(4);
document.addEventListener('change',function(e){if(e.target.name==='zfact'){var v=+e.target.value;draw(v>=1.7?5:v>=1.5?4:3)}});
})();

}catch(e){console.error('zfx',e)}}
if(document.querySelector('.zfp')){try{(async function(){

const root = document.querySelector('.zfp');
const LIB = window.ZFP_LIB || 'https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@1.4.0/vision_bundle.mjs';
const WASM = window.ZFP_WASM || 'https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@1.4.0/wasm';
const MODEL = window.ZFP_MODEL || 'https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task';
const $ = (s) => root.querySelector(s);
const ar = (n) => String(n).replace(/[0-9]/g, (d) => '٠١٢٣٤٥٦٧٨٩'[d]);
const show = (s) => root.querySelectorAll('.p-scr').forEach((e) => e.classList.toggle('on', e.dataset.s === s));

let vision = null, imgLm = null, vidLm = null;
async function loadLib() {
  if (vision) return vision;
  vision = await import(LIB);
  return vision;
}
async function landmarker(mode) {
  const v = await loadLib();
  const fs = await v.FilesetResolver.forVisionTasks(WASM);
  const opts = { baseOptions: { modelAssetPath: MODEL, delegate: 'GPU' }, runningMode: mode, numPoses: 1 };
  try { return await v.PoseLandmarker.createFromOptions(fs, opts); }
  catch (e) { opts.baseOptions.delegate = 'CPU'; return await v.PoseLandmarker.createFromOptions(fs, opts); }
}

/* ---------- measurements ---------- */
const deg = (r) => r * 180 / Math.PI;
const vis = (p) => (p && (p.visibility === undefined || p.visibility > 0.5));
function frontMetrics(L, W, H) {
  const P = (i) => ({ x: L[i].x * W, y: L[i].y * H });
  const tilt = (a, b) => { const A = P(a), B = P(b); let t = Math.abs(deg(Math.atan2(B.y - A.y, B.x - A.x))); if (t > 90) t = 180 - t; return t; };
  const sh = tilt(11, 12), hip = tilt(23, 24), head = tilt(7, 8);
  const ms = { x: (P(11).x + P(12).x) / 2 }, mh = { x: (P(23).x + P(24).x) / 2 };
  const shift = Math.abs(ms.x - mh.x) / Math.abs(P(11).x - P(12).x);
  return { sh, hip, head, shift };
}
function sideMetrics(L, W, H) {
  const P = (i) => ({ x: L[i].x * W, y: L[i].y * H, v: L[i].visibility ?? 1 });
  const side = (P(7).v + P(11).v + P(23).v) >= (P(8).v + P(12).v + P(24).v) ? [7, 11, 23] : [8, 12, 24];
  const [E, S, Hh] = side.map(P);
  // craniovertebral-style angle: line shoulder -> ear vs horizontal
  const cva = deg(Math.atan2(S.y - E.y, Math.abs(E.x - S.x) || 0.0001));
  const torso = Math.hypot(S.x - Hh.x, S.y - Hh.y);
  const facing = Math.sign((P(0).x) - S.x) || 1; // nose side = front
  const headFwd = ((E.x - S.x) * facing) / torso;
  const shFwd = ((S.x - Hh.x) * facing) / torso;
  return { cva, headFwd, shFwd };
}
function verdict(f, s) {
  const items = [];
  const add = (ok, t, good, bad, val) => items.push({ ok, t, msg: ok ? good : bad, val });
  if (f) {
    add(f.sh <= 3, 'مستوى الكتفين', 'الكتفين متوازنة', 'كتف أعلى من الثاني', ar(f.sh.toFixed(1)) + '°');
    add(f.hip <= 3, 'مستوى الحوض', 'الحوض مستوي', 'جهة من الحوض أعلى', ar(f.hip.toFixed(1)) + '°');
    add(f.head <= 4, 'ميلان الرأس', 'الرأس مستقيم', 'الرأس مايل لجهة', ar(f.head.toFixed(1)) + '°');
    add(f.shift <= 0.12, 'توازن الجذع', 'الجذع في المنتصف', 'الجذع مايل لجهة', ar(Math.round(f.shift * 100)) + '٪');
  }
  if (s) {
    add(s.cva >= 50 && s.headFwd <= 0.22, 'وضع الرقبة', 'الرأس فوق الكتف', 'الرأس متقدم للأمام', ar(Math.round(s.cva)) + '°');
    add(s.shFwd <= 0.12, 'استدارة الكتف', 'الكتف في مكانه', 'الكتف مايل للأمام', ar(Math.round(Math.max(0, s.shFwd) * 100)) + '٪');
  }
  return items;
}
function renderResult(items) {
  const okN = items.filter((i) => i.ok).length, score = Math.round(okN / items.length * 100);
  $('[data-items]').innerHTML = items.map((i, k) => `<div class="p-item ${i.ok ? 'ok' : 'warn'}" style="animation-delay:${k * 120}ms"><span class="ic">${i.ok ? '✓' : '!'}</span><div><b>${i.t}</b><span>${i.msg}</span></div><em>${i.val}</em></div>`).join('');
  $('[data-plan]').textContent = okN === items.length ? 'قوامك ممتاز. جدولك المخصص يحافظ عليه ويقوي العضلات اللي تثبته.' : 'تمارين تصحيح القوام داخلة في الجدول المخصص، وتنبني على النقاط اللي طلعت لك هنا.';
  $('[data-scoretxt]').textContent = okN === items.length ? 'وضع القوام ممتاز' : `${ar(items.length - okN)} نقاط تستاهل نشتغل عليها`;
  show('res');
  requestAnimationFrame(() => { $('[data-arc]').style.strokeDashoffset = 301.6 * (1 - score / 100); });
  let t0 = null; const el = $('[data-score]');
  const tick = (ts) => { t0 ??= ts; const p = Math.min((ts - t0) / 1000, 1); el.textContent = ar(Math.round(score * (1 - Math.pow(1 - p, 3)))); if (p < 1) requestAnimationFrame(tick); };
  requestAnimationFrame(tick);
}

/* ---------- camera flow ---------- */
let stream = null, raf = 0;
function stopCam() { cancelAnimationFrame(raf); if (stream) stream.getTracks().forEach((t) => t.stop()); stream = null; }
async function startCam() {
  show('cam');
  const video = $('.p-cam video'), cv = $('.p-cam canvas'), ctx = cv.getContext('2d'), msg = $('[data-msg]'), guide = $('.p-guide');
  try {
    stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'user', width: { ideal: 720 }, height: { ideal: 960 } }, audio: false });
  } catch (e) { show('intro'); const er = $('[data-err]'); er.textContent = 'ما قدرنا نشغل الكاميرا. اسمح للمتصفح باستخدامها، أو ارفع صورتين بدالها.'; er.classList.add('on'); return; }
  video.srcObject = stream; await video.play();
  msg.textContent = 'جاري تجهيز الفحص…';
  vidLm ??= await landmarker('VIDEO');
  let phase = 'front', stable = 0, samples = [], front = null, counting = false;
  const need = [0, 7, 8, 11, 12, 23, 24, 27, 28];
  const loop = () => {
    if (!stream) return;
    cv.width = video.videoWidth; cv.height = video.videoHeight;
    const r = vidLm.detectForVideo(video, performance.now());
    ctx.clearRect(0, 0, cv.width, cv.height);
    const L = r.landmarks && r.landmarks[0];
    if (L) {
      ctx.fillStyle = '#E8602C';
      [0, 7, 8, 11, 12, 13, 14, 23, 24, 25, 26, 27, 28].forEach((i) => { ctx.beginPath(); ctx.arc(L[i].x * cv.width, L[i].y * cv.height, 6, 0, 7); ctx.fill(); });
      ctx.strokeStyle = 'rgba(255,255,255,.8)'; ctx.lineWidth = 3;
      [[11, 12], [23, 24], [11, 23], [12, 24], [11, 13], [12, 14], [23, 25], [24, 26], [25, 27], [26, 28]].forEach(([a, b]) => { ctx.beginPath(); ctx.moveTo(L[a].x * cv.width, L[a].y * cv.height); ctx.lineTo(L[b].x * cv.width, L[b].y * cv.height); ctx.stroke(); });
    }
    const full = L && L[0].y > 0.02 && L[27].y < 0.99 && L[28].y < 0.99 && (phase === 'side' || need.every((i) => vis(L[i])));
    const shW = L ? Math.abs(L[11].x - L[12].x) : 0, torso = L ? Math.abs((L[11].y + L[12].y) / 2 - (L[23].y + L[24].y) / 2) : 1;
    const oriented = L && (phase === 'front' ? shW > torso * 0.45 : shW < torso * 0.28);
    guide.classList.toggle('good', !!(full && oriented));
    if (!L) msg.textContent = 'ما نشوفك. ابعد شوي عن الجوال';
    else if (!full) msg.textContent = 'ابعد لين يبان جسمك كامل من الرأس للقدم';
    else if (!oriented) msg.textContent = phase === 'front' ? 'وجهك للكاميرا، والإيدين جنبك' : 'لف على جنبك اليمين';
    else msg.textContent = 'اثبت كذا…';
    if (full && oriented) { stable++; samples.push(L.map((p) => ({ ...p }))); if (samples.length > 45) samples.shift(); } else { stable = 0; samples = []; }
    if (stable > 20 && !counting) {
      counting = true; const c = $('[data-count]'); let n = 3;
      const step = () => {
        if (stable === 0) { counting = false; c.classList.remove('on'); return; }
        if (n === 0) {
          c.classList.remove('on');
          const avg = samples[0].map((_, i) => ({ x: samples.reduce((a, s) => a + s[i].x, 0) / samples.length, y: samples.reduce((a, s) => a + s[i].y, 0) / samples.length, visibility: samples.reduce((a, s) => a + (s[i].visibility ?? 1), 0) / samples.length }));
          const W = cv.width, H = cv.height;
          if (phase === 'front') { front = frontMetrics(avg, W, H); phase = 'side'; stable = 0; samples = []; counting = false; $('[data-stepchip]').textContent = '٢ من ٢: لف على جنبك'; }
          else { const side = sideMetrics(avg, W, H); stopCam(); renderResult(verdict(front, side)); }
          return;
        }
        c.textContent = ar(n); c.classList.remove('on'); void c.offsetWidth; c.classList.add('on'); n--; setTimeout(step, 900);
      };
      step();
    }
    raf = requestAnimationFrame(loop);
  };
  loop();
}

/* ---------- upload flow ---------- */
const files = {};
root.querySelectorAll('[data-file]').forEach((inp) => inp.addEventListener('change', () => {
  const f = inp.files[0]; if (!f) return;
  const url = URL.createObjectURL(f); files[inp.dataset.file] = url;
  let im = inp.parentNode.querySelector('img'); if (!im) { im = document.createElement('img'); inp.parentNode.insertBefore(im, inp); }
  im.src = url;
}));
const loadImg = (u) => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = u; });
async function analyzeUploads() {
  const er = $('[data-err2]'); er.classList.remove('on');
  if (!files.front) { er.textContent = 'ارفع صورة من الأمام على الأقل.'; er.classList.add('on'); return; }
  er.textContent = 'جاري التحليل…'; er.classList.add('on');
  try {
    imgLm ??= await landmarker('IMAGE');
    const fi = await loadImg(files.front); const fr = imgLm.detect(fi);
    if (!fr.landmarks || !fr.landmarks[0]) throw new Error('front');
    const f = frontMetrics(fr.landmarks[0], fi.naturalWidth, fi.naturalHeight);
    let s = null;
    if (files.side) { const si = await loadImg(files.side); const sr = imgLm.detect(si); if (sr.landmarks && sr.landmarks[0]) s = sideMetrics(sr.landmarks[0], si.naturalWidth, si.naturalHeight); }
    er.classList.remove('on');
    window.__zfpLast = { f, s };
    renderResult(verdict(f, s));
  } catch (e) { er.textContent = 'ما قدرنا نقرأ الجسم في الصورة. تأكد إن جسمك كامل واضح من الرأس للقدم.'; er.classList.add('on'); }
}

root.addEventListener('click', (e) => {
  const a = e.target.closest('[data-act]'); if (a) {
    const act = a.dataset.act;
    if (act === 'cam') startCam();
    if (act === 'up') show('up');
    if (act === 'back') show('intro');
    if (act === 'analyze') analyzeUploads();
    if (act === 'again') show('intro');
    if (act === 'tocalc') { const c = document.getElementById('zf-calc'); if (c) { e.preventDefault(); c.scrollIntoView({ behavior: 'smooth', block: 'start' }); } }
  }
  if (e.target.closest('[data-close]')) { stopCam(); show('intro'); }
});

})().catch(function(e){console.error("zfx",e)});
}catch(e){console.error('zfx',e)}}
if(document.querySelector('#zf-quiz')){try{
(function(){
  if(window.__zfBooted) return; window.__zfBooted=1;
  function boot(){
    var $=function(i){return document.getElementById(i);};
    if(!$('zf-quiz')) return;
    var val=function(n){var e=document.querySelector('input[name="'+n+'"]:checked');return e?e.value:null;};
    var ar=function(n){return String(n).replace(/[0-9]/g,function(d){return "٠١٢٣٤٥٦٧٨٩"[d];});};

    var CUSTOM={
      food:["جدولك الغذائي الخاص","https://zahraafit.com/YxzVqg","٧٩٫٩٩",null],
      train:{
        gym:["تمارين النادي حسب هدفك","https://zahraafit.com/oVXyrZ","٧٩٫٩٩",null],
        weights:["تمارين بالأثقال حسب هدفك","https://zahraafit.com/EmXgXx","٧٩٫٩٩",null],
        body:["تمارين بوزن الجسم حسب هدفك","https://zahraafit.com/KdPOyG","٧٩٫٩٩",null]
      },
      both:{
        gym:["النادي: تغذية وتمارين حسب هدفك","https://zahraafit.com/dgKgAg","١٤٩","١٦٠"],
        weights:["أثقال المنزل: تغذية وتمارين حسب هدفك","https://zahraafit.com/oVXyOv","١٤٩","١٦٠"],
        body:["وزن الجسم: تمارين وتغذية حسب هدفك","https://zahraafit.com/lmzzZj","١٤٩","١٦٠"]
      }
    };
    var READY={
      1400:["جدول ١٤٠٠ سعرة","https://zahraafit.com/rAebwyn"],1500:["جدول ١٥٠٠ سعرة","https://zahraafit.com/XXOPqY"],
      1600:["جدول ١٦٠٠ سعرة","https://zahraafit.com/DjqYgW"],1700:["جدول ١٧٠٠ سعرة","https://zahraafit.com/RWwKWV"],
      1800:["جدول ١٨٠٠ سعرة","https://zahraafit.com/YqbYDE"],1900:["جدول ١٩٠٠ سعرة","https://zahraafit.com/YqbYZp"],
      2000:["جدول ٢٠٠٠ سعرة","https://zahraafit.com/QnrvRo"],2200:["جدول ٢٢٠٠ سعرة","https://zahraafit.com/VQGaem"],
      2500:["جدول ٢٥٠٠ سعرة","https://zahraafit.com/ZqBbzxY"],2800:["جدول ٢٨٠٠ سعرة","https://zahraafit.com/YzjOqXl"],
      3000:["جدول ٣٠٠٠ سعرة","https://zahraafit.com/rRVmEaO"]
    };
    var STEPS=[1400,1500,1600,1700,1800,1900,2000,2200,2500,2800,3000];
    var RGYM={
      f:{gym:["جدول النادي الجاهز","https://zahraafit.com/NblWry"],weights:["جدول الأثقال الجاهز","https://zahraafit.com/VQGEGx"],body:["جدول وزن الجسم الجاهز","https://zahraafit.com/ZarNgb"]},
      m:{gym:["جدول النادي الجاهز","https://zahraafit.com/wzaZoe"],weights:["جدول الأثقال الجاهز","https://zahraafit.com/ymbxDl"],body:["جدول وزن الجسم الجاهز","https://zahraafit.com/AnqbaB"]}
    };

    var cur=1, history=[];
    function total(){return val('zfneed')==='food'?5:6;}
    function show(n,back){
      var steps=document.querySelectorAll('#zf-quiz .zf-step');
      Array.prototype.forEach.call(steps,function(s){s.className='zf-step';});
      var el=document.querySelector('#zf-quiz .zf-step[data-step="'+n+'"]');
      el.className='zf-step zf-cur'+(back?' zf-back':'');
      cur=n;
      var idx=history.length+1, t=total();
      $('zf-count').textContent=ar(idx)+' من '+ar(t);
      $('zf-fill').style.width=Math.round((idx-1)/t*100)+'%';
      $('zf-back').style.visibility=history.length?'visible':'hidden';
    }
    function go(n){history.push(cur);show(n,false);}
    function next(){
      if(cur===1) go(2);
      else if(cur===2) go(3);
      else if(cur===3) go(4);
      else if(cur===4) go(5);
      else if(cur===5){ if(val('zfneed')==='food') finish(); else go(6); }
      else if(cur===6) finish();
    }
    ['zfneed','zfsex','zfact','zfgoal','zfgym'].forEach(function(n){
      Array.prototype.forEach.call(document.querySelectorAll('input[name="'+n+'"]'),function(r){
        r.addEventListener('change',function(){setTimeout(next,260);});
      });
    });
    $('zf-back').addEventListener('click',function(){ if(history.length){show(history.pop(),true);} });

    $('zf-next3').addEventListener('click',function(){
      var age=+$('zf-age').value, ht=+$('zf-ht').value, wt=+$('zf-wt').value, e=$('zf-err');
      if(!age||!ht||!wt){e.textContent="اكتب العمر والطول والوزن عشان نقدر نحسب.";e.className="zf-err zf-on";return;}
      if(age<18){e.textContent="الحاسبة مخصصة لعمر ١٨ سنة فأكثر. لأقل من كذا، المتابعة مع أخصائي أنسب.";e.className="zf-err zf-on";return;}
      if(age>90||ht<130||ht>220||wt<35||wt>250){e.textContent="أحد الأرقام يبدو خارج المدى المتوقع. راجعه وحاول مرة ثانية.";e.className="zf-err zf-on";return;}
      e.className="zf-err"; next();
    });

    function finish(){
      var age=+$('zf-age').value, ht=+$('zf-ht').value, wt=+$('zf-wt').value;
      var need=val('zfneed'), sex=val('zfsex'), act=+val('zfact'), goal=val('zfgoal');
      var gym = need==='food' ? 'body' : val('zfgym');

      var bmr=10*wt+6.25*ht-5*age+(sex==='m'?5:-161);
      var tdee=bmr*act;
      var target = goal==='cut'?tdee*0.80 : goal==='bulk'?tdee*1.12 : tdee;
      var floor = sex==='m'?1600:1400;
      if(target<floor)target=floor;
      if(target>3000)target=3000;
      var plan=STEPS.reduce(function(a,b){return Math.abs(b-target)<Math.abs(a-target)?b:a;});

      var item = need==='food' ? CUSTOM.food : CUSTOM[need][gym];
      var goalTxt={cut:"التنشيف",bulk:"التضخيم",recomp:"إعادة تشكيل الجسم"}[goal];
      var where={gym:"في النادي",weights:"بالأثقال في البيت",body:"بوزن الجسم"}[gym];

      $('zf-cname').textContent=item[0];
      $('zf-cprice').innerHTML = item[3] ? item[2]+" ر.س<s>"+item[3]+" ر.س</s>" : item[2]+" ر.س";
      $('zf-card').href=item[1];

      if(need==='food'){
        $('zf-cdesc').textContent="٧ أيام · ٢٨ وجبة محسوبة على "+ar(plan)+" سعرة والأصناف المفضلة";
        $('zf-picksub').textContent="هدف "+goalTxt+": الجدول يتصمم من الصفر على المعلومات، مو سعرات موحدة.";
      }else if(need==='train'){
        $('zf-cdesc').textContent="برنامج "+where+" · مبني على الهدف والمستوى وعدد الأيام";
        $('zf-picksub').textContent="هدف "+goalTxt+" وتمرين "+where+": التمارين تختار على الحالة الشخصية.";
      }else{
        $('zf-cdesc').textContent="غذاء "+ar(plan)+" سعرة + تمارين "+where+" · الاثنين مفصلين على الحالة";
        $('zf-picksub').textContent="هدف "+goalTxt+": أقوى نتيجة تجي لما الغذاء والتمرين يشتغلون على نفس الهدف.";
      }

      var up=$('zf-up');
      if(need==='train'){var bb=CUSTOM.both[gym];up.innerHTML="<b>أقوى نتيجة؟</b>خذ التغذية والتمارين مع بعض بـ "+bb[2]+" ر.س بدل "+bb[3]+" ر.س: <a href='"+bb[1]+"' target='_blank' rel='noopener'>"+bb[0]+"</a>";up.style.display='block';}
      else up.style.display='none';
      var L=function(a){return "<a href='"+a[1]+"' target='_blank' rel='noopener'>"+a[0]+"</a>";};
      var ready = need==='train' ? L(RGYM[sex][gym])
                : need==='food' ? L(READY[plan])
                : L(READY[plan])+" و"+L(RGYM[sex][gym]);
      $('zf-alt').innerHTML="<b>بداية أخف؟</b>جداول جاهزة بدون تخصيص ولا انتظار، التحميل فوري: "+ready+" بـ ٣٩ ر.س للواحد.";

      $('zf-fill').style.width='100%';
      $('zf-quiz').style.display='none';
      $('zf-result').className="zf-result zf-on";
      // count-up
      var k=$('zf-kcal'), t0=null, dur=900;
      function tick(ts){ if(!t0)t0=ts; var p=Math.min((ts-t0)/dur,1); var e=1-Math.pow(1-p,3); k.textContent=ar(Math.round(plan*e)); if(p<1) requestAnimationFrame(tick); }
      requestAnimationFrame(tick);
      try{$('zf-result').scrollIntoView({behavior:'smooth',block:'start'});}catch(x){}
    }

    $('zf-restart').addEventListener('click',function(){
      $('zf-result').className="zf-result";
      $('zf-quiz').style.display='block';
      Array.prototype.forEach.call(document.querySelectorAll('.zfcalc input[type=radio]'),function(r){r.checked=false;});
      history=[]; show(1,true);
      try{$('zf-quiz').scrollIntoView({behavior:'smooth',block:'center'});}catch(x){}
    });
    show(1,false);
  }
  if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',boot);}else{boot();}
})();

}catch(e){console.error('zfx',e)}}
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
