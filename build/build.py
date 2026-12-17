"""Builds the Miele Satellite Antenna pages into ../public ."""
import json, os, html
HERE = os.path.dirname(os.path.abspath(__file__))
from datetime import date
from data import TOWNS, SERVICES, FAQ, DIY_BRANDS, DIY_PARTS, town_report, region_summary, RATING_TEXT, channel_count, TOTAL_CHANNELS

OUT = os.path.join(HERE, "..", "public")
DOMAIN = "https://www.mielesatelliteantenna.com"
TODAY = date.today().isoformat()
VER = "13"
# Christmas hat, lights, snow and countdown on the home page. Shown Dec 1 - Jan 6 only (see site.js).
HOLIDAY = True
PHONE = "905-684-1900"
TEL = "tel:+19056841900"
EMAIL = "info@mielesatelliteantenna.com"
FACEBOOK = "https://www.facebook.com/Miele-Satellite-Antenna-439481069583224/"
X_URL = "https://x.com/MieleSatellites"
TV_GUIDE = "https://www.ontvtonight.com/ca/guide/listings/StCatharinesNight.html"
GOOGLE_REVIEWS = "https://www.google.com/maps/search/?api=1&query=Miele+Satellite+Antenna+St.+Catharines"

ICON_PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5z"/></svg>'
ICON_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
ICON_CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z"/></svg>'
ICON_FB = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8V6.1c0-.8.2-1.3 1.4-1.3H17V2h-2.6C11.3 2 10.5 3.6 10.5 6v2H8v3h2.5v11H14V11h2.6l.4-3z"/></svg>'
ICON_TV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 6h-7.6l3.3-3.3-.7-.7L12 6 8 2l-.7.7L10.6 6H3a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h18a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2zm0 13H3V8h18z"/></svg>'
ICON_X = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.2-8.3L1.9 3h6.4l4.4 5.8zm-1.1 16.2h1.7L7.4 4.7H5.6z"/></svg>'

e = html.escape


def head(title, desc, path, extra=""):
    canon = DOMAIN + path
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{canon}">
  <meta name="theme-color" content="#5066b3">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Miele Satellite Antenna">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{DOMAIN}/images/satellite-13.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@MieleSatellites">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon-180x180.png">
  <link rel="manifest" href="/assets/manifest.json">
  <link rel="preload" href="/fonts/opensans.woff" as="font" type="font/woff" crossorigin>
  <link rel="stylesheet" href="/css/site.css?v={VER}">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''


def header(home=False):
    p = "" if home else "/"
    links = [("starlink", "#starlink"), ("services", "#our-services"), ("channels", "#channels"), ("savings", "#savings"),
             ("gallery", "#gallery"), ("faq", "#faq"), ("contact", "#quote")]
    links.insert(2, ("parts", "/parts.php"))
    items = "\n".join(f'        <li><a href="{h if h.startswith('/') else p + h}">{t}</a></li>' for t, h in links)
    hat = '<img class="santa-hat holiday-only" src="/images/santa-hat.svg" alt="" width="40" height="33">' if (home and HOLIDAY) else ""
    bulbs = "".join('<i></i>' for _ in range(40))
    banner = (f'''<div class="holiday-banner holiday-only" role="note">
  <div class="lights" aria-hidden="true">{bulbs}</div>
  <div class="container">
    <p class="hb-greet"><span class="snow" aria-hidden="true">&#10052;</span> <strong id="hb-title">Merry Christmas &amp; Happy New Year</strong> <span class="snow" aria-hidden="true">&#10052;</span></p>
    <p class="hb-sub">from the Miele family to everybody!</p>
    <div class="countdown" id="countdown" hidden>
      <span class="cd-label" id="cd-label">Christmas in</span>
      <span class="cd-box"><b id="cd-d">0</b><small>days</small></span>
      <span class="cd-box"><b id="cd-h">0</b><small>hrs</small></span>
      <span class="cd-box"><b id="cd-m">0</b><small>min</small></span>
      <span class="cd-box"><b id="cd-s">0</b><small>sec</small></span>
    </div>
  </div>
</div>
''' if (home and HOLIDAY) else "")
    return banner + f'''<div class="topbar"><div class="container">
  <div><span>Family-run since 1993</span><span>Serving the whole Niagara Region</span></div>
  <div><a href="{TEL}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div></div>
<header class="site-header">
  <div class="container header-inner">
    <div class="brand-wrap">
    <a class="brand" href="{'#home' if home else '/'}" aria-label="Miele Satellite Antenna - home">
      <span class="brand-logo"><img src="/images/logo-icon.png" alt="" width="52" height="40">{hat}</span>
      <span class="brand-name">Miele<small>satellite antenna</small></span>
    </a>
    <a class="tvguide-link" href="{TV_GUIDE}" target="_blank" rel="noopener">&#128250; TV guide &middot; what&#39;s on tonight</a>
    </div>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="main-nav">
      <span></span><span></span><span></span>
    </button>
    <nav class="main-nav" id="main-nav" aria-label="Main">
      <ul>
{items}
        <li><a class="btn nav-call" href="{p}#quote">Free quote</a></li>
      </ul>
    </nav>
  </div>
</header>
'''


