#!/usr/bin/env python3
"""
Build smart-daddy.com from apps.json.

    python3 build_dist_site.py

Every page shares one header, one footer and one app registry, so adding a title
to apps.json puts it on the home page, the apps page and in the footer at once —
the site cannot drift from the apps again, which is exactly how it drifted
before (six games shipped while the site still listed three apps).

Self-contained HTML with inline styles and Google Fonts. No build step beyond
this script, no CSS framework, no JavaScript except the nav toggle and the
scroll reveal.
"""
import json, os, re

INK, INK_SOFT, CREAM, LINE = "#16233F", "#5A6376", "#FCFAF6", "#EFE8DC"
BLUE, CORAL = "#2E6BE6", "#FF7A59"
APPS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "apps.json")))
ALL = APPS["family"] + APPS["learning"] + APPS["games"]
BUSINESS = APPS["business"]  # Software for shops and companies: on the products page, not among the family apps
# The company's hat, from its logo
HAT = "m24,1c0-.552-.448-1-1-1s-.997.445-.999.996h0s-.009,2.069-.009,3.604c0,1.473-.145,2.85-.407,4.155C17.034,5.162,10.153.413,7.966,2.601c-.979.979-.979,2.305-.978,3.274,0,.346,0,.925-.069,1.044-.136.086-.702.082-1.041.081-.96-.004-2.276-.015-3.258.967-1.649,1.649.639,5.965,3.401,9.939,3.306-.264,6.002-1.473,8.206-3.677.966-.966,1.754-2.051,2.344-3.227.247-.493.849-.693,1.342-.446.494.248.693.849.445,1.342-.686,1.367-1.6,2.627-2.717,3.744-2.254,2.254-5.039,3.62-8.292,4.107.477.64.951,1.257,1.407,1.835-1.306.262-2.684.407-4.157.407-1.535,0-3.604.009-3.604.009h0c-.55.003-.996.449-.996,1s.448,1,1,1c.002,0,.003,0,.004,0h0s2.064-.008,3.596-.008c5.635,0,10.326-1.833,13.942-5.449s5.449-8.307,5.449-13.942c0-1.531.009-3.595.009-3.596h0s0-.003,0-.004Z"
TEXT_COLOR = lambda a: a.get("text", a["color"])
SITE = lambda a: a.get("site") or f"https://{a['sub']}.smart-daddy.com"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@300;400;500;600;700'
         '&family=Nunito:wght@400;500;600;700;800&display=swap" rel="stylesheet">')

STYLE = f"""
  * {{ box-sizing: border-box; }}
  @media (prefers-reduced-motion: no-preference) {{ html {{ scroll-behavior: smooth; }} }}
  html {{ scroll-padding-top: 90px; }}
  .nav-desktop a {{ white-space:nowrap; }}
  body {{ margin: 0; overflow-wrap: break-word; }}
  .skip {{ position: absolute; left: -9999px; }}
  .skip:focus {{ left: 16px; top: 12px; z-index: 60; background: #fff; color: {BLUE}; padding: 10px 16px; border-radius: 10px; font-weight: 700; }}
  :focus-visible {{ outline: 3px solid {INK}; outline-offset: 3px; }}
  @keyframes rise {{ from {{ opacity:0; transform:translateY(24px) }} to {{ opacity:1; transform:none }} }}
  a {{ text-decoration: none; }}
  /* Only hide for the animation once we know scripting is on — otherwise a
     blocked or failed script would leave the whole page invisible. */
  .js .reveal {{ opacity:0; }}
  .js .reveal.in {{ animation: rise .7s cubic-bezier(.2,.7,.2,1) both; }}
  @media (prefers-reduced-motion: reduce) {{
    .reveal,.js .reveal,.reveal.in {{ opacity:1!important; animation:none!important }}
  }}
  .nav-burger {{ display:none; background:none; border:0; cursor:pointer; padding:6px; color:{INK}; line-height:0; }}
  #navMobile {{ display:none; max-height:calc(100vh - 76px); max-height:calc(100dvh - 76px); overflow-y:auto; background:{CREAM}; border-top:1px solid {LINE}; padding:6px 24px 18px; }}
  #navMobile a {{ display:block; padding:13px 2px; font-weight:700; font-size:16px; color:#3D485E; border-bottom:1px solid {LINE}; }}
  #navMobile a.m-cta {{ border:0; text-align:center; margin-top:14px; background:{CORAL}; color:#fff;
    font-family:Fredoka,sans-serif; font-weight:600; border-radius:14px; }}
  @media (max-width:980px) {{
    .nav-desktop {{ display:none !important; }}
    .nav-burger {{ display:inline-flex !important; }}
    #navMobile.open {{ display:block; }}
  }}
  .card {{ background:#fff; border:1px solid {LINE}; border-radius:22px; padding:26px;
    box-shadow:0 20px 40px -28px rgba(22,35,63,.3); }}
  .grid {{ display:grid; gap:20px; grid-template-columns:repeat(auto-fit,minmax(17rem,1fr)); }}
  h1,h2,h3 {{ font-family:Fredoka,sans-serif; font-weight:600; color:{INK}; margin:0; }}
  p {{ color:{INK_SOFT}; }}
"""

# Flat, single-path marks — one per app, drawn on the same 100x100 grid so the
# row of tiles reads as a set rather than a pile of unrelated logos.
GLYPHS = {
 "tile": '<rect x="22" y="22" width="26" height="26" rx="7" fill="#fff"/>'
         '<rect x="52" y="52" width="26" height="26" rx="7" fill="#fff"/>'
         '<path d="M35 52 L35 65 L52 65" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>',
 "sudoku": '<rect x="24" y="24" width="52" height="52" rx="6" fill="none" stroke="#fff" stroke-width="6"/>'
           '<path d="M41.3 24v52M58.7 24v52M24 41.3h52M24 58.7h52" stroke="#fff" stroke-width="3.5"/>'
           '<rect x="60" y="26" width="14" height="13" fill="#fff"/><rect x="26" y="43" width="14" height="13" fill="#fff"/>',
 "crossword": '<rect x="24" y="24" width="52" height="52" rx="6" fill="none" stroke="#fff" stroke-width="6"/>'
              '<path d="M37 24v52M50 24v52M63 24v52M24 37h52M24 50h52M24 63h52" stroke="#fff" stroke-width="3"/>'
              '<rect x="38" y="25" width="11" height="11" fill="#fff"/><rect x="38" y="38" width="11" height="11" fill="#fff"/>'
              '<rect x="51" y="38" width="11" height="11" fill="#fff"/>',
 "word": '<path d="M32 68 L50 50 L68 32" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
         '<rect x="21" y="57" width="22" height="22" rx="6" fill="none" stroke="#fff" stroke-width="5.5"/>'
         '<rect x="39" y="39" width="22" height="22" rx="6" fill="none" stroke="#fff" stroke-width="5.5"/>'
         '<rect x="57" y="21" width="22" height="22" rx="6" fill="#fff"/>',
 "trivia": '<text x="50" y="72" font-family="Fredoka,sans-serif" font-size="62" font-weight="700"'
           ' fill="#fff" text-anchor="middle">?</text>',
 "jigsaw": '<path d="M26 26h22a6 6 0 0 1 12 0h16v16a6 6 0 0 1 0 12v20H54a6 6 0 0 0-12 0H26V26Z" fill="#fff"/>',
 "abc": '<path d="M50 29 31.5 71M50 29 68.5 71M37.45 57.5 62.55 57.5" fill="none" stroke="#fff"'
        ' stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
 "shield": '<path d="M30 28H70v22.5L50 75 30 50.5Z" fill="#fff"/>'
           '<path d="M40.5 49 46.5 56.5 60.5 40" fill="none" stroke="currentColor" stroke-width="6"'
           ' stroke-linecap="round" stroke-linejoin="round"/>',
 "block": '<circle cx="50" cy="50" r="23.5" fill="none" stroke="#fff" stroke-width="7.5"/>'
          '<path d="M36.7 36.7 63.3 63.3" stroke="#fff" stroke-width="7.5" stroke-linecap="round"/>',
}


def mark(app, size=84, radius=22):
    if "icon" in app:
        return (f'<img src="{app["icon"]}" width="{size}" height="{size}" alt=""'
                f' style="display:block;flex:none;border-radius:{radius}%;">')
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true"'
            f' style="color:{app["color"]};flex:none;">'
            f'<rect width="100" height="100" rx="{radius}" fill="{app["color"]}"/>'
            f'{GLYPHS[app["glyph"]]}</svg>')


def head(title, desc, extra=""):
    """`extra` goes into <head>: pages below the root set <base href="/"> so the shared links work."""
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1.0">\n{extra}'
            f'<title>{title}</title>\n<meta name="description" content="{desc}">\n'
            f'<link rel="icon" href="/favicon.ico" sizes="32x32">\n<link rel="icon" href="/img/icon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">\n'
            f'{FONTS}\n<style>{STYLE}</style>\n'
            f'<script>document.documentElement.classList.add("js")</script>\n</head>\n')


def header(current):
    links = [("index.html", "Home"), ("apps.html", "Apps"), ("products/", "Products"),
             ("custom-development.html", "Custom development"), ("about.html", "About"), ("contact.html", "Contact")]
    desktop = "".join(
        f'<a href="{h}"{" aria-current=page" if h == current else ""} style="color:{BLUE if h == current else "#3D485E"};">{t}</a>'
        for h, t in links)
    mobile = "".join(f'<a href="{h}">{t}</a>' for h, t in links)
    return f"""<body style="font-family:Nunito,sans-serif;color:{INK};background:{CREAM};overflow-x:hidden;line-height:1.6;">
<a class="skip" href="#main" onclick="var m=document.getElementById('main');m.focus();m.scrollIntoView();return false">Skip to the content</a>
<header style="position:sticky;top:0;z-index:50;background:rgba(252,250,246,.9);backdrop-filter:blur(10px);border-bottom:1px solid {LINE};">
<nav style="max-width:1180px;margin:0 auto;padding:14px 24px;display:flex;align-items:center;justify-content:space-between;gap:16px;">
<a href="index.html" style="display:flex;align-items:center;gap:11px;">
<span style="width:44px;height:44px;border-radius:13px;background:{BLUE};display:flex;align-items:center;justify-content:center;box-shadow:0 8px 18px -8px rgba(46,107,230,.6);flex:none;">
<svg viewBox="0 0 24 24" width="25" height="25" aria-hidden="true"><path fill="#fff" d="{HAT}"/></svg>
</span>
<span style="line-height:1.05;">
<span style="font-family:Fredoka,sans-serif;font-size:21px;white-space:nowrap;">
<span style="color:{INK};font-weight:400;">SMART</span> <span style="color:{BLUE};font-weight:700;">DADDY</span></span>
<span style="display:block;font-size:9px;letter-spacing:.18em;color:#646D80;font-weight:700;margin-top:3px;">(SMC-PRIVATE) LIMITED</span>
</span></a>
<div class="nav-desktop" style="display:flex;align-items:center;justify-content:flex-end;flex-wrap:wrap;gap:10px 28px;min-width:0;">
<div style="display:flex;flex-wrap:wrap;gap:6px 26px;font-weight:700;font-size:15px;">{desktop}</div>
<a href="apps.html" style="background:{CORAL};color:#fff;font-family:Fredoka,sans-serif;font-weight:600;font-size:15px;padding:11px 20px;border-radius:14px;">See the apps</a>
</div>
<button class="nav-burger" onclick="this.setAttribute('aria-expanded',document.getElementById('navMobile').classList.toggle('open'))" aria-expanded="false" aria-controls="navMobile" aria-label="Menu">
<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
</button>
</nav>
<div id="navMobile">{mobile}<a class="m-cta" href="apps.html">See the apps</a></div>
</header>
<main id="main" tabindex="-1" style="outline:none;scroll-margin-top:80px;">
"""


