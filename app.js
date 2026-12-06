/* ============================================================
   PRATISHTHA DIGITAL SOLUTIONS — Interactions
   Xentrox-style vanilla motion system:
   IO reveals · scroll-text · decode wordmark · particles ·
   stack-lock cards · expo counters · AI chatbot
   ============================================================ */
(function(){
'use strict';
const $=(s,c=document)=>c.querySelector(s);
const $$=(s,c=document)=>[...c.querySelectorAll(s)];
const reduced=window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- Page loaded (hero intro) ---------- */
window.addEventListener('DOMContentLoaded',()=>{
  document.body.classList.add('loaded');
  initLanguage();
  initPlanPreselect();
});

/* ---------- Language switcher (static EN / HI / MR pages) ---------- */
function initLanguage(){
  const select=$('#langSelect');
  if(!select)return;
  const match=location.pathname.match(/\.(hi|mr)\.html$/);
  const current=match?match[1]:'en';
  select.value=current;
  select.addEventListener('change',()=>{
    const lang=select.value;
    const enPath=location.pathname.replace(/\.(hi|mr)\.html$/,'.html');
    location.href=lang==='en'?enPath:enPath.replace(/\.html$/,'.'+lang+'.html');
  });
}

/* ---------- Pre-select package from pricing CTA ---------- */
function initPlanPreselect(){
  const service=$('#fService');
  if(!service)return;
  const plan=new URLSearchParams(location.search).get('plan');
  if(plan)service.value=plan;
}

/* ---------- Header scroll state ---------- */
const header=$('#siteHeader'),toTop=$('#toTop');
const onScroll=()=>{
  header.classList.toggle('scrolled',window.scrollY>30);
  toTop.classList.toggle('show',window.scrollY>600);
};
window.addEventListener('scroll',onScroll,{passive:true});onScroll();
toTop.addEventListener('click',()=>window.scrollTo({top:0,behavior:'smooth'}));

/* ---------- Mobile menu ---------- */
const burger=$('#hamburger'),mMenu=$('#mobileMenu');
burger.addEventListener('click',()=>{burger.classList.toggle('open');mMenu.classList.toggle('open');});
$$('#mobileMenu a').forEach(a=>a.addEventListener('click',()=>{burger.classList.remove('open');mMenu.classList.remove('open');}));

/* ---------- Active nav link ---------- */
const path=window.location.pathname.split('/').pop()||'index.html';
$$('nav.main-nav a').forEach(a=>{
  const href=a.getAttribute('href');
  if(href===path||(path===''&&href==='index.html'))a.classList.add('active');
});

/* ---------- Smooth anchors ---------- */
$$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{
  const id=a.getAttribute('href');
  if(id.length>1){const t=$(id);if(t){e.preventDefault();t.scrollIntoView({behavior:'smooth'});}}
}));

/* ============================================================
   SCROLL REVEAL (IntersectionObserver — Xentrox spec)
   ============================================================ */
const io=new IntersectionObserver(entries=>{
  entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('visible');io.unobserve(e.target);}});
},{threshold:.15,rootMargin:'0px 0px -40px 0px'});
$$('.reveal,.reveal-left,.reveal-right,.reveal-scale').forEach(el=>io.observe(el));

/* ============================================================
   SCROLL TEXT — text-through-space effect
   ============================================================ */
function initScrollText(){
  const lines=$$('.scroll-text-line');
  if(!lines.length||reduced)return;
  let ticking=false;
  function onScroll(){
    if(ticking)return;ticking=true;
    requestAnimationFrame(()=>{
      const vh=window.innerHeight;
      lines.forEach(line=>{
        const rect=line.getBoundingClientRect();
        const center=rect.top+rect.height/2;
        const distance=Math.abs(center-vh/2);
        const threshold=vh*0.35;
        if(distance<threshold){
          line.classList.add('active');
          const progress=1-(distance/threshold);
          const eased=progress*progress*(3-2*progress); /* smoothstep */
          line.style.transform=`translateY(${(1-eased)*-40}px)`;
        }else{
          line.classList.remove('active');
          line.style.transform='';
        }
      });
      ticking=false;
    });
  }
  window.addEventListener('scroll',onScroll,{passive:true});
  onScroll();
}
initScrollText();

/* ============================================================
   DECODE WORDMARK — scramble then lock in
   ============================================================ */
