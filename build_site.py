#!/usr/bin/env python3
"""Pratishtha Digital Solutions — light-theme agency site builder."""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
WA = "https://wa.me/919420250546"
EMAIL = "pratishthadigitalofficial@gmail.com"
PHONE = "+91 94202 50546"
PHONE2 = "+91 70584 84880"

# ---------------- Inline SVG icon set (stroke, 24x24) ----------------
def ic(paths, filled=False):
    if filled:
        return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{paths}</svg>'
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>'

ICONS = {
 'wa': ic('<path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/>', True),
 'arrow': ic('<line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/>'),
 'check': ic('<polyline points="20 6 9 17 4 12"/>'),
 'film': ic('<rect x="2" y="2" width="20" height="20" rx="2.18"/><line x1="7" y1="2" x2="7" y2="22"/><line x1="17" y1="2" x2="17" y2="22"/><line x1="2" y1="12" x2="22" y2="12"/><line x1="2" y1="7" x2="7" y2="7"/><line x1="2" y1="17" x2="7" y2="17"/><line x1="17" y1="17" x2="22" y2="17"/><line x1="17" y1="7" x2="22" y2="7"/>'),
 'pen': ic('<path d="M12 19l7-7 3 3-7 7-3-3z"/><path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z"/><path d="M2 2l7.586 7.586"/><circle cx="11" cy="11" r="2"/>'),
 'monitor': ic('<rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/>'),
 'pin': ic('<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0118 0z"/><circle cx="12" cy="10" r="3"/>'),
 'search': ic('<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>'),
 'share': ic('<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/>'),
 'camera': ic('<path d="M23 19a2 2 0 01-2 2H3a2 2 0 01-2-2V8a2 2 0 012-2h4l2-3h6l2 3h4a2 2 0 012 2z"/><circle cx="12" cy="13" r="4"/>'),
 'award': ic('<circle cx="12" cy="8" r="7"/><polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"/>'),
 'target': ic('<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>'),
 'msg': ic('<path d="M21 11.5a8.38 8.38 0 01-.9 3.8 8.5 8.5 0 01-7.6 4.7 8.38 8.38 0 01-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 01-.9-3.8 8.5 8.5 0 014.7-7.6 8.38 8.38 0 013.8-.9h.5a8.48 8.48 0 018 8v.5z"/>'),
 'play': ic('<polygon points="6 3 20 12 6 21 6 3"/>'),
 'printer': ic('<polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 01-2-2v-5a2 2 0 012-2h16a2 2 0 012 2v5a2 2 0 01-2 2h-2"/><rect x="6" y="14" width="12" height="8"/>'),
 'star': ic('<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>'),
 'phone': ic('<path d="M22 16.92v3a2 2 0 01-2.18 2 19.79 19.79 0 01-8.63-3.07 19.5 19.5 0 01-6-6 19.79 19.79 0 01-3.07-8.67A2 2 0 014.11 2h3a2 2 0 012 1.72c.127.96.361 1.903.7 2.81a2 2 0 01-.45 2.11L8.09 9.91a16 16 0 006 6l1.27-1.27a2 2 0 012.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0122 16.92z"/>'),
 'mail': ic('<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>'),
 'clock': ic('<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>'),
 'chevup': ic('<polyline points="18 15 12 9 6 15"/>'),
 'send': ic('<line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/>'),
 'x': ic('<line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>'),
 'bot': ic('<rect x="4" y="8" width="16" height="12" rx="2"/><path d="M12 8V4"/><circle cx="12" cy="3" r="1"/><circle cx="9" cy="13" r="1"/><circle cx="15" cy="13" r="1"/><path d="M9 17h6"/>'),
 'trend': ic('<polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/>'),
 'users': ic('<path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 00-3-3.87"/><path d="M16 3.13a4 4 0 010 7.75"/>'),
 'brief': ic('<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 00-2-2h-4a2 2 0 00-2 2v16"/>'),
 'globe': ic('<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 014 10 15.3 15.3 0 01-4 10 15.3 15.3 0 01-4-10 15.3 15.3 0 014-10z"/>'),
 'shield': ic('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>'),
 'heart': ic('<path d="M20.84 4.61a5.5 5.5 0 00-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 00-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 000-7.78z"/>'),
 'zap': ic('<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>'),
 'plus': ic('<line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/>'),
}

def header(base=''):
    nav = [('index.html','Home'),('services.html','Services'),('work.html','Work'),
           ('about.html','About'),('blog.html','Blog'),('pricing.html','Pricing'),('contact.html','Contact')]
    links = ''.join(f'<a href="{base}{h}">{t}</a>' for h,t in nav)
    mlinks = ''.join(f'<a href="{base}{h}">{t}</a>' for h,t in nav)
    return f'''<header id="siteHeader">
  <div class="container header-in">
    <a class="logo" href="{base}index.html" aria-label="Pratishtha Digital Solutions — Home">
      <img src="{base}images/logo.png" alt="Pratishtha Digital Solutions" width="1200" height="454">
    </a>
    <nav class="main-nav" aria-label="Main navigation">{links}</nav>
    <div class="header-cta">
      <div class="lang-picker notranslate" translate="no">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 014 10 15.3 15.3 0 01-4 10 15.3 15.3 0 01-4-10 15.3 15.3 0 014-10z"/></svg>
        <select id="langSelect" aria-label="Choose language">
          <option value="en">English</option>
          <option value="hi">हिन्दी</option>
          <option value="mr">मराठी</option>
        </select>
      </div>
      <a class="wa-icon" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ICONS['wa']}</a>
      <a class="btn btn-primary" href="{base}contact.html">Get Free Quote {ICONS['arrow']}</a>
      <button class="hamburger" id="hamburger" aria-label="Open menu"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-menu" id="mobileMenu">{mlinks}<a class="btn btn-primary" href="{base}contact.html">Get Free Quote</a></div>'''

def footer(base=''):
    svc = [('services.html#video','Video Editing & Reels'),('services.html#design','Graphic Design'),
           ('services.html#web','Website Development'),('services.html#gbp','Google Business Profile'),
           ('services.html#seo','Local SEO'),('services.html#ads','Paid Ads'),
           ('services.html#social','Social Media'),('services.html#branding','Branding & Logo')]
    svclinks = ''.join(f'<li><a href="{base}{h}">{t}</a></li>' for h,t in svc)
    return f'''<footer>
  <div class="container">
    <div class="footer-grid">
      <div>
        <span class="f-logo"><img src="{base}images/logo.png" alt="Pratishtha Digital Solutions"></span>
        <p>A full-service digital agency helping businesses build strong online visibility, a credible online presence and stronger brand visibility — from Chhatrapati Sambhajinagar to all of India.</p>
        <div class="socials">
          <a href="https://www.instagram.com" target="_blank" rel="noopener" aria-label="Instagram">{ic('<rect x="2" y="2" width="20" height="20" rx="5"/><path d="M16 11.37A4 4 0 1112.63 8 4 4 0 0116 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/>')}</a>
          <a href="https://www.facebook.com" target="_blank" rel="noopener" aria-label="Facebook">{ic('<path d="M18 2h-3a5 5 0 00-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 011-1h3z"/>')}</a>
          <a href="https://www.youtube.com" target="_blank" rel="noopener" aria-label="YouTube">{ic('<path d="M22.54 6.42a2.78 2.78 0 00-1.94-2C18.88 4 12 4 12 4s-6.88 0-8.6.46a2.78 2.78 0 00-1.94 2A29 29 0 001 11.75a29 29 0 00.46 5.33A2.78 2.78 0 003.4 19c1.72.46 8.6.46 8.6.46s6.88 0 8.6-.46a2.78 2.78 0 001.94-2 29 29 0 00.46-5.25 29 29 0 00-.46-5.33z"/><polygon points="9.75 15.02 15.5 11.75 9.75 8.48 9.75 15.02"/>')}</a>
          <a href="https://www.linkedin.com" target="_blank" rel="noopener" aria-label="LinkedIn">{ic('<path d="M16 8a6 6 0 016 6v7h-4v-7a2 2 0 00-2-2 2 2 0 00-2 2v7h-4V8h4v2.5"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>')}</a>
          <a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICONS['wa']}</a>
        </div>
      </div>
      <div>
        <h4>Quick Links</h4>
        <ul>
          <li><a href="{base}index.html">Home</a></li>
          <li><a href="{base}services.html">Services</a></li>
          <li><a href="{base}work.html">Our Work</a></li>
          <li><a href="{base}about.html">About Us</a></li>
          <li><a href="{base}blog.html">Blog</a></li>
          <li><a href="{base}pricing.html">Pricing</a></li>
          <li><a href="{base}contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Our Services</h4>
        <ul>{svclinks}</ul>
      </div>
      <div>
        <h4>Get In Touch</h4>
        <ul class="f-contact">
          <li>{ICONS['pin']}<span>Chhatrapati Sambhajinagar (Aurangabad), Maharashtra, India</span></li>
          <li>{ICONS['phone']}<span>WhatsApp: <a href="{WA}" target="_blank" rel="noopener">{PHONE}</a><br>Founder: <a href="tel:+917058484880">{PHONE2}</a></span></li>
          <li>{ICONS['mail']}<span><!--email_off--><a href="mailto:{EMAIL}">{EMAIL}</a><!--/email_off--></span></li>
          <li>{ICONS['shield']}<span>Your domain, your accounts — clear deliverables and honest reporting.</span></li>
        </ul>
      </div>
    </div>
    <div class="footer-bar">
      <span>© 2026 Pratishtha Digital Solutions. All rights reserved.</span>
      <span><b>Building Reputation. Creating Impact.</b></span>
    </div>
  </div>
</footer>'''