def footer():
    cols = []
    for title, items in (("Family safety", APPS["family"]), ("Learning", APPS["learning"]), ("Games", APPS["games"]), ("For business", BUSINESS)):
        links = "".join(
            f'<a href="{SITE(a)}" style="display:block;color:{INK_SOFT};'
            f'font-size:14px;padding:3px 0;">{a["name"]}</a>' for a in items)
        if items is BUSINESS:
            links += (f'<a href="custom-development.html" style="display:block;color:{INK_SOFT};'
                      f'font-size:14px;padding:3px 0;">Custom development</a>')
        cols.append(f'<div><div style="font-family:Fredoka,sans-serif;font-weight:600;'
                    f'color:{INK};margin-bottom:8px;">{title}</div>{links}</div>')
    return f"""</main>
<footer style="background:#fff;border-top:1px solid {LINE};margin-top:20px;">
<div style="max-width:1180px;margin:0 auto;padding:52px 24px 30px;">
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(13rem,1fr));">
{''.join(cols)}
<div><div style="font-family:Fredoka,sans-serif;font-weight:600;color:{INK};margin-bottom:8px;">Company</div>
<a href="about.html" style="display:block;color:{INK_SOFT};font-size:14px;padding:3px 0;">About</a>
<a href="contact.html" style="display:block;color:{INK_SOFT};font-size:14px;padding:3px 0;">Contact</a>
<a href="privacy.html" style="display:block;color:{INK_SOFT};font-size:14px;padding:3px 0;">Privacy</a>
<a href="terms.html" style="display:block;color:{INK_SOFT};font-size:14px;padding:3px 0;">Terms</a>
<a href="pricing.html" style="display:block;color:{INK_SOFT};font-size:14px;padding:3px 0;">Prices and refunds</a></div>
</div>
<p style="margin:34px 0 0;font-size:13px;color:#646D80;text-align:center;">
&copy; 2026 SMART DADDY (SMC-PRIVATE) LIMITED · <a href="mailto:support@smart-daddy.com" style="color:{BLUE};text-decoration:underline;">support@smart-daddy.com</a>
</p></div></footer>
<script>
// Reveal on scroll, and nothing else. With JS off the `js` class is never set,
// so nothing is hidden in the first place; if JS runs but IntersectionObserver
// is missing, reveal everything at once rather than leaving a blank page.
(function () {{
  var els = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window)) {{
    els.forEach(function (el) {{ el.classList.add('in'); }});
    return;
  }}
  var io = new IntersectionObserver(function (es) {{
    es.forEach(function (e) {{ if (e.isIntersecting) io.unobserve(e.target), e.target.classList.add('in'); }});
  }}, {{threshold: .12}});
  els.forEach(function (el) {{ io.observe(el); }});
}})();
</script>
</body>
</html>"""


def app_card(a):
    cta = (f'<a href="{a["appstore"]}" target="_blank" rel="noopener noreferrer" '
           f'style="color:{TEXT_COLOR(a)};font-weight:700;font-size:14px;">On the App Store &rarr;</a>'
           if a["appstore"] else
           f'<a href="{a["android"]}" style="color:{TEXT_COLOR(a)};font-weight:700;font-size:14px;">For Android &rarr;</a>' if a.get("android") else
           f'<span style="color:#646D80;font-weight:700;font-size:14px;">Coming soon</span>')
    return f"""<div class="card reveal" style="display:flex;flex-direction:column;gap:14px;">
{mark(a, 64, 17)}
<div><h3 style="font-size:20px;margin-bottom:6px;">{a['name']}</h3>
<p style="margin:0;font-size:15px;">{a['tagline']}</p></div>
<div style="display:flex;gap:16px;align-items:center;margin-top:auto;padding-top:6px;">
<a href="{SITE(a)}" style="color:{TEXT_COLOR(a)};font-weight:700;font-size:14px;">Site &rarr;</a>{cta}
</div></div>"""


def business_card(p):
    return f"""<div class="card reveal" style="display:flex;flex-direction:column;gap:14px;">
{mark(p, 64, 21)}
<div><h3 style="font-size:20px;margin-bottom:6px;">{p['name']}</h3>
<p style="margin:0;font-size:15px;">{p['tagline']}</p></div>
<div style="display:flex;gap:8px 16px;align-items:center;flex-wrap:wrap;margin-top:auto;padding-top:6px;">
<a href="{p['site']}" style="color:{p['color']};font-weight:700;font-size:14px;">What it does &rarr;</a>
<a href="{p['url']}" target="_blank" rel="noopener" style="color:{p['color']};font-weight:700;font-size:14px;">{p['domain']} &rarr;</a>
</div></div>"""


def custom_card():
    return f"""<div class="card reveal" style="display:flex;flex-direction:column;gap:14px;">
<svg width="64" height="64" viewBox="0 0 100 100" aria-hidden="true" style="flex:none;"><rect width="100" height="100" rx="21" fill="{BLUE}"/>
<path d="M38 32 20 50l18 18M62 32l18 18-18 18M55 26 45 74" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div><h3 style="font-size:20px;margin-bottom:6px;">Custom development</h3>
<p style="margin:0;font-size:15px;">Your own website, software or app, made for you. Also with generative AI inside.</p></div>
<div style="margin-top:auto;padding-top:6px;"><a href="custom-development.html" style="color:{BLUE};font-weight:700;font-size:14px;">What we can build &rarr;</a></div></div>"""


def section(title, kicker, body, bg=""):
    return f"""<section style="{bg}"><div style="max-width:1180px;margin:0 auto;padding:72px 24px;">
<div class="reveal" style="text-align:center;max-width:720px;margin:0 auto 40px;">
<p style="text-transform:uppercase;letter-spacing:.16em;font-size:12px;font-weight:800;color:{BLUE};margin:0 0 10px;">{kicker}</p>
<h2 style="font-size:32px;margin-bottom:12px;">{title}</h2></div>
{body}</div></section>"""


PROMISE = [
 ("No advertising", "Not a banner, not an interstitial, not a rewarded video. Nothing in any of our apps is trying to sell you something else."),
 ("Your data stays yours", "Our games, Kindergarten, SafeNet and Ad Blocker collect no data. FamilyGuard needs a location to put you on the map, and shows it only to your own groups."),
 ("Everyone agrees", "Nobody appears on a FamilyGuard map until they join themselves. They can stop sharing whenever they like."),
 ("Nothing that hurries you", "No lives, no energy meters, no countdowns pushing you to pay. Our games wait for you, however long you take."),
]


def page_index():
    cards = lambda kind: '<div class="grid">' + "".join(app_card(a) for a in APPS[kind]) + "</div>"
    kinder = APPS["learning"][0]
    promise = "".join(
        f'<div class="card reveal"><h3 style="font-size:18px;margin-bottom:8px;">{t}</h3>'
        f'<p style="margin:0;font-size:15px;">{d}</p></div>' for t, d in PROMISE)
    tiles = "".join(f'<div style="animation:none;">{mark(a, 62, 16)}</div>' for a in ALL)
    learning = f"""<div class="card reveal" style="display:flex;gap:28px 36px;align-items:center;flex-wrap:wrap;max-width:860px;margin:0 auto;padding:34px;">
{mark(kinder, 132, 30)}
<div style="flex:1 1 min(18rem,100%);min-width:0;"><h3 style="font-size:26px;margin-bottom:8px;">{kinder["name"]}</h3>
<p style="margin:0 0 14px;font-size:17px;">Children trace their first letters and numbers, hear every word read aloud, and learn with small games. For ages 2 to 6. Ad-free, and always will be.</p>
<div style="display:flex;gap:8px 18px;flex-wrap:wrap;"><a href="{SITE(kinder)}" style="color:{kinder["color"]};font-weight:700;font-size:15px;">Site &rarr;</a>
<a href="{kinder["appstore"]}" target="_blank" rel="noopener noreferrer" style="color:{kinder["color"]};font-weight:700;font-size:15px;">On the App Store &rarr;</a></div></div></div>"""
    return head("SMART DADDY — Apps for parents and children",
                "SMART DADDY makes apps for parents and children: family location sharing, a safer web, "
                "early learning and puzzle games.") + header("index.html") + f"""
<section><div style="max-width:1180px;margin:0 auto;padding:80px 24px 56px;text-align:center;">
<div class="reveal">
<h1 style="font-size:46px;line-height:1.12;max-width:18ch;margin:0 auto 18px;">Apps for parents and their children.</h1>
<p style="font-size:19px;max-width:56ch;margin:0 auto 30px;">See that your family is safe, keep the bad parts of the internet away, give small
children a place to learn, and relax with a good puzzle. No advertising in any of them.</p>
<div style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap;">
<a href="apps.html" style="background:{BLUE};color:#fff;font-family:Fredoka,sans-serif;font-weight:600;font-size:17px;padding:15px 30px;border-radius:16px;box-shadow:0 16px 30px -14px rgba(46,107,230,.8);">Browse the apps</a>
<a href="about.html" style="border:1px solid {LINE};background:#fff;color:{INK};font-family:Fredoka,sans-serif;font-weight:600;font-size:17px;padding:15px 30px;border-radius:16px;">Why we build this way</a>
</div></div>
<div class="reveal" style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin-top:52px;">{tiles}</div>
</div></section>
{section("Family safety", "For parents", cards("family"), "background:#fff;")}
{section("Learning", "For children", learning)}
{section("Puzzle games", "For everyone", cards("games"), "background:#fff;")}
{section("Software for business", "For shops and companies", '<div class="grid">' + "".join(business_card(p) for p in BUSINESS) + custom_card() + "</div>")}
{section("What we promise", "In every family app", f'<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));">{promise}</div>', "background:#fff;")}
""" + footer()


def page_apps():
    rows = []
    for i, a in enumerate(ALL):
        cta = (f'<a href="{a["appstore"]}" target="_blank" rel="noopener noreferrer" '
               f'style="display:inline-block;background:{a["color"]};color:#fff;font-family:Fredoka,sans-serif;'
               f'font-weight:600;font-size:16px;padding:14px 26px;border-radius:15px;">Download on the App Store &rarr;</a>'
               if a["appstore"] else
               f'<a href="{a["site"]}" style="display:inline-block;background:{a["color"]};color:#fff;font-family:Fredoka,sans-serif;'
               f'font-weight:600;font-size:16px;padding:14px 26px;border-radius:15px;">Get FamilyGuard &rarr;</a>' if a.get("android") else
               f'<span style="display:inline-block;border:1px dashed {LINE};color:#646D80;font-family:Fredoka,sans-serif;'
               f'font-weight:600;font-size:16px;padding:14px 26px;border-radius:15px;">Coming soon</span>')
        text = f"""<div style="flex:1.2;min-width:16rem;">
<h2 style="font-size:30px;margin-bottom:10px;">{a['full']}</h2>
<p style="font-size:17px;">{a['tagline']}</p>
<div style="margin-top:20px;display:flex;gap:14px;align-items:center;flex-wrap:wrap;">{cta}
<a href="{SITE(a)}" style="color:{TEXT_COLOR(a)};font-weight:700;">Visit the site &rarr;</a></div></div>"""
        art = f'<div style="flex:1;display:flex;justify-content:center;min-width:12rem;">{mark(a, 168, 38)}</div>'
        order = [art, text] if i % 2 else [text, art]
        rows.append('<div class="reveal" style="display:flex;gap:44px;align-items:center;'
                    'flex-wrap:wrap;padding:38px 0;">' + "".join(order) + '</div>')
    return head("Apps — SMART DADDY", "FamilyGuard, SafeNet, Ad Blocker, Kindergarten and our puzzle games: every app for your family, and where to get it.") + header("apps.html") + f"""
<section><div style="max-width:1180px;margin:0 auto;padding:72px 24px 24px;text-align:center;">
<div class="reveal"><h1 style="font-size:40px;margin-bottom:14px;">Our apps</h1>
<p style="font-size:18px;max-width:56ch;margin:0 auto;">For parents, for children and for a quiet half hour. No advertising in any of them.</p></div>
</div></section>
<section style="background:#fff;"><div style="max-width:1180px;margin:0 auto;padding:20px 24px 72px;">
{''.join(rows)}
</div></section>
""" + footer()


def button(href, text, color=BLUE, out=False):
    away = ' target="_blank" rel="noopener"' if out else ""
    return (f'<a href="{href}"{away} style="display:inline-block;background:{color};color:#fff;font-family:Fredoka,sans-serif;'
            f'font-weight:600;font-size:17px;padding:15px 30px;border-radius:16px;">{text}</a>')