def footer():
    town_links = "".join(f'<li><a href="/areas/{s}.html">{e(n)}</a></li>' for s, n, *_ in TOWNS)
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <h3 class="brand-title">Miele Satellite Antenna</h3>
        <p>St. Catharines &amp; the whole Niagara Region, Ontario<br>
        T.: <a href="{TEL}">+1 {PHONE}</a><br>
        <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <div class="social">
          <a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook">{ICON_FB}</a>
          <a href="{X_URL}" target="_blank" rel="noopener" aria-label="X (Twitter)">{ICON_X}</a>
        </div>
      </div>
      <div>
        <h3>quick links</h3>
        <ul>
          <li><a href="/">home</a></li>
          <li><a href="/services.html">all services</a></li>
          <li><a href="/parts.php">parts store</a></li>
          <li><a href="/#channels">channel finder</a></li>
          <li><a href="/#savings">savings calculator</a></li>
          <li><a href="{TV_GUIDE}" target="_blank" rel="noopener">tv guide (on tv tonight)</a></li>
          <li><a href="/#faq">faq</a></li>
          <li><a href="/#quote">free quote</a></li>
          <li><a href="/privacy-policy.html">privacy policy</a></li>
        </ul>
      </div>
      <div>
        <h3>areas we serve</h3>
        <ul class="areas-foot">{town_links}</ul>
      </div>
    </div>
    <p class="copy">Copyright &copy; <span id="year">{date.today().year}</span> Miele Satellite Antenna. All rights reserved.</p>
  </div>
</footer>

<div class="action-bar">
  <a class="btn" href="{TEL}">{ICON_PHONE} Call now</a>
  <a class="btn outline" href="/#quote">Free quote</a>
</div>

<script src="/js/site.js?v={VER}"></script>
</body>
</html>
'''


def town_options(selected=""):
    opts = ['<option value="">Choose your town…</option>']
    for s, n, *_ in TOWNS:
        sel = " selected" if s == selected else ""
        opts.append(f'<option value="{s}"{sel}>{e(n)}</option>')
    return "\n".join(opts)


def service_options():
    opts = ['<option value="">Choose a service…</option>']
    for _, name, *_ in SERVICES:
        opts.append(f'<option>{e(name[0].upper() + name[1:])}</option>')
    opts.append('<option>DIY parts / other</option>')
    return "\n".join(opts)


def quote_form():
    return f'''<form class="form" id="contact-form" action="/contact.php" method="post" enctype="multipart/form-data" novalidate>
          <div class="form-row">
            <div><label for="f-name">Name <span class="req">*</span></label>
              <input id="f-name" name="name" type="text" autocomplete="name" required maxlength="100"></div>
            <div><label for="f-phone">Telephone <span class="req">*</span></label>
              <input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required maxlength="40"></div>
          </div>
          <div><label for="f-email">Email <span class="req">*</span></label>
            <input id="f-email" name="email" type="email" autocomplete="email" inputmode="email" required maxlength="150"></div>
          <div class="form-row">
            <div><label for="f-town">Town</label>
              <select id="f-town" name="town">{town_options()}<option value="other">Other</option></select></div>
            <div><label for="f-service">What do you need?</label>
              <select id="f-service" name="service">{service_options()}</select></div>
          </div>
          <div><label for="f-message">Tell us about your home or the problem</label>
            <textarea id="f-message" name="message" maxlength="5000" placeholder="e.g. two-storey house, want Toronto and Buffalo channels on 3 TVs"></textarea></div>
          <div class="file-drop">
            <label for="f-photos">Add photos (optional)</label>
            <input id="f-photos" name="photos[]" type="file" accept="image/*" multiple>
            <small>Your roof, current antenna or dish. Up to 3 photos, 8 MB each.</small>
            <div class="thumbs" id="thumbs"></div>
          </div>
          <div class="hp" aria-hidden="true"><label for="f-website">Leave this empty</label>
            <input id="f-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
          <input type="hidden" name="ts" id="f-ts" value="">
          <div class="form-status" id="form-status" role="status" aria-live="polite"></div>
          <button class="btn" type="submit">Send my request</button>
        </form>'''


def contact_info():
    return f'''<ul class="contact-info">
            <li>{ICON_PHONE}<div>Phone<br><a href="{TEL}">+1 {PHONE}</a></div></li>
            <li>{ICON_MAIL}<div>Email<br><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
            <li>{ICON_PIN}<div>Service area<br><strong>St. Catharines &amp; the whole Niagara Region</strong></div></li>
          </ul>'''


ARROW = '<svg class="arrow" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 3 29 33 20 27 11 33z"/></svg>'

# ============================================================ HOME
def build_home():
    services = "\n".join(
        f'<li class="reveal"><a href="/services.html#{s}"><img src="/images/{icon}" alt="" width="64" height="64" loading="lazy">{e(name)}</a></li>'
        for s, name, icon, _ in SERVICES)
    gallery = "\n".join(
        f'<button type="button" data-full="/images/gallery/job-{i}.jpg" aria-label="View photo {i}"><img src="/images/gallery/job-{i}.jpg" alt="Antenna and satellite installation by Miele Satellite Antenna" loading="lazy" width="1000" height="665"></button>'
        for i in range(1, 7))
    faq = "\n".join(f'<details><summary>{e(q)}</summary><p>{a}</p></details>' for q, a in FAQ)
    parts = "".join(f"<li>{e(p)}</li>" for p in DIY_PARTS)
    brands = "".join(f"<li>{e(b)}</li>" for b in DIY_BRANDS)
    area_links = "".join(f'<li><a href="/areas/{s}.html">{e(n)}</a></li>' for s, n, *_ in TOWNS)

    ld = {
        "@context": "https://schema.org", "@type": "LocalBusiness",
        "name": "Miele Satellite Antenna", "url": DOMAIN + "/",
        "telephone": "+1-905-684-1900", "email": EMAIL, "foundingDate": "1993",
        "image": DOMAIN + "/images/satellite-13.jpg",
        "address": {"@type": "PostalAddress", "addressLocality": "St. Catharines",
                    "addressRegion": "ON", "addressCountry": "CA"},
        "areaServed": [n for _, n, *_ in TOWNS],
        "sameAs": [FACEBOOK, X_URL],
    }
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(
            __import__("re").sub("<[^>]+>", "", a))}} for q, a in FAQ]}
    extra = ('  <script type="application/ld+json">' + json.dumps(ld) + '</script>\n'
             '  <script type="application/ld+json">' + json.dumps(faq_ld) + '</script>\n')

    page = head("Miele Satellite Antenna | Antenna & Satellite Installation in the Niagara Region",
                "Family-run antenna and satellite installation, repair and sales in St. Catharines and the whole Niagara Region since 1993. Free quotes: 905-684-1900.",
                "/", extra) + header(home=True) + f'''
