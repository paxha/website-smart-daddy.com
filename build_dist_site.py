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
import json, os

INK, INK_SOFT, CREAM, LINE = "#16233F", "#5A6376", "#FCFAF6", "#EFE8DC"
BLUE, CORAL = "#2E6BE6", "#FF7A59"
APPS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "apps.json")))
ALL = APPS["games"] + APPS["family"]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@300;400;500;600;700'
         '&family=Nunito:wght@400;500;600;700;800&display=swap" rel="stylesheet">')

STYLE = f"""
  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{ margin: 0; }}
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
  #navMobile {{ display:none; background:{CREAM}; border-top:1px solid {LINE}; padding:6px 24px 18px; }}
  #navMobile a {{ display:block; padding:13px 2px; font-weight:700; font-size:16px; color:#3D485E; border-bottom:1px solid {LINE}; }}
  #navMobile a.m-cta {{ border:0; text-align:center; margin-top:14px; background:{CORAL}; color:#fff;
    font-family:Fredoka,sans-serif; font-weight:600; border-radius:14px; }}
  @media (max-width:820px) {{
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
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true"'
            f' style="color:{app["color"]};flex:none;">'
            f'<rect width="100" height="100" rx="{radius}" fill="{app["color"]}"/>'
            f'{GLYPHS[app["glyph"]]}</svg>')


def head(title, desc):
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
            f'<title>{title}</title>\n<meta name="description" content="{desc}">\n'
            f'{FONTS}\n<style>{STYLE}</style>\n'
            f'<script>document.documentElement.classList.add("js")</script>\n</head>\n')


def header(current):
    links = [("index.html", "Home"), ("apps.html", "Apps"),
             ("about.html", "About"), ("contact.html", "Contact")]
    desktop = "".join(
        f'<a href="{h}" style="color:{BLUE if h == current else "#3D485E"};">{t}</a>'
        for h, t in links)
    mobile = "".join(f'<a href="{h}">{t}</a>' for h, t in links)
    return f"""<body style="font-family:Nunito,sans-serif;color:{INK};background:{CREAM};overflow-x:hidden;line-height:1.6;">
<header style="position:sticky;top:0;z-index:50;background:rgba(252,250,246,.9);backdrop-filter:blur(10px);border-bottom:1px solid {LINE};">
<nav style="max-width:1180px;margin:0 auto;padding:14px 24px;display:flex;align-items:center;justify-content:space-between;gap:16px;">
<a href="index.html" style="display:flex;align-items:center;gap:11px;">
<span style="width:44px;height:44px;border-radius:13px;background:{BLUE};display:flex;align-items:center;justify-content:center;box-shadow:0 8px 18px -8px rgba(46,107,230,.6);flex:none;">
<svg viewBox="0 0 24 24" width="23" height="23" aria-hidden="true"><path fill="#fff" d="M12 2.5 14.7 8l6.1.9-4.4 4.3 1 6.1-5.4-2.9-5.4 2.9 1-6.1L3.2 8.9 9.3 8Z"/></svg>
</span>
<span style="line-height:1.05;">
<span style="font-family:Fredoka,sans-serif;font-size:21px;white-space:nowrap;">
<span style="color:{INK};font-weight:400;">SMART</span> <span style="color:{BLUE};font-weight:700;">DADDY</span></span>
<span style="display:block;font-size:9px;letter-spacing:.18em;color:#8A93A6;font-weight:700;margin-top:3px;">(SMC-PRIVATE) LIMITED</span>
</span></a>
<div class="nav-desktop" style="display:flex;align-items:center;gap:28px;">
<div style="display:flex;gap:26px;font-weight:700;font-size:15px;">{desktop}</div>
<a href="apps.html" style="background:{CORAL};color:#fff;font-family:Fredoka,sans-serif;font-weight:600;font-size:15px;padding:11px 20px;border-radius:14px;">See the apps</a>
</div>
<button class="nav-burger" onclick="document.getElementById('navMobile').classList.toggle('open')" aria-label="Menu">
<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
</button>
</nav>
<div id="navMobile">{mobile}<a class="m-cta" href="apps.html">See the apps</a></div>
</header>
"""


def footer():
    cols = []
    for title, items in (("Games", APPS["games"]), ("Family & safety", APPS["family"])):
        links = "".join(
            f'<a href="https://{a["sub"]}.smart-daddy.com" style="display:block;color:{INK_SOFT};'
            f'font-size:14px;padding:3px 0;">{a["name"]}</a>' for a in items)
        cols.append(f'<div><div style="font-family:Fredoka,sans-serif;font-weight:600;'
                    f'color:{INK};margin-bottom:8px;">{title}</div>{links}</div>')
    return f"""<footer style="background:#fff;border-top:1px solid {LINE};margin-top:20px;">
