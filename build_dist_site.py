#!/usr/bin/env python3
"""
Build smart-daddy.com from apps.json.

    python3 build_dist_site.py

Every page shares one header, one footer and one list of apps: add an app to
apps.json and it is on the apps page and in the footer. The home page is written
by hand, because each kind of app is shown in its own way.

Plain HTML with inline styles and Google Fonts. The only JavaScript opens the menu.
The pictures in img/ come from the company's letterhead and its App Store pages.
"""
import json, os

INK, INK_SOFT, CREAM, LINE = "#002B72", "#41557F", "#F7FDFF", "#D3E3F0"
BLUE, SKY = "#0A4FC0", "#00B5F8"
HERE = os.path.dirname(os.path.abspath(__file__))
GROUPS = json.load(open(os.path.join(HERE, "apps.json"), encoding="utf-8"))["groups"]
FACE = "Red Hat Display,sans-serif"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@500;700;800'
         '&family=Red+Hat+Text:wght@400;500;700&display=swap" rel="stylesheet">')

# The colours, the hat and the slanted corners come from the company's letterhead.
HAT = ("m24,1c0-.552-.448-1-1-1s-.997.445-.999.996h0s-.009,2.069-.009,3.604c0,1.473-.145,2.85-.407,4.155C17.034,5.162,10.153.413,7.966,2.601"
       "c-.979.979-.979,2.305-.978,3.274,0,.346,0,.925-.069,1.044-.136.086-.702.082-1.041.081-.96-.004-2.276-.015-3.258.967-1.649,1.649.639,"
       "5.965,3.401,9.939,3.306-.264,6.002-1.473,8.206-3.677.966-.966,1.754-2.051,2.344-3.227.247-.493.849-.693,1.342-.446.494.248.693.849"
       ".445,1.342-.686,1.367-1.6,2.627-2.717,3.744-2.254,2.254-5.039,3.62-8.292,4.107.477.64.951,1.257,1.407,1.835-1.306.262-2.684.407-4.157"
       ".407-1.535,0-3.604.009-3.604.009h0c-.55.003-.996.449-.996,1s.448,1,1,1c.002,0,.003,0,.004,0h0s2.064-.008,3.596-.008c5.635,0,10.326"
       "-1.833,13.942-5.449s5.449-8.307,5.449-13.942c0-1.531.009-3.595.009-3.596h0s0-.003,0-.004Z")

STYLE = f"""
  * {{ box-sizing: border-box; }}
  html {{ -webkit-text-size-adjust: 100%; }}
  @media (prefers-reduced-motion: no-preference) {{ html {{ scroll-behavior: smooth; }} }}
  body {{ margin: 0; font-family: Red Hat Text,sans-serif; color: {INK}; background: {CREAM}; line-height: 1.6; overflow-x: hidden; overflow-wrap: break-word; }}
  a {{ text-decoration: none; }}
  p a, li a {{ text-decoration: underline; text-underline-offset: .18em; }}
  :focus-visible {{ outline: 3px solid {INK}; outline-offset: 3px; border-radius: 4px; }}
  .foot :focus-visible {{ outline-color: {SKY}; }}
  h1,h2,h3 {{ font-family: {FACE}; font-weight: 800; color: {INK}; margin: 0; letter-spacing: -.015em; line-height: 1.200; text-wrap: balance; }}
  p {{ color: {INK_SOFT}; }}
  img {{ max-width: 100%; }}
  .wrap {{ max-width: 1160px; margin: 0 auto; padding-left: 24px; padding-right: 24px; }}
  .skip {{ position: absolute; left: -9999px; }}
  .skip:focus {{ left: 16px; top: 12px; z-index: 60; background: #fff; padding: 10px 16px; }}

  .top {{ position: sticky; top: 0; z-index: 50; background: {CREAM}; border-bottom: 1px solid {LINE}; }}
  .top nav {{ display: flex; align-items: center; justify-content: space-between; gap: 16px 32px; padding-top: 14px; padding-bottom: 14px; }}
  .top .logo img {{ display: block; height: 42px; width: 232px; }}
  .links {{ display: flex; gap: 30px; }}
  .links a {{ color: {INK}; font-weight: 500; padding: 8px 0; border-bottom: 3px solid transparent; }}
  .links a:hover, .links a[aria-current] {{ border-color: {SKY}; }}
  .menu {{ display: none; font: 700 1rem {FACE}; color: {INK}; background: none; border: 2px solid {INK}; border-radius: 8px; padding: 8px 14px; cursor: pointer; }}
  @media (max-width: 760px) {{
    .top nav {{ flex-wrap: wrap; }}
    .top .logo img {{ height: auto; width: min(199px,50vw); }}
    .js .menu {{ display: block; }}
    .links {{ flex-basis: 100%; flex-wrap: wrap; gap: 4px 24px; }}
    .js .links {{ display: none; flex-direction: column; gap: 0; }}
    .js .links.open {{ display: flex; }}
    .js .links a {{ padding: 12px 0; border-bottom: 1px solid {LINE}; }}
  }}

  .btn {{ display: inline-block; font-family: {FACE}; font-weight: 700; font-size: 17px; line-height: 1.3; padding: 14px 24px; border-radius: 10px;
    background: {INK}; color: #fff; border: 2px solid {INK}; }}
  .btn:hover {{ background: {BLUE}; border-color: {BLUE}; }}
  .btn.plain {{ background: transparent; color: {INK}; }}
  .btn.plain:hover {{ background: #fff; border-color: {BLUE}; color: {BLUE}; }}
  .btns {{ display: flex; flex-wrap: wrap; gap: 12px; margin-top: 28px; }}

  .card {{ background: #fff; border: 1px solid {LINE}; border-radius: 14px; padding: 26px; }}
  .grid {{ display: grid; gap: 20px; grid-template-columns: repeat(auto-fit,minmax(min(17rem,100%),1fr)); }}
  .icon {{ display: block; flex: none; border-radius: 23%; }}

  .foot {{ position: relative; background: {INK}; color: #fff; margin-top: 150px; padding: 56px 0 34px; }}
  .foot::before, .foot::after {{ content: ""; position: absolute; right: 0; bottom: calc(100% - 1px); width: min(420px,64vw); height: 130px; }}
  .foot::before {{ background: {SKY}; clip-path: polygon(0 100%,74% 26%,55% 100%); }}
  .foot::after {{ background: {INK}; clip-path: polygon(100% 0,100% 100%,60% 100%); }}
  .foot .cols {{ display: grid; gap: 34px; grid-template-columns: 1.6fr repeat(3,1fr); }}
  .foot .cols > *, .two > *, .count > *, .boards > *, .group > *, .hero .wrap > *, .app > div {{ min-width: 0; }}
  .foot h2 {{ color: #fff; font-size: 17px; font-weight: 700; margin-bottom: 8px; letter-spacing: 0; }}
  .foot a {{ display: block; color: #D8E8FA; padding: 5px 0; }}
  .foot a:hover {{ color: #fff; text-decoration: underline; }}
  .foot p {{ color: #D8E8FA; margin: 16px 0 0; }}
  .foot p a {{ display: inline; }}
  @media (max-width: 860px) {{ .foot .cols {{ grid-template-columns: repeat(auto-fit,minmax(min(9rem,100%),1fr)); }} .foot .who {{ grid-column: 1/-1; }} }}
"""

