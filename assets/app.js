/* Ocean Paradise — concept 6 · motion */
(function(){
  const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hasG=typeof gsap!=='undefined'&&typeof ScrollTrigger!=='undefined';
  const desk=()=>innerWidth>820;
  let lenis=null;
  /* ---------------- booking engine link ---------------- */
  const BOOK='https://oceanparadiseresort.securedreservations.com/reservation';
  const DEST='b1db78f5-aef0-4466-85e4-6e8c0e88501f', PROP='UI-0480660';
  const iso=d=>{const z=n=>String(n).padStart(2,'0');return d.getFullYear()+'-'+z(d.getMonth()+1)+'-'+z(d.getDate())};
  const addDays=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x};
  function defaults(){const ci=addDays(new Date(),14);return {ci:iso(ci),co:iso(addDays(ci,4)),ad:2,ages:[]}}
  function state(){try{const s=JSON.parse(sessionStorage.getItem('opr_book')||'null');if(s&&s.ci>=iso(new Date()))return s}catch(e){}return defaults()}
  function bookURL(s){
    const guest='[ac1='+s.ad+',cc1='+s.ages.length+',ca1=['+s.ages.join(',')+']]';
    return BOOK+'?desttype=2&checkInDate='+s.ci+'&checkOutDate='+s.co+'&guest='+encodeURIComponent(guest)+'&destid='+DEST+'&propCode='+PROP;
  }
  window.oprBookURL=()=>bookURL(state());
  document.addEventListener('click',e=>{
    const b=e.target.closest('[data-book]');if(!b)return;
    e.preventDefault();location.href=bookURL(state());
  });
  $$('form.bookform').forEach(f=>{
    const ci=$('[name=ci]',f),co=$('[name=co]',f),ad=$('[name=ad]',f),ch=$('[name=ch]',f),ages=$('.ages',f),agesIn=$('.ages-in',f);
    const s=state();ci.value=s.ci;co.value=s.co;ad.value=s.ad;ch.value=s.ages.length;
    ci.min=iso(new Date());co.min=iso(addDays(new Date(),1));
    function drawAges(){
      const n=+ch.value,cur=$$('select',agesIn).map(x=>x.value);
      agesIn.innerHTML='';for(let i=0;i<n;i++){const sel=document.createElement('select');sel.setAttribute('aria-label','Age of child '+(i+1));for(let a=0;a<=17;a++){const o=document.createElement('option');o.value=a;o.textContent=a===0?'Under 1':a+' yrs';sel.appendChild(o)}sel.value=cur[i]||(s.ages[i]??5);agesIn.appendChild(sel)}
      ages.classList.toggle('show',n>0);
    }
    drawAges();ch.addEventListener('change',drawAges);
    ci.addEventListener('change',()=>{if(co.value<=ci.value)co.value=iso(addDays(new Date(ci.value),3));co.min=iso(addDays(new Date(ci.value),1))});
    f.addEventListener('submit',e=>{
      e.preventDefault();
      const st={ci:ci.value,co:co.value>ci.value?co.value:iso(addDays(new Date(ci.value),1)),ad:+ad.value,ages:$$('select',agesIn).map(x=>+x.value)};
      try{sessionStorage.setItem('opr_book',JSON.stringify(st))}catch(err){}
      location.href=bookURL(st);
    });
  });


  /* split characters */
  $$('[data-chars]').forEach(el=>{$$('.ln>span',el).concat(el.querySelector('.ln')?[]:[el]).forEach(t=>{
    const walk=n=>[...n.childNodes].forEach(ch=>{if(ch.nodeType===3){const f=document.createDocumentFragment();[...ch.textContent].forEach(c=>{if(c===' '){f.appendChild(document.createTextNode(' '));return}const s=document.createElement('span');s.className='c';s.textContent=c;f.appendChild(s)});ch.replaceWith(f)}else if(ch.nodeType===1&&!ch.classList.contains('sc'))walk(ch)});walk(t)});el.classList.add('ch-split')});

  /* menu */
  const menu=$('#menu');
  $$('[data-menu]').forEach(b=>b.addEventListener('click',()=>{menu.classList.add('open');lenis&&lenis.stop()}));
  $$('#menu .x').forEach(b=>b.addEventListener('click',()=>{menu.classList.remove('open');lenis&&lenis.start()}));
  addEventListener('keydown',e=>{if(e.key==='Escape'){menu.classList.remove('open');lenis&&lenis.start()}});
  $$('#menu a.m').forEach((a,i)=>{a.style.transitionDelay=(.25+i*.06)+'s';a.addEventListener('mouseenter',()=>$$('#menu .r>img').forEach((m,k)=>m.classList.toggle('on',k===i)))});

  /* page transitions via loader */
  const ld=$('#ld');
  document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||a.target==='_blank')return;const h=a.getAttribute('href')||'';
    if(!/\.html(#.*)?$/.test(h)||/^(https?|mailto|tel):/.test(h)||reduce||!ld)return;e.preventDefault();ld.classList.remove('off');setTimeout(()=>location.href=h,900)});
  addEventListener('pageshow',e=>{if(e.persisted&&ld)ld.classList.add('off')});

  /* hero video + day/night */
  const hero=$('.hero');
  if(hero){const v=$('video',hero);if(v){v.muted=true;const play=()=>{if(v.paused&&!hero.classList.contains('is-night')){const p=v.play();p&&p.catch(()=>{})}};play();['pointermove','scroll','touchstart','click'].forEach(ev=>addEventListener(ev,play,{passive:true}))}
    $$('.dn button',hero).forEach(b=>b.addEventListener('click',()=>{const n=b.dataset.m==='night';hero.classList.toggle('is-night',n);$$('.dn button',hero).forEach(x=>x.classList.toggle('on',x===b));if(v){n?v.pause():v.play().catch(()=>{})}}))}

  /* reasons (index by scroll) */
  const rs=$('.rs');
  function setReason(i){if(!rs)return;const n=+rs.style.getPropertyValue('--n');$$('.bigt h2',rs).forEach((h,k)=>h.classList.toggle('on',k===i));$$('.fr img',rs).forEach((h,k)=>h.classList.toggle('on',k===i));$$('.tx p',rs).forEach((h,k)=>h.classList.toggle('on',k===i));
    $('.pg .a',rs).textContent=i+1;$('.pg i b',rs).style.width=((i+1)/n*100)+'%'}
  setReason(0);
  if(rs)addEventListener('scroll',()=>{const r=rs.getBoundingClientRect(),n=+rs.style.getPropertyValue('--n');const p=Math.min(.999,Math.max(0,-r.top/(r.height-innerHeight)));setReason(Math.floor(p*n))},{passive:true});

  /* rooms slider */
  $$('.rooms').forEach(s=>{const ims=$$('.ph img',s),nm=$$('.name h2',s),inf=$$('.info',s),rt=$$('.rt',s);let i=0;const n=ims.length;
    const go=k=>{i=(k+n)%n;[ims,nm,inf,rt].forEach(L=>L.forEach((x,j)=>{x.classList.toggle('on',j===i);if(x.tagName==='DIV')x.style.display=j===i?'':'none'}));$('.pg .a',s).textContent=i+1;
      if(hasG&&!reduce){gsap.fromTo($$('.c',nm[i]),{yPercent:110},{yPercent:0,stagger:.025,duration:.9,ease:'expo.out'})}};
    $('.prev',s).onclick=()=>go(i-1);$('.next',s).onclick=()=>go(i+1);go(0)});

  /* gated hover list */
  $$('.gated').forEach(g=>{const as=$$('.list a',g),ims=$$('img.bg',g);const go=i=>{as.forEach((a,k)=>a.classList.toggle('on',k===i));ims.forEach((m,k)=>m.classList.toggle('on',k===i))};as.forEach((a,i)=>a.addEventListener('mouseenter',()=>go(i)));go(0)});

  /* lightbox / drag strip / filters / forms / reveals */
  const lb=$('#lb');let L=[],li=0;const show=()=>{$('img',lb).src=L[li].currentSrc||L[li].src;$('.c',lb).textContent=(li+1)+' / '+L.length};
  document.addEventListener('click',e=>{const t=e.target.closest('[data-lb]');if(!t||!lb)return;if(t.closest('.strip')&&t.closest('.strip').dataset.moved==='1')return;const g=t.closest('[data-lb-group]')||t;L=$$('img',g).filter(x=>!x.closest('.hide'));li=Math.max(0,L.indexOf($('img',t)));show();lb.classList.add('open');lenis&&lenis.stop()});
  if(lb){const cl=()=>{lb.classList.remove('open');lenis&&lenis.start()};$('.x',lb).onclick=cl;$('.p',lb).onclick=()=>{li=(li-1+L.length)%L.length;show()};$('.n',lb).onclick=()=>{li=(li+1)%L.length;show()};lb.addEventListener('click',e=>{if(e.target===lb)cl()});addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')cl();if(e.key==='ArrowLeft')$('.p',lb).click();if(e.key==='ArrowRight')$('.n',lb).click()})}
  $$('.strip').forEach(s=>{s.setAttribute('data-lenis-prevent-horizontal','');let d=false,sx=0,sl=0;s.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;d=true;sx=e.clientX;sl=s.scrollLeft;s.dataset.moved='0'});addEventListener('pointermove',e=>{if(!d)return;const dx=e.clientX-sx;if(Math.abs(dx)>5)s.dataset.moved='1';s.scrollLeft=sl-dx});addEventListener('pointerup',()=>{if(d){d=false;setTimeout(()=>s.dataset.moved='0',40)}})});
  $$('.filters button').forEach(b=>b.addEventListener('click',()=>{$$('.filters button').forEach(x=>x.classList.toggle('on',x===b));const f=b.dataset.f;$$('.masonry figure').forEach(g=>g.classList.toggle('hide',f!=='all'&&g.dataset.cat!==f));hasG&&ScrollTrigger.refresh()}));
  $$('form.form').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();f.classList.add('sent')}));
  const rio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rio.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});$$('.rv').forEach(x=>rio.observe(x));

  /* rail progress + section counter */
  const secs=$$('[data-sec]'),cnt=$('.rail .cnt'),bar=$('.rail .bar i');
  addEventListener('scroll',()=>{const h=document.documentElement.scrollHeight-innerHeight;if(bar)bar.style.height=(h>0?scrollY/h*100:0)+'%';let k=0;secs.forEach((s,i)=>{if(s.getBoundingClientRect().top<innerHeight*.5)k=i});if(cnt)cnt.textContent=String(k+1).padStart(2,'0')+' / '+String(secs.length).padStart(2,'0')},{passive:true});
  dispatchEvent(new Event('scroll'));

  /* loader */
  let introDone=false;
  function intro(){
    if(introDone)return;introDone=true;
    if(!ld){heroIn();return}
    const n=$('.n',ld);const finish=()=>{ld.classList.add('off');heroIn()};
    if(reduce||!n){finish();return}
    const first=!sessionStorage.getItem('opr6');try{sessionStorage.setItem('opr6','1')}catch(e){}
    if(!first){n.textContent='';setTimeout(finish,250);return}
    const t0=performance.now();(function st(t){const p=Math.min(1,(t-t0)/1400);n.textContent=String(Math.round(p*100)).padStart(3,'0');if(p<1)requestAnimationFrame(st);else setTimeout(finish,200)})(t0);
  }
  function heroIn(){if(!hasG||reduce)return;
    gsap.from('.hero h1 .c, .ihero h1 .c',{yPercent:110,duration:1.4,stagger:.035,ease:'expo.out',delay:.35});
    gsap.from('.hero .sc, .ihero .sc',{opacity:0,y:30,duration:1.6,ease:'power3.out',delay:.9});
    gsap.from('.hero .mid>*, .ihero .crumb, .ihero .lead',{opacity:0,y:20,duration:1.2,stagger:.1,ease:'power3.out',delay:1.1});
    gsap.from('.hero .pic, .ihero .pic',{scale:1.18,duration:2.6,ease:'expo.out',delay:.2})}

  if(!hasG||reduce){addEventListener('load',intro);setTimeout(intro,1500);return}
  gsap.registerPlugin(ScrollTrigger);
  if(typeof Lenis!=='undefined'){lenis=new Lenis({lerp:.07,smoothWheel:true,wheelMultiplier:.9});lenis.on('scroll',ScrollTrigger.update);gsap.ticker.add(t=>lenis.raf(t*1000));gsap.ticker.lagSmoothing(0)}
  const mm=gsap.matchMedia();

  // HERO: title rises away, picture settles, hotspots + circle appear
  if(hero){const tl=gsap.timeline({scrollTrigger:{trigger:hero,start:'top top',end:'bottom bottom',scrub:1,onUpdate:s=>hero.classList.toggle('hots',s.progress>.45)}});
    tl.to('.hero .ttl',{yPercent:-70,opacity:0,ease:'none',duration:.4},0).to('.hero .mid',{opacity:0,y:-60,ease:'none',duration:.3},0)
      .fromTo('.hero .pic',{scale:1.12},{scale:1,ease:'none',duration:.6},0).to('.hero .circ',{opacity:1,duration:.2},.45)}
  // inner hero: title away, picture frames in
  $$('.ihero').forEach(h=>{const tl=gsap.timeline({scrollTrigger:{trigger:h,start:'top top',end:'bottom bottom',scrub:1}});
    tl.to($('.ttl',h),{yPercent:-60,opacity:0,ease:'none'},0).fromTo($('.pic',h),{clipPath:'inset(0% 0% 0% 0%)'},{clipPath:'inset(10% 12% 10% 12%)',ease:'none'},0).to($$('.crumb,.lead',h),{opacity:0,ease:'none',duration:.4},0)});
  // ARC: curved text sweeps in, line grows
  $$('.arc').forEach(a=>{const tp=$('textPath',a);const tl=gsap.timeline({scrollTrigger:{trigger:a,start:'top bottom',end:'top top',scrub:1}});
    tl.fromTo(tp,{attr:{startOffset:'95%'}},{attr:{startOffset:'50%'},ease:'none'},0).fromTo($('.vl',a),{scaleY:0},{scaleY:1,ease:'none'},0).fromTo($('.ctr',a),{y:120,opacity:0},{y:0,opacity:1,ease:'none',duration:.4},0)});
  // char reveals on scroll
  $$('[data-chars]').forEach(el=>{if(el.closest('.hero,.ihero,.rooms,.rs'))return;gsap.from($$('.c',el),{yPercent:110,opacity:0,duration:1.1,stagger:.02,ease:'expo.out',scrollTrigger:{trigger:el,start:'top 85%'}})});
  $$('[data-lines]').forEach(el=>gsap.from($$('.ln>span',el),{yPercent:110,duration:1.3,stagger:.08,ease:'expo.out',scrollTrigger:{trigger:el,start:'top 85%'}}));
  // parallax
  $$('.bleed img, .arch img').forEach(im=>gsap.fromTo(im,{yPercent:-8},{yPercent:8,ease:'none',scrollTrigger:{trigger:im.parentElement,start:'top bottom',end:'bottom top',scrub:true}}));
  $$('.detail .p1 img, .detail .p2 img, .duo .im img').forEach(im=>gsap.fromTo(im,{yPercent:-8},{yPercent:0,ease:'none',scrollTrigger:{trigger:im.parentElement,start:'top bottom',end:'bottom top',scrub:true}}));
  $$('.bloom').forEach((b,i)=>gsap.fromTo(b,{y:i%2?140:-60,rotate:i%2?8:-6},{y:i%2?-80:120,rotate:0,ease:'none',scrollTrigger:{trigger:b.parentElement,start:'top bottom',end:'bottom top',scrub:true}}));
  $$('.detail .blk').forEach(b=>gsap.from(b,{scaleX:0,transformOrigin:'left',duration:1.6,ease:'expo.out',scrollTrigger:{trigger:b,start:'top 80%'}}));
  // PLACE: picture wipes in, letters stagger, route draws
  mm.add('(min-width: 821px)',()=>{
    $$('.place').forEach(p=>{const path=$('.route path',p);const L=path.getTotalLength();path.style.strokeDasharray=L;
      const tl=gsap.timeline({scrollTrigger:{trigger:p,start:'top top',end:'bottom bottom',scrub:1}});
      tl.to($('.pic',p),{clipPath:'inset(0 0% 0 0)',ease:'none',duration:.35},0).from($$('.word .c',p),{yPercent:120,opacity:0,stagger:.02,ease:'none',duration:.35},.05)
        .fromTo($('.flower',p),{yPercent:60},{yPercent:-10,ease:'none',duration:.6},.1).fromTo(path,{strokeDashoffset:L},{strokeDashoffset:0,ease:'none',duration:.4},.45)
        .from($$('.route .pt',p),{opacity:0,y:10,stagger:.05,ease:'none',duration:.2},.55).from($('.cta',p),{scale:.6,opacity:0,ease:'none',duration:.2},.7)});
    // PANORAMA pinned horizontal pan
    $$('.pano').forEach(p=>{const im=$('img',p);gsap.to(im,{x:()=>Math.min(0,-(im.offsetWidth-innerWidth)),ease:'none',scrollTrigger:{trigger:p,start:'top top',end:()=>'+='+innerHeight*1.4,pin:true,scrub:1,invalidateOnRefresh:true}})});
    // COLLAGE spread
    $$('.collage').forEach(c=>{const tl=gsap.timeline({scrollTrigger:{trigger:c,start:'top bottom',end:'bottom bottom',scrub:1}});
      tl.fromTo($('.f1',c),{x:'14vw',y:'20vh'},{x:0,y:0,ease:'none'},0).fromTo($('.f2',c),{x:'-12vw',y:'34vh'},{x:0,y:0,ease:'none'},0)
        .fromTo($('.fb1',c),{x:'-20vw'},{x:0,ease:'none'},0).fromTo($('.fb2',c),{x:'20vw'},{x:0,ease:'none'},0).from($('.q',c),{opacity:0,y:60,ease:'none',duration:.4},.5)});
  });
  mm.add('(max-width: 820px)',()=>{$$('.route path').forEach(p=>{p.style.strokeDasharray='none'})});
  $$('.climate .bar i').forEach((b,i)=>gsap.from(b,{scaleY:0,duration:1.3,delay:i*.04,ease:'expo.out',scrollTrigger:{trigger:'.climate',start:'top 82%'}}));
  addEventListener('load',()=>ScrollTrigger.refresh());
  document.readyState==='complete'?intro():addEventListener('load',intro);setTimeout(intro,3500);
})();