def chatbot(base=''):
    return f'''<button class="chat-fab" id="chatFab" aria-label="Open AI assistant">{ICONS['bot']}<span class="ping"></span></button>
<div class="chat-panel" id="chatPanel" role="dialog" aria-label="Prath AI assistant">
  <div class="chat-head">
    <span class="bot-ava">{ICONS['bot']}</span>
    <div><b>Prath — AI Assistant</b><small>Online · replies instantly</small></div>
    <button class="close-x" id="chatClose" aria-label="Close chat">{ICONS['x']}</button>
  </div>
  <div class="chat-body" id="chatBody"></div>
  <div class="chips" id="chips">
    <button data-q="What are your prices?">Pricing</button>
    <button data-q="What services do you offer?">Services</button>
    <button data-q="Do you do video editing?">Video Editing</button>
    <button data-q="How do I contact you?">Contact</button>
    <button data-q="Where are you located?">Location</button>
  </div>
  <div class="chat-input">
    <input type="text" id="chatInput" placeholder="Type your question..." autocomplete="off">
    <button id="chatSend" aria-label="Send message">{ICONS['send']}</button>
  </div>
</div>
<button class="to-top" id="toTop" aria-label="Back to top">{ICONS['chevup']}</button>'''

def head(title, desc, base='', extra=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="digital agency Maharashtra, video editing, graphic design, Google Business Profile, local SEO, website development, social media management, paid ads, branding, Pratishtha Digital Solutions">
<meta name="author" content="Pratishtha Digital Solutions">
<meta name="robots" content="index, follow">
<link rel="canonical" href="https://www.pratishthadigital.com/">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://www.pratishthadigital.com/">
<meta property="og:image" content="https://www.pratishthadigital.com/images/hero.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{base}images/favicon.png">
<link rel="stylesheet" href="{base}style.css">
{extra}
</head>'''

def scripts(base=''):
    return f'''<script src="{base}chat-i18n.js"></script>
<script src="{base}app.js"></script>'''

def cta_band():
    return f'''<section style="padding-top:0">
  <div class="container">
    <div class="cta-band reveal-scale">
      <h2>Ready to Bring Your Business Online?</h2>
      <p>From concept to growth — let's build something extraordinary together. Get a free consultation and quote today.</p>
      <div class="cta-btns">
        <a class="btn btn-primary" href="contact.html">Start Your Project {ICONS['arrow']}</a>
        <a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">{ICONS['wa']} Chat on WhatsApp</a>
      </div>
    </div>
  </div>
</section>'''

def faq(items):
    out = '<div class="faq-wrap">'
    for q,a in items:
        out += f'<div class="faq-item reveal"><button class="faq-q">{q}<span class="plus">{ICONS["plus"]}</span></button><div class="faq-a"><p>{a}</p></div></div>'
    return out + '</div>'

def checklist(items):
    return '<ul class="check-list">' + ''.join(f'<li>{ICONS["check"]}<span>{i}</span></li>' for i in items) + '</ul>'

# ---------------- Shared data ----------------
SERVICES = [
 dict(id='video', icon='film', img='images/svc-video.jpg', title='Video Editing & Reels',
      short='Scroll-stopping Reels, Shorts, YouTube videos and ad films — edited with hooks, captions, color grading and trending audio that hold attention till the last second.',
      points=['Reels, Shorts & YouTube editing','Color grading & sound design','Captions, subtitles & hooks','Thumbnails & cover design','Event & wedding films']),
 dict(id='design', icon='pen', img='images/svc-design.jpg', title='Graphic Design & Creatives',
      short='Posters, social media creatives, banners and marketing designs that make your brand look premium and get noticed in a crowded feed.',
      points=['Social media posts & carousels','Festival & offer posters','Brochures, flyers & banners','Business cards & stationery','Print-ready files']),
 dict(id='web', icon='monitor', img='images/svc-web.jpg', title='Website Design & Development',
      short='Fast, mobile-friendly business websites and landing pages that turn visitors into enquiries — with WhatsApp buttons, Google Maps and SEO built in.',
      points=['Mobile-responsive websites','Landing pages for ads','WhatsApp enquiry integration','Basic SEO setup included','Domain & hosting guidance']),
 dict(id='gbp', icon='pin', img='images/cap-gbp.jpg', title='Google Business Profile',
      short='Complete setup and optimisation of your Google profile so customers find you first on Google Search and Maps — with a review system that builds trust.',
      points=['Profile setup & verification','Category & services writing','Photo & cover setup','Review growth guidance','Negative review handling']),
 dict(id='seo', icon='search', img='images/cap-seo.jpg', title='Local SEO & Website SEO',
      short='Rank higher on Google for the searches that bring real customers — keyword research, on-page optimisation and monthly reporting you can actually understand.',
      points=['SEO audit & keyword research','On-page & technical SEO','Local & Maps ranking','Schema & speed optimisation','Monthly SEO reports']),
 dict(id='social', icon='share', img='images/cap-social.jpg', title='Social Media Management',
      short='Page optimisation, content planning, creatives and posting — so your Instagram and Facebook stay active, professional and growing every month.',
      points=['Page optimisation & bio setup','Monthly content calendar','Creatives, captions & hashtags','Reels planning & posting','Monthly performance report']),
 dict(id='photo', icon='camera', img='images/cap-photo.jpg', title='Photography & Product Shoots',
      short='Professional product, food, interior and event photography that makes your business look its best — on Google, Instagram and your website.',
      points=['Product & food photography','Business & team shoots','Event coverage','Edited, ready-to-post photos','Same-week delivery']),
 dict(id='branding', icon='award', img='images/cap-branding.jpg', title='Brand Identity & Logo Design',
      short='Logos and complete brand identities — colours, fonts, stationery and guidelines — so your business looks consistent and trustworthy everywhere.',
      points=['Logo design (multiple concepts)','Colour & font system','Business cards & letterhead','Brand guidelines','Social media kit']),
 dict(id='ads', icon='target', img='images/svc-marketing.jpg', title='Paid Ads — Google & Meta',
      short='Google Search, Display and Facebook/Instagram ad campaigns engineered for leads and sales — with tracking, testing and weekly optimisation.',
      points=['Google Search & Display ads','Facebook & Instagram ads','Lead generation campaigns','Remarketing & conversion tracking','Weekly performance reports']),
 dict(id='whatsapp', icon='msg', img='images/cap-whatsapp.jpg', title='WhatsApp & SMS Marketing',
      short='Broadcast campaigns, festival offers and personalised messages that bring customers back — the channel your customers actually read.',
      points=['Broadcast list setup','Festival & offer messages','Catalogue & quick replies','Campaign planning','Compliance-safe sending']),
 dict(id='motion', icon='play', img='images/cap-motion.jpg', title='Motion Graphics & Animation',
      short='Animated logos, explainer videos and motion creatives that make your brand feel alive — perfect for ads, intros and social content.',
      points=['Animated logo intros','Explainer & promo videos','Animated social creatives','Text & kinetic typography','Ad-ready formats']),
 dict(id='print', icon='printer', img='images/cap-print.jpg', title='Print & Outdoor Design',
      short='Flex banners, hoardings, pamphlets and packaging design — bold, readable and print-ready, designed to be seen from across the street.',
      points=['Flex & hoarding design','Pamphlets & leaflets','Packaging design','Shop & office branding','CMYK print-ready files']),
]

PLAN_CODES = {
 'Google Business Profile':'gbp', 'Business Website':'website',
 'Social Media Management':'social', 'Ads Management':'ads',
 'Video Editing':'video', 'Graphic Design':'design'
}
PLAN_FIT = {
 'Google Business Profile':'Best for local shops, clinics & service businesses',
 'Business Website':'Best for businesses that need a professional online presence',
 'Social Media Management':'Best for brands that want consistent, active social pages',
 'Ads Management':'Best for businesses ready to generate enquiries through paid ads',
 'Video Editing':'Best for Reels, Shorts, YouTube videos & event highlights',
 'Graphic Design':'Best for logos, brand identity, creatives & print material'
}

WORK = [
 dict(img='images/cap-branding.jpg', cat='Concept · Branding', title='Restaurant Brand Identity', desc='Logo, menu design & complete brand kit concept for a café.', result='Logo · Menu · Brand kit'),
 dict(img='images/svc-web.jpg', cat='Concept · Website + Google', title='Clinic Website & Google Presence', desc='Website concept with Google profile optimisation and review guidance.', result='Website · Google Profile'),
 dict(img='images/svc-marketing.jpg', cat='Concept · Paid Ads', title='Real Estate Lead Campaign', desc='A Google + Meta campaign structure with lead tracking and optimisation.', result='Campaign · Tracking · Leads'),
 dict(img='images/cap-photo.jpg', cat='Concept · Photography', title='Fashion Product Shoot', desc='A styled product photography concept — edited and ready to post.', result='Styled · Edited · Ready'),
 dict(img='images/svc-video.jpg', cat='Concept · Video Editing', title='Reel Series for a Café', desc='A 30-day Reel editing concept with hooks, captions and trending audio.', result='Reels · Captions · Hooks'),
 dict(img='images/cap-gbp.jpg', cat='Concept · Local SEO', title='Showroom Google Presence', desc='A Google profile rebuild concept with photos, reviews and local keywords.', result='Profile · Photos · Reviews'),
]

POSTS = [
 dict(slug='google-business-profile-reviews', img='images/cap-gbp.jpg', cat='Google Growth',
      title='Google Business Profile: How Reviews Bring You More Customers',
      date='Nov 6, 2026', read='5 min read',
      excerpt='Your Google profile is your new shopfront. Here is how reviews, photos and a complete profile turn searches into phone calls — and how to get more of them.'),
 dict(slug='video-editing-reels-tips', img='images/svc-video.jpg', cat='Video Editing',
      title='7 Video Editing Tricks That Make Reels Go Viral',
      date='Oct 28, 2026', read='6 min read',
      excerpt='The first 2 seconds decide everything. These 7 editing techniques — hooks, captions, pattern interrupts and more — are what separate average Reels from viral ones.'),
 dict(slug='business-website-2026', img='images/svc-web.jpg', cat='Websites',
      title='Why Every Local Business Needs a Website in 2026',
      date='Oct 15, 2026', read='4 min read',
      excerpt='Google profile is not enough anymore. A website builds trust, captures enquiries 24/7 and makes your business look bigger than it is. Here is why — and what it costs.'),
]

def blog_card(p, base=''):
    return f'''<a class="blog-card reveal" href="{base}blog/{p['slug']}.html">
  <div class="blog-media"><img src="{base}{p['img']}" alt="{p['title']}" loading="lazy"></div>
  <div class="blog-body">
    <div class="blog-meta"><span class="cat">{p['cat']}</span><span>{p['date']}</span><span>{p['read']}</span></div>
    <h3>{p['title']}</h3><p>{p['excerpt']}</p>
    <span class="cap-link">Read Article {ICONS['arrow']}</span>
  </div></a>'''

# ============================================================
# HOME
# ============================================================
def home():
    marquee_items = ['VIDEO EDITING','GRAPHIC DESIGN','GOOGLE BUSINESS PROFILE','LOCAL SEO','WEBSITE DEVELOPMENT','SOCIAL MEDIA','PAID ADS','BRANDING','PHOTOGRAPHY','WHATSAPP MARKETING']
    m = ''.join(f'<span>{i}</span>' for i in marquee_items)
    industries = ['Clinics & Hospitals','Restaurants & Cafés','Real Estate','Automobiles','Institutes & Coaching','Retail & Fashion','Salons & Spas','Hotels & Travel','Event Organisers','Local Shops & MSMEs']
    ind = ''.join(f'<span><i></i>{i}</span>' for i in industries)
    big = [
      ('01','images/svc-video.jpg','Video & Content Production','Reels, ads and films edited to stop the scroll and grow your audience.','Video Editing|Reels & Shorts|YouTube Videos|Event Films','services.html#video'),
      ('02','images/svc-design.jpg','Design & Branding','Logos, identities and creatives that make your business look premium.','Logo Design|Brand Identity|Social Creatives|Print Design','services.html#design'),
      ('03','images/svc-web.jpg','Web & Digital Presence','Websites and Google profiles that turn searches into enquiries.','Business Websites|Landing Pages|Google Profile|Local SEO','services.html#web'),
      ('04','images/svc-marketing.jpg','Growth & Marketing','Ads, social media and WhatsApp campaigns that bring real customers.','Paid Ads|Social Media|WhatsApp Marketing|Reputation','services.html#marketing'),
    ]
    big_html = ''
    for num,img,t,d,tags,link in big:
        tag_html = ''.join(f'<span>{x}</span>' for x in tags.split('|'))
        big_html += f'''<a class="big-card reveal" href="{link}">
  <img class="bg" src="{img}" alt="{t}" loading="lazy"><span class="num">{num} //</span>
  <div class="body"><h3>{t}</h3><p>{d}</p><div class="tags">{tag_html}</div>
  <span class="arrow"><span class="circ">{ICONS['arrow']}</span> Explore Services</span></div></a>'''
    caps = ''
    for i,s in enumerate(SERVICES):
        if s['img']:
            media = f'<div class="cap-media"><img src="{s["img"]}" alt="{s["title"]}" loading="lazy"><span class="cap-ic">{ICONS[s["icon"]]}</span></div>'
        else:
            media = f'<div class="cap-media icon-only"><span class="big-ic">{ICONS[s["icon"]]}</span></div>'
        caps += f'''<article class="cap-card reveal d-{i%3+1}">
  {media}<div class="cap-body"><h3>{s['title']}</h3><p>{s['short']}</p>
  <a class="cap-link" href="services.html#{s['id']}">Learn More {ICONS['arrow']}</a></div></article>'''
    work_html = ''
    for i,w in enumerate(WORK):
        work_html += f'''<article class="work-card reveal d-{i%3+1}">
  <img src="{w['img']}" alt="{w['title']}" loading="lazy">
  <div class="work-overlay"><span class="cat">{w['cat']}</span><h3>{w['title']}</h3><p>{w['desc']}</p><span class="result">{w['result']}</span></div></article>'''
    steps = [('Discover','Requirement discussion & business analysis'),('Research','Competitor research & digital audit'),
             ('Strategy','Custom plan & proposal approval'),('Execute','Project execution with weekly updates'),
             ('Grow','Monitoring, optimisation & monthly reports')]
    steps_html = ''.join(f'<div class="step-card reveal d-{i+1}"><span class="step-num">{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(steps))
    # No testimonials are published until we have explicit client approval.
    testi_html = ''
    blog_html = ''.join(blog_card(p) for p in POSTS)
    prices = [
      ('Google Business Profile','₹999','one-time','Setup & optimisation','Category & services writing','Photo setup','Review guidance',False),
      ('Business Website','₹4,999','one-time','Mobile-responsive website','WhatsApp enquiry button','Basic SEO setup','Google Maps integration',True),
      ('Social Media Management','₹1,999','/month','Content planning','Creatives & captions','Posting & hashtags','Monthly report',False),
      ('Ads Management','₹2,999','/month','Google + Meta ads','Campaign setup & tracking','Weekly optimisation','Performance report',False),
    ]
    price_html = ''
    for t,amt,per,*feats,pop in prices:
        lis = ''.join(f'<li>{ICONS["check"]}{f}</li>' for f in feats)
        price_html += f'''<div class="price-card reveal{' popular' if pop else ''}">{'<span class="pop-badge">Most Popular</span>' if pop else ''}
  <h3>{t}</h3><p class="plan-fit">{PLAN_FIT[t]}</p><div class="amt">{amt} <small>{per}</small></div><ul>{lis}</ul>
  <a class="btn {'btn-primary' if pop else 'btn-ghost'}" href="contact.html?plan={PLAN_CODES[t]}" style="justify-content:center">Get Started</a></div>'''
    faqs = faq([
      ('Is ad budget included in your price?','No. Ad budget is paid by you directly to Google or Meta — we only charge for managing the campaigns. You always stay in control of your money.'),
      ('Is domain & hosting included?','No, domain and hosting are separate. We guide you to buy them in your own name so you always own your website and domain.'),
      ('Do you provide monthly packages?','Yes. Social media, ads management and SEO are available as structured monthly packages with clear deliverables.'),
      ('Do you work with small businesses?','Absolutely. Most of our clients are local businesses, clinics, shops and growing brands. Our pricing is built for them.'),
      ('How long does it take to see results?','Initial improvements usually show within a few weeks. Google rankings and reviews grow steadily over 2–3 months of consistent work.'),
      ('How do we start?','Simply message us on WhatsApp or fill the enquiry form. We will understand your requirement, share a clear proposal, and begin.'),
    ])
    jsonld = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"LocalBusiness","name":"Pratishtha Digital Solutions",
"slogan":"Building Reputation. Creating Impact.","url":"https://www.pratishthadigital.com/",
"email":"pratishthadigitalofficial@gmail.com","telephone":"+91-9420250546",
"address":{"@type":"PostalAddress","addressLocality":"Chhatrapati Sambhajinagar","addressRegion":"Maharashtra","addressCountry":"IN"},
"founder":{"@type":"Person","name":"Arjunkumar S. Udawant","jobTitle":"Founder & CEO"},
"priceRange":"₹₹"}
</script>'''
    return head('Pratishtha Digital Solutions | Digital Agency — Video Editing, Design, Web, Google Growth',
                'Full-service digital agency in Maharashtra: video editing, graphic design, websites, Google Business Profile, local SEO, social media, ads & branding. Building Reputation. Creating Impact.', extra=jsonld) + f'''
<body>
{header()}
<main>
<!-- HERO -->
<section class="hero">
  <canvas class="particle-canvas" id="heroParticles" aria-hidden="true"></canvas>
  <div class="container hero-grid">
    <div>
      <span class="hero-badge hero-anim"><span class="dot"></span> Digital Agency · Chhatrapati Sambhajinagar, Maharashtra</span>
      <h1>
        <span class="line"><span class="word hero-anim d-1">Building</span> <span class="word hero-anim d-1">Reputation.</span></span>
        <span class="line"><span class="word hero-anim d-2">Creating</span> <span class="word grad decode-word hero-anim d-2" id="decodeWord" data-text="Impact.">Impact.</span></span>
      </h1>
      <p class="lead hero-anim d-3">We are a full-service digital agency — <b>video editing, graphic design, websites, Google growth, ads &amp; social media</b> — everything your business needs to grow online, under one roof.</p>
      <div class="hero-ctas hero-anim d-4">
        <a class="btn btn-primary" href="contact.html">Start Your Project {ICONS['arrow']}</a>
        <a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">{ICONS['wa']} Chat on WhatsApp</a>
      </div>
      <div class="hero-proof hero-anim d-4">
        <span class="proof-chip">{ICONS['check']} Clear scope</span>
        <span class="proof-chip">{ICONS['check']} Direct communication</span>
        <span class="proof-chip">{ICONS['check']} Honest pricing</span>
      </div>
    </div>
    <div class="hero-visual">
      <div class="hero-img-wrap hero-img-anim"><img src="images/hero.jpg" alt="Pratishtha Digital Solutions creative team at work"></div>
      <div class="float-card fc-1"><span class="ic" style="background:#FFF0E6;color:#E4570A">{ICONS['film']}</span><div><b>Video &amp; Design</b><small>Reels · Posts · Ads</small></div></div>
      <div class="float-card fc-2"><span class="ic" style="background:#EAF7EF;color:#1FAF57">{ICONS['pin']}</span><div><b>Google Growth</b><small>Maps · Reviews · SEO</small></div></div>
    </div>
  </div>
  <div class="scroll-cue"><span class="wheel"></span>Scroll to explore</div>
</section>

<!-- MARQUEE -->
<div class="marquee-band" aria-hidden="true"><div class="marquee-track">{m}{m}</div></div>

<!-- TRUSTED -->
<div class="trusted container">
  <p>Trusted by growing businesses across industries</p>
  <div class="industry-marquee"><div class="industry-track">{ind}{ind}</div></div>
</div>

<!-- STATS -->
<section style="padding-top:40px">
  <div class="container">
    <div class="center reveal"><span class="eyebrow">Our Capabilities</span>
      <h2 class="sec-title">Numbers That Speak <span class="grad">For Us</span></h2>
      <p class="sec-sub">A clear, capable and transparent digital partner for your business.</p></div>
    <div class="stats-shell reveal-scale">
      <div class="stat-item reveal d-1">
        <span class="stat-icon">{ICONS['brief']}</span>
        <div class="stat-num"><span data-count="12">0</span><em>+</em></div>
        <div class="stat-label">Services Offered</div>
        <p>One team for your complete digital presence</p>
      </div>
      <div class="stat-item reveal d-2">
        <span class="stat-icon">{ICONS['users']}</span>
        <div class="stat-num"><span data-count="6">0</span></div>
        <div class="stat-label">Core Business Sectors</div>
        <p>Local businesses to growing brands</p>
      </div>
      <div class="stat-item reveal d-3">
        <span class="stat-icon">{ICONS['globe']}</span>
        <div class="stat-num"><span data-count="3">0</span></div>
        <div class="stat-label">Languages Supported</div>
        <p>English, Hindi &amp; Marathi</p>
      </div>
      <div class="stat-item reveal d-4">
        <span class="stat-icon">{ICONS['shield']}</span>
        <div class="stat-num"><span data-count="100">0</span><em>%</em></div>
        <div class="stat-label">Transparent Pricing</div>
        <p>Clear scope. No hidden charges</p>
      </div>
    </div>
  </div>
</section>

<!-- SCROLL TEXT -->
<section class="scroll-text-section" aria-label="Our promise">
  <div class="container">
    <p class="scroll-text-line">We Build <span>Digital</span></p>
    <p class="scroll-text-line">Reputation That <span>Wins</span></p>
    <p class="scroll-text-line">Customers &amp; <span>Trust</span></p>
  </div>
</section>

<!-- ABOUT -->
<section class="section-alt">
  <div class="container about-grid">
    <div class="reveal-left">
      <span class="eyebrow">Who We Are</span>
      <h2 class="sec-title">A Digital Partner That Treats Your Business <span class="grad">Like Its Own</span></h2>
      <p class="sec-sub" style="max-width:none">Pratishtha Digital Solutions is a professional digital agency based in Maharashtra. We help businesses, professionals and public figures build a strong, trusted digital identity across Google, social media, video and the web.</p>
      <p class="sec-sub" style="max-width:none;margin-top:14px">Today, customers search online before they buy. Our job is to make sure that when they search for you, they see professionalism, credibility and trust — and choose you.</p>
      <ul class="about-points">
        <li>{ICONS['check']}<span><b>Everything under one roof</b> — editing, design, web, Google, ads &amp; social.</span></li>
        <li>{ICONS['check']}<span><b>Transparent pricing</b> — clear deliverables, no hidden charges.</span></li>
        <li>{ICONS['check']}<span><b>Founder-led strategy</b> — every project is personally overseen.</span></li>
      </ul>
      <div class="pills"><span>Video Editing</span><span>Graphic Design</span><span>Web Development</span><span>Local SEO</span><span>Google Ads</span><span>Social Media</span><span>Branding</span><span>Photography</span><span>WhatsApp Marketing</span><span>Reputation</span></div>
    </div>
    <div class="founder-card reveal-right">
      <div class="img-wrap"><img src="images/founder.jpg" alt="Arjunkumar S. Udawant, Founder and CEO of Pratishtha Digital Solutions" loading="lazy"></div>
      <div class="founder-body">
        <h3>Arjunkumar S. Udawant</h3><div class="role">Founder &amp; CEO</div>
        <p>A digital presence strategist focused on building strong and trusted digital identities for businesses and professionals — with a structured, transparent approach and long-term impact.</p>
      </div>
    </div>
  </div>
</section>

<!-- BIG SERVICES -->
<section>
  <div class="container">
    <div class="center reveal"><span class="eyebrow">What We Deliver</span>
      <h2 class="sec-title">Four Pillars. <span class="grad">One Agency.</span></h2>
      <p class="sec-sub">Everything your business needs to look great, rank higher and sell more — delivered by one team.</p></div>
    <div class="stack-wrap">{big_html}</div>
  </div>
</section>

<!-- CAPABILITIES -->
<section class="section-alt">
  <div class="container">
    <div class="center reveal"><span class="eyebrow">Capabilities</span>
      <h2 class="sec-title">What We <span class="grad">Offer</span></h2>
      <p class="sec-sub">Twelve specialised services, one goal — your growth.</p></div>
    <div class="cap-grid">{caps}</div>
  </div>
</section>

<!-- WORK -->
<section>
  <div class="container">
    <div class="center reveal"><span class="eyebrow">Selected Work</span>
      <h2 class="sec-title">Recent <span class="grad">Projects</span></h2>
      <p class="sec-sub">A glimpse of the brands and businesses we have helped grow.</p></div>
    <div class="work-grid">{work_html}</div>
    <div class="center" style="margin-top:44px"><a class="btn btn-ghost reveal" href="work.html">View All Work {ICONS['arrow']}</a></div>
  </div>
</section>

<!-- PROCESS -->
<section class="section-alt">
  <div class="container">
    <div class="center reveal"><span class="eyebrow">How We Work</span>
      <h2 class="sec-title">A Simple, Proven <span class="grad">Process</span></h2></div>
    <div class="process-grid">{steps_html}</div>
  </div>
</section>

<!-- WORKING PRINCIPLES -->
<section class="working-principles">
  <div class="container">
    <div class="center reveal"><span class="eyebrow">How We Partner</span>
      <h2 class="sec-title">Clear work. <span class="grad">Clear expectations.</span></h2>
      <p class="sec-sub">Every project begins with a written scope, practical review points and work that remains under your ownership.</p></div>
    <div class="principle-grid">
      <article class="principle-card reveal d-1"><span>01</span><h3>Scope first</h3><p>We define the deliverables, timeline and responsibilities before the work begins.</p></article>
      <article class="principle-card reveal d-2"><span>02</span><h3>Work you can review</h3><p>Key stages are shared for feedback, so the final result stays aligned with your business.</p></article>
      <article class="principle-card reveal d-3"><span>03</span><h3>Accounts stay yours</h3><p>Your domain, ad accounts and business profiles remain in your ownership.</p></article>
    </div>
  </div>
</section>

<!-- BLOG -->
<section class="section-alt">
  <div class="container">
    <div class="center reveal"><span class="eyebrow">From The Blog</span>
      <h2 class="sec-title">Growth Tips &amp; <span class="grad">Insights</span></h2>
      <p class="sec-sub">Practical advice for local businesses — no fluff, only what works.</p></div>
    <div class="blog-grid">{blog_html}</div>
    <div class="center" style="margin-top:44px"><a class="btn btn-ghost reveal" href="blog.html">Read All Articles {ICONS['arrow']}</a></div>
  </div>
</section>

<!-- PRICING -->
<section>
  <div class="container">
    <div class="center reveal"><span class="eyebrow">Transparent Pricing</span>
      <h2 class="sec-title">Simple Prices. <span class="grad">No Surprises.</span></h2>
      <p class="sec-sub">Start with what you need today — upgrade anytime.</p></div>
    <div class="price-grid">{price_html}</div>
    <p class="price-note">Ad budget &amp; domain/hosting are separate. GST not applicable (unregistered). Custom quotes for video, design &amp; branding projects.</p>
  </div>
</section>

<!-- FAQ -->
<section class="section-alt">
  <div class="container">
    <div class="center reveal"><span class="eyebrow">FAQ</span>
      <h2 class="sec-title">Questions? <span class="grad">Answered.</span></h2></div>
    {faqs}
  </div>
</section>

{cta_band()}
</main>
{footer()}
{chatbot()}
{scripts()}
</body>
</html>'''

# ============================================================
# SERVICES
# ============================================================
def services():
    rows = ''
    for i,s in enumerate(SERVICES):
        flip = ' flip' if i % 2 else ''
        if s['img']:
            media = f'<div class="svc-media reveal-scale"><img src="{s["img"]}" alt="{s["title"]}" loading="lazy"></div>'
        else:
            media = f'<div class="svc-media reveal-scale" style="background:linear-gradient(135deg,var(--navy),var(--navy-3) 55%,var(--orange) 130%);display:grid;place-items:center"><span style="width:110px;height:110px;border-radius:30px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.3);display:grid;place-items:center;color:#fff">{ic(f"<svg viewBox='0 0 24 24' width='54' height='54' fill='none' stroke='currentColor' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>{''}</svg>")}</span></div>'
            # simpler: big icon via ICONS with inline size
            media = f'<div class="svc-media reveal-scale" style="background:linear-gradient(135deg,var(--navy),var(--navy-3) 55%,var(--orange) 130%);display:grid;place-items:center"><span style="width:110px;height:110px;border-radius:30px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.3);display:grid;place-items:center;color:#fff">{ICONS[s["icon"]]}</span></div>'
        rows += f'''<div class="svc-row{flip}" id="{s['id']}">
  {media}
  <div class="reveal-right">
    <span class="eyebrow">{s['title']}</span>
    <h3>{s['title']}</h3>
    <p>{s['short']}</p>
    {checklist(s['points'])}
    <a class="btn btn-primary" href="contact.html">Get a Free Quote {ICONS['arrow']}</a>
  </div>
</div>'''
    return head('Our Services | Pratishtha Digital Solutions — Video Editing, Design, Web, SEO, Ads',
                'Explore all 12 services of Pratishtha Digital Solutions: video editing, graphic design, websites, Google Business Profile, local SEO, social media, paid ads, photography, branding, WhatsApp marketing, motion graphics & print design.') + f'''
<body>
{header()}
<main>
<section class="page-hero">
  <div class="container">
    <div class="crumbs"><a href="index.html">Home</a> / Services</div>
    <h1>Everything Your Business Needs To <span class="grad">Grow Online</span></h1>
    <p>Twelve specialised services under one roof — from video editing and graphic design to Google growth and paid ads. Pick what you need, or let us build your complete digital presence.</p>
  </div>
</section>
<section style="padding-top:20px">
  <div class="container">{rows}</div>
</section>
{cta_band()}
</main>
{footer()}
{chatbot()}
{scripts()}
</body>
</html>'''

# ============================================================
# WORK
# ============================================================
def work():
    cards = ''
    for i,w in enumerate(WORK):
        cards += f'''<article class="work-card reveal d-{i%3+1}">
  <img src="{w['img']}" alt="{w['title']}" loading="lazy">
  <div class="work-overlay"><span class="cat">{w['cat']}</span><h3>{w['title']}</h3><p>{w['desc']}</p><span class="result">{w['result']}</span></div></article>'''
    return head('Our Work | Pratishtha Digital Solutions',
                'Selected projects by Pratishtha Digital Solutions — branding, websites, Google growth, paid ads, photography and video editing for businesses across Maharashtra and India.') + f'''
<body>
{header()}
<main>
<section class="page-hero">
  <div class="container">
    <div class="crumbs"><a href="index.html">Home</a> / Work</div>
    <h1>Work That Builds <span class="grad">Real Results</span></h1>
    <p>Every project is different, but the goal is always the same — more visibility, more trust and more customers for your business.</p>
  </div>
</section>
<section style="padding-top:20px">
  <div class="container">
    <div class="work-grid" style="margin-top:0">{cards}</div>
    <div class="center reveal" style="margin-top:60px">
      <h2 class="sec-title" style="font-size:clamp(1.6rem,3vw,2.2rem)">Want results like these for your business?</h2>
      <p class="sec-sub" style="margin:0 auto 26px">Tell us about your project — we will share a clear plan and quote.</p>
      <a class="btn btn-primary" href="contact.html">Start Your Project {ICONS['arrow']}</a>
    </div>
  </div>
</section>
</main>
{footer()}
{chatbot()}
{scripts()}
</body>
</html>'''

# ============================================================
# ABOUT
# ============================================================
def about():
    vals = [('shield','Reputation First','We focus on long-term presence and trust — not shortcuts or hype.'),
            ('eye','Transparent Services','Clear deliverables, clear pricing, clear timelines. Always.'),
            ('pin','Local Understanding','Deep knowledge of Maharashtra markets and customer behaviour.'),
            ('users','Founder Involvement','Strategy is led personally by our founder on every project.'),
            ('trend','Long-term Impact','Consistency over hype — growth that compounds month after month.'),
            ('heart','Client-First Approach','Your business goals decide the plan — never our convenience.')]
    def eye_ic():
        return ic('<path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/>')
    val_html = ''
    for i,(icn,t,d) in enumerate(vals):
        icon = eye_ic() if icn=='eye' else ICONS[icn]
        val_html += f'<div class="step-card reveal d-{i%3+1}" style="text-align:left"><span class="step-num" style="margin:0 0 16px">{icon}</span><h3>{t}</h3><p>{d}</p></div>'
    return head('About Us | Pratishtha Digital Solutions',
                'Pratishtha Digital Solutions is a digital agency from Chhatrapati Sambhajinagar, Maharashtra, founded by Arjunkumar S. Udawant. Building Reputation. Creating Impact.') + f'''
<body>
{header()}
<main>
<section class="page-hero">
  <div class="container">
    <div class="crumbs"><a href="index.html">Home</a> / About</div>
    <h1>Building Reputation. <span class="grad">Creating Impact.</span></h1>
    <p>We are a digital agency from Chhatrapati Sambhajinagar, Maharashtra — helping businesses across India build a strong, trusted digital identity.</p>
  </div>
</section>
<section style="padding-top:20px">
  <div class="container about-grid">
    <div class="reveal-left">
      <span class="eyebrow">Our Story</span>
      <h2 class="sec-title">Why We <span class="grad">Exist</span></h2>
      <p class="sec-sub" style="max-width:none">In today's digital world, customers search online before making any decision. Most local businesses have great products and services — but a weak or invisible online presence. That gap costs them customers every single day.</p>
      <p class="sec-sub" style="max-width:none;margin-top:14px">Pratishtha Digital Solutions was founded to close that gap. We work closely with each client — understanding their business, their customers and their market — and build a structured digital presence that attracts enquiries and builds confidence.</p>
      <p class="sec-sub" style="max-width:none;margin-top:14px">From video editing and graphic design to websites, Google growth and paid ads, everything is delivered with one promise: <b>professional work, honest pricing and long-term impact.</b></p>
      <div class="pills"><span>Video Editing</span><span>Graphic Design</span><span>Web Development</span><span>Local SEO</span><span>Google Ads</span><span>Social Media</span><span>Branding</span><span>Photography</span></div>
    </div>
    <div class="founder-card reveal-right">
      <div class="img-wrap"><img src="images/founder.jpg" alt="Arjunkumar S. Udawant, Founder and CEO" loading="lazy"></div>
      <div class="founder-body">
        <h3>Arjunkumar S. Udawant</h3><div class="role">Founder &amp; CEO</div>
        <p>A digital presence strategist focused on building strong and trusted digital identities for businesses and professionals. Every client strategy is personally reviewed by him.</p>
      </div>
    </div>
  </div>
</section>
<section style="padding-top:0">
  <div class="container">
    <figure class="team-banner reveal-scale" style="margin:0;position:relative;border-radius:26px;overflow:hidden;box-shadow:var(--shadow-md)">
      <img src="images/team.jpg" alt="The Pratishtha Digital Solutions creative team collaborating" loading="lazy" style="width:100%;height:clamp(260px,36vw,440px);object-fit:cover;display:block">
      <figcaption style="position:absolute;left:0;right:0;bottom:0;padding:50px 34px 26px;background:linear-gradient(180deg,transparent,rgba(11,31,51,.85));color:#fff;font-family:'Sora';font-weight:700;font-size:clamp(1rem,2.2vw,1.4rem)">One team. Design, video, web, Google &amp; growth — all working together for your business.</figcaption>
    </figure>
  </div>
</section>
<section class="section-alt">
      <h2 class="sec-title">The Pratishtha <span class="grad">Difference</span></h2></div>
    <div class="process-grid" style="grid-template-columns:repeat(3,1fr)">{val_html}</div>
  </div>
</section>
{cta_band()}
</main>
{footer()}
{chatbot()}
{scripts()}
</body>
</html>'''

# ============================================================
# BLOG INDEX
# ============================================================
def blog_index():
    cards = ''.join(blog_card(p) for p in POSTS)
    return head('Blog | Pratishtha Digital Solutions — Growth Tips for Local Businesses',
                'Practical digital growth tips from Pratishtha Digital Solutions: Google Business Profile, video editing, websites, SEO and social media — written for local businesses.') + f'''
<body>
{header()}
<main>
<section class="page-hero">
  <div class="container">
    <div class="crumbs"><a href="index.html">Home</a> / Blog</div>
    <h1>Growth Tips &amp; <span class="grad">Insights</span></h1>
    <p>Practical advice for local businesses — Google growth, video editing, websites and social media. No fluff, only what works.</p>
  </div>
</section>
<section style="padding-top:20px">
  <div class="container">
    <div class="blog-grid" style="margin-top:0">{cards}</div>
  </div>
</section>
{cta_band()}
</main>
{footer()}
{chatbot()}
{scripts()}
</body>
</html>'''

# ============================================================
# BLOG POSTS
# ============================================================
def post_page(p, body_html, prev_p, next_p):
    nav = ''
    if prev_p: nav += f'<a class="btn btn-ghost" href="{prev_p["slug"]}.html">← Previous: {prev_p["title"][:40]}...</a>'
    if next_p: nav += f'<a class="btn btn-ghost" href="{next_p["slug"]}.html">Next: {next_p["title"][:40]}... →</a>'
    return head(f'{p["title"]} | Pratishtha Digital Solutions', p['excerpt'], base='../') + f'''
<body>
{header('../')}
<main>
<section class="post-hero">
  <div class="container">
    <div class="crumbs"><a href="../index.html">Home</a> / <a href="../blog.html">Blog</a> / {p['cat']}</div>
    <h1>{p['title']}</h1>
    <div class="meta"><span>{p['date']}</span><span>·</span><span>{p['read']}</span><span>·</span><span>By Pratishtha Digital Solutions</span></div>
    <div class="post-img"><img src="../{p['img']}" alt="{p['title']}"></div>
    <article class="post-body">{body_html}
      <div class="tip"><b>Want help with this?</b> Our team can set up and manage everything for you. <a href="../contact.html" style="color:var(--orange);font-weight:700">Get a free quote →</a></div>
    </article>
    <div class="post-nav container">{nav}</div>
  </div>
</section>
</main>
{footer('../')}
{chatbot('../')}
{scripts('../')}
</body>
</html>'''

POST_BODIES = {
 'google-business-profile-reviews': '''
<p>When a customer searches "best clinic near me" or "restaurant in my city", Google shows a map pack with three businesses. If your business is not in that list, you are invisible — no matter how good your product is. Your <b>Google Business Profile (GBP)</b> is what decides whether you appear there.</p>
<h2>Why Reviews Matter More Than Anything</h2>
<p>Studies consistently show that businesses with more and better reviews get significantly more calls, directions and enquiries. Reviews are the trust signal of the internet. A business with 4.5 stars and 200 reviews will almost always beat a business with 3.8 stars and 20 reviews — even if the second one is better in real life.</p>
<h2>What Customers See on Your Profile</h2>
<ul>
<li><b>Star rating &amp; review count</b> — the first thing people judge</li>
<li><b>Photos</b> — businesses with photos get far more clicks and direction requests</li>
<li><b>Business hours &amp; services</b> — complete information builds confidence</li>
<li><b>Recent posts</b> — offers, updates and events keep your profile alive</li>
</ul>
<h2>5 Steps to Get More Reviews (The Right Way)</h2>
<ul>
<li><b>Ask at the right moment</b> — right after a happy customer pays or receives service</li>
<li><b>Make it easy</b> — share your Google review link on WhatsApp, bill or counter card</li>
<li><b>Reply to every review</b> — thank happy customers, respond calmly to unhappy ones</li>
<li><b>Never buy fake reviews</b> — Google removes them and it can hurt your ranking</li>
<li><b>Keep your profile updated</b> — new photos, posts and correct hours every month</li>
</ul>
<h2>How We Help</h2>
<p>At Pratishtha Digital Solutions, we set up and optimise your complete Google Business Profile — category writing, photos, services, review strategy and negative-review handling — so your business ranks higher on Maps and wins more customers. Setup starts at just <b>₹999</b>.</p>
<div class="tip"><b>Remember:</b> Your Google profile is your new shopfront. Treat it like one — keep it clean, updated and full of happy customer proof.</div>
''',
 'video-editing-reels-tips': '''
<p>Every business owner knows Reels work. But most Reels get ignored. The difference is rarely the camera — it is the <b>editing</b>. Here are 7 techniques our editors use on every video that performs.</p>
<h2>1. Hook in the First 2 Seconds</h2>
<p>People decide in 2 seconds whether to keep watching. Start with the most interesting frame, a bold question, or a surprising result — never with a slow logo intro.</p>
<h2>2. Captions on Every Video</h2>
<p>Most people watch on mute. Big, readable captions with key words highlighted keep them engaged and make your video searchable.</p>
<h2>3. Cut Every 2–3 Seconds</h2>
<p>Fast cuts, zooms and angle changes keep energy high. If a shot feels boring, cut it — your viewer already has.</p>
<h2>4. Pattern Interrupts</h2>
<p>Change something every few seconds — a zoom, a sticker, a sound effect, a new angle. Small surprises reset attention and stop the scroll.</p>
<h2>5. Trending Audio (Used Smartly)</h2>
<p>Trending sounds boost distribution, but only if they fit your content. Use them as background energy, not as the whole video.</p>
<h2>6. End With a Clear CTA</h2>
<p>Tell viewers exactly what to do next — "Call now", "Visit our shop", "DM us to book". A video without a CTA is entertainment, not marketing.</p>
<h2>7. Post Consistently, Analyse Honestly</h2>
<p>One viral Reel is luck. A system is growth. Post regularly, check which videos get saves and shares, and make more of what works.</p>
<div class="tip"><b>Short on time?</b> Send us your raw footage — our editing team handles hooks, captions, grading and posting-ready delivery. <a href="../contact.html" style="color:var(--orange);font-weight:700">Ask for a quote →</a></div>
''',
 'business-website-2026': '''
<p>"We already have a Google profile — why do we need a website?" It is the most common question we hear. The honest answer: your Google profile brings you <b>discovery</b>, but a website brings you <b>trust and control</b>. In 2026, you need both.</p>
<h2>1. A Website Makes You Look Bigger</h2>
<p>A customer who finds you on Google will often check your website before calling. A clean, professional website instantly makes a small business look established and trustworthy.</p>
<h2>2. You Own It — Google Rents You Space</h2>
<p>Your Google profile exists on Google's platform. Your website is <b>yours</b> — your domain, your content, your rules. If anything changes on Google, your website still works.</p>
<h2>3. Enquiries 24/7, Even When You Sleep</h2>
<p>A website with a WhatsApp button and enquiry form collects leads round the clock — including nights, Sundays and holidays when your shop is closed.</p>
<h2>4. Better SEO, Better Rankings</h2>
<p>With a website, you can rank on Google for many more searches than your profile alone allows — services, areas, products and more.</p>
<h2>5. It Costs Less Than You Think</h2>
<p>A professional business website starts at just <b>₹4,999</b> with us — less than a single month of most marketing spends. Domain and hosting are separate, and we guide you to buy them in your own name.</p>
<div class="tip"><b>Bottom line:</b> Google profile = people find you. Website = people trust you and enquire. Together, they grow your business.</div>
''',
}

# ============================================================
# CONTACT
# ============================================================
def contact():
    return head('Contact Us | Pratishtha Digital Solutions',
                'Contact Pratishtha Digital Solutions — WhatsApp +91 94202 50546, email pratishthadigitalofficial@gmail.com. Free consultation for video editing, design, websites, Google growth & ads.') + f'''
<body>
{header()}
<main>
<section class="page-hero">
  <div class="container">
    <div class="crumbs"><a href="index.html">Home</a> / Contact</div>
    <h1>Tell Us Your <span class="grad">Requirement</span></h1>
    <p>Fill the form and we will reply on WhatsApp — or reach us directly through any channel below. Free consultation, no obligation.</p>
  </div>
</section>
<section style="padding-top:20px">
  <div class="container contact-grid">
    <div class="contact-cards">
      <div class="contact-card reveal-left"><span class="ic" style="background:#EAF7EF;color:#1FAF57">{ICONS['wa']}</span>
        <div><h3>WhatsApp (Fastest)</h3><p><a href="{WA}" target="_blank" rel="noopener">{PHONE}</a><br>Usually replies within a few hours.</p></div></div>
      <div class="contact-card reveal-left d-1"><span class="ic" style="background:#FFF0E6;color:#E4570A">{ICONS['phone']}</span>
        <div><h3>Call Us</h3><p>Business: <a href="tel:+919420250546">{PHONE}</a><br>Founder: <a href="tel:+917058484880">{PHONE2}</a></p></div></div>
      <div class="contact-card reveal-left d-2"><span class="ic" style="background:#FEF6E0;color:#C9972E">{ICONS['mail']}</span>
        <div><h3>Email</h3><p><!--email_off--><a href="mailto:{EMAIL}">{EMAIL}</a><!--/email_off--></p></div></div>
      <div class="contact-card reveal-left d-3"><span class="ic" style="background:#EAF0F8;color:#0B1F33">{ICONS['pin']}</span>
        <div><h3>Office</h3><p>Chhatrapati Sambhajinagar (Aurangabad),<br>Maharashtra, India — serving clients across India.</p></div></div>
      <div class="contact-card reveal-left d-4"><span class="ic" style="background:#F3EAF8;color:#7B3FBF">{ICONS['users']}</span>
        <div><h3>Service Area</h3><p>Chhatrapati Sambhajinagar &amp; across Maharashtra.<br>Online projects accepted all over India.</p></div></div>
    </div>
    <div class="form-card reveal-right">
      <h3>Send an Enquiry</h3>
      <p>Fill this in — it opens WhatsApp with your message ready to send.</p>
      <form id="enquiryForm">
        <div class="f-row">
          <div class="f-group"><label for="fName">Your Name *</label><input id="fName" type="text" required placeholder="e.g. Rahul Sharma"></div>
          <div class="f-group"><label for="fPhone">Phone / WhatsApp *</label><input id="fPhone" type="tel" required placeholder="e.g. 98XXXXXXXX"></div>
        </div>
        <div class="f-group"><label for="fService">Service Needed</label>
          <select id="fService">
            <option value="video">Video Editing &amp; Reels</option><option value="design">Graphic Design &amp; Branding</option>
            <option value="website">Website Development</option><option value="gbp">Google Business Profile</option>
            <option value="seo">Local SEO</option><option value="social">Social Media Management</option>
            <option value="ads">Paid Ads (Google / Meta)</option><option value="photo">Photography</option>
            <option value="whatsapp">WhatsApp Marketing</option><option value="complete">Complete Digital Presence</option><option value="other">Other</option>
          </select></div>
        <div class="f-group"><label for="fMsg">Tell Us About Your Project</label>
          <textarea id="fMsg" placeholder="What does your business do? What do you need help with?"></textarea></div>
        <button class="btn btn-wa" type="submit">{ICONS['wa']} Send via WhatsApp</button>
      </form>
    </div>
  </div>
</section>
{cta_band()}
</main>
{footer()}
{chatbot()}
{scripts()}
</body>
</html>'''

# ============================================================
# PRICING
# ============================================================
def pricing():
    plans = [
      ('Google Business Profile','₹999','one-time',False,
       ['Complete profile setup','Category & services writing','Photo & cover setup','Review growth guidance','Negative review handling']),
      ('Business Website','₹4,999','one-time',True,
       ['Mobile-responsive website','WhatsApp enquiry button','Basic SEO setup','Google Maps integration','Contact/enquiry forms']),
      ('Social Media Management','₹1,999','/month',False,
       ['Monthly content calendar','Creatives & captions','Posting & hashtags','Page optimisation','Monthly report']),
      ('Ads Management','₹2,999','/month',False,
       ['Google + Meta campaigns','Setup & conversion tracking','Weekly optimisation','Lead quality focus','Performance report']),
      ('Video Editing','Custom','per project',False,
       ['Reels, Shorts & YouTube','Hooks & captions','Color grading','Thumbnails included','Fast turnaround']),
      ('Graphic Design','Custom','per project',False,
       ['Social media creatives','Posters & banners','Logo & brand kit','Print-ready files','Bulk discounts available']),
    ]
    cards = ''
    for t,amt,per,pop,feats in plans:
        lis = ''.join(f'<li>{ICONS["check"]}{f}</li>' for f in feats)
        cards += f'''<div class="price-card reveal{' popular' if pop else ''}">{'<span class="pop-badge">Most Popular</span>' if pop else ''}
  <h3>{t}</h3><p class="plan-fit">{PLAN_FIT[t]}</p><div class="amt">{amt} <small>{per}</small></div><ul>{lis}</ul>
  <a class="btn {'btn-primary' if pop else 'btn-ghost'}" href="contact.html?plan={PLAN_CODES[t]}" style="justify-content:center">Get Started</a></div>'''
    faqs = faq([
      ('Is ad budget included?','No. Ad budget is paid by you directly to Google or Meta. We charge only for managing the campaigns, and you always control your spend.'),
      ('Is domain & hosting included?','No, they are separate. We guide you to purchase them in your own name so you fully own your website and domain.'),
      ('Are there any hidden charges?','No. The price you see is the price you pay for our services. Any third-party cost (domain, hosting, ad budget) is always told to you upfront.'),
      ('Can I upgrade or change plans later?','Yes, anytime. Start with one service and add more as your business grows — no lock-in, no penalties.'),
    ])
    return head('Pricing | Pratishtha Digital Solutions — Transparent Digital Agency Prices',
                'Transparent pricing: Google Business Profile setup ₹999, business website ₹4,999, social media ₹1,999/month, ads management ₹2,999/month. No hidden charges.') + f'''
<body>
{header()}
<main>
<section class="page-hero">
  <div class="container">
    <div class="crumbs"><a href="index.html">Home</a> / Pricing</div>
    <h1>Simple Prices. <span class="grad">No Surprises.</span></h1>
    <p>Start with what you need today and upgrade anytime. Every plan is delivered with clear deliverables and honest reporting.</p>
  </div>
</section>
<section style="padding-top:20px">
  <div class="container">
    <div class="price-grid" style="grid-template-columns:repeat(3,1fr);margin-top:0">{cards}</div>
    <p class="price-note">Ad budget &amp; domain/hosting are separate. GST not applicable (unregistered). For video, design &amp; branding projects, share your requirement for a custom quote.</p>
  </div>
</section>
<section class="section-alt">
  <div class="container">
    <div class="center reveal"><span class="eyebrow">Pricing FAQ</span>
      <h2 class="sec-title">Before You <span class="grad">Ask...</span></h2></div>
    {faqs}
  </div>
</section>
{cta_band()}
</main>
{footer()}
{chatbot()}
{scripts()}
</body>
</html>'''

# ============================================================
# BUILD
# ============================================================
def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content)
    print('wrote', path)