function initDecode(){
  const el=$('#decodeWord');
  /* Indic scripts use joined glyphs: never split/scramble them character by character. */
  if(!el||reduced||document.documentElement.lang!=='en')return;
  const SCRAMBLE='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#$%&<>/';
  const target=el.dataset.text||el.textContent;
  const chars=target.split('');
  el.innerHTML=chars.map(()=>'<span class="ch">?</span>').join('');
  const spans=[...el.querySelectorAll('.ch')];
  let frame=0;const total=28;
  const timer=setInterval(()=>{
    frame+=1;
    spans.forEach((s,idx)=>{
      const unlockAt=8+idx*3;
      if(frame<unlockAt){
        s.textContent=SCRAMBLE[Math.floor(Math.random()*SCRAMBLE.length)];
        s.style.color=frame%2?'#E4570A':'#C9972E';
      }else{
        s.textContent=chars[idx];
        s.style.color='';
      }
    });
    if(frame>=total){
      clearInterval(timer);
      el.classList.add('glow-text');
    }
  },45);
}
initDecode();

/* ============================================================
   ATMOSPHERIC PARTICLE CANVAS (hero)
   ============================================================ */
function initParticles(){
  const canvas=$('#heroParticles');
  if(!canvas||reduced)return;
  const ctx=canvas.getContext('2d');
  let w,h,particles=[],running=true;
  const COLORS=['rgba(228,87,10,','rgba(201,151,46,','rgba(11,31,51,'];
  function resize(){
    const parent=canvas.parentElement;
    w=canvas.width=parent.clientWidth;
    h=canvas.height=parent.clientHeight;
  }
  function create(){
    const count=window.innerWidth<768?26:55;
    particles=Array.from({length:count},()=>({
      x:Math.random()*w,y:Math.random()*h,
      r:Math.random()*2.2+0.6,
      vx:(Math.random()-.5)*.35,vy:(Math.random()-.5)*.35-.12,
      c:COLORS[Math.floor(Math.random()*COLORS.length)],
      a:Math.random()*.3+.1
    }));
  }
  function draw(){
    if(running){
      ctx.clearRect(0,0,w,h);
      particles.forEach(p=>{
        p.x+=p.vx;p.y+=p.vy;
        if(p.x<0)p.x=w;if(p.x>w)p.x=0;if(p.y<0)p.y=h;if(p.y>h)p.y=0;
        ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
        ctx.fillStyle=p.c+p.a+')';ctx.fill();
      });
    }
    requestAnimationFrame(draw);
  }
  new IntersectionObserver(e=>{running=e[0].isIntersecting;}).observe(canvas.parentElement);
  resize();create();draw();
  window.addEventListener('resize',()=>{resize();create();});
}
initParticles();

/* ============================================================
   STACK LOCK — sticky stacking cards with smoothstep scaling
   ============================================================ */
function initStackLock(){
  const cards=$$('.stack-wrap .big-card');
  if(!cards.length||reduced||window.innerWidth<900)return;
  let ticking=false;
  function onScroll(){
    if(ticking)return;ticking=true;
    requestAnimationFrame(()=>{
      const vh=window.innerHeight;
      cards.forEach((card,i)=>{
        const next=cards[i+1];
        if(!next)return;
        const nextRect=next.getBoundingClientRect();
        const stickyTop=parseFloat(getComputedStyle(card).top)||100;
        let p=(vh-nextRect.top)/(vh-stickyTop);
        p=Math.max(0,Math.min(1,p));
        const eased=p*p*(3-2*p);
        card.style.transform=`scale(${1-eased*0.045})`;
        card.style.filter=`brightness(${1-eased*0.1})`;
      });
      ticking=false;
    });
  }
  window.addEventListener('scroll',onScroll,{passive:true});
  onScroll();
}
initStackLock();

/* ============================================================
   ANIMATED COUNTERS (easeOutExpo)
   ============================================================ */
