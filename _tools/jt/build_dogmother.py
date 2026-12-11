#!/usr/bin/env python3
"""CEO 12/11 1:20 PM: two artists under Howling Moon Music. The Dogmother slideshow hero moves from the homepage to
Valentina's own artist page /the-dogmother.html (like /el-jefe-tribal.html). Reads the CURRENT index.html for the hero,
nav, bio and footer so nothing is retyped. Run BEFORE homepage_label.py (which removes the hero from index.html)."""
import re, json, html, pathlib
W = pathlib.Path(__file__).resolve().parents[2]
SITE = "https://howlingmoonmusic.com"
idx = (W / "index.html").read_text()
if 'id="montage"' not in idx:
    import subprocess; idx = subprocess.run(["git","-C",str(W),"show","HEAD:index.html"],capture_output=True,text=True).stdout  # hero source = last commit
if 'id="montage"' not in idx:
    raise SystemExit("index.html no longer has the hero — restore it (git) before rebuilding the Dogmother page")
hero = re.search(r'<section class="hero">.*?</section>', idx, re.S).group(0)
hero = hero.replace('href="#music" class="hero__cta"', 'href="#albums" class="hero__cta"')
card = re.search(r'<div class="artist-card reveal">(.*?)</div>\s*<div class="artist-card reveal reveal-d1">', idx, re.S).group(1)
bio = "\n".join(re.findall(r'\s*<p(?: class="pink-accent")?>.*?</p>', card, re.S))  # her bio paragraphs + tagline (sec-sub is not matched)
bio = re.sub(r'\s*<p><a href="/the-dogmother.html".*?</p>', '', bio)  # homepage-only link back to this page
photo = re.search(r'<img src="([^"]+)"', card).group(1)
footer = re.search(r'<footer class="footer">.*?</footer>', idx, re.S).group(0)
ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', idx, re.S).group(1))
ld["url"] = f"{SITE}/the-dogmother.html"
ld["image"] = photo
ALBUMS = ["unleashed", "ghost-wanted-dead-or-alive", "coconut-kisses", "new-mexico-nights", "songs-to-cry-to",
          "silent-treatment", "healing-frequencies", "healing-instrumental-frequencies"]
cards = []
for slug in ALBUMS:
    a = (W / f"{slug}.html").read_text()
    t = html.unescape(re.search(r"<title>([^<]*)", a).group(1))
    name, _, rest = t.partition(" — ")
    tag = rest.split(" | ")[0] if " | " in rest else ""
    if tag.startswith("The Dogmother"): tag = "New Album"
    img = re.search(r'property="og:image" content="([^"]+)"', a).group(1)
    cards.append(f'''      <a class="dm-album" href="/{slug}.html"><img src="{img}" alt="{html.escape(name)} album cover" loading="lazy"><span class="dm-album-name">{html.escape(name)}</span><span class="dm-album-tag">{html.escape(tag)}</span></a>''')