# Only for the apps that have no icon in the App Store yet.
GLYPHS = {
 "crossword": '<rect x="24" y="24" width="52" height="52" rx="6" fill="none" stroke="#fff" stroke-width="6"/>'
              '<path d="M37 24v52M50 24v52M63 24v52M24 37h52M24 50h52M24 63h52" stroke="#fff" stroke-width="3"/>'
              '<rect x="38" y="25" width="11" height="11" fill="#fff"/><rect x="38" y="38" width="11" height="11" fill="#fff"/>'
              '<rect x="51" y="38" width="11" height="11" fill="#fff"/>',
 "word": '<path d="M32 68 L50 50 L68 32" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
         '<rect x="21" y="57" width="22" height="22" rx="6" fill="none" stroke="#fff" stroke-width="5.5"/>'
         '<rect x="39" y="39" width="22" height="22" rx="6" fill="none" stroke="#fff" stroke-width="5.5"/>'
         '<rect x="57" y="21" width="22" height="22" rx="6" fill="#fff"/>',
 "trivia": '<path d="M37 38a13.5 13.5 0 1 1 19 12.500c-4 2-6 4.500-6 9.500" fill="none" stroke="#fff" stroke-width="8.500" stroke-linecap="round"/>'
           '<circle cx="50" cy="74" r="5.500" fill="#fff"/>',
}


def icon(app, size):
    if "icon" in app:
        return f'<img class="icon" src="{app["icon"]}" width="{size}" height="{size}" alt="">'
    return (f'<svg class="icon" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true">'
            f'<rect width="100" height="100" fill="{app["color"]}"/>{GLYPHS[app["glyph"]]}</svg>')


def app_named(name):
    return next(a for g in GROUPS for a in g["apps"] if a["name"] == name)


def head(title, desc, extra=""):
    """`extra` goes into <head>: pages below the root set <base href="/"> so the shared links work."""
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1.0">\n{extra}'
            f'<title>{title}</title>\n<meta name="description" content="{desc}">\n'
            f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n'
            f'<meta property="og:image" content="https://smart-daddy.com/img/share.png">\n<meta name="theme-color" content="{INK}">\n'
            f'<link rel="icon" href="/img/icon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">\n'
            f'{FONTS}\n<style>{STYLE}</style>\n'
            f'<script>document.documentElement.classList.add("js")</script>\n</head>\n')


def header(current):
    links = [("apps.html", "Apps"), ("pricing.html", "Prices"), ("about.html", "About"), ("contact.html", "Contact")]
    items = "".join(f'<a href="{h}"{" aria-current=page" if h == current else ""}>{t}</a>' for h, t in links)
    return f"""<body>
<header class="top"><nav class="wrap" aria-label="Main">
<a class="logo" href="index.html"><img src="img/logo.svg" width="232" height="42" alt="Smart Daddy, home"></a>
<button class="menu" type="button" aria-expanded="false" aria-controls="links">Menu</button>
<div class="links" id="links">{items}</div>
</nav></header>
<script>
document.querySelector('.menu').onclick = function () {{
  this.setAttribute('aria-expanded', document.getElementById('links').classList.toggle('open'));
}};
</script>
"""


def footer():
    link = lambda a: f'<a href="{a.get("site") or a["appstore"]}">{a["name"]}</a>'
    col = lambda title, links: f'<div><h2>{title}</h2>{links}</div>'
    of = lambda *ids: "".join(link(a) for g in GROUPS if g["id"] in ids for a in g["apps"])
    return f"""<footer class="foot"><div class="wrap"><div class="cols">
<div class="who"><img src="img/logo-white.svg" width="232" height="42" alt="Smart Daddy">
<p>Apps for parents, children and the whole family.<br><a href="mailto:support@smart-daddy.com">support@smart-daddy.com</a></p></div>
{col("Family and learning", of("family-safety", "learning", "safer-web"))}
{col("Puzzle games", of("puzzles"))}
{col("Company", '<a href="about.html">About</a><a href="contact.html">Contact</a><a href="pricing.html">Prices and refunds</a>'
     '<a href="privacy.html">Privacy</a><a href="terms.html">Terms</a>')}
</div><p style="margin-top:40px;font-size:15px;">&copy; 2026 SMART DADDY (SMC-PRIVATE) LIMITED</p></div></footer>
</body>
</html>"""


def section(title, kicker, body, bg=""):
    """A titled part of the FamilyGuard page. The kicker only says in the code what the part is about."""
    return f"""<section style="{bg}"><div class="wrap" style="padding-top:72px;padding-bottom:72px;">
<h2 style="font-size:34px;margin-bottom:32px;">{title}</h2>
{body}</div></section>"""