def quiet_button(href, text, out=False):
    away = ' target="_blank" rel="noopener"' if out else ""
    return (f'<a href="{href}"{away} style="display:inline-block;border:1px solid {LINE};background:#fff;color:{INK};'
            f'font-family:Fredoka,sans-serif;font-weight:600;font-size:17px;padding:15px 30px;border-radius:16px;">{text}</a>')


def tiles_of(items):
    return '<div class="grid">' + "".join(
        f'<div class="card reveal"><h3 style="font-size:18px;margin-bottom:8px;">{t}</h3>'
        f'<p style="margin:0;font-size:15px;">{d}</p></div>' for t, d in items) + "</div>"


def page_products():
    rows = "".join(f"""<div class="reveal" style="display:flex;gap:36px 44px;align-items:center;flex-wrap:wrap;">
<div style="flex:1 1 min(20rem,100%);min-width:0;">
<div style="display:flex;gap:16px;align-items:center;margin-bottom:14px;">{mark(p, 64, 21)}<h2 style="font-size:30px;">{p['name']}</h2></div>
<p style="font-size:17px;margin:0 0 22px;">{p['tagline']} It works without internet, and connects Tier-1 retailers to FBR.</p>
<div style="display:flex;gap:14px;flex-wrap:wrap;">{button(p['site'], "What it does", p['color'])}
{quiet_button(p['url'], "Go to " + p['domain'] + " &rarr;", True)}</div></div>
<a href="{p['url']}" target="_blank" rel="noopener" style="flex:1.3 1 min(20rem,100%);min-width:0;">{shot(p['shot'], p['shot_alt'])}</a></div>""" for p in BUSINESS)
    return head("Products for business — SMART DADDY", "Software SMART DADDY makes for shops and companies, such as AsanPOS, a free point of sale for Windows.",
                '<base href="/">\n') + header("products/") + f"""
<section><div style="max-width:1180px;margin:0 auto;padding:72px 24px 56px;text-align:center;">
<div class="reveal"><h1 style="font-size:40px;line-height:1.15;margin-bottom:14px;">Products for business</h1>
<p style="font-size:18px;max-width:56ch;margin:0 auto;">Software we make for shops and companies. Looking for something for your family?
<a href="apps.html" style="color:{BLUE};font-weight:700;">See our apps</a>.</p></div>
</div></section>
<section style="background:#fff;"><div style="max-width:1180px;margin:0 auto;padding:64px 24px;">{rows}</div></section>
{custom_call("Need something of your own?", "We also build websites, software and apps to order.")}
""" + footer()


def shot(src, alt, lazy=""):
    return (f'<img src="{src}" alt="{alt}" width="1440" height="765"{lazy} style="display:block;width:100%;height:auto;'
            f'border-radius:14px;border:1px solid {LINE};box-shadow:0 20px 40px -28px rgba(22,35,63,.3);">')


def custom_call(title, text):
    return f"""<section><div style="max-width:760px;margin:0 auto;padding:72px 24px;text-align:center;"><div class="reveal">
<h2 style="font-size:30px;margin-bottom:12px;">{title}</h2>
<p style="font-size:18px;margin:0 0 24px;">{text}</p>
{button("custom-development.html", "Custom development")}</div></div></section>"""


# What asanpos.pk says about it. Change it there first.
ASANPOS_FEATURES = [
 ("Fast billing", "Scan a barcode or type a few letters. Discounts on a line or the whole bill."),
 ("Udhaar ledgers", "What every customer owes and what you owe suppliers. Print a statement or send it on WhatsApp."),
 ("Stock", "Products with sizes and units, alerts when something runs low, and a history of every movement."),
 ("Purchase orders", "Order from a supplier, receive the goods into stock, and keep the bill in step."),
 ("Reports", "Sales, stock and finance for any dates, by product, brand, customer or payment method."),
 ("Works without internet", "Everything is saved on the shop's own PC first, so load-shedding or a dead line doesn't stop a sale."),
]


def page_asanpos():
    p = BUSINESS[0]
    link = f'style="color:{p["color"]};font-weight:700;"'
    return head("AsanPOS: free point of sale for Windows — SMART DADDY", "AsanPOS is SMART DADDY's free point of sale for shops in Pakistan: billing, udhaar ledgers, stock and reports, with or without internet.",
                '<base href="/">\n') + header("products/") + f"""
<section><div style="max-width:1180px;margin:0 auto;padding:40px 24px 64px;">
<p style="margin:0 0 28px;"><a href="products/" style="color:{BLUE};font-weight:700;">&larr; Products</a></p>
<div class="reveal" style="text-align:center;">
<div style="display:flex;justify-content:center;margin-bottom:18px;">{mark(p, 88, 21)}</div>
<h1 style="font-size:40px;line-height:1.15;margin-bottom:14px;">AsanPOS</h1>
<p style="font-size:19px;max-width:52ch;margin:0 auto 28px;">{p['tagline']}</p>
<div style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap;">
{button(p['url'], "Go to " + p['domain'] + " &rarr;", p['color'], True)}
{quiet_button(p['store'], "Get it from Microsoft Store", True)}</div>
<p style="font-size:15px;margin:16px 0 0;">For Windows 10 and 11. No account and no time limit.</p></div>
<div class="reveal" style="max-width:980px;margin:44px auto 0;"><a href="{p['url']}" target="_blank" rel="noopener">{shot(p['shot'], p['shot_alt'])}</a></div>
</div></section>
{section("What it does", "For kiryana stores, general stores and wholesalers", tiles_of(ASANPOS_FEATURES), "background:#fff;")}
<section><div style="max-width:760px;margin:0 auto;padding:72px 24px;"><div class="reveal">
<h2 style="font-size:24px;margin-bottom:10px;">FBR integration</h2>
<p>Tier-1 retailers have to report their sales to FBR. AsanPOS does it from the till, at no cost. You need FBR's IMS component on the PC
and a POS ID from FBR. <a href="{p['url']}/fbr" target="_blank" rel="noopener" {link}>How it works &rarr;</a></p>
<h2 style="font-size:24px;margin:34px 0 10px;">More than one counter</h2>
<p>AsanPOS is free on every PC. To keep several counters in step with each other there is AsanPOS Cloud, an optional paid add-on inside the app.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Help, privacy and terms</h2>
<p>AsanPOS has its own site, with its own <a href="{p['url']}/support" target="_blank" rel="noopener" {link}>support</a>,
<a href="{p['url']}/privacy" target="_blank" rel="noopener" {link}>privacy policy</a> and
<a href="{p['url']}/terms" target="_blank" rel="noopener" {link}>terms</a>.</p>
</div></div></section>
""" + footer()


PROJECT_MAIL = ("mailto:support@smart-daddy.com?subject=A%20project%20for%20SMART%20DADDY"
                "&amp;body=What%20I%20need%3A%0A%0AWho%20will%20use%20it%3A%0A%0AWhen%20I%20need%20it%3A%0A%0AMy%20budget%2C%20if%20I%20have%20one%3A%0A")
WE_BUILD = [
 ("Websites", "A site for your company or shop, that reads well on a phone and that people can find on Google."),
 ("Software for your work", "Billing, stock, orders, staff, records: made around the way you already work."),
 ("Mobile apps", "Apps for iPhone, iPad and Android, from the first drawing to the finished app."),
 ("Apps with generative AI", "An assistant that answers from your own documents, an app that writes, sums up or translates, or one that reads forms and pictures."),
 ("AI in what you already have", "Your website or software stays, and gets the one thing AI can take off your hands."),
 ("Something else", "If it runs on a phone, a computer or the web, ask us. If we are not the right people for it, we will say so."),
]
HOW_WE_WORK = [
 ("Tell us what you need", "In your own words, in English or Urdu. No technical terms needed."),
 ("Get a plan and a price", "In writing, before any work begins, so that you know what you get, when, and what it costs."),
 ("See it grow", "You try it while we build it, and say what should change."),
 ("Start using it", "We put it live with you, and agree with you how it is looked after from then on."),
]


def page_custom():
    steps = "".join(f"""<li class="reveal" style="display:flex;gap:18px;align-items:flex-start;padding:16px 0;">
<span aria-hidden="true" style="flex:none;width:40px;height:40px;border-radius:50%;background:{BLUE};color:#fff;font-family:Fredoka,sans-serif;font-weight:600;font-size:18px;display:flex;align-items:center;justify-content:center;">{i}</span>
<div style="min-width:0;"><h3 style="font-size:20px;margin:5px 0 4px;">{t}</h3><p style="margin:0;font-size:16px;">{d}</p></div></li>"""
                    for i, (t, d) in enumerate(HOW_WE_WORK, 1))
    link = f'style="color:{BLUE};font-weight:700;"'
    return head("Custom development — SMART DADDY", "SMART DADDY builds websites, software, mobile apps and apps with generative AI to order. Tell us what you need.") + header("custom-development.html") + f"""
<section><div style="max-width:1180px;margin:0 auto;padding:80px 24px 64px;text-align:center;"><div class="reveal">
<h1 style="font-size:44px;line-height:1.12;max-width:20ch;margin:0 auto 18px;">We build it for you.</h1>
<p style="font-size:19px;max-width:54ch;margin:0 auto 30px;">Your own website, software or app, also with generative AI inside. You tell us what it should do, and we make it.</p>
{button("custom-development.html#contact", "Contact us")}
</div></div></section>
{section("What we can build", "To order", tiles_of(WE_BUILD), "background:#fff;")}
<section><div style="max-width:760px;margin:0 auto;padding:72px 24px;">
<h2 class="reveal" style="font-size:32px;margin-bottom:14px;text-align:center;">How it goes</h2>
<ol style="list-style:none;margin:0;padding:0;">{steps}</ol></div></section>
<section style="background:#fff;"><div style="max-width:760px;margin:0 auto;padding:72px 24px;"><div class="reveal">
<h2 style="font-size:24px;margin-bottom:10px;">Our own work</h2>
<p>We make and look after our own products too, so you can try what we build before you ask:
<a href="familyguard/" {link}>FamilyGuard</a>, a family map for iPhone and Android, <a href="products/asanpos" {link}>AsanPOS</a>, a point of sale for Windows,
and <a href="apps.html" {link}>our other apps</a>.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Generative AI, with care</h2>
<p>AI can be wrong. We agree with you which of your data it may see, which company's AI it uses, and where a person should check its answer.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Paying</h2>
<p>Every project has its own price. You agree it with us in writing and pay us directly, by invoice. Nothing is bought on this website.</p>
</div></div></section>
<section id="contact" style="scroll-margin-top:80px;"><div style="max-width:760px;margin:0 auto;padding:72px 24px;text-align:center;"><div class="reveal">
<h2 style="font-size:32px;margin-bottom:12px;">Contact us here</h2>
<p style="font-size:18px;margin:0 0 22px;">Write what you need, who will use it and when you need it. A person answers, usually within two working days.</p>
<p style="margin:0;"><a href="{PROJECT_MAIL}" style="font-family:Fredoka,sans-serif;font-weight:600;font-size:clamp(20px,6vw,30px);color:{BLUE};text-decoration:underline;text-underline-offset:6px;">support@smart-daddy.com</a></p>
</div></div></section>
""" + footer()