const easeOutExpo=t=>t>=1?1:1-Math.pow(2,-10*t);
function animateCounter(el){
  const target=parseFloat(el.dataset.count),dur=1800,start=performance.now();
  const step=now=>{
    const p=Math.min((now-start)/dur,1);
    el.textContent=Math.round(target*easeOutExpo(p));
    if(p<1)requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}
const cio=new IntersectionObserver(entries=>{
  entries.forEach(e=>{if(e.isIntersecting){animateCounter(e.target);cio.unobserve(e.target);}});
},{threshold:.5});
$$('[data-count]').forEach(el=>cio.observe(el));

/* ---------- FAQ accordion ---------- */
$$('.faq-item').forEach(item=>{
  const q=$('.faq-q',item),a=$('.faq-a',item);
  q.addEventListener('click',()=>{
    const open=item.classList.contains('open');
    $$('.faq-item.open').forEach(o=>{o.classList.remove('open');$('.faq-a',o).style.maxHeight='0';});
    if(!open){item.classList.add('open');a.style.maxHeight=a.scrollHeight+'px';}
  });
});

/* ---------- Contact form -> WhatsApp ---------- */
const form=$('#enquiryForm');
if(form){
  form.addEventListener('submit',e=>{
    e.preventDefault();
    const name=$('#fName').value.trim(),phone=$('#fPhone').value.trim(),
          serviceEl=$('#fService'),
          svc=serviceEl.options[serviceEl.selectedIndex].text,
          msg=$('#fMsg').value.trim();
    const text=`Hello Pratishtha Digital Solutions!%0A%0AName: ${encodeURIComponent(name)}%0APhone: ${encodeURIComponent(phone)}%0AService Needed: ${encodeURIComponent(svc)}%0AMessage: ${encodeURIComponent(msg||'—')}`;
    window.open(`https://wa.me/919420250546?text=${text}`,'_blank');
  });
}

/* ============================================================
   PRATH — AI Assistant Chatbot (smart rule-based brain)
   ============================================================ */
const WA='https://wa.me/919420250546';
const chatFab=$('#chatFab'),chatPanel=$('#chatPanel'),chatBody=$('#chatBody'),
      chatInput=$('#chatInput'),chatSend=$('#chatSend'),chips=$('#chips');

const BRAIN=[
 {k:['price','pricing','cost','charge','rate','kitna','how much','package','₹','rs','budget'],
  r:`Here are our starting prices:<br>• <b>Google Business Profile Setup</b> — ₹999 (one-time)<br>• <b>Business Website</b> — ₹4,999 (one-time)<br>• <b>Social Media Management</b> — ₹1,999/month<br>• <b>Ads Management</b> — ₹2,999/month<br><br>Video editing, design & branding are quoted per project. Want a free quote? <a href="${WA}" target="_blank">Chat on WhatsApp</a>.`},
 {k:['service','services','what do you do','offer','kaunsi service','work'],
  r:`We are a <b>full digital agency</b>. Our services:<br>• Video Editing & Reels<br>• Graphic Design & Branding<br>• Websites & Landing Pages<br>• Google Business Profile & Local SEO<br>• Social Media Management<br>• Google & Meta Ads<br>• Photography & Shoots<br>• WhatsApp Marketing<br><br>See full details on our <a href="services.html">Services page</a>.`},
 {k:['video','reel','editing','shoot','film'],
  r:`Yes! We do <b>professional video editing</b> — Reels, Shorts, YouTube videos, ads & event films with color grading, captions, trending audio & smooth transitions.<br><br>Send us your raw footage on WhatsApp and we will share a quote: <a href="${WA}" target="_blank">Chat now</a>.`},
 {k:['design','graphic','logo','branding','poster','creative','banner'],
  r:`Our <b>design team</b> creates logos, brand identity, posters, social media creatives, brochures, banners & print designs — all print-ready and on-brand.<br><br>Want samples? <a href="work.html">See our work</a> or <a href="${WA}" target="_blank">ask on WhatsApp</a>.`},
 {k:['website','web','site','landing','development'],
  r:`We build <b>fast, mobile-friendly business websites</b> starting at <b>₹4,999</b> — with SEO setup, WhatsApp button, Google Maps & enquiry forms.<br><br>Domain & hosting are separate (we guide you). <a href="pricing.html">See pricing</a>.`},
 {k:['google','gbp','maps','review','local seo','ranking','rank'],
  r:`We specialise in <b>Google Business Profile</b> — setup, optimisation, review growth & Maps ranking so customers find you first when they search.<br><br>GBP setup starts at <b>₹999</b>. <a href="services.html#gbp">Learn more</a>.`},
 {k:['social','instagram','facebook','reel','post','content'],
  r:`Our <b>social media management</b> (₹1,999/month) includes page optimisation, content planning, creatives, captions & posting — so your brand stays active and grows.<br><br>We also make <b>Reels & short videos</b> for extra reach.`},
 {k:['ads','advertise','meta','google ads','lead','campaign'],
  r:`We run <b>Google Ads & Meta (Facebook/Instagram) Ads</b> for leads & sales. Management starts at <b>₹2,999/month</b> — ad budget is separate and paid by you directly to Google/Meta.<br><br><a href="${WA}" target="_blank">Get a free ad plan on WhatsApp</a>.`},
 {k:['contact','call','phone','number','email','reach','talk','human'],
  r:`You can reach us directly:<br>• WhatsApp / Call: <b>+91 94202 50546</b><br>• Founder: <b>+91 70584 84880</b><br>• Email: <b>pratishthadigitalofficial@gmail.com</b><br><br>Or <a href="${WA}" target="_blank">start a WhatsApp chat</a> — we usually reply within a few hours.`},
 {k:['where','location','address','city','office','aurangabad','sambhajinagar','maharashtra'],
  r:`We are based in <b>Chhatrapati Sambhajinagar (Aurangabad), Maharashtra</b> and work with clients across India — online, so distance doesn't matter.`},
 {k:['time','long','days','deliver','urgent','fast'],
  r:`Timelines depend on the project: websites usually take <b>5–7 days</b>, designs <b>2–3 days</b>, video editing <b>3–5 days</b>. Need it urgent? Tell us on <a href="${WA}" target="_blank">WhatsApp</a> — we will try our best.`},
 {k:['founder','owner','who are you','about','company','pratishtha'],
  r:`<b>Pratishtha Digital Solutions</b> — "Building Reputation. Creating Impact." Founded by <b>Arjunkumar S. Udawant</b>, we help businesses build a strong, trusted digital presence across Google, social media & the web.<br><br>More on our <a href="about.html">About page</a>.`},
 {k:['hi','hello','hey','namaste','namaskar','hii'],
  r:`Hello! Welcome to <b>Pratishtha Digital Solutions</b>. I can help you with <b>services, pricing, timelines</b> or connecting you to our team.<br><br>What would you like to know?`},
 {k:['thank','thanks','dhanyavaad','shukriya'],
  r:`You're most welcome! If you need anything else — or want to start a project — just <a href="${WA}" target="_blank">message us on WhatsApp</a>. Have a great day!`},
 {k:['internship','job','work with','freelance','career','join'],
  r:`We offer <b>work-based freelance opportunities</b> for students & individuals (client coordination, social media support, lead generation, content help). It's not a fixed-salary role — payment is strictly work-based.<br><br>Interested? <a href="${WA}" target="_blank">Apply on WhatsApp</a>.`},
];
const FALLBACK=`I can help with <b>services, pricing, timelines, location</b> or contact details. Could you tell me a bit more?<br><br>For anything urgent, our team is on <a href="${WA}" target="_blank">WhatsApp: +91 94202 50546</a>.`;

/* ---------- Localised chatbot content ---------- */
const PAGE_LANG=(document.documentElement.lang||'en').slice(0,2);
const CHAT_I18N=(window.PRATH_CHAT||{})[PAGE_LANG];
let activeFallback=FALLBACK;
let welcomeMessage=`Hi there! I'm <b>Prath</b>, the AI assistant of Pratishtha Digital Solutions.<br><br>Ask me about <b>services, pricing, timelines</b> — or tap a topic below.`;
function localizeChatLinks(html){
  if(PAGE_LANG==='en')return html;
  return html.replace(/href="([^"]+\.html)(#[^"]*)?"/g,(m,path,hash)=>`href="${path.replace(/\.html$/,'.'+PAGE_LANG+'.html')}"${hash||''}`);
}
if(CHAT_I18N){
  if(Array.isArray(CHAT_I18N.responses)){
    CHAT_I18N.responses.forEach((r,i)=>{if(BRAIN[i]&&r)BRAIN[i].r=localizeChatLinks(r);});
  }
  if(Array.isArray(CHAT_I18N.keywords)){
    CHAT_I18N.keywords.forEach((list,i)=>{if(BRAIN[i]&&Array.isArray(list))BRAIN[i].k=BRAIN[i].k.concat(list);});
  }
  if(CHAT_I18N.fallback)activeFallback=localizeChatLinks(CHAT_I18N.fallback);
  if(CHAT_I18N.welcome)welcomeMessage=CHAT_I18N.welcome;
}

function addMsg(html,who){
  const d=document.createElement('div');d.className='msg '+who;d.innerHTML=html;
  chatBody.appendChild(d);chatBody.scrollTop=chatBody.scrollHeight;return d;
}
function botReply(userText){
  const t=userText.toLowerCase();
  const hit=BRAIN.find(b=>b.k.some(k=>t.includes(k)));
  const typing=document.createElement('div');typing.className='typing';
  typing.innerHTML='<i></i><i></i><i></i>';chatBody.appendChild(typing);
  chatBody.scrollTop=chatBody.scrollHeight;
  setTimeout(()=>{typing.remove();addMsg(hit?hit.r:activeFallback,'bot');},900+Math.random()*500);
}
function sendUser(text,displayText){
  if(!text.trim())return;
  addMsg((displayText||text).replace(/</g,'&lt;'),'user');chatInput.value='';botReply(text);
}
chatFab.addEventListener('click',()=>{
  chatPanel.classList.toggle('open');
  if(chatPanel.classList.contains('open')&&!chatBody.children.length){
    setTimeout(()=>addMsg(welcomeMessage,'bot'),350);
  }
  if(chatPanel.classList.contains('open'))setTimeout(()=>chatInput.focus(),400);
});
$('#chatClose').addEventListener('click',()=>chatPanel.classList.remove('open'));
chatSend.addEventListener('click',()=>sendUser(chatInput.value));
chatInput.addEventListener('keydown',e=>{if(e.key==='Enter')sendUser(chatInput.value);});
chips.addEventListener('click',e=>{
  const b=e.target.closest('button');if(b)sendUser(b.dataset.q||b.textContent,b.textContent);
});
})();