# ---------------------------------------------------------------- the home page: a house that wears the hat
HOME_CSS = f"""<style>
  .hero {{ position: relative; overflow: hidden; }}
  .hero::before, .hero::after {{ content: ""; position: absolute; inset: 0; }}
  .hero::before {{ background: {SKY}; clip-path: polygon(50% 0,100% 0,100% 100%,40% 100%); }}
  .hero::after {{ background: {INK}; clip-path: polygon(55% 0,100% 0,100% 100%,41.500% 100%); }}
  .hero .wrap {{ position: relative; z-index: 1; display: grid; grid-template-columns: 5fr 7fr; gap: 28px; align-items: end; }}
  .hero .say {{ align-self: center; padding: 56px 0; }}
  .hero h1 {{ font-size: clamp(2.5rem,4.700vw,3.700rem); line-height: 1.040; letter-spacing: -.030em; }}
  .hero .say p {{ font-size: 1.200rem; margin: 22px 0 0; max-width: 23em; }}

  .house {{ width: min(100%,530px,42vw); margin: 0 0 0 auto; padding-top: 34px; }}
  .hat {{ display: block; width: 100%; height: auto; position: relative; z-index: 2; margin-bottom: -14.500%; pointer-events: none; }}
  .walls {{ width: 82%; margin: 0 auto; background: #fff; padding: 14% 12px 0; border-radius: 6px 6px 0 0; display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
  .room {{ display: block; min-width: 0; color: {INK}; font: 700 clamp(.950rem,1.500vw,1.150rem)/1.250 {FACE}; }}
  .room svg {{ display: block; width: 100%; height: auto; border-radius: 4px; }}
  .room span {{ display: block; padding: 8px 2px 14px; }}
  .room:hover span {{ text-decoration: underline; text-decoration-thickness: 3px; text-decoration-color: {SKY}; text-underline-offset: 5px; }}
  .ground {{ height: 14px; background: {SKY}; border-radius: 7px 7px 0 0; }}
  @media (prefers-reduced-motion: no-preference) {{
    .hat {{ animation: puton .700s cubic-bezier(.300,1.300,.500,1) both; }}
    .room svg {{ animation: light .500s ease-out both; }}
    .room:nth-child(1) svg {{ animation-delay: .650s; }} .room:nth-child(2) svg {{ animation-delay: .800s; }}
    .room:nth-child(3) svg {{ animation-delay: .950s; }} .room:nth-child(4) svg {{ animation-delay: 1.100s; }}
    @keyframes puton {{ from {{ transform: translateY(-46%) rotate(-9deg); }} }}
    @keyframes light {{ from {{ filter: brightness(.350) saturate(.600); }} }}
  }}
  @media (max-width: 860px) {{
    .hero .wrap {{ grid-template-columns: 1fr; gap: 0; }}
    .hero .say {{ padding: 40px 0 20px; }}
    .hero::before, .hero::after {{ content: none; }}
    .house {{ position: relative; }}
    .house::before, .house::after {{ content: ""; position: absolute; z-index: -1; left: calc(50% - 50vw); width: 100vw; bottom: 0; }}
    .house::before {{ top: 0; background: {SKY}; clip-path: polygon(0 70px,100% 0,100% 100%,0 100%); }}
    .house::after {{ top: 22px; background: {INK}; clip-path: polygon(0 74px,100% 0,100% 100%,0 100%); }}
    .house {{ width: min(100%,530px); margin: 0 auto; padding-top: 104px; }}
    .walls {{ width: 88%; padding-left: 9px; padding-right: 9px; gap: 9px; }}
  }}

  .part {{ scroll-margin-top: 84px; padding: 88px 0; }}
  .part h2 {{ font-size: clamp(2rem,3.400vw,2.750rem); line-height: 1.100; letter-spacing: -.025em; }}
  .part .lead {{ font-size: 1.180rem; max-width: 34em; margin: 14px 0 0; }}
  .two {{ display: grid; grid-template-columns: 1fr 1fr; gap: 48px 72px; align-items: center; }}
  .name {{ display: flex; flex-wrap: wrap; align-items: center; gap: 14px; font: 700 1.300rem/1.300 {FACE}; color: {INK}; margin: 0 0 22px; }}
  .facts {{ margin: 26px 0 0; padding: 0; list-style: none; }}
  .facts li {{ padding: 13px 0; border-top: 1px solid {LINE}; color: {INK_SOFT}; }}
  .facts strong {{ color: {INK}; }}
  .phone {{ display: block; width: 100%; height: auto; border-radius: 13%/6%; border: 7px solid {INK}; background: {INK}; }}
  .stage {{ display: flex; justify-content: center; align-items: flex-start; gap: 5%; border-radius: 14px; overflow: hidden; }}
  .safety {{ background: #BFE9FD; height: 560px; padding: 48px 24px 0; }}
  .safety .phone {{ width: 290px; }}
  .learn {{ background: #FFD257; }}
  .learn .stage {{ padding-top: 50px; height: 500px; border-radius: 0; }}
  .learn .phone {{ width: 46%; max-width: 250px; }}
  .learn .phone + .phone {{ margin-top: -44px; }}
  .learn .cut {{ align-self: end; margin-bottom: -88px; }}
  .learn p, .learn .facts li {{ color: {INK}; }}
  .learn .facts li {{ border-color: rgba(0,43,114,.250); }}
  .boards {{ display: grid; grid-template-columns: repeat(4,1fr); gap: 26px; margin-top: 44px; }}
  .board {{ color: {INK_SOFT}; }}
  .board img {{ display: block; width: 100%; height: auto; aspect-ratio: 1; border-radius: 8px; border: 1px solid {LINE}; }}
  .board h3 {{ font-size: 1.250rem; margin: 18px 0 4px; }}
  .board p {{ margin: 0; }}
  .soon {{ margin: 40px 0 0; }}
  .web {{ background: #DDF5EA; }}
  .web .two {{ align-items: start; margin-top: 44px; }}
  .web .two h3 {{ font-size: 1.500rem; margin-top: 18px; }}
  .web .two p {{ margin: 8px 0 14px; max-width: 30em; }}
  .go {{ display: inline-block; color: {BLUE}; font-weight: 700; text-decoration: underline; text-underline-offset: .180em; }}
  .go + .go {{ margin-left: 22px; }}
  .count {{ display: grid; grid-template-columns: 5fr 7fr; gap: 32px 72px; }}
  .count dl {{ margin: 0; }}
  .count dt {{ font: 700 1.200rem/1.300 {FACE}; }}
  .count dd {{ margin: 6px 0 26px; color: {INK_SOFT}; }}
  @media (max-width: 860px) {{
    .part {{ padding: 60px 0; }}
    .two, .count {{ grid-template-columns: 1fr; }}
    .boards {{ grid-template-columns: 1fr 1fr; gap: 28px 18px; }}
    .safety {{ height: 430px; }} .safety .phone {{ width: 230px; }}
    .learn .cut {{ order: 2; margin-bottom: -60px; }} .learn .stage {{ height: 420px; }}
  }}
  @media (max-width: 340px) {{ .boards {{ grid-template-columns: 1fr; }} .board img {{ max-width: 280px; }} }}
</style>
"""