<main id="main">

  <section class="hero" id="home">
    <div class="hero-art" id="hero-art" aria-hidden="true"></div>
    <canvas class="snowfall holiday-only" id="snowfall" aria-hidden="true"></canvas>
    <div class="container">
      <img class="hero-logo" src="/images/logo-icon-white.png" alt="" width="90" height="70">
      <ul class="badges">
        <li class="badge-new"><a href="#starlink">NEW: Starlink installation</a></li>
        <li>{ICON_CHECK} Family-owned since 1993</li>
        <li>{ICON_CHECK} Neat, tidy installs</li>
        <li>{ICON_CHECK} Free quotes</li>
      </ul>
      <h1>Free HD TV,<strong>installed right.</strong></h1>
      <p class="hero-tagline">Reliable. No monthly bill. Built for Niagara weather.</p>
      <p>Antenna and satellite installation, repair and parts for St. Catharines and the whole Niagara Region. Cut the cable bill and watch Toronto, Hamilton and Buffalo channels for free.</p>
      <div class="hero-actions">
        <a class="btn" href="{TEL}">{ICON_PHONE} Call {PHONE}</a>
        <a class="btn ghost" href="#channels">See what channels you can get</a>
      </div>
    </div>
  </section>

  <section class="stats" aria-label="Miele at a glance">
    <div class="container">
      <ul>
        <li><strong data-count="1993" data-plain="1">1993</strong><span>family-run since</span></li>
        <li><strong data-count="{date.today().year - 1993}" data-suffix="+" data-years="1">{date.today().year - 1993}+</strong><span>years of experience</span></li>
        <li><strong data-count="60" data-suffix="+">60+</strong><span>free TV channels in reach</span></li>
        <li><strong data-count="{len(TOWNS)}">{len(TOWNS)}</strong><span>Niagara communities served</span></li>
      </ul>
    </div>
  </section>

  <section class="section starlink" id="starlink">
    <div class="container">
      <div class="starlink-grid">
        <div class="reveal">
          <span class="new-tag">New service</span>
          <h2 style="text-transform:none">Starlink installation</h2>
          <p class="lead">Got a Starlink kit, or thinking about one? Let a local installer put it up properly, so it stays put through Niagara wind, snow and ice.</p>
          <ul class="tick-list starlink-list">
            <li>Roof, chimney, wall &amp; pole mounts</li>
            <li>Standard and compact dishes</li>
            <li>Clear-sky spot checked before we drill</li>
            <li>Neat cable run, sealed through the wall</li>
            <li>Router set up for the best Wi-Fi</li>
            <li>Moving a dish off the ground or deck</li>
          </ul>
          <div class="hero-actions">
            <a class="btn" href="#quote" data-service="Starlink installation">Get a Starlink quote</a>
            <a class="btn outline-blue" href="{TEL}">{ICON_PHONE} {PHONE}</a>
          </div>
        </div>
        <div class="starlink-photos reveal">
          <figure class="sl-main"><img src="/images/starlink/starlink-1.jpg" alt="Installer setting up a Starlink dish on a brick chimney" width="600" height="450"><figcaption>Roof &amp; chimney mounts</figcaption></figure>
          <figure><img src="/images/starlink/starlink-2.jpg" alt="Starlink dish on a pole beside a travel trailer" width="600" height="450" loading="lazy"><figcaption>Pole &amp; RV mounts</figcaption></figure>
          <figure><img src="/images/starlink/starlink-3.jpg" alt="Starlink dish on its stand outdoors among trees" width="600" height="450" loading="lazy"><figcaption>Cottages &amp; compact kits</figcaption></figure>
        </div>
      </div>
      <p class="sl-note">Starlink is a trademark of Space Exploration Technologies Corp. Miele Satellite Antenna is an independent local installer. Top photo: Horacio Cambeiro / Wikimedia Commons, <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a> (cropped).</p>
    </div>
  </section>

  <section class="section" id="about-us">
    <div class="container about-grid">
      <div class="reveal">
        <h2>about us</h2>
        <p>Miele Satellite &amp; Antenna is a local, family-operated business founded in 1993, specializing in antenna and satellite installation, repairs and sales. We are based in St. Catharines, Ontario, and serve the whole Niagara Region.</p>
        <p>As a small local company, our reputation is of utmost importance, and it's how we receive the large majority of our work. We use only top-quality products, installed to a high, neat and tidy standard, and we give excellent after-sales service should you have any problems.</p>
        <p>We are always available to answer questions by phone or email, and we always aim to do a good job at a fair price.</p>
        <ul class="area-links" aria-label="Areas we serve">{area_links}</ul>
      </div>
      <img class="reveal" src="/images/satellite-17.jpg" alt="HD TV antenna mounted on a mast against a blue sky" width="1000" height="665" loading="lazy">
    </div>
  </section>

  <section class="section soft center" id="our-services">
    <div class="container">
      <h2>our services</h2>
      <p class="lead">From a single antenna repair to a complete tower installation, we do it all, and we do it neatly.</p>
      <ul class="services">
{services}
      </ul>
      <a class="more-link" href="/services.html">More about our services &rarr;</a>
    </div>
  </section>

  <section class="section" id="channels">
    <div class="container">
      <h2>which channels can you get?</h2>
      <p class="lead">Niagara sits between Toronto, Hamilton and Buffalo, which makes it one of the best places in Canada for free antenna TV. Pick your town to see which of the {TOTAL_CHANNELS} channels and sub-channels you can expect, and which way to point your antenna.</p>
      <div class="finder reveal" id="finder">
        <div class="finder-controls">
          <label for="town-select">Your town</label>
          <select id="town-select">{town_options("st-catharines")}</select>
        </div>
        <div id="finder-out" aria-live="polite"></div>
        <p class="finder-note">Tap any channel to see what&#39;s on it. Reception is an estimate, based on distance and direction to each broadcast tower. Hills, trees and tall buildings can change what you receive. We will check the actual signal at your home for free with professional meters.</p>
        <div class="finder-cta">
          <a class="btn" href="#quote">Book a free signal check</a>
          <a class="btn outline" href="{TEL}">{ICON_PHONE} {PHONE}</a>
          <a class="btn outline" href="{TV_GUIDE}" target="_blank" rel="noopener">{ICON_TV} What's on TV tonight</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section savings" id="savings">
    <div class="container calc">
      <div class="reveal">
        <h2>cut your cable bill</h2>
        <p>An antenna is a one-time cost. After that, every channel it receives is free in full HD, for as long as you own your home. See how much you are spending on TV today.</p>
        <p>Many families keep a streaming service or two and use an antenna for local news, sports and network shows.</p>
      </div>
      <div class="calc-box reveal">
        <label for="bill">My monthly TV bill</label>
        <div class="bill-row">
          <input id="bill" type="range" min="20" max="250" step="5" value="90" aria-describedby="bill-out">
          <output class="bill-out" id="bill-out" for="bill">$90</output>
        </div>
        <div class="calc-results">
          <div><strong id="r1">$1,080</strong><span>per year</span></div>
          <div><strong id="r5">$5,400</strong><span>in 5 years</span></div>
          <div><strong id="r10">$10,800</strong><span>in 10 years</span></div>
        </div>
        <p class="calc-note">That is what you could stop paying for TV. With an antenna, local channels cost $0 a month.</p>
        <a class="btn" href="#quote" style="width:100%;margin-top:14px">Get my free antenna quote</a>
      </div>
    </div>
  </section>

  <section class="section soft center" id="gallery">
    <div class="container">
      <h2>our work</h2>
      <p class="lead">Neat, solid installations built to handle Niagara weather.</p>
      <div class="gallery" id="gallery-grid">
{gallery}
      </div>
    </div>
  </section>

  <section class="section" id="reviews">
    <div class="container">
      <h2>what our customers say</h2>
      <p class="lead">Most of our work comes from word of mouth and returning customers. Were you happy with our work? A quick Google review really helps a small local business.</p>
      <div class="reviews-box">
        <!-- REVIEWS: copy this block for each real customer review, then remove the comment marks.
        <div class="review">
          <div class="stars" aria-label="5 out of 5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
          <p>"Paste the customer's own words here."</p>
          <strong>Customer first name, Town</strong>
        </div>
        -->
        <div class="review-cta">
          <div class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
          <p><strong>Had us out to your home?</strong><br>Tell others about your experience.</p>
          <a class="btn" href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">Review us on Google</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section soft" id="diy">
    <div class="container diy">
      <div class="reveal">
        <h2>do-it-yourself parts</h2>
        <p>Prefer to install it yourself? We carry all the parts you need, and we are happy to give you advice so you get it right the first time. Call ahead to check what's in stock.</p>
        <ul class="brands" aria-label="Brands">{brands}</ul>
        <p style="margin-top:20px"><a class="btn" href="/parts.php">Shop parts online</a></p>
      </div>
      <ul class="tick-list reveal">{parts}</ul>
    </div>
  </section>

  <section class="section skills" id="our-skills">
    <div class="container">
      <h2>why choose us</h2>
      <ul class="skill-list">
        <li><strong>{date.today().year - 1993}+ years</strong>of experience, serving Niagara since 1993</li>
        <li><strong>Troubleshooting</strong>and repair of antennas &amp; satellites, whoever installed them</li>
        <li><strong>Latest equipment</strong>professional signal meters to aim every install precisely</li>
        <li><strong>Best signal</strong>the best possible reception for your home and every TV</li>
      </ul>
    </div>
  </section>

  <section class="section soft center" id="faq">
    <div class="container">
      <h2>questions &amp; answers</h2>
      <div class="faq">
{faq}
      </div>
    </div>
  </section>

  <section class="section" id="quote">
    <div class="container">
      <h2>get a free quote</h2>
      <p class="lead">Tell us what you need. Photos of your roof or current setup help us give you an accurate price, often without a visit.</p>
      <div class="contact-grid">
        <div>
          {contact_info()}
          <iframe class="map" title="Map: our service area, the Niagara Region" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
            src="https://www.google.com/maps?q=Niagara+Region,+Ontario&amp;z=9&amp;output=embed"></iframe>
        </div>
        {quote_form()}
      </div>
    </div>
  </section>