def page_about():
    return head("About — SMART DADDY", "Who SMART DADDY is, and why we build apps for parents and children without advertising.") + header("about.html") + f"""
<section><div style="max-width:760px;margin:0 auto;padding:72px 24px;">
<div class="reveal">
<h1 style="font-size:40px;margin-bottom:18px;">Why we build this way</h1>
<p style="font-size:18px;">SMART DADDY (SMC-PRIVATE) LIMITED makes apps we are happy to hand to
our own families. That single test decides most of what we do.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">The economics most apps use are ugly</h2>
<p>A free puzzle game usually pays for itself with advertising, an energy meter that runs out,
or both. Both work by making the app worse until you pay — the advert interrupts you, the
meter stops you. We do not want to build that, so our apps are free in a part that is
genuinely worth playing, and the rest is bought outright, once or by subscription.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Privacy is not a feature</h2>
<p>Our games, Kindergarten, SafeNet and Ad Blocker collect no data about you. There is nothing to switch off, because there is
nothing there. FamilyGuard has to know where you are to put you on the map: it shows that only to your own groups, after you
have agreed, and you can stop sharing or delete it whenever you like.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">What we make</h2>
<p>FamilyGuard puts a family on one map, with everyone's agreement. SafeNet and Ad Blocker do the unglamorous work of keeping
the rest of the web out of the way. Kindergarten teaches letters and numbers without a single advert. Our puzzle games have a
free part that stays free, and no timers pushing you anywhere.</p>
<p>For shops we make <a href="products/asanpos" style="color:{BLUE};font-weight:700;">AsanPOS</a>, a free point of sale for Windows. We also
<a href="custom-development.html" style="color:{BLUE};font-weight:700;">build websites, software and apps to order</a>.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Talk to us</h2>
<p>A person reads every message sent to
<a href="mailto:support@smart-daddy.com" style="color:{BLUE};font-weight:700;">support@smart-daddy.com</a>,
usually within two working days.</p>
</div></div></section>
""" + footer()


def page_contact():
    return head("Contact — SMART DADDY", "Write to SMART DADDY for help with an app, a purchase or a refund. A person reads every message.") + header("contact.html") + f"""
<section><div style="max-width:760px;margin:0 auto;padding:72px 24px;">
<div class="reveal" style="text-align:center;">
<h1 style="font-size:40px;margin-bottom:14px;">Get in touch</h1>
<p style="font-size:18px;">A person reads every message, usually within two working days.</p>
<div class="card" style="margin-top:28px;text-align:left;">
<h2 style="font-size:19px;margin-bottom:8px;">Support</h2>
<p>Trouble with an app, a purchase that did not unlock, or a bug to report:
<a href="mailto:support@smart-daddy.com" style="color:{BLUE};font-weight:700;">support@smart-daddy.com</a>.
Telling us your device and its system version makes it much quicker to help.</p>
<h2 style="font-size:19px;margin:24px 0 8px;">Purchases and refunds</h2>
<p>For iPhone and iPad, Apple handles the billing. Cancel a subscription in <strong>Settings &rarr; your name &rarr;
Subscriptions</strong>, and request refunds at
<a href="https://reportaproblem.apple.com" style="color:{BLUE};font-weight:700;">reportaproblem.apple.com</a>.
For Android, see <a href="pricing.html" style="color:{BLUE};font-weight:700;">prices and refunds</a>.</p>
<h2 style="font-size:19px;margin:24px 0 8px;">A project of your own</h2>
<p>We build websites, software and apps to order. <a href="custom-development.html" style="color:{BLUE};font-weight:700;">See what we can build</a>,
or write to us at the same address.</p>
<h2 style="font-size:19px;margin:24px 0 8px;">Company</h2>
<p>SMART DADDY (SMC-PRIVATE) LIMITED</p>
</div></div></div></section>
""" + footer()


# Turn on the day Plus for Android goes on sale: the prices page, the terms and both privacy policies then say
# who takes the payment and what happens to the buyer's data. Set FG_PRIVACY_DATE and "Last updated" that day too.
PLUS_ON_SALE = False


def on_sale(after, before):
    return after if PLUS_ON_SALE else before


FREEMIUS = ('<a href="https://freemius.com/privacy/" style="font-weight:700;">Freemius, Inc.</a>')


def page_legal(kind):
    if kind == "privacy":
        title, h1 = "Privacy — SMART DADDY", "Privacy Policy"
        body = f"""
<div class="card"><p style="margin:0;"><strong>The short version.</strong> This website sets no
cookies and contains no analytics. Our apps for families and our games show no advertising and contain no third-party tracking.
All of them but one collect no personal information. The exception is FamilyGuard, which exists to share
your location with people you choose; it has
<a href="familyguard/privacy" style="color:{BLUE};font-weight:700;">its own privacy policy</a>. AsanPOS, our software for shops, has
<a href="https://www.asanpos.pk/privacy" style="color:{BLUE};font-weight:700;">its own</a> too.</p></div>
<h2 style="font-size:24px;margin:34px 0 10px;">This website</h2>
<p>smart-daddy.com is a set of static pages hosted on GitHub Pages. We set no cookies and run no
analytics. GitHub records standard server logs, including IP addresses, as described in their own
privacy statement. Web fonts are served by Google Fonts.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Our apps</h2>
<p>Each app has its own privacy policy. For all our family apps and games except FamilyGuard they say the same thing:
no accounts, no personal data, no advertising, no third-party tracking. Progress stays on your
device, or in your own iCloud account if you turn sync on.</p>
<p>FamilyGuard keeps your name and location on our servers so that the people you share with can
see them. What it keeps, and for how long, is in the
<a href="familyguard/privacy" style="color:{BLUE};font-weight:700;">FamilyGuard privacy policy</a>.</p>
<p>Read them at each app's own site, linked in the footer below.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">AsanPOS</h2>
<p>AsanPOS keeps a shop's records on the shop's own PC. With AsanPOS Cloud, an optional paid subscription, we also keep them on our
servers. Its website, asanpos.pk, uses analytics if you agree to it. All of it is in the
<a href="https://www.asanpos.pk/privacy" style="color:{BLUE};font-weight:700;">AsanPOS privacy policy</a>.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">When you write to us</h2>
<p>If you write to us for help or about a project, we use your address and what you tell us to answer you and to do the work you ask for.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Purchases</h2>
<p>On iPhone, iPad and Mac, Apple handles purchases. {on_sale(f"""For Android, {FREEMIUS} sells our subscriptions: it takes
the payment and sends the receipt to the email address you give it. It shows us your name, email address and country with the purchase. We use them only
to find your purchase, for help or a refund.""", """Nothing is on sale for Android yet. When it is, our payment partner will take
the payment and send the receipt to the email address you give it. We will use that address only to find your purchase, for help or a
refund.""")} We never see your card or your other payment details. FamilyGuard keeps
a record of which subscription belongs to whom, so that Plus covers your groups; no other
family app or game keeps purchase records of its own.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Children</h2>
<p>Our learning app and our games are safe for children: nothing to sign up for, no chat, no user-generated content, no
advertising, and no external links inside gameplay.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Contact</h2>
<p><a href="mailto:support@smart-daddy.com" style="color:{BLUE};font-weight:700;">support@smart-daddy.com</a></p>"""
    else:
        title, h1 = "Terms — SMART DADDY", "Terms of Use"
        body = f"""
<h2 style="font-size:24px;margin:34px 0 10px;">This website</h2>
<p>smart-daddy.com is provided for information. We work to keep it accurate, but we make no
warranty that it is complete or error-free.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">The apps</h2>
<p>Each app has its own terms of use, which govern that app. For apps from the App Store, they apply alongside Apple's
<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" style="color:{BLUE};font-weight:700;">Licensed
Application End User License Agreement</a>. Each app's terms are linked from its own site.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Subscriptions</h2>
<p>Paid family apps and games offer a monthly plan and a yearly plan, and most also a one-off lifetime purchase.
On iPhone, iPad and Mac, subscriptions renew automatically unless cancelled at least 24 hours before the period ends, and
are managed in <strong>Settings &rarr; your name &rarr; Subscriptions</strong>. Refunds are handled
by Apple at <a href="https://reportaproblem.apple.com" style="color:{BLUE};font-weight:700;">reportaproblem.apple.com</a>.</p>
<p>{on_sale("A subscription for Android is sold by our partner Freemius, Inc. and renews until you cancel. For anything you buy for Android,", "A subscription you buy from us on this website, for Android, renews until you cancel. For anything you buy here,")} you get all of your money back if you ask
within 14 days of buying. See <a href="pricing.html#refunds" style="color:{BLUE};font-weight:700;">prices and refunds</a>.</p>
<p>AsanPOS has <a href="https://www.asanpos.pk/terms" style="color:{BLUE};font-weight:700;">its own terms</a>.
Work we do to order is agreed with each customer in writing.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Trade marks</h2>
<p>SMART DADDY and the app names on this site are trade marks of SMART DADDY (SMC-PRIVATE) LIMITED.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Contact</h2>
<p><a href="mailto:support@smart-daddy.com" style="color:{BLUE};font-weight:700;">support@smart-daddy.com</a></p>"""
    return head(title, "What smart-daddy.com and SMART DADDY's apps do with your data." if kind == "privacy" else "The terms for smart-daddy.com, SMART DADDY's apps and subscriptions.") + header(f"{kind}.html") + f"""
<section><div style="max-width:760px;margin:0 auto;padding:72px 24px;overflow-wrap:break-word;"><div class="reveal">
<h1 style="font-size:40px;margin-bottom:6px;">{h1}</h1>
<p style="font-size:14px;color:{INK_SOFT};">Last updated 28 December 2026</p>
{body}
</div></div></section>
""" + footer()


def page_pricing():
    """The company's prices, cancelling and refunds, for everything it sells itself rather than through a store.
    A payment service asks a seller to show these. Add an app's row when its Android version has prices."""
    link = lambda href, text: f'<a href="{href}" style="color:{BLUE};font-weight:700;">{text}</a>'
    h2 = lambda text, anchor: f'<h2 id="{anchor}" style="font-size:25px;margin:40px 0 10px;scroll-margin-top:90px;">{text}</h2>'
    mail = "support@smart-daddy.com"
    return head("Prices and refunds | SMART DADDY", "What SMART DADDY's apps cost, how to cancel, and how to get your money back.") + header("") + f"""
<section><div style="max-width:760px;margin:0 auto;padding:56px 24px 64px;font-size:17px;overflow-wrap:break-word;">
<h1 style="font-size:38px;line-height:1.2;margin-bottom:12px;">Prices and refunds</h1>
<p style="font-size:19px;margin:0;">SMART DADDY (SMC-PRIVATE) LIMITED makes {link("apps.html", "apps for families, and quiet games")}. This page says
what they cost, how to cancel and how to get your money back.</p>
{h2("Android", "android")}
{on_sale("<p>For Android you buy in the app. Our partner Freemius, Inc. sells it to you and takes the payment. On sale now:</p>",
 "<p>What you buy for Android, you buy from us on this website. Nothing is on sale here yet. This will be the first:</p>")}
<div class="card" style="padding:22px 24px;"><h3 style="font-size:20px;margin-bottom:6px;">FamilyGuard Plus</h3>
<p style="margin:0 0 10px;">More people, pings without the wait, and Live, on a family map where everyone agrees first.</p>
<p style="margin:0;color:{INK};"><strong>$49.99 a year or $6.99 a month</strong>, the same in every country. Tax may be added.
{link("familyguard/plus", "What you get")}</p></div>
<p>When another of our apps comes to Android, its price is shown here before you can buy it.</p>
{h2("iPhone, iPad and Mac", "apple")}
<p>There you buy in the app, from Apple. The App Store shows the price for your country before you pay.</p>
{h2("Paying", "paying")}
<p>For Android, our payment partner takes the payment and sends you the receipt. You see any tax before you
pay. We never see your card.</p>
{h2("Renewing and cancelling", "cancel")}
<p>A subscription renews by itself every year or every month, until you cancel. You can cancel at any time, and you keep what you
bought until the end of the time you have paid for.</p>
{h2("Refunds", "refunds")}
<p><strong style="color:{INK};">Bought from us, for Android:</strong> if you ask within 14 days of buying, you get all of your money back. You don't need to
give a reason. Write to {link("mailto:" + mail + "?subject=Refund", mail)} with the email address on your receipt. The money goes back
to the card or account you paid with, and the subscription ends.</p>
<p>After 14 days, or if a renewal surprised you, write to us all the same and we will look at it with you.</p>
<p><strong style="color:{INK};">Bought on iPhone, iPad or Mac:</strong> Apple took the payment, so Apple decides on the refund. Ask at
{link("https://reportaproblem.apple.com", "reportaproblem.apple.com")}.</p>
<p>None of this takes away rights that the law of your country gives you.</p>
{h2("Questions", "questions")}
<p>Write to {link("mailto:" + mail, mail)}. Read also our {link("terms.html", "terms")} and {link("privacy.html", "privacy policy")}.</p>
<p style="font-size:14px;color:{INK_SOFT};">Last updated 28 December 2026</p>
</div></section>
""" + footer()