NAV = '''<nav class="nav scrolled" id="nav">
  <div class="nav__inner">
    <a href="/" class="nav__logo">
      <img src="https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/branding/howling-moon-logo.png" alt="Howling Moon Music">
      <span>Howling Moon Music</span>
    </a>
    <ul class="nav__links">
      <li><a href="/">Home</a></li>
      <li><a href="/the-dogmother.html" class="active">The Dogmother</a></li>
      <li><a href="/el-jefe-tribal.html">El Jefe Tribal</a></li>
      <li><a href="/#music">Music</a></li>
      <li><a href="/build-your-own.html">Build a Bundle</a></li>
    </ul>
    <button class="nav__toggle" id="mobBtn" aria-label="Menu"><span></span><span></span><span></span></button>
  </div>
</nav>
<div class="mob-nav" id="mobNav">
  <a href="/" onclick="closeMob()">Home</a>
  <a href="/the-dogmother.html" onclick="closeMob()">The Dogmother</a>
  <a href="/el-jefe-tribal.html" onclick="closeMob()">El Jefe Tribal</a>
  <a href="/#music" onclick="closeMob()">Music</a>
  <a href="/build-your-own.html" onclick="closeMob()">Build a Bundle</a>
  <button class="close-btn" onclick="closeMob()">Close</button>
</div>'''
TITLE = "The Dogmother (Valentina Talor) — Southwest Country Soul | Howling Moon Music"
DESC = re.search(r'<meta name="description" content="([^"]+)"', idx).group(1)
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{TITLE}</title>
  <meta name="description" content="{DESC}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{SITE}/the-dogmother.html">
  <meta property="og:type" content="profile">
  <meta property="og:url" content="{SITE}/the-dogmother.html">
  <meta property="og:title" content="{TITLE}">
  <meta property="og:description" content="{DESC}">
  <meta property="og:image" content="{photo}">
  <meta property="og:site_name" content="Howling Moon Music">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{photo}">
  <link rel="icon" href="https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/branding/howling-moon-logo.png">
  <link rel="stylesheet" href="css/styles.css?v=20260813radio">
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
  <style>
    .dm-sec{{background:#0d0b0f;color:#f3ede2;padding:4rem 1.25rem}}
    .dm-wrap{{max-width:1100px;margin:0 auto}}
    .dm-h2{{font-family:var(--font-d);font-size:clamp(1.8rem,4vw,2.6rem);text-align:center;margin:0 0 .4rem;color:#fff}}
    .dm-sub{{text-align:center;color:#ff5a9e;letter-spacing:.14em;text-transform:uppercase;font-size:.8rem;margin:0 auto 2rem;max-width:none}}
    .dm-bio{{display:grid;grid-template-columns:minmax(0,360px) 1fr;gap:2.2rem;align-items:center}}
    .dm-bio img{{width:100%;border-radius:16px;box-shadow:0 10px 40px rgba(255,45,123,.25)}}
    .dm-bio p{{color:#f3ede2;line-height:1.8;font-size:1.05rem;margin:0 0 1rem}}
    .dm-bio .pink-accent{{color:#ff2d7b;font-family:var(--font-d);font-style:italic;font-size:1.25rem}}
    .dm-albums{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:1.3rem}}
    .dm-album{{display:block;background:#17121a;border:1px solid rgba(255,45,123,.25);border-radius:14px;overflow:hidden;text-decoration:none;color:#fff;transition:transform .2s,border-color .2s}}
    .dm-album:hover{{transform:translateY(-3px);border-color:#ff2d7b}}
    .dm-album img{{width:100%;aspect-ratio:1/1;object-fit:cover;display:block}}
    .dm-album-name{{display:block;padding:.75rem .9rem .2rem;font-weight:800;letter-spacing:.03em}}
    .dm-album-tag{{display:block;padding:0 .9rem .9rem;color:#c9bfb4;font-size:.85rem;line-height:1.4}}
    .dm-cta{{display:inline-block;margin-top:2rem;padding:.85rem 1.6rem;border-radius:999px;background:#ff2d7b;color:#fff;font-weight:700;text-decoration:none}}
    .dm-other{{display:flex;gap:1.4rem;align-items:center;background:#0b1414;border:1px solid rgba(26,255,240,.45);border-radius:16px;padding:1.2rem;text-decoration:none;color:#fff;max-width:760px;margin:0 auto;box-shadow:0 0 26px rgba(26,255,240,.15)}}
    .dm-other img{{width:120px;height:120px;object-fit:cover;border-radius:12px;flex:0 0 120px}}
    .dm-other b{{display:block;font-family:var(--font-d);font-size:1.6rem;letter-spacing:.04em}}
    .dm-other i{{display:block;color:#1afff0;font-style:normal;letter-spacing:.12em;margin:.2rem 0 .5rem}}
    .dm-other span{{color:#1afff0;font-weight:700}}
    @media(max-width:760px){{.dm-bio{{grid-template-columns:1fr}}.dm-other{{flex-direction:column;text-align:center}}}}
  </style>
</head>
<body>
{NAV}

{hero}

<section class="dm-sec" id="about">
  <div class="dm-wrap">
    <h2 class="dm-h2">The DogMother</h2>
    <p class="dm-sub">Valentina Talor</p>
    <div class="dm-bio">
      <img src="{photo}" alt="The DogMother - Valentina Talor">
      <div>
{bio}
      </div>
    </div>
  </div>
</section>

<section class="dm-sec" id="albums" style="background:#120e14">
  <div class="dm-wrap">
    <h2 class="dm-h2">The Albums</h2>
    <p class="dm-sub">Every record by The Dogmother</p>
    <div class="dm-albums">
{chr(10).join(cards)}
    </div>
    <p style="text-align:center"><a class="dm-cta" href="/#music">Hear every song &rarr;</a></p>
  </div>
</section>

<section class="dm-sec">
  <div class="dm-wrap">
    <p class="dm-sub" style="margin-bottom:1rem">Also on Howling Moon Music</p>
    <a class="dm-other" href="/el-jefe-tribal.html">
      <img src="https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/photos/gallery/IMG_7308.jpeg" alt="El Jefe Tribal (JT)">
      <div><b>EL JEFE TRIBAL</b><i>JT</i><span>Meet the artist &rarr;</span></div>
    </a>
  </div>
</section>

{footer}

<script>
document.getElementById('mobBtn').addEventListener('click',function(){{document.getElementById('mobNav').classList.add('open');}});
function closeMob(){{document.getElementById('mobNav').classList.remove('open');}}
(function(){{var imgs=document.querySelectorAll('#montage img');if(!imgs.length)return;var c=0;setInterval(function(){{imgs[c].classList.remove('active');c=(c+1)%imgs.length;imgs[c].classList.add('active');}},400);}})();
</script>
</body>
</html>
'''
(W / "the-dogmother.html").write_text(page)
print("the-dogmother.html", len(page), "albums", len(cards))