</main>

<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo">
  <button type="button" aria-label="Close">&times;</button>
  <img src="" alt="">
</div>
''' + footer().replace('<script src="/js/site.js', '<script src="/js/channels-data.js?v=' + VER + '"></script>\n<script src="/js/site.js')
    open(os.path.join(OUT, "index.html"), "w").write(page)


# ============================================================ SERVICES
def build_services():
    blocks = "\n".join(f'''      <div class="svc-block" id="{s}">
        <img src="/images/{icon}" alt="" width="64" height="64" loading="lazy">
        <div><h2>{e(name[0].upper() + name[1:])}</h2><p>{e(text)}</p></div>
      </div>''' for s, name, icon, text in SERVICES)
    page = head("Services | Miele Satellite Antenna, Niagara Region",
                "HD antenna installation and repair, satellite installation and relocation, towers, rotors, multi-TV hook-ups and more across the Niagara Region.",
                "/services.html") + header() + f'''
<main id="main">
  <section class="page-head"><div class="container">
    <div class="crumbs"><a href="/">Home</a> / Services</div>
    <h1>Our services</h1>
    <p>Everything for free over-the-air TV and satellite in the Niagara Region, from one family business since 1993.</p>
  </div></section>
  <section class="section"><div class="container">
{blocks}
    <div class="cta-band">
      <h2 style="text-transform:none">Not sure what you need?</h2>
      <p>Call us or send a few photos. We'll tell you honestly what will work best.</p>
      <div class="hero-actions"><a class="btn" href="{TEL}">{ICON_PHONE} {PHONE}</a><a class="btn ghost" href="/#quote">Free quote</a></div>
    </div>
  </div></section>