# ---------------------------------------------------------------- FamilyGuard

FG_APP_ID = "7H4C752A95.com.familyaura.carer"
FG_STORE = "https://apps.apple.com/app/id6450408337"
FG_BLUE = "#2E6BE6"
# When the policy as written here starts to apply: set it to the day it goes live.
FG_PRIVACY_DATE = "27 December 2026"


def aasa():
    """Lets iOS open invite links in the app. Served from /.well-known/."""
    return json.dumps({"applinks": {"details": [{
        "appIDs": [FG_APP_ID],
        "components": [{"/": "/familyguard/join", "comment": "FamilyGuard invite links"}],
    }]}}, indent=2) + "\n"


FG_ANDROID_PACKAGE = "com.smart_daddy.familyguard"
# Google Play signs the app with this key; Play Console > App integrity shows it.
FG_ANDROID_CERT = "13:84:25:0D:3A:0E:D8:27:11:0F:2E:2C:00:63:65:B3:8C:BC:CF:44:B8:20:E2:97:B4:68:75:19:E3:AD:BB:2A"


FG_ANDROID_MANIFEST = "https://smart-daddy.com/familyguard/android/latest.json"


# Has the newest APK, for when latest.json can't be read.
FG_ANDROID_RELEASES = "https://github.com/paxha/website-smart-daddy.com/releases/latest"

FG_STEPS_CSS = """<style>
  .steps { list-style:none; margin:0; padding:0; display:grid; gap:14px; text-align:left; }
  .steps li { display:flex; flex-wrap:wrap; gap:12px 16px; align-items:center; background:#F4F7FE; border-radius:18px; padding:16px; }
  .steps .shot { flex:none; width:128px; max-width:100%; overflow-wrap:anywhere; background:#fff; border:1px solid #D9E2F5; border-radius:14px;
    padding:12px; font-size:11px; line-height:1.35; color:#3D485E; }
  .steps .row { display:flex; align-items:center; justify-content:space-between; gap:8px; }
  .steps .key { display:inline-block; background:#2E6BE6; color:#fff; font-weight:700; border-radius:99px; padding:4px 12px; }
  .steps .switch { flex:none; width:32px; height:19px; border-radius:99px; background:#2E6BE6; position:relative; }
  .steps .switch::after { content:""; position:absolute; right:3px; top:3px; width:13px; height:13px; border-radius:50%; background:#fff; }
  .steps b { display:block; font-family:Fredoka,sans-serif; font-weight:600; font-size:17px; color:#16233F; }
  .steps .say { flex:1 1 8rem; min-width:0; overflow-wrap:anywhere; font-size:15px; line-height:1.45; color:#5A6376; }
  .big { display:block; background:#2E6BE6; color:#fff; font-family:Fredoka,sans-serif; font-weight:600; font-size:20px;
    padding:18px 20px; border-radius:18px; }
  .big:focus-visible, .steps a:focus-visible { outline:3px solid #16233F; outline-offset:3px; }
  [hidden] { display:none !important; }
</style>
"""


def fg_install_steps():
    """How to install the downloaded file, with small drawings of what Android shows. The words on them are
    stock Android's; makers change them a little, so the text beside each one says what to look for."""
    def step(shot, title, text):
        return (f'<li><div class="shot" aria-hidden="true">{shot}</div>'
                f'<div class="say"><b>{title}</b>{text}</div></li>')
    return '<ol class="steps">' + "".join([
        step('<div style="margin-bottom:9px;">FamilyGuard.apk<br>Download complete</div><span class="key">Open</span>',
             "1. Open the file", "When the download ends, tap <strong>Open</strong>, or tap it in your notifications."),
        step('<div class="row"><span>Allow from this source</span><span class="switch"></span></div>',
             "2. Allow it once", "If your phone asks, tap <strong>Settings</strong>, turn this on, and go back."),
        step('<div style="margin-bottom:9px;">Do you want to install this app?</div><span class="key">Install</span>',
             "3. Install", "Tap <strong>Install</strong>, then open FamilyGuard."),
    ]) + '</ol>'


def page_fg_android():
    """Where the Android app is downloaded from, now that it isn't on Google Play. A QR code can lead any
    device here: Android gets the download, an iPhone the App Store, and a computer a code to scan."""
    return head("FamilyGuard for Android", "Download FamilyGuard for Android.",
                '<base href="/">\n' + FG_STEPS_CSS) + header("") + f"""
<section><div style="max-width:560px;margin:0 auto;padding:36px 20px 64px;text-align:center;">
<div class="card" style="padding:32px 22px;">
<img src="familyguard/img/icon.webp" alt="" width="84" height="84" style="border-radius:22px;display:block;margin:0 auto 16px;">
<h1 id="title" style="font-size:32px;line-height:1.2;margin-bottom:10px;overflow-wrap:anywhere;">FamilyGuard for Android</h1>
<p style="font-size:17px;margin:0 0 24px;">See your family and friends on one map. No account, no password.</p>
<div id="apple" hidden>
<a class="big" href="{FG_STORE}">Get it from the App Store</a>
<p style="font-size:14px;margin:14px 0 0;">For iPhone and iPad with iOS 26 or later.</p>
</div>
<div id="scan" hidden>
<img src="familyguard/img/android-qr.svg" alt="QR code that opens this page on a phone" width="200" height="200" style="display:block;margin:0 auto 12px;border:1px solid {LINE};border-radius:18px;">
<p style="font-size:16px;margin:0 0 24px;"><strong style="color:{INK};">Scan this with your phone's camera</strong> to get FamilyGuard there.</p>
</div>
<div id="android">
<a id="get" class="big" href="{FG_ANDROID_RELEASES}">Download</a>
<p id="version" role="status" style="font-size:14px;margin:12px 0 0;">For Android 10 or later. About 7 MB.</p>
<h2 id="steps" style="font-size:21px;margin:30px 0 14px;scroll-margin-top:90px;">Then, three small steps</h2>
{fg_install_steps()}
<p style="font-size:14px;margin:18px 0 0;text-align:left;">The words can differ a little from phone to phone. Android asks this for every
app that doesn't come from a store. After that, FamilyGuard tells you when there is an update.</p>
</div>
<p id="other" style="font-size:13px;color:#6B7488;margin:22px 0 0;">On iPhone,
<a href="{FG_STORE}" style="color:{FG_BLUE};font-weight:700;">get it from the App Store</a>.</p>
</div></div></section>
<script>
(function () {{
  var at = function (id) {{ return document.getElementById(id); }}, get = at('get'), version = at('version');
  // An iPad says that it is a Mac, but a Mac has no touch screen.
  var apple = /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
  if (apple) {{
    at('title').textContent = 'FamilyGuard';
    at('apple').hidden = false;
    at('android').hidden = at('other').hidden = true;
    return;
  }}
  if (!/Android/i.test(navigator.userAgent)) at('scan').hidden = false;
  fetch('{FG_ANDROID_MANIFEST}', {{cache: 'no-store'}}).then(function (r) {{ return r.json(); }}).then(function (latest) {{
    if (!/^https:/.test(latest.url)) return;
    get.href = latest.url;
    version.textContent = 'Version ' + latest.versionName + ', for Android 10 or later. About 7 MB.';
  }}).catch(function () {{}}); // The button then opens the page with the newest file.
  get.addEventListener('click', function () {{
    at('steps').scrollIntoView({{behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'}});
  }});
}})();
</script>
""" + footer()


# Our own upload key signs the APKs downloaded from smart-daddy.com.
FG_ANDROID_DIRECT_CERT = "7A:A5:4C:8D:23:DE:FF:33:13:0E:F8:11:F5:03:5F:A2:25:ED:1B:FE:26:3E:9B:11:6D:D5:85:F3:20:E5:3C:06"


def assetlinks():
    """Lets Android open invite links in the app. Served from /.well-known/."""
    return json.dumps([{
        "relation": ["delegate_permission/common.handle_all_urls"],
        "target": {"namespace": "android_app", "package_name": FG_ANDROID_PACKAGE,
                   "sha256_cert_fingerprints": [FG_ANDROID_CERT, FG_ANDROID_DIRECT_CERT]},
    }], indent=2) + "\n"


def page_fg_join():
    """Where an invite link lands when FamilyGuard isn't installed, or iOS didn't open it.
    The token is in the fragment (#...), which browsers never send to any server.
    It stays on this page and never goes to the App Store by itself: with the app installed, "Open" there
    starts it without the invite. The Smart App Banner did the same. Apple describes its app-argument only
    as set by a server, which must not see the token."""
    return head("You're invited — FamilyGuard",
                "Someone wants to share locations with you on FamilyGuard.",
                '<base href="/">\n<meta name="robots" content="noindex">\n' + FG_STEPS_CSS) + header("") + f"""
<section><div style="max-width:560px;margin:0 auto;padding:64px 24px 72px;text-align:center;">
<div class="card" style="padding:36px 28px;">
<div style="width:84px;height:84px;margin:0 auto 18px;border-radius:22px;background:linear-gradient(135deg,#3366FA,#0DBBAD);display:flex;align-items:center;justify-content:center;">
<svg width="40" height="40" viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M21 3 3 10.5l7.5 3L13.5 21Z"/></svg></div>
<h1 id="title" style="font-size:32px;margin-bottom:10px;">You're invited</h1>
<p id="lead" style="font-size:17px;margin:0 0 26px;">Someone wants to share locations with you on
<strong>FamilyGuard</strong>. You see each other on one map. No account, no password.</p>
<div id="actions">
<a id="open" href="#" style="display:block;background:{FG_BLUE};color:#fff;font-family:Fredoka,sans-serif;font-weight:600;font-size:18px;padding:15px 20px;border-radius:16px;margin-bottom:12px;">Open in FamilyGuard</a>
<a id="get" href="{FG_STORE}" style="display:block;border:1px solid {LINE};background:#fff;color:{INK};font-family:Fredoka,sans-serif;font-weight:600;font-size:18px;padding:15px 20px;border-radius:16px;">Get FamilyGuard</a>
<p id="how" style="font-size:14px;margin:22px 0 0;">Don't have FamilyGuard yet? Get it from the App Store, but don't open it there.
<strong>Come back to this page</strong> and tap <strong>Open in FamilyGuard</strong>, or scan the code or tap the link again.
The invite works for 24 hours.</p>
</div>
<div id="steps" hidden style="margin-top:24px;">{fg_install_steps()}</div>
<p id="fine" style="font-size:13px;color:#6B7488;margin:22px 0 0;">For iPhone and iPad with iOS 26 or later.
Nothing is shared until you say yes in the app.</p>
</div></div></section>
<script>
(function () {{
  // Another invite opened in this tab changes only the part after the #, which loads nothing.
  addEventListener('hashchange', function () {{ location.reload(); }});
  var token = location.hash.slice(1);
  if (!/^[A-Za-z0-9_-]{{22}}$/.test(token)) {{
    document.getElementById('title').textContent = 'This link is incomplete';
    document.getElementById('lead').textContent = 'Ask the person who sent it for a new invite link, and open it straight from their message.';
    document.getElementById('open').style.display = 'none';
    document.getElementById('how').style.display = 'none';
    if (/Android/i.test(navigator.userAgent)) {{
      document.getElementById('get').href = 'https://smart-daddy.com/familyguard/android/';
      document.getElementById('fine').textContent = 'For Android 10 or later.';
    }}
    return;
  }}
  document.getElementById('open').href = 'familyguard://join#' + token;
  var ua = navigator.userAgent;
  if (!/Android/i.test(ua)) return;
  // Android: the app comes from here, not a store. Downloading copies the invite,
  // and FamilyGuard picks it up the first time it opens.
  var get = document.getElementById('get');
  get.textContent = 'Download for Android';
  get.href = '{FG_ANDROID_MANIFEST.rsplit("/", 1)[0]}/';
  document.getElementById('how').innerHTML = 'New to FamilyGuard? Download it, open the file to install it, '
    + 'then open <strong>FamilyGuard</strong>: it finds this invite by itself. The invite works for 24 hours.';
  document.getElementById('fine').textContent = 'For Android 10 or later. Nothing is shared until you say yes in the app.';
  fetch('{FG_ANDROID_MANIFEST}', {{cache: 'no-store'}}).then(function (r) {{ return r.json(); }})
    .then(function (latest) {{ if (/^https:/.test(latest.url)) get.href = latest.url; }}).catch(function () {{}});
  get.addEventListener('click', function () {{
    var steps = document.getElementById('steps');
    steps.hidden = false;
    steps.scrollIntoView({{behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center'}});
    if (navigator.clipboard) navigator.clipboard.writeText('https://smart-daddy.com/familyguard/join#' + token).catch(function () {{}});
  }});
}})();
</script>
""" + footer()