ROOMS = {
 # a map on the wall, with the way out next to it
 "family-safety": '<rect width="240" height="160" fill="#BFE9FD"/><rect y="134" width="240" height="26" fill="#7CCBF0"/>'
  '<rect x="18" y="20" width="138" height="92" rx="4" fill="#fff"/><rect x="25" y="27" width="124" height="78" fill="#E3F3DC"/>'
  '<path d="M25 82c30-4 34-30 62-28s30-18 62-20" fill="none" stroke="#fff" stroke-width="10"/><path d="M70 27c2 30 26 40 24 78" fill="none" stroke="#fff" stroke-width="7"/>'
  '<path d="M112 105c4-20 16-30 37-32v32z" fill="#9BDAF7"/>'
  '<g stroke="#fff" stroke-width="3"><circle cx="50" cy="64" r="11" fill="#002B72"/><circle cx="96" cy="50" r="11" fill="#E8553A"/><circle cx="122" cy="80" r="11" fill="#0A4FC0"/></g>'
  '<g fill="#fff"><circle cx="50" cy="61.500" r="3.400"/><path d="M43.500 70.500a6.500 5.500 0 0 1 13 0z"/><circle cx="96" cy="47.500" r="3.400"/><path d="M89.500 56.500a6.500 5.500 0 0 1 13 0z"/><circle cx="122" cy="77.500" r="3.400"/><path d="M115.500 86.500a6.500 5.500 0 0 1 13 0z"/></g>'
  '<path d="M176 134V38a4 4 0 0 1 4-4h40a4 4 0 0 1 4 4v96z" fill="#002B72"/><rect x="184" y="43" width="32" height="34" rx="2" fill="#FFD257"/><circle cx="215" cy="92" r="3.500" fill="#fff"/>',
 # letter blocks on the rug
 "learning": '<rect width="240" height="160" fill="#FFD257"/><rect y="134" width="240" height="26" fill="#EDB42E"/><ellipse cx="92" cy="146" rx="78" ry="9" fill="#fff" opacity=".700"/>'
  '<g font-family="Red Hat Display,sans-serif" font-weight="800" font-size="34" text-anchor="middle" fill="#fff"><rect x="34" y="92" width="50" height="50" rx="6" fill="#E8553A"/><text x="59" y="129">A</text>'
  '<rect x="90" y="92" width="50" height="50" rx="6" fill="#0A4FC0"/><text x="115" y="129">B</text><g transform="rotate(-7 87 66)"><rect x="62" y="41" width="50" height="50" rx="6" fill="#1D8A5F"/><text x="87" y="78">1</text></g></g>'
  '<path d="m172 142 12-92m36 92-12-92" stroke="#002B72" stroke-width="6" stroke-linecap="round"/><rect x="160" y="28" width="70" height="72" rx="4" fill="#fff" stroke="#002B72" stroke-width="5"/>'
  '<path d="M208 57a14 13 0 1 0 0 15m0-22v29" fill="none" stroke="#E8553A" stroke-width="6.500" stroke-linecap="round" stroke-linejoin="round"/>',
 # a jigsaw on the table under the lamp
 "puzzles": '<rect width="240" height="160" fill="#FFB5A3"/><rect y="134" width="240" height="26" fill="#F08D76"/><path d="M120 0v22" stroke="#002B72" stroke-width="4"/>'
  '<path d="M92 44a28 24 0 0 1 56 0z" fill="#002B72"/><path d="m94 44-40 56h132l-40-56z" fill="#fff" opacity=".350"/>'
  '<path d="M48 104h144v8H48zM60 112h8v34h-8zM172 112h8v34h-8z" fill="#002B72"/>'
  '<path d="M80 60h22a6 6 0 1 1 11 0h20v13a6 6 0 1 1 0 11v20H80z" fill="#0A4FC0"/><path d="M136 60h21v44h-24V87a7 7 0 0 0 3-13z" fill="#1D8A5F" transform="rotate(12 146 82) translate(12 0)"/>'
  '<rect x="16" y="30" width="46" height="46" rx="4" fill="#fff"/><path d="M31.300 30v46M46.700 30v46M16 45.300h46M16 60.700h46" stroke="#002B72" stroke-width="2.500"/><rect x="32.500" y="46.500" width="13" height="13" fill="#FFD257"/><rect x="48" y="31" width="13" height="13" fill="#FFD257"/>',
 # a screen with a lock on it
 "safer-web": '<rect width="240" height="160" fill="#A9E3CB"/><rect y="134" width="240" height="26" fill="#6FC7A4"/>'
  '<path d="M24 108h192v8H24zM38 116h8v30h-8zM194 116h8v30h-8z" fill="#002B72"/><rect x="58" y="30" width="104" height="68" rx="6" fill="#002B72"/><rect x="65" y="37" width="90" height="54" rx="2" fill="#fff"/>'
  '<path d="M104 98h12v10h-12z" fill="#002B72"/><path d="M110 41c7 5 13 6 20 6 0 20-6 32-20 40-14-8-20-20-20-40 7 0 13-1 20-6z" fill="#1D8A5F"/><path d="m101 64 7 7 12-14" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
  '<path d="M178 108v-9h28v9z" fill="#fff"/><path d="M192 99V82m-10-2a14 14 0 0 1 20 0m-27-8a24 24 0 0 1 34 0" fill="none" stroke="#002B72" stroke-width="4" stroke-linecap="round"/><path d="M26 108V90h20v18zM30 90c-6-16 2-24 6-30 5 8 12 16 6 30z" fill="#1D8A5F"/>',
}