</main>
''' + footer()
    open(os.path.join(OUT, "services.html"), "w").write(page)


# ============================================================ TOWN PAGES
def build_towns(reports):
    for slug, name, lat, lon in TOWNS:
        rows = reports[slug]["rows"]
        summ = reports[slug]["summary"]
        good_ch = channel_count(rows)
        possible_ch = channel_count(rows, ("fringe",))
        tor, buf = summ["Toronto"], summ["Buffalo"]
        groups = "<div>"
        for region in ("Toronto", "Hamilton", "Niagara", "Buffalo"):
            if region == "Buffalo":
                groups += "</div><div>"
            items = "".join(
                f'<li><span class="ch-num">{r["ch"]}</span><span class="ch-net"><a href="{r["url"]}" target="_blank" rel="noopener" title="What&#39;s on {e(r["net"])}">{e(r["net"])}</a><small>{r["call"]} · {r["km"]} km {r["dir"]}</small></span><span class="pill {r["rating"]}">{RATING_TEXT[r["rating"]]}</span>'
                + (('<ul class="ch-subs">' + "".join(f'<li><a href="{x["url"]}" target="_blank" rel="noopener" title="What&#39;s on {e(x["net"])}"><b>{x["ch"]}</b> {e(x["net"])}</a></li>' for x in r["subs"]) + '</ul>') if r["subs"] else '')
                + '</li>'
                for r in rows if r["region"] == region)
            groups += f'<div class="ch-group"><h3>{region}</h3><ul class="ch-list">{items}</ul></div>'
        if good_ch >= 45:
            verdict = f"{name} is a great spot for antenna TV"
        elif good_ch >= 25:
            verdict = f"{name} gets plenty of free channels"
        else:
            verdict = f"{name} can get free TV with the right antenna"
        others = "".join(f'<li><a href="/areas/{s}.html">{e(n)}</a></li>' for s, n, *_ in TOWNS if s != slug)
        services = "".join(f'<li><a href="/services.html#{s}">{e(n)}</a></li>' for s, n, *_ in SERVICES)
        intro = (f"{name} is about {tor['km']} km from the CN Tower in Toronto (to the {tor['dir']}) and about "
                 f"{buf['km']} km from the Buffalo broadcast towers (to the {buf['dir']}). With a properly installed "
                 f"outdoor antenna, most homes in {name} can expect around {good_ch} free channels (including sub-channels) with a good or strong signal"
                 + (f", plus about {possible_ch} more that are possible with a larger antenna or amplifier." if possible_ch else "."))
        page = head(f"Antenna & Satellite Installation in {name} | Miele Satellite Antenna",
                    f"HD antenna and satellite installation and repair in {name}. See which Toronto and Buffalo TV channels you can get in {name}. Free quotes: {PHONE}.",
                    f"/areas/{slug}.html") + header() + f'''