def page_fg_plus_done():
    """Where Freemius sends a buyer after paying for Plus on Android, when the app didn't open by itself.
    The address carries Freemius's signed proof of the purchase: it goes only to the app, unchanged."""
    return head("Payment received \u2014 FamilyGuard", "Go back to FamilyGuard to start Plus.",
                '<base href="/">\n<meta name="robots" content="noindex">\n<meta name="referrer" content="no-referrer">\n') + header("") + f"""
<section><div style="max-width:560px;margin:0 auto;padding:64px 24px 72px;text-align:center;">
<div class="card" style="padding:36px 28px;">
<h1 id="title" style="font-size:32px;margin-bottom:10px;">Go back to FamilyGuard</h1>
<p id="lead" style="font-size:17px;margin:0 0 26px;">One tap and Plus starts on your phone.</p>
<a id="open" href="familyguard://plus-done" style="display:block;background:{FG_BLUE};color:#fff;font-family:Fredoka,sans-serif;font-weight:600;font-size:18px;padding:15px 20px;border-radius:16px;">Open FamilyGuard</a>
<p style="font-size:14px;margin:22px 0 0;">Didn't work? Your receipt email has a license key. In FamilyGuard, open Plus, tap
<strong>Restore Plus</strong> and paste the key. Or write to {fg_link("mailto:" + FG_MAIL, FG_MAIL)}.</p>
</div></div></section>
<script>
(function () {{
  var open = document.getElementById('open');
  if (!/[?&]signature=/.test(location.search)) {{
    document.getElementById('title').textContent = 'Nothing to open here';
    document.getElementById('lead').textContent = 'This page is for the moment after you pay for FamilyGuard Plus.';
    open.style.display = 'none';
    return;
  }}
  // Names our package, so that no other app can take the purchase. The query stays as signed.
  open.href = 'intent://plus-done' + location.search + '#Intent;scheme=familyguard;package={FG_ANDROID_PACKAGE};end';
  var skip = document.querySelector('.skip'); // Keeps the purchase in the address.
  if (skip) skip.href = location.pathname + location.search + '#main';
}})();
</script>
""" + footer()


def fg_link(href, text):
    return f'<a href="{href}" style="color:{FG_BLUE};font-weight:700;">{text}</a>'


FG_MAIL = "support@smart-daddy.com"


def page_fg_home():
    """The app's own page, and its marketing and support address on the App Store."""
    img = "familyguard/img"
    shot = lambda name, alt: (
        f'<img src="{img}/{name}.webp" width="600" height="1304" alt="{alt}" loading="lazy" '
        f'style="display:block;width:100%;max-width:270px;height:auto;margin:0 auto;border-radius:32px;border:1px solid {LINE};'
        f'box-shadow:0 26px 50px -30px rgba(22,35,63,.5);">')
    card = lambda t, d: (f'<div class="card reveal"><h3 style="font-size:19px;margin-bottom:8px;">{t}</h3>'
                         f'<p style="margin:0;font-size:16px;">{d}</p></div>')
    cards = lambda items: '<div class="grid">' + "".join(card(t, d) for t, d in items) + '</div>'
    plan = lambda t, items: (
        f'<div class="card reveal"><h3 style="font-size:22px;margin-bottom:10px;">{t}</h3>'
        f'<ul style="margin:0;padding-left:20px;color:{INK_SOFT};font-size:16px;">'
        + "".join(f'<li style="margin:7px 0;">{i}</li>' for i in items) + '</ul></div>')
    button = "display:inline-block;font-family:Fredoka,sans-serif;font-weight:600;font-size:17px;padding:15px 28px;border-radius:16px;"

    does = cards([
        ("One map", "See where each person is, how far away, and how long ago their phone last said so."),
        ("Ping", "Ask someone's phone where it is right now. They get a notification with your name."),
        ("Live, with Plus", "Follow someone on the map while they move, once they have agreed. Their phone shows it "
                            "unless they turned notifications off, and they can stop it in the app."),
        ("Phone check", "See what on someone's phone keeps their location from reaching you, such as location being "
                        "turned off, or that the app was removed. If they agreed, you also see how full its battery was when it last sent its location."),
        ("Groups that stay apart", "Family, friends and work can each have a group. People in one don't see the others."),
        ("Directions", "Open the way to someone in your maps app."),
    ])
    honest = cards([
        ("Everyone agrees first", "Nobody is on your map until they open your invite, read what the group will see, and "
                                  "agree. Everyone in a group sees each other."),
        ("Not for secret tracking", "FamilyGuard is an ordinary app with its own icon, not one that hides. Pings say who asked. While someone is followed live, or their "
                                    "phone keeps sending its location in the background, the phone shows it. If its notifications are off, sharing goes on, and the app still shows who follows them. Please don't put it on a phone without its owner knowing."),
        ("Why it asks for location all the time", "To keep you on the map while the app is closed, it needs location "
            "access set to Always on iPhone, or Allow all the time on Android. You can say no; then your place updates only "
            "while the app is open. Your phone sends it mostly when you move, when someone asks, and every few seconds while "
            "someone follows you live. If you agree, it may also keep sending it while someone in a group with Plus has the app open."),
        ("You can always stop", "Hide from a group, stop Live, leave, or delete all your data in the app, whenever you like. "
                                "Stopping Live ends only Live: to stop everything, turn off sharing with the group."),
        ("When a location is late", "A phone that is off, offline or saving battery may not answer. You then see its last "
                                    "known place and how old it is. Don't rely on FamilyGuard in an emergency."),
    ])
    plans = f"""<div class="grid" style="max-width:900px;margin:0 auto;">
{plan("Free", ["Join as many groups as you are invited to", "Invite one person with your own link", "One answered ping an hour",
               "The map, phone check and directions"])}
{plan("Plus", ["Invite more people: up to 50 in a group", "Follow people live, once they have agreed", "Pings without the hourly limit",
               "One person's Plus covers everyone in their groups"])}
</div><p style="text-align:center;max-width:60ch;margin:26px auto 0;">Plus is a monthly or yearly subscription, bought in the iPhone and iPad
app. The price is shown there before you buy. It renews until you cancel it in your App Store settings. The people in your
groups on Android are covered too, but Plus can't be bought in the Android app yet: see the
{fg_link("familyguard/plus", "planned prices")}.</p>"""
    return head("FamilyGuard: Live Family Map", "See your family and friends on one map. Everyone agrees first, "
                "and there is no account or password. For iPhone, iPad and Android.",
                '<base href="/">\n<link rel="canonical" href="https://smart-daddy.com/familyguard/">\n'
                '<meta name="apple-itunes-app" content="app-id=6450408337">\n') + header("") + f"""
<section><div style="max-width:1180px;margin:0 auto;padding:56px 24px 64px;display:flex;gap:44px;align-items:center;justify-content:center;flex-wrap:wrap;">
<div style="flex:1 1 20rem;max-width:560px;">
<img src="{img}/icon.webp" width="88" height="88" alt="FamilyGuard app icon" style="display:block;border-radius:20px;margin-bottom:20px;">
<h1 style="font-size:42px;line-height:1.12;margin-bottom:14px;">FamilyGuard: Live Family Map</h1>
<p style="font-size:19px;margin:0 0 26px;">See your family and friends on one map. Type your name, send a link or show a
QR code, and everyone who joins sees each other. No account, no password, no ads.</p>
<div style="display:flex;gap:14px;flex-wrap:wrap;">
<a href="{FG_STORE}" style="{button}background:{FG_BLUE};color:#fff;">Get it on the App Store</a>
<a href="familyguard/android/" style="{button}border:1px solid {LINE};background:#fff;color:{INK};">Get it for Android</a>
</div>
<p style="font-size:14px;margin:18px 0 0;">For iPhone and iPad with iOS 26 or later, and Android 10 or later. Free, with an
optional Plus subscription.</p>
</div>
<div style="flex:0 1 270px;">{shot("map", "The map in FamilyGuard with six people on it, and a list below that shows where each one is, how far away and how long ago")}</div>
</div></section>
{section("What it does", "On the map", does, "background:#fff;")}
{section("Sharing is by agreement", "Your location", honest)}
<section style="background:#fff;"><div style="max-width:900px;margin:0 auto;padding:72px 24px;display:flex;gap:44px 60px;justify-content:center;flex-wrap:wrap;">
<figure style="margin:0;flex:0 1 270px;">{shot("welcome", "The first screen of FamilyGuard: Your people, on one map. It asks only for your name")}
<figcaption style="text-align:center;margin-top:16px;font-weight:700;">Start with your name</figcaption></figure>
<figure style="margin:0;flex:0 1 270px;">{shot("invite", "The Add People screen with a QR code to scan and a Send Link button")}
<figcaption style="text-align:center;margin-top:16px;font-weight:700;">Invite with a code or a link</figcaption></figure>
</div></section>
{section("Free and Plus", "Plans", plans)}
<section id="support" style="background:#fff;"><div style="max-width:760px;margin:0 auto;padding:72px 24px;">
<h2 style="font-size:32px;margin-bottom:14px;">Help</h2>
<p>Write to {fg_link("mailto:" + FG_MAIL, FG_MAIL)}. Tell us your phone and its system version, and what you see. If a location is late, it helps to
share the Activity Log from the app's settings: it holds no coordinates or names, and stays on your phone unless you share it.</p>
<h3 style="font-size:19px;margin:26px 0 6px;">Someone's place is old</h3>
<p>Open them on the map. Under Phone you see what to turn on. On an iPhone, Location should be Always with Precise Location on; on
Android, Allow all the time.</p>
<h3 style="font-size:19px;margin:26px 0 6px;">An invite doesn't work</h3>
<p>Invites work for 24 hours. Ask for a new one.</p>
<h3 style="font-size:19px;margin:26px 0 6px;">I want to stop, or be deleted</h3>
<p>Turn off sharing for a group, or choose Delete My Data, in the app's settings. Do this before you remove the app: removing it
doesn't delete your last location. {fg_link("familyguard/privacy#delete", "How to be deleted without the app")}.</p>
<p style="margin-top:34px;">{fg_link("familyguard/privacy", "Privacy Policy")} &nbsp;·&nbsp; {fg_link("terms", "Terms of Use")} &nbsp;·&nbsp;
{fg_link("contact", "Contact")}</p>
</div></section>
""" + footer()


# What Plus costs when it is bought for Android, in US dollars, the same in every country: a year, a month.
FG_ANDROID_PRICE = ("$49.99", "$6.99")