<div style="max-width:1180px;margin:0 auto;padding:52px 24px 30px;">
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(13rem,1fr));">
{''.join(cols)}
<div><div style="font-family:Fredoka,sans-serif;font-weight:600;color:{INK};margin-bottom:8px;">Company</div>
<a href="about.html" style="display:block;color:{INK_SOFT};font-size:14px;padding:3px 0;">About</a>
<a href="contact.html" style="display:block;color:{INK_SOFT};font-size:14px;padding:3px 0;">Contact</a>
<a href="privacy.html" style="display:block;color:{INK_SOFT};font-size:14px;padding:3px 0;">Privacy</a>
<a href="terms.html" style="display:block;color:{INK_SOFT};font-size:14px;padding:3px 0;">Terms</a></div>
</div>
<p style="margin:34px 0 0;font-size:13px;color:#8A93A6;text-align:center;">
&copy; 2026 SMART DADDY (SMC-PRIVATE) LIMITED · <a href="mailto:support@smart-daddy.com" style="color:{BLUE};">support@smart-daddy.com</a>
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
           f'style="color:{a["color"]};font-weight:700;font-size:14px;">On the App Store &rarr;</a>'
           if a["appstore"] else
           f'<span style="color:#8A93A6;font-weight:700;font-size:14px;">Coming soon</span>')
    return f"""<div class="card reveal" style="display:flex;flex-direction:column;gap:14px;">
{mark(a, 64, 17)}
<div><h3 style="font-size:20px;margin-bottom:6px;">{a['name']}</h3>
<p style="margin:0;font-size:15px;">{a['tagline']}</p></div>
<div style="display:flex;gap:16px;align-items:center;margin-top:auto;padding-top:6px;">
<a href="https://{a['sub']}.smart-daddy.com" style="color:{a['color']};font-weight:700;font-size:14px;">Site &rarr;</a>{cta}
</div></div>"""


def section(title, kicker, body, bg=""):
    return f"""<section style="{bg}"><div style="max-width:1180px;margin:0 auto;padding:72px 24px;">
<div class="reveal" style="text-align:center;max-width:720px;margin:0 auto 40px;">
<p style="text-transform:uppercase;letter-spacing:.16em;font-size:12px;font-weight:800;color:{BLUE};margin:0 0 10px;">{kicker}</p>
<h2 style="font-size:32px;margin-bottom:12px;">{title}</h2></div>
{body}</div></section>"""


PROMISE = [
 ("No advertising", "Not a banner, not an interstitial, not a rewarded video. Nothing in any of our apps is trying to sell you something else."),
 ("No tracking", "No analytics SDKs, no advertising identifier, no third-party code watching what you do. We could not build a profile of you if we wanted to."),
 ("No accounts", "Nothing to sign up for. Your progress lives on your device, and syncs through your own iCloud if you want it to."),
 ("Nothing that hurries you", "No lives, no energy meters, no countdowns pushing you to pay. Our games wait for you, however long you take."),
]