<main id="main">
  <section class="page-head"><div class="container">
    <div class="crumbs"><a href="/">Home</a> / Areas / {e(name)}</div>
    <h1>Antenna &amp; satellite installation in {e(name)}</h1>
    <p>Local, family-run service from St. Catharines since 1993. Free quotes and honest advice.</p>
  </div></section>
  <section class="section"><div class="container">
    <h2 style="text-transform:none">{e(verdict)}</h2>
    <p>{e(intro)}</p>
    <p>Toronto and Buffalo are in different directions from {e(name)}, so to get both we usually recommend a rotor or a two-antenna setup. We will test the signal at your home and recommend the simplest setup that gets you the channels you want.</p>
    <div class="finder" style="margin-top:20px">
      <p class="ch-total"><strong>{good_ch}</strong> channels with a good or strong signal in {e(name)} <small>(counting sub-channels like 2.2 and 7.3)</small></p>
      <div class="ch-cols">{groups}</div></div>
      <p class="finder-note">Tap any channel to see what&#39;s on it. Reception is an estimate, based on distance and direction to each broadcast tower. Your exact location, hills and trees can change what you receive.</p>
      <p style="margin:14px 0 0"><a class="btn outline" style="background:#fff;color:var(--blue)" href="{TV_GUIDE}" target="_blank" rel="noopener">{ICON_TV} What's on TV tonight</a></p>
    </div>
    <h2 style="text-transform:none;margin-top:48px">Our services in {e(name)}</h2>
    <ul class="area-links">{services}</ul>
    <div class="cta-band">
      <h2 style="text-transform:none">Get a free quote in {e(name)}</h2>
      <p>Call us or send a few photos of your home and we'll get back to you quickly.</p>
      <div class="hero-actions"><a class="btn" href="{TEL}">{ICON_PHONE} {PHONE}</a><a class="btn ghost" href="/#quote">Free quote</a></div>
    </div>
    <h2 style="text-transform:none;margin-top:48px">Other areas we serve</h2>
    <ul class="area-links">{others}</ul>
  </div></section>
