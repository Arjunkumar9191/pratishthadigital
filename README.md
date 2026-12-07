# Pratishtha Digital Solutions — Agency Website

Light-theme, multi-page agency website with Xentrox-style scroll motion.
**Tagline:** Building Reputation. Creating Impact.

## Languages
Three complete static versions of every page are included:
- English: `index.html`, `services.html`, etc.
- Hindi: `index.hi.html`, `services.hi.html`, etc.
- Marathi: `index.mr.html`, `services.mr.html`, etc.

The header language dropdown switches between them and remembers the selected page.
Hindi and Marathi use local Noto Sans Devanagari fonts for correct rendering.
Blog posts are translated too, and the Prath chatbot answers in the selected language.

## Live Pages
- `index.html` — hero, marquees, animated counters, scroll-text statement, about/founder,
  sticky stacking service cards (12 capabilities, all with photos), portfolio, process,
  testimonials, blog, pricing, FAQ
- `services.html` — all 12 services with deliverables
- `work.html` — portfolio grid
- `about.html` — story, founder, team photo, values
- `blog.html` + `blog/*.html` — 3 SEO articles
- `pricing.html`, `contact.html` (WhatsApp enquiry form)
- `robots.txt`, `sitemap.xml`, `llms.txt`

## Motion System (vanilla JS, no libraries)
- Scroll reveals: IntersectionObserver, 32px offset, 0.9s expo easing
- Scroll-text "text-through-space" with smoothstep easing
- Decode/scramble hero wordmark
- Atmospheric particle canvas (pauses off-screen)
- Sticky stack-lock service cards with scale/brightness depth
- Expo-eased counters, marquees, FAQ accordion, page hero intros
- `prefers-reduced-motion` fully respected

## AI Chatbot ("Prath")
Rule-based assistant in `app.js` — answers services, pricing, timelines, location,
contact; every answer escalates to WhatsApp (wa.me/919420250546).

## Tech
- Pure HTML/CSS/JS — no build step, no CDN, no dependencies
- Fonts: Sora + Inter (local `.woff2` in `fonts/`)
- Images: local JPGs in `images/` (optimised, 16 images, all used)
- Fully responsive; all 30 language pages checked on desktop and mobile
- Concept work is labelled transparently; no invented client counts or ranking claims

## Deploy (Hostinger)
1. hPanel → File Manager → `public_html`
2. Delete the old site files (back up first)
3. Upload ALL files and folders so `index.html` sits directly in `public_html`
   (keep the `.hi.html` / `.mr.html` files and `chat-i18n.js` alongside it)
4. Hard refresh (Ctrl+Shift+R) to clear cache

## Business Details (keep consistent)
- WhatsApp / Call: +91 94202 50546
- Founder: +91 70584 84880
- Email: pratishthadigitalofficial@gmail.com
- Base: Chhatrapati Sambhajinagar (Aurangabad), Maharashtra