def page_index():
    rooms = "".join(f'<a class="room" href="#{g["id"]}"><svg viewBox="0 0 240 160" aria-hidden="true">{ROOMS[g["id"]]}</svg><span>{g["name"]}</span></a>'
                    for g in GROUPS if g["id"] in ROOMS)
    phone = lambda src, w, h, alt: f'<img class="phone" src="{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy">'
    title = lambda a: f'<p class="name">{icon(a, 56)}{a["name"]}</p>'
    board = lambda name, img, alt: (
        f'<div class="board"><img src="img/{img}.webp" width="560" height="560" alt="{alt}" loading="lazy"><h3>{name}</h3>'
        f'<p>{app_named(name)["tagline"]}</p><p style="margin-top:10px;">{app_links(app_named(name), short=True)}</p></div>')
    soon = [a for g in GROUPS if g["id"] == "puzzles" for a in g["apps"] if not a.get("appstore")]
    web = "".join(f'<div>{icon(a, 88)}<h3>{a["name"]}</h3><p>{a["tagline"]}</p>{app_links(a)}</div>'
                  for g in GROUPS if g["id"] == "safer-web" for a in g["apps"])
    guard, school = app_named("FamilyGuard"), app_named("Kindergarten")
    return head("Smart Daddy | Apps for parents and children",
                "Smart Daddy makes apps for families: location sharing that everyone agrees to, early learning, puzzle games and a safer web.",
                HOME_CSS) + header("index.html") + f"""
<main>
<section class="hero"><div class="wrap">
<div class="say"><h1>Apps for parents, and for their children</h1>
<p>Smart Daddy makes the apps a family uses every day: to see that everyone is safe, to learn the first letters, to play a good
puzzle, and to keep the web clean.</p>
<div class="btns"><a class="btn" href="apps.html">See all apps</a><a class="btn plain" href="about.html">About Smart Daddy</a></div></div>
<div class="house">
<svg class="hat" viewBox="-18 -11.500 36 22" aria-hidden="true"><path fill="{INK}" d="M-9-1.500C-6 2 4 2.500 8.500-1.500L8 6-8 6z"/><path fill="{SKY}" transform="rotate(43) translate(-12 -12)" d="{HAT}"/></svg>
<nav class="walls" aria-label="Kinds of apps">{rooms}</nav><div class="ground"></div></div>
</div></section>

<section class="part" id="family-safety"><div class="wrap two">
<div>{title(guard)}<h2>See that your family is safe</h2>
<p class="lead">Parents, children, grandparents: everyone shares their location with each other, on one map. You see who has arrived, and who is still on the way.</p>
<ul class="facts">
<li><strong>Everyone agrees first.</strong> Nobody appears on the map until they join themselves.</li>
<li><strong>Ask where someone is.</strong> Their phone answers with its place, and a notification says who asked.</li>
<li><strong>Follow someone on the way home.</strong> They see it in the app, and can stop it at any time.</li>
</ul>
<div class="btns"><a class="btn" href="familyguard/">See FamilyGuard</a><a class="btn plain" href="familyguard/plus">Plans and prices</a></div></div>
<div class="stage safety">{phone("familyguard/img/map.webp", 600, 1304, "The FamilyGuard map with six people on it, and a list of where each one is")}</div>
</div></section>

<section class="part learn" id="learning"><div class="wrap two">
<div class="cut"><div class="stage">{phone("img/kindergarten-balloons.webp", 540, 1178, "A Kindergarten game: pop the balloons with the number 18")}{phone("img/kindergarten-trail.webp", 540, 1178, "A trail of lessons with a bear in a top hat")}</div></div>
<div>{title(school)}<h2>Their first letters, numbers and words</h2>
<p class="lead">For children from 2 to 6. Every card is read aloud, so a child can start long before they can read.</p>
<ul class="facts">
<li><strong>Trace to write.</strong> An arrow leads the finger through A to Z and 0 to 9, in the right order.</li>
<li><strong>Learn by playing.</strong> Pop the right balloon, feed the bear, build a word.</li>
<li><strong>Nothing else on the screen.</strong> No ads, and no links that lead out of the app.</li>
</ul>
<div class="btns"><a class="btn" href="{school["appstore"]}">Get it on the App Store</a><a class="btn plain" href="{school["site"]}">See Kindergarten</a></div></div>
</div></section>

<section class="part" id="puzzles"><div class="wrap">
<h2>Puzzle games for a quiet mind</h2>
<p class="lead">For older children and grown-ups. Logic, numbers and pictures, with no ads between the levels and nothing that hurries you.</p>
<div class="boards">
{board("Sudoku Zen", "board-sudoku", "A sudoku that has just been started")}
{board("Tile Match", "board-tile", "Tiles with waves, snow and leaves on them, laid out in a diamond")}
{board("Orchard", "board-orchard", "A grid of coloured plots with two trees planted")}
{board("Jigsaw Grove", "board-jigsaw", "Loose jigsaw pieces of a night sky")}
</div>
<p class="soon">Coming next: {", ".join(f'<a style="color:{BLUE};" href="{a["site"]}">{a["name"]}</a>' for a in soon[:-1])} and <a style="color:{BLUE};" href="{soon[-1]["site"]}">{soon[-1]["name"]}</a>.</p>
</div></section>

<section class="part web" id="safer-web"><div class="wrap">
<h2>A safer web for the whole house</h2>
<p class="lead">Two apps for iPhone and iPad: one keeps adult sites away from children, the other takes out ads and trackers.</p>
<div class="two">{web}</div>
</div></section>

<section class="part" style="padding-bottom:20px;"><div class="wrap count">
<h2>What you can count on from us</h2>
<dl>
<dt>No ads in our apps</dt><dd>Our apps are paid for by the people who choose to subscribe, not by advertisers.</dd>
<dt>We say what an app needs to know</dt><dd>FamilyGuard needs a location to put you on the map, and only your groups see it. Every other app on this page
that is out now collects no data at all, as its App Store page shows.</dd>
<dt>Money back within 14 days</dt><dd>That holds for everything you will buy from us for Android. On iPhone and iPad, Apple handles purchases and refunds.
<a class="go" href="pricing.html">Prices and refunds</a></dd>
</dl></div></section>
</main>
""" + footer()


def app_links(a, short=False):
    links = []
    if a.get("appstore"):
        links.append(f'<a class="go" href="{a["appstore"]}" aria-label="{a["name"]} on the App Store">App Store</a>')
    if a.get("android"):
        links.append(f'<a class="go" href="{a["android"]}" aria-label="{a["name"]} for Android">Android</a>')
    if a.get("site") and not short:
        links.append(f'<a class="go" href="{a["site"]}" aria-label="More about {a["name"]}">Learn more</a>')
    return "".join(links)


