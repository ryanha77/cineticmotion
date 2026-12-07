document.documentElement.classList.add('js');
// Reload always starts at the top of the page (browser would otherwise restore the old scroll position).
if('scrollRestoration' in history){history.scrollRestoration='manual';}
if(!location.hash){window.scrollTo(0,0);}
document.addEventListener('DOMContentLoaded',function(){
  // Scroll reveal: .reveal elements fade in from below when they enter the viewport.
  var rv=document.querySelectorAll('.reveal');
  if(rv.length){
    if('IntersectionObserver' in window){
      var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.2,rootMargin:'0px 0px -8% 0px'});
      rv.forEach(function(el){io.observe(el);});
    } else { rv.forEach(function(el){el.classList.add('in');}); }
  }

  var h=document.querySelector('.site-header'),t=document.querySelector('.nav-toggle');
  if(t){t.addEventListener('click',function(){var o=h.classList.toggle('open');t.setAttribute('aria-expanded',o);});}

  // Analytics helper: no-op when GA is not configured.
  function track(name,params){if(typeof gtag==='function'){gtag('event',name,params||{});}}
  // Outbound / mail link clicks
  document.querySelectorAll('a[href^="mailto:"],a[href^="http"]').forEach(function(a){
    if(a.host===location.host&&a.protocol!=='mailto:')return;
    a.addEventListener('click',function(){track(a.protocol==='mailto:'?'email_click':'outbound_click',{link_url:a.href});});
  });

  var f=document.querySelector('.contact-form');
  if(f){f.addEventListener('submit',function(e){
    e.preventDefault();
    var page=document.body.className.replace('page-','');
    if(f.action.indexOf('YOUR_FORM_ID')>-1){
      // No form backend configured (GitHub Pages is static): open the visitor's mail client with the form content.
      var fd=new FormData(f),lines=[];
      ['name','company','address','email','phone','subject','message'].forEach(function(k){var v=fd.get(k);if(v)lines.push(k+': '+v);});
      var subj=encodeURIComponent('[cineticmotion.com] '+(fd.get('subject')||'Contact')+' - '+(fd.get('name')||''));
      track('form_submit',{method:'mailto',page:page});
      location.href='mailto:'+f.dataset.mailto+'?subject='+subj+'&body='+encodeURIComponent(lines.join('\n'));
      return;
    }
    var btn=f.querySelector('button[type=submit]'),err=f.querySelector('.form-error'),done=f.parentNode.querySelector('.form-done');
    err.hidden=true;btn.disabled=true;btn.textContent=btn.dataset.sending;
    fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}})
      .then(function(r){if(!r.ok)throw 0;
        f.reset();f.hidden=true;done.hidden=false;
        done.scrollIntoView({behavior:'smooth',block:'center'});done.focus({preventScroll:true});
        track('form_submit',{method:'formspree',page:page});})
      .catch(function(){err.hidden=false;track('form_error',{page:page});})
      .then(function(){btn.disabled=false;btn.textContent=btn.dataset.label;});
  });
  var again=document.querySelector('.form-done .again');
  if(again){again.addEventListener('click',function(){
    var done=again.closest('.form-done');done.hidden=true;f.hidden=false;
    f.scrollIntoView({behavior:'smooth',block:'start'});var first=f.querySelector('input:not([type=hidden]):not([name=_gotcha])');if(first)first.focus({preventScroll:true});
  });}}
});

// Smooth wheel scrolling: the wheel sets a target position and the page eases toward it every frame,
// instead of jumping one notch at a time. Keyboard, scrollbar, touch and anchor links stay native.
(function(){
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches)return;
  var EASE_MS=130;   // larger = floatier, smaller = snappier
  var cur=0,target=0,last=0,raf=0,lastSet=-1;
  function maxY(){return Math.max(0,document.documentElement.scrollHeight-window.innerHeight);}
  // True when the wheel happened over an inner scrollable box (e.g. the contact textarea) that can still scroll that way.
  function innerScrollable(el,dy){
    for(;el&&el!==document.body&&el!==document.documentElement;el=el.parentElement){
      if(el.scrollHeight<=el.clientHeight+1)continue;
      var o=getComputedStyle(el).overflowY;
      if(o!=='auto'&&o!=='scroll'&&el.tagName!=='TEXTAREA')continue;
      if(dy<0?el.scrollTop>0:el.scrollTop+el.clientHeight<el.scrollHeight-1)return true;
    }
    return false;
  }
  function frame(now){
    var dt=Math.min(50,now-last);last=now;
    // Something else moved the page (scrollbar drag, keyboard, anchor link): hand control back.
    if(lastSet>=0&&Math.abs(window.scrollY-lastSet)>2){raf=0;lastSet=-1;return;}
    cur+=(target-cur)*(1-Math.exp(-dt/EASE_MS));
    if(Math.abs(target-cur)<.5)cur=target;
    window.scrollTo({top:cur,behavior:'instant'});   // 'instant' bypasses html{scroll-behavior:smooth}
    lastSet=window.scrollY;
    if(cur===target){raf=0;lastSet=-1;return;}
    raf=requestAnimationFrame(frame);
  }
  window.addEventListener('wheel',function(e){
    if(e.defaultPrevented||e.ctrlKey||e.metaKey||e.shiftKey)return;          // pinch-zoom / horizontal intent
    if(Math.abs(e.deltaX)>Math.abs(e.deltaY))return;
    if(innerScrollable(e.target,e.deltaY))return;
    var dy=e.deltaY*(e.deltaMode===1?40:e.deltaMode===2?window.innerHeight:1);
    e.preventDefault();
    if(!raf){cur=target=window.scrollY;}
    target=Math.max(0,Math.min(maxY(),target+dy));
    if(!raf){last=performance.now();lastSet=-1;raf=requestAnimationFrame(frame);}
  },{passive:false});
})();