def page_index():
    games = "".join(app_card(a) for a in APPS["games"])
    family = "".join(app_card(a) for a in APPS["family"])
    promise = "".join(
        f'<div class="card reveal"><h3 style="font-size:18px;margin-bottom:8px;">{t}</h3>'
        f'<p style="margin:0;font-size:15px;">{d}</p></div>' for t, d in PROMISE)
    tiles = "".join(f'<div style="animation:none;">{mark(a, 62, 16)}</div>' for a in ALL)
    return head("SMART DADDY — Calm, ad-free apps for play and focus",
                "SMART DADDY builds calm, ad-free, private apps: six puzzle games, "
                "a children's learning app, and two tools that keep the web clean.") + header("index.html") + f"""
<section><div style="max-width:1180px;margin:0 auto;padding:80px 24px 56px;text-align:center;">
<div class="reveal">
<h1 style="font-size:46px;line-height:1.12;max-width:16ch;margin:0 auto 18px;">Quiet apps, made properly.</h1>
<p style="font-size:19px;max-width:56ch;margin:0 auto 30px;">Nine apps built to one standard: no advertising, no tracking, no accounts, and
nothing designed to keep you scrolling. Puzzles that wait for you, a place for children to learn, and two tools that keep the web clean.</p>
<div style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap;">
<a href="apps.html" style="background:{BLUE};color:#fff;font-family:Fredoka,sans-serif;font-weight:600;font-size:17px;padding:15px 30px;border-radius:16px;box-shadow:0 16px 30px -14px rgba(46,107,230,.8);">Browse the apps</a>
<a href="about.html" style="border:1px solid {LINE};background:#fff;color:{INK};font-family:Fredoka,sans-serif;font-weight:600;font-size:17px;padding:15px 30px;border-radius:16px;">Why we build this way</a>
</div></div>
<div class="reveal" style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin-top:52px;">{tiles}</div>
</div></section>
{section("The games", "Six puzzles", f'<div class="grid">{games}</div>', f"background:#fff;")}
{section("Family and safety", "Three more", f'<div class="grid">{family}</div>')}
{section("What we promise", "The standard", f'<div class="grid">{promise}</div>', "background:#fff;")}
""" + footer()


def page_apps():
    rows = []
    for i, a in enumerate(ALL):
        cta = (f'<a href="{a["appstore"]}" target="_blank" rel="noopener noreferrer" '
               f'style="display:inline-block;background:{a["color"]};color:#fff;font-family:Fredoka,sans-serif;'
               f'font-weight:600;font-size:16px;padding:14px 26px;border-radius:15px;">Download on the App Store &rarr;</a>'
               if a["appstore"] else
               f'<span style="display:inline-block;border:1px dashed {LINE};color:#8A93A6;font-family:Fredoka,sans-serif;'
               f'font-weight:600;font-size:16px;padding:14px 26px;border-radius:15px;">Coming soon</span>')
        text = f"""<div style="flex:1.2;min-width:16rem;">
<h2 style="font-size:30px;margin-bottom:10px;">{a['full']}</h2>
<p style="font-size:17px;">{a['tagline']}</p>
<div style="margin-top:20px;display:flex;gap:14px;align-items:center;flex-wrap:wrap;">{cta}
<a href="https://{a['sub']}.smart-daddy.com" style="color:{a['color']};font-weight:700;">Visit the site &rarr;</a></div></div>"""
        art = f'<div style="flex:1;display:flex;justify-content:center;min-width:12rem;">{mark(a, 168, 38)}</div>'
        order = [art, text] if i % 2 else [text, art]
        rows.append('<div class="reveal" style="display:flex;gap:44px;align-items:center;'
                    'flex-wrap:wrap;padding:38px 0;">' + "".join(order) + '</div>')
    return head("Apps — SMART DADDY", "Every SMART DADDY app: six puzzle games, a children's "
                "learning app, and two tools that keep the web clean.") + header("apps.html") + f"""
<section><div style="max-width:1180px;margin:0 auto;padding:72px 24px 24px;text-align:center;">
<div class="reveal"><h1 style="font-size:40px;margin-bottom:14px;">Nine apps, one standard</h1>
<p style="font-size:18px;max-width:56ch;margin:0 auto;">No advertising, no tracking and no accounts, in every one of them.</p></div>
</div></section>
<section style="background:#fff;"><div style="max-width:1180px;margin:0 auto;padding:20px 24px 72px;">
{''.join(rows)}
</div></section>
""" + footer()


def page_about():
    return head("About — SMART DADDY", "Why SMART DADDY builds apps without advertising, "
                "tracking or accounts.") + header("about.html") + f"""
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
<p>None of our apps contain analytics, advertising identifiers or third-party tracking code.
This is not a setting you have to find. There is nothing to switch off, because there is
nothing there. Your progress is on your device, and syncs through your own iCloud account
if you turn that on — an account we cannot read.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">One standard, nine apps</h2>
<p>The six puzzle games share the same shape: a free part that stays free, one membership
offered three ways, and no timers pushing you anywhere. Kindergarten teaches letters and
numbers without a single advert. SafeNet and Ad Blocker do the unglamorous work of keeping
the rest of the web out of the way.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Talk to us</h2>
<p>A person reads every message sent to
<a href="mailto:support@smart-daddy.com" style="color:{BLUE};font-weight:700;">support@smart-daddy.com</a>,
usually within two working days.</p>
</div></div></section>
""" + footer()