def page_apps():
    css = f"""<style>
  .group {{ display: grid; grid-template-columns: 1fr 2fr; gap: 20px 60px; padding: 46px 0; border-top: 1px solid {LINE}; scroll-margin-top: 84px; }}
  .group h2 {{ font-size: 1.800rem; line-height: 1.150; }}
  .group > div > p {{ margin: 8px 0 0; }}
  .app {{ display: flex; gap: 20px; margin-bottom: 30px; }}
  .app:last-child {{ margin-bottom: 0; }}
  .app h3 {{ font-size: 1.250rem; font-weight: 700; }}
  .app p {{ margin: 2px 0 8px; }}
  .go {{ display: inline-block; color: {BLUE}; font-weight: 700; text-decoration: underline; text-underline-offset: .180em; margin-right: 22px; }}
  @media (max-width: 760px) {{ .group {{ grid-template-columns: 1fr; }} }}
</style>
"""
    row = lambda a: (f'<div class="app">{icon(a, 72)}<div><h3>{a["name"]}</h3><p>{a["tagline"]}'
                     f'{"" if a.get("appstore") or a.get("android") else " Coming soon."}</p>{app_links(a)}</div></div>')
    groups = "".join(f'<section class="group" id="{g["id"]}"><div><h2>{g["name"]}</h2><p>{g["line"]}</p></div>'
                     f'<div>{"".join(row(a) for a in g["apps"])}</div></section>' for g in GROUPS)
    return head("Apps | Smart Daddy", "Smart Daddy apps for family safety, learning, puzzle games and a safer web.", css) + header("apps.html") + f"""
<main class="wrap" style="padding-top:64px;">
<h1 style="font-size:clamp(2.200rem,4vw,3.200rem);line-height:1.080;">Our apps</h1>
<p style="font-size:1.180rem;max-width:36em;margin:14px 0 48px;">For iPhone and iPad. FamilyGuard is on Android too, and more of our apps will follow.</p>
{groups}
</main>
""" + footer()


TEXT = 'class="wrap" style="max-width:760px;padding-top:64px;font-size:1.060rem;"'
H1 = 'style="font-size:clamp(2.200rem,4vw,3rem);line-height:1.080;margin-bottom:18px;"'
H2 = 'style="font-size:1.600rem;line-height:1.200;margin:38px 0 8px;"'


def page_about():
    a = lambda href, text: f'<a href="{href}" style="color:{BLUE};font-weight:700;">{text}</a>'
    return head("About | Smart Daddy", "Who makes Smart Daddy's apps, and how we think about children, privacy and money.") + header("about.html") + f"""
<main {TEXT}>
<h1 {H1}>Apps we would give our own children</h1>
<p>Smart Daddy is a small software company. We make apps for parents and for their children: to know that everyone is
safe, to learn, to play, and to keep the worst of the web out of the house. Before we release one, we ask whether we would
hand it to our own family.</p>
<h2 {H2}>For parents</h2>
<p>{a("familyguard/", "FamilyGuard")} puts the family on one map, with everyone's agreement. It isn't an app for watching someone
in secret. SafeNet blocks adult sites, and Ad Blocker stops ads and trackers.</p>
<h2 {H2}>For children</h2>
<p>Kindergarten teaches letters, numbers and first words to children from 2 to 6. Older children, and their parents, will like
our puzzle games. There are no ads in any of them.</p>
<h2 {H2}>How we earn money</h2>
<p>Our apps have a free part that is worth using. If you want more, you pay for it, and you can cancel whenever you like.
See {a("pricing.html", "prices and refunds")}.</p>
<h2 {H2}>The company</h2>
<p>SMART DADDY (SMC-PRIVATE) LIMITED, Pakistan. Write to {a("mailto:support@smart-daddy.com", "support@smart-daddy.com")}. A person reads every
message.</p>
</main>
""" + footer()


def page_contact():
    a = lambda href, text: f'<a href="{href}" style="color:{BLUE};font-weight:700;">{text}</a>'
    return head("Contact | Smart Daddy", "Write to Smart Daddy about an app, a purchase or a refund.") + header("contact.html") + f"""
<main {TEXT}>
<h1 {H1}>Write to us</h1>
<p style="font-size:1.500rem;margin:0 0 6px;">{a("mailto:support@smart-daddy.com", "support@smart-daddy.com")}</p>
<p style="margin-top:0;">A person reads every message, and usually answers within two working days.</p>
<h2 {H2}>Help with an app</h2>
<p>Tell us which app it is, which phone or tablet you have, its system version, and what you see. Then we can help you sooner.</p>
<h2 {H2}>A purchase or a refund</h2>
<p>Bought on iPhone or iPad: Apple took the payment. Cancel in Settings, under your name and Subscriptions, and ask for a refund at
{a("https://reportaproblem.apple.com", "reportaproblem.apple.com")}. For Android, see {a("pricing.html", "prices and refunds")}.</p>
<h2 {H2}>Your data</h2>
<p>Read our {a("privacy.html", "privacy policy")}. For FamilyGuard, here is {a("familyguard/privacy#delete", "how to be deleted")}.</p>
<h2 {H2}>Company</h2>
<p>SMART DADDY (SMC-PRIVATE) LIMITED, Pakistan</p>
</main>
""" + footer()


def page_legal(kind):
    if kind == "privacy":
        title, h1 = "Privacy — SMART DADDY", "Privacy Policy"
        body = f"""
<div class="card"><p style="margin:0;"><strong>The short version.</strong> This website sets no
cookies and contains no analytics. Our apps show no advertising and contain no third-party tracking.
All but one collect no personal information. The exception is FamilyGuard, which exists to share
your location with people you choose; it has
<a href="familyguard/privacy" style="color:{BLUE};font-weight:700;">its own privacy policy</a>.</p></div>
<h2 style="font-size:24px;margin:34px 0 10px;">This website</h2>
<p>smart-daddy.com is a set of static pages hosted on GitHub Pages. We set no cookies and run no
analytics. GitHub records standard server logs, including IP addresses, as described in their own
privacy statement. Web fonts are served by Google Fonts.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Our apps</h2>
<p>Each app has its own privacy policy. For every app except FamilyGuard they say the same thing:
no accounts, no personal data, no advertising, no third-party tracking. Progress stays on your
device, or in your own iCloud account if you turn sync on.</p>
<p>FamilyGuard keeps your name and location on our servers so that the people you share with can
see them. What it keeps, and for how long, is in the
<a href="familyguard/privacy" style="color:{BLUE};font-weight:700;">FamilyGuard privacy policy</a>.</p>
<p>Read them at each app's own site, linked in the footer below.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Purchases</h2>
<p>On iPhone, iPad and Mac, Apple handles purchases. Nothing is on sale for Android yet. When it is, our payment partner will take
the payment and send the receipt to the email address you give it. We will use that address only to find your purchase, for help or a
refund. We never see your card or your other payment details. FamilyGuard keeps
a record of which subscription belongs to whom, so that Plus covers your groups; no other app
keeps purchase records of its own.</p>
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
<p>Each app has its own terms of use, which govern that app. For apps from the App Store, they apply alongside Apple's
<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" style="color:{BLUE};font-weight:700;">Licensed
Application End User License Agreement</a>. Each app's terms are linked from its own site.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Subscriptions</h2>
<p>Paid apps offer a monthly plan and a yearly plan, and most also a one-off lifetime purchase.
On iPhone, iPad and Mac, subscriptions renew automatically unless cancelled at least 24 hours before the period ends, and
are managed in <strong>Settings &rarr; your name &rarr; Subscriptions</strong>. Refunds are handled
by Apple at <a href="https://reportaproblem.apple.com" style="color:{BLUE};font-weight:700;">reportaproblem.apple.com</a>.</p>
<p>A subscription you buy from us on this website, for Android, renews until you cancel. For anything you buy here, you get all of your money back if you ask
within 14 days of buying. See <a href="pricing.html#refunds" style="color:{BLUE};font-weight:700;">prices and refunds</a>.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Trade marks</h2>
<p>SMART DADDY and the app names on this site are trade marks of SMART DADDY (SMC-PRIVATE) LIMITED.</p>
<h2 style="font-size:24px;margin:34px 0 10px;">Contact</h2>
<p><a href="mailto:support@smart-daddy.com" style="color:{BLUE};font-weight:700;">support@smart-daddy.com</a></p>"""
    return head(title, f"{h1} for SMART DADDY.") + header(f"{kind}.html") + f"""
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
    return head("Prices and refunds | SMART DADDY", "What SMART DADDY's apps cost, how to cancel, and how to get your money back.") + header("pricing.html") + f"""