def page_fg_plus():
    """Prices and the refund policy for Plus on Android, which a payment service asks a seller to show."""
    h2 = lambda text, anchor: f'<h2 id="{anchor}" style="font-size:25px;margin:40px 0 10px;scroll-margin-top:90px;">{text}</h2>'
    year, month = FG_ANDROID_PRICE
    points = "".join(f'<li style="margin:7px 0;">{t}</li>' for t in [
        "Invite more people: up to 50 in a group. Without Plus you can invite 1.",
        "Ping without waiting an hour in between. Without Plus, one answered ping an hour. A fair limit protects everyone's battery: up to 30 pings an hour and 90 a day to one person.",
        "Live: follow someone on the map while they are on their way, for up to 8 hours at a time, once they have agreed. They see in the app who follows them, also with notifications off, and can stop it there.",
        "How many people you can follow live at once, and for how long in a day, can have a fair limit. The app tells you when you reach it.",
        "One person's Plus covers everyone in their groups, on iPhone and on Android."])
    return head("FamilyGuard Plus: prices and refunds", "What FamilyGuard Plus gives you, what it costs, and how to get your money back.",
                '<base href="/">\n<link rel="canonical" href="https://smart-daddy.com/familyguard/plus">\n') + header("") + f"""
<section><div style="max-width:760px;margin:0 auto;padding:56px 24px 64px;font-size:17px;overflow-wrap:break-word;">
<h1 style="font-size:38px;line-height:1.2;margin-bottom:12px;">FamilyGuard Plus</h1>
<p style="font-size:19px;margin:0 0 22px;">FamilyGuard shows your family and friends on one map. Everyone agrees first, and it is free to use.
Plus is a subscription for people who want more from it.</p>
<div class="card" style="background:#F4F7FE;border-color:#D9E2F5;padding:18px 22px;"><p style="margin:0;color:{INK};">{on_sale("<strong>On Android you buy Plus in the app.</strong>", "<strong>Plus for Android isn't on sale yet.</strong> This is the price it will have.")}
On iPhone and iPad you buy Plus in the app, where the App Store shows its price.</p></div>
{h2("What you get", "what")}
<ul style="margin:0;padding-left:22px;color:{INK_SOFT};">{points}</ul>
{h2("Prices for Android", "prices")}
<div class="card" style="padding:20px 24px;"><p style="margin:0;color:{INK};font-size:19px;"><strong>{year} a year</strong>, or <strong>{month} a month</strong></p></div>
<p style="font-size:15px;">In US dollars, the same in every country. You see any tax before you pay.
Our payment partner handles the payment: we never see your card.</p>
{h2("Renewing and cancelling", "cancel")}
<p>Plus renews by itself every year or every month, at the price you agreed to, until you cancel. You can cancel at any time, and you
keep Plus until the end of the time you have paid for. After that FamilyGuard goes on as the
free app, which covers one person you invited. The groups you started beyond that are paused, and nobody in them is on the map, until
someone in the group has Plus again.</p>
{h2("Refunds", "refunds")}
<p><strong style="color:{INK};">Bought for Android:</strong> if you ask within 14 days of buying Plus, you get all of your money back. You don't need
to give a reason. Write to {fg_link("mailto:" + FG_MAIL + "?subject=FamilyGuard%20Plus%20refund", FG_MAIL)} with the email address on your receipt.
The money goes back to the card or account you paid with, and Plus ends.</p>
<p>The same {fg_link("pricing.html#refunds", "refund policy")} holds for everything SMART DADDY sells for Android.</p>
<p><strong style="color:{INK};">Bought on iPhone or iPad:</strong> Apple took the payment, so Apple decides on the refund. Ask at
{fg_link("https://reportaproblem.apple.com", "reportaproblem.apple.com")}.</p>
<p>None of this takes away rights that the law of your country gives you.</p>
{h2("Who you buy from", "seller")}
<p>FamilyGuard is made by SMART DADDY (SMC-PRIVATE) LIMITED. Questions: {fg_link("mailto:" + FG_MAIL, FG_MAIL)}.
Read also the {fg_link("terms.html", "terms")} and FamilyGuard's {fg_link("familyguard/privacy", "privacy policy")}.</p>
<p style="font-size:14px;color:{INK_SOFT};">Last updated 28 December 2026</p>
</div></section>
""" + footer()


def page_fg_privacy():
    parts = [("keep", "What we keep"), ("who", "Who sees it"), ("asking", "Pings and fresh locations"), ("live", "Live"),
             ("services", "Services we use"), ("how-long", "How long we keep it"), ("delete", "Deleting your data"),
             ("choices", "Your choices"), ("children", "Children"), ("contact", "Contact")]
    names = dict(parts)
    # With <base href="/">, a bare "#live" would lead to the home page.
    contents = " &nbsp;·&nbsp; ".join(fg_link(f"familyguard/privacy#{i}", t) for i, t in parts)
    sec = lambda i: f'<h2 id="{i}" style="font-size:24px;margin:34px 0 10px;scroll-margin-top:90px;">{names[i]}</h2>'
    # No "reveal" here: on a phone the page is too tall to ever be 12% in view.
    return head("Privacy — FamilyGuard", "What FamilyGuard keeps, who sees it, and for how long.",
                '<base href="/">\n') + header("privacy.html") + f"""
<section><div style="max-width:760px;margin:0 auto;padding:72px 24px;">
<h1 style="font-size:40px;line-height:1.15;margin-bottom:6px;">FamilyGuard Privacy Policy</h1>
<p style="font-size:14px;color:#6B7487;">Effective {FG_PRIVACY_DATE}. Some features, such as Live, need the newest version of the app.</p>

<div class="card"><p style="margin:0;"><strong>The short version.</strong> FamilyGuard shows your
location only to the people in the groups you join or start, and only while you share with them. If you agree, they also see your phone's
battery level. In a group with Plus they can also follow you live, and your phone shows it when they do, unless you
turned off its notifications: your location is shared then too. There is no account, no advertising, no analytics and no
tracking for ads. We never sell your data. You can delete it in the app at any time. Removing the app does not
delete it: your groups keep seeing your last location.</p></div>
<p style="font-size:15px;margin-top:22px;">{contents}</p>

{sec("keep")}
<p><strong>Your name</strong>, as you typed it, so people in your groups know who you are.</p>
<p><strong>Your location</strong>: one pin per group, with its accuracy, its time and, if you stayed somewhere, since when.
Each new pin replaces the last one; we keep no history of where you have been. Your phone sends it mostly when you move, also while the
app is closed if you allowed that. In a group with Plus it can send it more often while someone has the app open, all the time if you agreed to that: see
{fg_link("familyguard/privacy#asking", "Pings and fresh locations")}.</p>
<p><strong>Your phone's battery</strong>: how full it is and whether it is charging, only if you agreed to it: see
{fg_link("familyguard/privacy#choices", "Your choices")}. It is sent only together with your location and
stored only with your latest pin and live position, so each new one replaces it. We keep no history of it.</p>
<p><strong>Your live location</strong>, only while someone follows you. See {fg_link("familyguard/privacy#live", "Live")}.</p>
<p><strong>Your groups</strong>: who is in each one, who started it, when you joined, whether you are sharing, when you agreed to Live,
and which version of the agreement in the app you said yes to.</p>
<p><strong>A random identifier</strong> that our sign-in service (Firebase) gives you instead of an account, and your phones' push
tokens, which let us reach them.</p>
<p><strong>Your phone's setup</strong>: whether it is an iPhone or an Android phone, and a short list of what can keep your location from reaching
your groups, with the time it was checked. The list can say that location is off, not allowed, allowed only while the app is open or only
approximate; that notifications, Background App Refresh or Live Activities are off; that Low Power Mode, Battery Saver or battery optimization is on; that
background use is restricted; that Google Play services are missing; or that Android may take permissions away. Each new check replaces the last one.</p>
<p><strong>Plus</strong>: a record of your subscription from {on_sale("Apple, or on Android from Freemius", "Apple or Google")} (its transaction number, plan and dates) and whom it
covers. They handle the payment; we never see your card or your {on_sale("Apple", "Apple or Google")} account.{on_sale(""" Buying on Android opens Freemius's payment page
in your browser. Freemius asks for your name, email address and payment details, and shows us the purchase with your name, email address and country, so that we can help you or
give your money back. We don't add those to your FamilyGuard record. After you pay, Freemius sends you back to the app through an address on this website that has your
email address and the purchase in it: it goes through the website's hosts and our server, and your phone keeps it only until the purchase is confirmed.""", "")}</p>
<p><strong>Counters that prevent misuse</strong>: when you last asked for people's locations and how often your phone was asked today. The
people you asked appear there as codes, not names.</p>
<p><strong>Whether someone is looking</strong>: a time until which your phone may keep sending its location, because someone in a group
with Plus has the app open, and since when that has been so. It doesn't say who. It is kept only if you agreed to this, and is normally deleted within about a day.</p>
<p><strong>Not sent to us: the Activity Log.</strong> The app keeps a log on your phone of what it did, such as when it woke up, when it sent
your location and why, and your battery level. It helps to find out why a location is late. It holds no coordinates, place names or names of
people. It leaves your phone only if you share it yourself.</p>
<p>The app doesn't collect your contacts, photos, messages or an advertising identifier.</p>

{sec("who")}
<p>The people in a group see your name and your pin. If you agreed to it, they also see your phone's battery level and whether it is charging. People who aren't in a group with you don't. Before joining,
anyone who has a group's invite link can see the names of the people in it, and can then join, for as long as the link works. So send it
only to people you trust.</p>
<p>The people in a group also see your phone's setup, so they know why your location may be late, and whether FamilyGuard is still on your
phone. When Apple or Google tells us that the app was removed, your groups see that until you install it again and it reaches
us.</p>

{sec("asking")}
<p><strong>Pings.</strong> Someone in your group can ping you: your phone then sends a fresh location, even if the app is closed. You get
a notification that says who asked. If the same person asks several times within 15 minutes, you are told once. If notifications
are off for FamilyGuard, your phone still answers but you don't see who asked. We don't keep a list of pings.</p>
<p><strong>Turning off notifications doesn't stop sharing.</strong> Your groups keep seeing your pin, your phone keeps updating it, and pings and
Live go on. To stop, turn off sharing with the group in the app.</p>
<p><strong>Without a ping.</strong> While someone in your group has the app open, their app can ask your phone for a fresh location if yours
is getting old. In a group with Plus, it asks again from time to time while it is open. An Android phone may then send its location every minute or two for
about 10 minutes, and longer while it moves, with a quiet notification that your group is checking where you are. You don't get a notification that says who opened the app.</p>
<p><strong>While someone has the app open, in a group with Plus, and only if you agreed to it,</strong> your phone may keep sending its location
by itself, several times a minute while you move. All your groups then see your pin move. This is part of the one agreement in the app: see
{fg_link("familyguard/privacy#choices", "Your choices")}.</p>
<ul style="color:{INK_SOFT};padding-left:22px;">
<li style="margin:9px 0;"><strong>Your phone shows it</strong> if FamilyGuard isn't open there: an iPhone with the location indicator of iOS, an
Android phone with the quiet notification, unless you turned notifications off. Neither says who is looking. An iPhone does this in the background only if location access is set to
Always.</li>
<li style="margin:9px 0;"><strong>It ends</strong> within a few minutes after nobody has the app open any more, or when you stay in one place and
FamilyGuard isn't open on your phone. After 8 hours without a break it rests for 30 minutes.</li>
<li style="margin:9px 0;"><strong>You can stop it at any time</strong>: turn off sharing with a group in the app, or leave the group.</li>
</ul>
<p>On Android, a small notification can also show for a few seconds while your phone answers a ping or a request.</p>