</main>
''' + footer()
        open(os.path.join(OUT, "areas", f"{slug}.html"), "w").write(page)


# ============================================================ PRIVACY & 404
PRIVACY = open(os.path.join(HERE, "privacy_body.html")).read()


def build_privacy():
    page = head("Privacy Policy | Miele Satellite Antenna",
                "This Privacy Policy governs the manner in which mielesatelliteantenna.com collects, uses, maintains and discloses information collected from users.",
                "/privacy-policy.html") + header() + PRIVACY + footer()
    open(os.path.join(OUT, "privacy-policy.html"), "w").write(page)


def build_404():
    page = head("Page not found | Miele Satellite Antenna", "Page not found.", "/404.html",
                '  <meta name="robots" content="noindex">\n') + header() + f'''
<main id="main">
  <section class="page-head"><div class="container"><h1>Page not found</h1></div></section>
  <section class="section"><div class="container">
    <p>Sorry, the page you are looking for doesn't exist or has moved.</p>
    <div class="hero-actions" style="flex-direction:row;flex-wrap:wrap"><a class="btn" href="/">Go to the home page</a><a class="btn outline" style="background:#fff;color:var(--blue)" href="{TEL}">{ICON_PHONE} {PHONE}</a></div>
  </div></section>
</main>
''' + footer()
    open(os.path.join(OUT, "404.html"), "w").write(page)


def build_parts():
    php_top = """<?php
require __DIR__ . '/includes/shop.php';
$settings = shop_settings();
$all = array_values(array_filter(shop_items(), function ($i) { return in_array($i['status'], ['available', 'reserved'], true); }));
$cats = array_values(array_unique(array_filter(array_map(function ($i) { return $i['category']; }, $all))));
sort($cats);
?>"""
    body = head("Antenna & Satellite Parts for Sale | Miele Satellite Antenna, St. Catharines",
                "Antennas, mounts, masts, cable, splitters and satellite parts for sale in St. Catharines. Reserve online, pick up or get it delivered in the Niagara Region.",
                "/parts.php") + header() + f'''
<main id="main">
  <section class="page-head"><div class="container">
    <div class="crumbs"><a href="/">Home</a> / Parts store</div>
    <h1>Parts store</h1>
    <p>Antennas, mounts, cable and more. Reserve online and we deliver it to you, or pick it up by appointment. Pay in person.</p>
  </div></section>
  <section class="section" style="padding-top:28px"><div class="container">
    <div class="shop-info">
      <div><strong>Reserve online</strong>No payment online. Pay on delivery or at pickup.</div>
      <div><strong>Delivery</strong><?= $settings['delivery_enabled'] ? 'We deliver anywhere in the ' . h($settings['delivery_area']) . ' for ' . shop_money($settings['delivery_fee']) . '.' : 'Pickup only for now.' ?></div>
      <div><strong>Pickup</strong><?= h($settings['pickup_note']) ?></div>
    </div>
<?php if (!$all): ?>
    <div class="shop-empty"><p><strong>New items are coming soon.</strong><br>Looking for something specific? Call <a href="{TEL}">{PHONE}</a>, we probably have it.</p></div>
<?php else: ?>
<?php if (count($cats) > 1): ?>
    <div class="shop-filters" role="group" aria-label="Filter by type"><button type="button" class="on" data-cat="">All</button><?php foreach ($cats as $c): ?><button type="button" data-cat="<?= h($c) ?>"><?= h($c) ?></button><?php endforeach; ?></div>
<?php endif; ?>
    <div class="shop-grid" id="shop-grid">
<?php foreach ($all as $it): ?>
      <article class="shop-card<?= $it['status'] === 'reserved' ? ' is-reserved' : '' ?>" id="item-<?= h($it['id']) ?>" data-cat="<?= h($it['category']) ?>">
        <div class="sc-photo"><?php if ($it['photos']): ?><img src="/shop-photos/<?= h($it['photos'][0]) ?>" alt="<?= h($it['title']) ?>" loading="lazy"><?php endif; ?><?php if ($it['condition'] === 'New'): ?><span class="sc-tag">New</span><?php endif; ?></div>
        <div class="sc-body">
          <h3><?= h($it['title']) ?></h3>
          <div class="sc-price"><?= shop_money($it['price']) ?></div>
          <div class="sc-meta"><?= h($it['condition']) ?><?= !empty($it['delivery']) && $settings['delivery_enabled'] ? ' · pickup or delivery' : ' · pickup' ?></div>
          <button class="btn" type="button" data-open="<?= h($it['id']) ?>">View &amp; reserve</button>
        </div>
        <script type="application/json" class="item-data"><?= json_encode(['id' => $it['id'], 'title' => $it['title'], 'price' => (float) $it['price'], 'priceText' => shop_money($it['price']), 'condition' => $it['condition'], 'qty' => (int) $it['qty'], 'notes' => $it['notes'] ?? '', 'description' => $it['description'], 'delivery' => !empty($it['delivery']) && $settings['delivery_enabled'], 'photos' => $it['photos'], 'status' => $it['status']], JSON_HEX_TAG | JSON_HEX_AMP) ?></script>
      </article>