<section><div style="max-width:760px;margin:0 auto;padding:56px 24px 64px;font-size:17px;overflow-wrap:break-word;">
<h1 style="font-size:38px;line-height:1.2;margin-bottom:12px;">Prices and refunds</h1>
<p style="font-size:19px;margin:0;">SMART DADDY (SMC-PRIVATE) LIMITED makes {link("apps.html", "apps for families, and quiet games")}. This page says
what they cost, how to cancel and how to get your money back.</p>
{h2("Android", "android")}
<p>What you buy for Android, you buy from us on this website. Nothing is on sale here yet. This will be the first:</p>
<div class="card" style="padding:22px 24px;"><h3 style="font-size:20px;margin-bottom:6px;">FamilyGuard Plus</h3>
<p style="margin:0 0 10px;">More people, pings without the wait, and Live, on a family map where everyone agrees first.</p>
<p style="margin:0;color:{INK};"><strong>$49.99 a year or $6.99 a month</strong> in the United States and most of Europe, and less in many countries, from $14.99 a year.
{link("familyguard/plus", "All prices and what you get")}</p></div>
<p>When another of our apps comes to Android, its price is shown here before you can buy it.</p>
{h2("iPhone, iPad and Mac", "apple")}
<p>There you buy in the app, from Apple. The App Store shows the price for your country before you pay.</p>
{h2("Paying", "paying")}
<p>For Android, our payment partner takes the payment and sends you the receipt. You see the price for your country and any tax before you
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
FG_BLUE = BLUE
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
  .steps li { display:flex; flex-wrap:wrap; gap:12px 16px; align-items:center; background:#E6F6FE; border-radius:18px; padding:16px; }
  .steps .shot { flex:none; width:128px; max-width:100%; overflow-wrap:anywhere; background:#fff; border:1px solid #BFE0F2; border-radius:14px;
    padding:12px; font-size:11px; line-height:1.35; color:#3D485E; }
  .steps .row { display:flex; align-items:center; justify-content:space-between; gap:8px; }
  .steps .key { display:inline-block; background:#002B72; color:#fff; font-weight:700; border-radius:99px; padding:4px 12px; }
  .steps .switch { flex:none; width:32px; height:19px; border-radius:99px; background:#002B72; position:relative; }
  .steps .switch::after { content:""; position:absolute; right:3px; top:3px; width:13px; height:13px; border-radius:50%; background:#fff; }
  .steps b { display:block; font-family:Red Hat Display,sans-serif; font-weight:600; font-size:17px; color:#002B72; }
  .steps .say { flex:1 1 8rem; min-width:0; overflow-wrap:anywhere; font-size:15px; line-height:1.45; color:#5A6376; }
  .big { display:block; background:#002B72; color:#fff; font-family:Red Hat Display,sans-serif; font-weight:600; font-size:20px;
    padding:18px 20px; border-radius:18px; }
  .big:focus-visible, .steps a:focus-visible { outline:3px solid #002B72; outline-offset:3px; }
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
<a id="open" href="#" style="display:block;background:{INK};color:#fff;font-family:Red Hat Display,sans-serif;font-weight:700;font-size:18px;padding:15px 20px;border-radius:10px;margin-bottom:12px;">Open in FamilyGuard</a>
<a id="get" href="{FG_STORE}" style="display:block;border:1px solid {LINE};background:#fff;color:{INK};font-family:Red Hat Display,sans-serif;font-weight:700;font-size:18px;padding:15px 20px;border-radius:10px;">Get FamilyGuard</a>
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


def fg_link(href, text):
    return f'<a href="{href}" style="color:{FG_BLUE};font-weight:700;">{text}</a>'


FG_MAIL = "support@smart-daddy.com"


def page_fg_home():
    """The app's own page, and its marketing and support address on the App Store."""
    img = "familyguard/img"
    shot = lambda name, alt: (
        f'<img src="{img}/{name}.webp" width="600" height="1304" alt="{alt}" loading="lazy" '
        f'style="display:block;width:100%;max-width:270px;height:auto;margin:0 auto;border-radius:13%/6%;border:7px solid {INK};background:{INK};'
        f'">')
    card = lambda t, d: (f'<div class="card reveal"><h3 style="font-size:19px;margin-bottom:8px;">{t}</h3>'
                         f'<p style="margin:0;font-size:16px;">{d}</p></div>')
    cards = lambda items: '<div class="grid">' + "".join(card(t, d) for t, d in items) + '</div>'
    plan = lambda t, items: (
        f'<div class="card reveal"><h3 style="font-size:22px;margin-bottom:10px;">{t}</h3>'
        f'<ul style="margin:0;padding-left:20px;color:{INK_SOFT};font-size:16px;">'
        + "".join(f'<li style="margin:7px 0;">{i}</li>' for i in items) + '</ul></div>')
    button = "display:inline-block;font-family:Red Hat Display,sans-serif;font-weight:700;font-size:17px;padding:15px 28px;border-radius:10px;"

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
    plans = f"""<div class="grid">
{plan("Free", ["Join as many groups as you are invited to", "Invite one person with your own link", "One answered ping an hour",
               "The map, phone check and directions"])}
{plan("Plus", ["Invite more people: up to 50 in a group", "Follow people live, once they have agreed", "Pings without the hourly limit",
               "One person's Plus covers everyone in their groups"])}
</div><p style="max-width:60ch;margin:26px 0 0;">Plus is a monthly or yearly subscription, bought in the iPhone and iPad
app. The price is shown there before you buy. It renews until you cancel it in your App Store settings. The people in your
groups on Android are covered too, but Plus can't be bought in the Android app yet: see the
{fg_link("familyguard/plus", "planned prices")}.</p>"""
    return head("FamilyGuard: Live Family Map", "See your family and friends on one map. Everyone agrees first, "
                "and there is no account or password. For iPhone, iPad and Android.",
                '<base href="/">\n<link rel="canonical" href="https://smart-daddy.com/familyguard/">\n'
                '<meta name="apple-itunes-app" content="app-id=6450408337">\n') + header("") + f"""
<section><div style="max-width:1160px;margin:0 auto;padding:56px 24px 64px;display:flex;gap:44px;align-items:center;justify-content:space-between;flex-wrap:wrap;">
<div style="flex:1 1 min(20rem,100%);min-width:0;max-width:560px;">
<img src="{img}/icon.webp" width="88" height="88" alt="FamilyGuard app icon" style="display:block;border-radius:20px;margin-bottom:20px;">
<h1 style="font-size:42px;line-height:1.12;margin-bottom:14px;">FamilyGuard: Live Family Map</h1>
<p style="font-size:19px;margin:0 0 26px;">See your family and friends on one map. Type your name, send a link or show a
QR code, and everyone who joins sees each other. No account, no password, no ads.</p>
<div style="display:flex;gap:14px;flex-wrap:wrap;">
<a href="{FG_STORE}" style="{button}background:{INK};color:#fff;">Get it on the App Store</a>
<a href="familyguard/android/" style="{button}background:transparent;color:{INK};border:2px solid {INK};">Get it for Android</a>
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


# What Plus will cost when it is bought for Android, in US dollars: where, a year, a month. The App Store's
# groups of countries (store/plus-prices.json in paxha/FamilyGuard). No monthly plan where it costs under $3:
# a payment's fixed fee would take a third of it.
FG_ANDROID_PRICES = [
    ("United States, Canada, United Kingdom, Australia, most of Europe and the Gulf", "$49.99", "$6.99"),
    ("Middle prices, such as Mexico, Brazil, T\u00fcrkiye, Malaysia and South Africa", "$29.99", "$3.99"),
    ("Lower prices, such as Ghana, Kenya, Nepal and Ukraine", "$17.99", None),
    ("Lowest prices, such as Pakistan, India, Egypt, Indonesia and Vietnam", "$14.99", None),
]


def page_fg_plus():
    """Prices and the refund policy for Plus on Android, which a payment service asks a seller to show."""
    h2 = lambda text, anchor: f'<h2 id="{anchor}" style="font-size:25px;margin:40px 0 10px;scroll-margin-top:90px;">{text}</h2>'
    cell = f"padding:14px 12px;border-top:1px solid {LINE};text-align:left;vertical-align:top;"
    rows = "".join(
        f'<tr><th scope="row" style="{cell}color:{INK_SOFT};font-weight:400;">{where}</th>'
        f'<td style="{cell}color:{INK};font-weight:800;">{year}</td>'
        f'<td style="{cell}color:{INK};font-weight:800;">{month or "Yearly only"}</td></tr>'
        for where, year, month in FG_ANDROID_PRICES)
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
<div class="card" style="background:#E6F6FE;border-color:#BFE0F2;padding:18px 22px;"><p style="margin:0;color:{INK};"><strong>Plus for Android isn't on sale yet.</strong>
These are the prices it will have. On iPhone and iPad you buy Plus in the app, where the App Store shows its price.</p></div>
{h2("What you get", "what")}
<ul style="margin:0;padding-left:22px;color:{INK_SOFT};">{points}</ul>
{h2("Prices for Android", "prices")}
<div class="card" tabindex="0" role="region" aria-label="Prices for Android" style="padding:6px 10px 2px;overflow-x:auto;"><table style="width:100%;border-collapse:collapse;font-size:16px;">
<thead><tr style="color:{INK};font-family:Red Hat Display,sans-serif;"><th scope="col" style="padding:12px;text-align:left;font-weight:600;">Where you live</th>
<th scope="col" style="padding:12px;text-align:left;font-weight:600;">A year</th><th scope="col" style="padding:12px;text-align:left;font-weight:600;">A month</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p style="font-size:15px;">In US dollars. You see the exact price for your country, in its currency where we can, and any tax before you pay.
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
<p><strong>Plus</strong>: a record of your subscription from Apple or Google (its transaction number, plan and dates) and whom it
covers. They handle the payment; we never see your card or your Apple or Google account.</p>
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
<li style="margin:9px 0;"><strong>The App Store and Google Play</strong> confirm Plus subscriptions.</li>
<li style="margin:9px 0;"><strong>GitHub</strong> hosts this website and the Android app's download and updates, so it sees the internet
address of a phone that looks for an update.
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
straight away. It also clears the Activity Log on that phone. Do this before you remove the app. A subscription is separate: cancel it in the App Store or Google Play.</p>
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


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    pages = {"index.html": page_index(), "apps.html": page_apps(),
             "about.html": page_about(), "contact.html": page_contact(),
             "privacy.html": page_legal("privacy"), "terms.html": page_legal("terms"),
             "pricing.html": page_pricing()}
    pages.update({"familyguard/index.html": page_fg_home(),
                  "familyguard/join.html": page_fg_join(),
                  "familyguard/android/index.html": page_fg_android(),
                  "familyguard/plus.html": page_fg_plus(),
                  "familyguard/privacy.html": page_fg_privacy(),
                  ".well-known/apple-app-site-association": aasa(),
                  ".well-known/assetlinks.json": assetlinks()})
    for name, html in pages.items():
        os.makedirs(os.path.dirname(os.path.join(here, name)), exist_ok=True)
        with open(os.path.join(here, name), "w", encoding="utf-8") as f:
            f.write(html)
        print(f"wrote {name} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