{sec("live")}
<p>In a group with Plus, someone can follow you live: they see you move on the map, with a new position every few seconds.</p>
<ul style="color:{INK_SOFT};padding-left:22px;">
<li style="margin:9px 0;"><strong>You agree once.</strong> Live is part of the one agreement that the app asks for before you join or start a group.
After that, Live can start without asking you each time.</li>
<li style="margin:9px 0;"><strong>Only the person who follows you</strong> sees your live position. Everyone else in the group keeps seeing your
normal pin.</li>
<li style="margin:9px 0;"><strong>Your phone shows it.</strong> An iPhone shows a Live Activity with the name of the person, or a
notification if Live Activities are turned off, and iOS shows its own location sign. If you swipe the Live Activity away,
sharing goes on and the iOS sign stays. An Android phone shows a silent notification with the name while it shares. If you swipe it away, sharing
goes on too. If an iPhone may not start by itself, you get a request to tap first.</li>
<li style="margin:9px 0;"><strong>If you turn off notifications, your location is still shared, also live.</strong> This is so for FamilyGuard's
notifications and for Live Activities. With all of them off, your phone shows no sign from FamilyGuard that someone follows you, and you aren't told when it
starts. You still see it in the app, with who follows you and Stop. The system shows it too: iOS with its location sign, and Android 13 or later
by listing FamilyGuard under active apps. If you agreed to an earlier text that promised a notification
every time, Live doesn't start while notifications are off until you agree to this in the app.</li>
<li style="margin:9px 0;"><strong>You can stop at any time</strong> in the app. Tapping the Live Activity or the notification, if your phone shows one, opens it. The same person
then can't start Live with you again for 15 minutes, unless you allow it earlier in the app. In that time they can ask you once, with a
notification; Live starts again only if you allow it. After the 15 minutes they can start it without a new question. Choosing Not Now on a
request to tap doesn't start this wait.</li>
<li style="margin:9px 0;"><strong>Stopping Live ends only Live.</strong> The group keeps seeing your normal pin, and your phone still answers pings
and requests for a fresh location. It doesn't keep sending its location by itself for the person you stopped, until the 15 minutes are over or you allow
Live again, but it may do so when someone else in a group with Plus has the app open. To stop all of it, turn off sharing with that group.</li>
<li style="margin:9px 0;"><strong>You can take your agreement back</strong>: turn off sharing with the group in the app, or leave it. That ends Live
there, and nobody in that group can start it while you don't share with it.</li>
<li style="margin:9px 0;"><strong>It ends by itself</strong> 15 minutes after the follower's app was last there, and after 8 hours at most. They can then start
it again.</li>
</ul>
<p>While it lasts we store your newest live position, with your battery level if you agreed to that, which each new one replaces, and a note of the session: who follows whom, in which
group, when it started and ended, whether you were asked to share again and allowed it, and what on your phone kept it from working. The position is deleted when Live is
stopped. If it runs out by itself, nobody can see the position any more from that moment, and it is deleted at the next
clean-up, normally within about half an hour. The note is normally deleted within about an hour of the end.</p>

{sec("services")}
<p>These companies process data so that FamilyGuard can work, under their own terms and privacy policies:</p>
<ul style="color:{INK_SOFT};padding-left:22px;">
<li style="margin:9px 0;"><strong>Google Firebase and Google Cloud</strong> store the data above on our behalf, in the United States, and run our
server. {fg_link("https://firebase.google.com/support/privacy", "Firebase privacy")}</li>
<li style="margin:9px 0;"><strong>Apple's and Google's push services</strong> carry pings, Live requests and notifications to phones. A
notification can contain the name of the person who asks or joins.</li>
<li style="margin:9px 0;"><strong>Maps</strong>: Apple Maps on iPhone, Google Maps on Android. To draw the map and turn a pin into an address, your app
sends them the area you look at and the positions of the people you see.
{fg_link("https://www.apple.com/legal/privacy/", "Apple privacy")} · {fg_link("https://policies.google.com/privacy", "Google privacy")}</li>
<li style="margin:9px 0;"><strong>Apple App Attest and Google Play Integrity</strong> help our server tell the real app from a fake one.</li>
<li style="margin:9px 0;"><strong>{on_sale("The App Store, and Freemius, Inc. in the United States for Android,", "The App Store and Google Play")}</strong> {on_sale("sell and confirm", "confirm")} Plus subscriptions.{on_sale(" " + fg_link("https://freemius.com/privacy/", "Freemius privacy"), "")}</li>
<li style="margin:9px 0;"><strong>GitHub</strong> hosts this website and the Android app's download and updates, so it sees the internet
address of a phone that looks for an update.{on_sale(" Cloudflare delivers the website.", "")}
{fg_link("https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement", "GitHub privacy")}</li>
</ul>
<p>We don't sell your data or give it to advertisers.</p>

{sec("how-long")}
<p>Your pin, and any battery level stored with it, is deleted when you stop sharing with a group, leave it, or are removed from it. Without internet, that happens once your phone
is back online.</p>
<p>Invite links work for 24 hours and are then deleted, normally within a day. When Plus ends, groups beyond the free plan are paused and the pins in them
are deleted.</p>
<p><strong>If you remove the app without deleting your data, the rest stays.</strong> The people in your groups keep seeing your last location, any
battery level sent with it and how old they are, together with your name and the note that the app was removed. No time limit deletes it. It goes when you are
taken out of the group, when the group ends, or when your data is deleted. The person who started a group can remove
you from it. In a group of two, it also goes when the other person leaves.</p>
<p>The Activity Log on your phone keeps the last 7 days at most, and less if it gets too big. You can clear it in the app at any time, and it goes
when you delete your data in the app or remove the app. A copy that you shared stays with whoever you sent it to.</p>
<p>Everything else is kept until you delete your data.</p>

{sec("delete")}
<p><strong>In the app:</strong> open the settings from your picture or initials on the map and choose <strong>Delete My Data</strong>. This takes you
out of every group and deletes your name, pins and live positions with their battery levels, push tokens, phone setup, counters and sign-in identifier from our database
straight away. It also clears the Activity Log on that phone. Do this before you remove the app. A subscription is separate: cancel it in the App Store{on_sale(", or for Android at " + fg_link("https://customers.freemius.com", "customers.freemius.com") + " with the email address you bought it with", " or Google Play")}.</p>
<p><strong>Without the app:</strong> write to {fg_link("mailto:" + FG_MAIL + "?subject=Delete%20my%20FamilyGuard%20data", FG_MAIL)} and ask us to delete your
FamilyGuard data. As there is no account, tell us the name you used and the names of the people in your groups, so that we can find
you. We may ask a question to make sure that it is you. You can also ask the person who started the group to remove you, which deletes
your pin there. Installing the app again may not bring your old entry back, so write to us if you can't find your groups in it.</p>
<p><strong>What stays after deletion:</strong> a note with your random identifier, for about a day, so that nothing of yours is
written again by accident. A subscription record that still covers other people stays without your identifier, and so does the record of
a refunded purchase, so that a refund can't be used twice.</p>

{sec("choices")}
<p>You choose which groups to be in, and you can stop Live at any time.</p>
<p><strong>One agreement.</strong> Before you join or start a group, the app tells you what its people can see and do, and asks you to agree: they see
your location and your phone's battery level, they can ping you, and in a group with Plus they can follow you live, and your phone may keep sending its
location while someone has the app open. Your yes counts for all your groups. If you were in a group before the app told you about the battery level and
about sending while someone has the app open, neither happens until you agree.</p>
<p><strong>To take it back</strong>, use the app at any time:</p>
<ul style="color:{INK_SOFT};padding-left:22px;">
<li style="margin:9px 0;"><strong>Turn off sharing with a group.</strong> Its people then no longer see your location or battery level, and can't ping you
or follow you live. If you turn sharing on again, your agreement applies again.</li>
<li style="margin:9px 0;"><strong>Leave the group.</strong></li>
<li style="margin:9px 0;"><strong>Delete your data</strong>, which takes you out of every group: see {fg_link("familyguard/privacy#delete", "Deleting your data")}.</li>
</ul>
<p>In your phone's settings you can turn off location access for FamilyGuard; then your pin and any battery level are no longer updated, but the last ones stay until you
stop sharing or delete them.</p>
<p>To ask what we keep about you, or to have it corrected or deleted, write to the address below.</p>

{sec("children")}
<p>FamilyGuard is for families, but it is not directed at children under 13. A parent or guardian
should install it on a child's phone and decide who the child shares with.</p>

{sec("contact")}
<p>SMART DADDY (SMC-PRIVATE) LIMITED ·
{fg_link("mailto:" + FG_MAIL, FG_MAIL)}</p>
<p>If this policy changes, the new version appears on this page with a new date.
{fg_link("familyguard/", "About FamilyGuard")} · {fg_link("terms", "Terms of Use")}</p>
</div></section>
""" + footer()


def page_404():
    return head("Page not found — SMART DADDY", "This page doesn't exist.", '<base href="/">\n<meta name="robots" content="noindex">\n') + header("") + f"""
<section><div style="max-width:760px;margin:0 auto;padding:96px 24px;text-align:center;">
<h1 style="font-size:40px;line-height:1.15;margin-bottom:14px;">We can't find this page</h1>
<p style="font-size:18px;margin:0 0 28px;">The address may be mistyped, or the page has moved.</p>
<div style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap;">
<a href="index.html" style="background:{BLUE};color:#fff;font-family:Fredoka,sans-serif;font-weight:600;font-size:17px;padding:15px 30px;border-radius:16px;">Go to the home page</a>
<a href="contact.html" style="border:1px solid {LINE};background:#fff;color:{INK};font-family:Fredoka,sans-serif;font-weight:600;font-size:17px;padding:15px 30px;border-radius:16px;">Contact us</a>
</div></div></section>
""" + footer()


# ---------------------------------------------------------------- search engines and link previews
HOST = "https://smart-daddy.com/"
COMPANY = {"@context": "https://schema.org", "@graph": [
    {"@type": "Organization", "@id": HOST + "#company", "name": "SMART DADDY", "legalName": "SMART DADDY (SMC-PRIVATE) LIMITED",
     "url": HOST, "logo": HOST + "img/icon-512.png", "email": "support@smart-daddy.com",
     "sameAs": ["https://apps.apple.com/us/developer/smart-daddy-smc-private-limited/id1691579578"]},
    {"@type": "WebSite", "@id": HOST + "#site", "name": "SMART DADDY", "url": HOST, "publisher": {"@id": HOST + "#company"}}]}


def address(name):
    """The one address of a page that search engines should keep: the one our own links use."""
    if name.endswith("index.html"):
        return HOST + name[:-len("index.html")]
    return HOST + (name[:-len(".html")] if "/" in name else name)


def with_head_tags(name, html):
    title = re.search("<title>(.*?)</title>", html).group(1)
    desc = re.search('name="description" content="(.*?)"', html).group(1)
    tags = [f'<meta property="og:title" content="{title}">', f'<meta property="og:description" content="{desc}">',
            '<meta property="og:type" content="website">', '<meta property="og:site_name" content="SMART DADDY">',
            f'<meta property="og:image" content="{HOST}img/share.png">', '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">', '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="theme-color" content="{CREAM}">']
    if "noindex" not in html:
        tags.append(f'<meta property="og:url" content="{address(name)}">')
        if 'rel="canonical"' not in html:
            tags.append(f'<link rel="canonical" href="{address(name)}">')
    if name != "404.html":  # with <base href="/"> a bare "#main" would lead to the home page
        html = html.replace('href="#main"', f'href="/{address(name)[len(HOST):]}#main"')
    if name == "index.html":
        tags.append(f'<script type="application/ld+json">{json.dumps(COMPANY)}</script>')
    return html.replace("</title>\n", "</title>\n" + "\n".join(tags) + "\n", 1)


def sitemap(names):
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"<url><loc>{address(n)}</loc></url>\n" for n in names) + "</urlset>\n")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    pages = {"index.html": page_index(), "apps.html": page_apps(),
             "products/index.html": page_products(), "products/asanpos.html": page_asanpos(),
             "custom-development.html": page_custom(), "about.html": page_about(), "contact.html": page_contact(),
             "privacy.html": page_legal("privacy"), "terms.html": page_legal("terms"),
             "pricing.html": page_pricing(), "404.html": page_404()}
    pages.update({"familyguard/index.html": page_fg_home(),
                  "familyguard/join.html": page_fg_join(),
                  "familyguard/android/index.html": page_fg_android(),
                  "familyguard/plus.html": page_fg_plus(),
                  "familyguard/plus-done.html": page_fg_plus_done(),
                  "familyguard/privacy.html": page_fg_privacy(),
                  })
    pages = {name: with_head_tags(name, html) for name, html in pages.items()}
    pages.update({"sitemap.xml": sitemap([n for n, h in pages.items() if "noindex" not in h]),
                  "robots.txt": f"User-agent: *\nAllow: /\n\nSitemap: {HOST}sitemap.xml\n",
                  ".well-known/apple-app-site-association": aasa(),
                  ".well-known/assetlinks.json": assetlinks()})
    for name, html in pages.items():
        os.makedirs(os.path.dirname(os.path.join(here, name)), exist_ok=True)
        with open(os.path.join(here, name), "w", encoding="utf-8") as f:
            f.write(html)
        print(f"wrote {name} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