def page_contact():
    return head("Contact — SMART DADDY", "Get in touch with SMART DADDY.") + header("contact.html") + f"""
<section><div style="max-width:760px;margin:0 auto;padding:72px 24px;">
<div class="reveal" style="text-align:center;">
<h1 style="font-size:40px;margin-bottom:14px;">Get in touch</h1>
<p style="font-size:18px;">A person reads every message, usually within two working days.</p>
<div class="card" style="margin-top:28px;text-align:left;">
<h3 style="font-size:19px;margin-bottom:8px;">Support</h3>
<p>Trouble with an app, a purchase that did not unlock, or a bug to report:
<a href="mailto:support@smart-daddy.com" style="color:{BLUE};font-weight:700;">support@smart-daddy.com</a>.
Telling us your device and iOS version makes it much quicker to help.</p>
<h3 style="font-size:19px;margin:24px 0 8px;">Purchases and refunds</h3>
<p>Apple handles all billing. Cancel a subscription in <strong>Settings &rarr; your name &rarr;
Subscriptions</strong>, and request refunds at
<a href="https://reportaproblem.apple.com" style="color:{BLUE};font-weight:700;">reportaproblem.apple.com</a>.</p>
<h3 style="font-size:19px;margin:24px 0 8px;">Company</h3>
<p>SMART DADDY (SMC-PRIVATE) LIMITED</p>
</div></div></div></section>
""" + footer()


def page_legal(kind):
    if kind == "privacy":
        title, h1 = "Privacy — SMART DADDY", "Privacy Policy"
        body = f"""
<div class="card"><p style="margin:0;"><strong>The short version.</strong> This website sets no
cookies and contains no analytics. Our apps collect no personal information, show no advertising,
and contain no third-party tracking.</p></div>
<h2 style="font-size:24px;margin:34px 0 10px;">This website</h2>
<p>smart-daddy.com is a set of static pages hosted on GitHub Pages. We set no cookies and run no
analytics. GitHub records standard server logs, including IP addresses, as described in their own
privacy statement. Web fonts are served by Google Fonts.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Our apps</h2>
<p>Each app has its own privacy policy, all saying the same thing: no accounts, no personal data,
no advertising, no third-party tracking. Progress stays on your device, or in your own iCloud
account if you turn sync on.</p>
<p>Read them at each app's own site, linked in the footer below.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Purchases</h2>
<p>Purchases are handled entirely by Apple. We never see your payment details, and we hold no
purchase records of our own.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Children</h2>
<p>Our apps are safe for children: nothing to sign up for, no chat, no user-generated content, no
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
<p>Each app has its own terms of use, which govern that app, alongside Apple's
<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" style="color:{BLUE};font-weight:700;">Licensed
Application End User License Agreement</a>. Each app's terms are linked from its own site.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Subscriptions</h2>
<p>Every paid app offers a monthly plan, a yearly plan and a one-off lifetime purchase.
Subscriptions renew automatically unless cancelled at least 24 hours before the period ends, and
are managed in <strong>Settings &rarr; your name &rarr; Subscriptions</strong>. Refunds are handled
by Apple at <a href="https://reportaproblem.apple.com" style="color:{BLUE};font-weight:700;">reportaproblem.apple.com</a>.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Trade marks</h2>
<p>SMART DADDY and the app names on this site are trade marks of SMART DADDY (SMC-PRIVATE) LIMITED.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Contact</h2>
<p><a href="mailto:support@smart-daddy.com" style="color:{BLUE};font-weight:700;">support@smart-daddy.com</a></p>"""
    return head(title, f"{h1} for SMART DADDY.") + header(f"{kind}.html") + f"""
<section><div style="max-width:760px;margin:0 auto;padding:72px 24px;"><div class="reveal">
<h1 style="font-size:40px;margin-bottom:6px;">{h1}</h1>
<p style="font-size:14px;color:#8A93A6;">Last updated 29 August 2026</p>
{body}
</div></div></section>
""" + footer()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    pages = {"index.html": page_index(), "apps.html": page_apps(),
             "about.html": page_about(), "contact.html": page_contact(),
             "privacy.html": page_legal("privacy"), "terms.html": page_legal("terms")}
    for name, html in pages.items():
        with open(os.path.join(here, name), "w", encoding="utf-8") as f:
            f.write(html)
        print(f"wrote {name} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