<?php endforeach; ?>
    </div>
<?php endif; ?>
    <div class="cta-band">
      <h2 style="text-transform:none">Need it installed?</h2>
      <p>We have been installing antennas and satellites in Niagara since 1993. Buy the part, and we can put it up for you.</p>
      <div class="hero-actions"><a class="btn" href="{TEL}">{ICON_PHONE} {PHONE}</a><a class="btn ghost" href="/#quote">Free installation quote</a></div>
    </div>
  </div></section>
</main>

<div class="modal" id="item-modal" role="dialog" aria-modal="true" aria-labelledby="m-title">
  <div class="modal-box">
    <div class="modal-head"><div><h2 id="m-title"></h2><div class="sc-price" id="m-price"></div><div class="sc-meta" id="m-meta"></div></div><button class="modal-close" type="button" aria-label="Close">&times;</button></div>
    <div class="modal-gallery" id="m-gallery"></div>
    <p class="sc-notes" id="m-notes"></p>
    <p class="modal-desc" id="m-desc"></p>
    <form class="form" id="reserve-form" novalidate>
      <h3 style="margin:8px 0 0">Reserve it</h3>
      <input type="hidden" name="item" id="m-item">
      <input type="hidden" name="ts" id="m-ts">
      <div class="method" id="m-method">
        <label id="m-deliv-opt"><input type="radio" name="method" value="delivery">Delivery<small id="m-deliv-text"></small></label>
        <label><input type="radio" name="method" value="pickup">Pickup<small>By appointment, free</small></label>
      </div>
      <div id="m-addr-wrap" hidden><label for="m-addr">Delivery address <span class="req">*</span></label><input id="m-addr" name="address" autocomplete="street-address" maxlength="200"></div>
      <div class="form-row">
        <div><label for="m-name">Name <span class="req">*</span></label><input id="m-name" name="name" autocomplete="name" maxlength="100" required></div>
        <div><label for="m-phone">Phone <span class="req">*</span></label><input id="m-phone" name="phone" type="tel" autocomplete="tel" maxlength="40" required></div>
      </div>
      <div class="form-row">
        <div><label for="m-email">Email</label><input id="m-email" name="email" type="email" autocomplete="email" maxlength="150"></div>
        <div><label for="m-qty">Quantity</label><input id="m-qty" name="qty" type="number" min="1" value="1"></div>
      </div>
      <div><label for="m-note">Note</label><textarea id="m-note" name="note" rows="2" maxlength="1000" placeholder="Best time to call, questions..."></textarea></div>
      <div class="hp" aria-hidden="true"><input name="website" tabindex="-1" autocomplete="off"></div>
      <p class="total-line">Total: <strong id="m-total"></strong> <small>(pay on delivery / at pickup)</small></p>
      <div class="form-status" id="m-status" role="status" aria-live="polite"></div>
      <button class="btn" type="submit" style="width:100%">Reserve</button>
    </form>
  </div>
</div>
<script>window.SHOP_DELIVERY_FEE = <?= json_encode((float) $settings['delivery_fee']) ?>; window.SHOP_DELIVERY_FEE_TEXT = <?= json_encode(shop_money($settings['delivery_fee'])) ?>;</script>
''' + footer().replace('<script src="/js/site.js', '<script src="/js/shop.js?v=' + VER + '"></script>\n<script src="/js/site.js')
    body = body.replace('<link rel="stylesheet" href="/css/site.css?v=' + VER + '">', '<link rel="stylesheet" href="/css/site.css?v=' + VER + '">\n  <link rel="stylesheet" href="/css/shop.css?v=' + VER + '">')
    open(os.path.join(OUT, "parts.php"), "w").write(php_top + body)


def build_sitemap():
    urls = [("/", "1.0"), ("/services.html", "0.8")] + \
           [("/parts.php", "0.8")] + [(f"/areas/{s}.html", "0.7") for s, *_ in TOWNS] + [("/privacy-policy.html", "0.2")]
    body = "\n".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>" for u, p in urls)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "\n</urlset>\n")


def main():
    reports = {}
    for slug, name, lat, lon in TOWNS:
        rows = town_report(lat, lon)
        reports[slug] = {"name": name, "rows": rows, "summary": region_summary(rows)}
    with open(os.path.join(OUT, "js", "channels-data.js"), "w") as f:
        f.write("/* Generated by build.py - estimated reception per town */\nwindow.MIELE_CHANNELS = " +
                json.dumps(reports, separators=(",", ":"), ensure_ascii=False) + ";\n")
    build_home(); build_services(); build_towns(reports); build_privacy(); build_404(); build_parts(); build_sitemap()
    print("built")


if __name__ == "__main__":
    main()