def main():
    write('index.html', home())
    write('services.html', services())
    write('work.html', work())
    write('about.html', about())
    write('blog.html', blog_index())
    for i,p in enumerate(POSTS):
        prev_p = POSTS[i-1] if i > 0 else None
        next_p = POSTS[i+1] if i < len(POSTS)-1 else None
        write(f'blog/{p["slug"]}.html', post_page(p, POST_BODIES[p['slug']], prev_p, next_p))
    write('contact.html', contact())
    write('pricing.html', pricing())
    write('robots.txt', 'User-agent: *\nAllow: /\nSitemap: https://www.pratishthadigital.com/sitemap.xml\n')
    pages = ['','services.html','work.html','about.html','blog.html','pricing.html','contact.html'] + [f'blog/{p["slug"]}.html' for p in POSTS]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for pg in pages:
        sm.append(f'  <url><loc>https://www.pratishthadigital.com/{pg}</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>')
    sm.append('</urlset>')
    write('sitemap.xml', '\n'.join(sm))
    write('llms.txt', '''# Pratishtha Digital Solutions
> Full-service digital agency in Chhatrapati Sambhajinagar (Aurangabad), Maharashtra, India. Tagline: Building Reputation. Creating Impact. Founder: Arjunkumar S. Udawant.
> Services: Video Editing & Reels, Graphic Design & Branding, Website Development, Google Business Profile, Local SEO, Social Media Management, Paid Ads (Google & Meta), Photography, WhatsApp Marketing, Motion Graphics, Print Design, Reputation Management.
> Contact: WhatsApp +91 94202 50546 · Founder +91 70584 84880 · Email pratishthadigitalofficial@gmail.com · Website https://www.pratishthadigital.com
> Pricing: Google Business Profile setup ₹999 one-time · Business website ₹4,999 one-time · Social media ₹1,999/month · Ads management ₹2,999/month. Ad budget & domain/hosting separate.
''')
    print('DONE')

if __name__ == '__main__':
    main()
