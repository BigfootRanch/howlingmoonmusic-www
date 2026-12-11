#!/usr/bin/env python3
"""CEO 12/11 1:20 PM: homepage = Howling Moon Music label front door with BOTH artists. The Dogmother slideshow hero
now lives on /the-dogmother.html (run build_dogmother.py first). Words reused from the site; no new taglines."""
import re, json, pathlib
W = pathlib.Path(__file__).resolve().parents[2]
p = W / "index.html"; s = p.read_text()
if 'id="montage"' not in s: raise SystemExit("already converted")
DM_IMG = "https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/photos/gallery/IMG_0199.jpeg"
JT_IMG = "https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/photos/gallery/IMG_7308.jpeg"
LOGO = "https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/branding/howling-moon-logo.png"
LABEL_HERO = f'''<section class="hm-label-hero" aria-label="Howling Moon Music artists">
  <div class="hm-lh-head">
    <img src="{LOGO}" alt="Howling Moon Music" class="hm-lh-logo">
    <h1>HOWLING MOON MUSIC</h1>
  </div>
  <div class="hm-lh-artists">
    <a class="hm-lh-artist hm-lh-dm" href="/the-dogmother.html">
      <img src="{DM_IMG}" alt="The Dogmother - Valentina Talor">
      <span class="hm-lh-name">THE DOGMOTHER</span>
      <span class="hm-lh-sub">Valentina Talor</span>
      <span class="hm-lh-genre">Southwest Country Soul</span>
      <span class="hm-lh-go">Meet the artist &rarr;</span>
    </a>
    <a class="hm-lh-artist hm-lh-jt" href="/el-jefe-tribal.html">
      <img src="{JT_IMG}" alt="El Jefe Tribal (JT)">
      <span class="hm-lh-name">EL JEFE TRIBAL</span>
      <span class="hm-lh-sub">JT</span>
      <span class="hm-lh-genre">Hip Hop / Rap &middot; Outlaw</span>
      <span class="hm-lh-go">Meet the artist &rarr;</span>
    </a>
  </div>
  <a href="#music" class="hero__cta hm-lh-cta">&#9835; Explore the Music</a>
</section>
<style>
.hm-label-hero{{background:radial-gradient(ellipse at 25% 30%,rgba(255,45,123,.16),transparent 55%),radial-gradient(ellipse at 75% 30%,rgba(26,255,240,.14),transparent 55%),#0b090c;padding:6.5rem 1.25rem 3rem;text-align:center}}
.hm-lh-head{{display:flex;flex-direction:column;align-items:center;gap:.6rem;margin-bottom:2rem}}
.hm-lh-logo{{width:84px;height:84px;border-radius:50%;object-fit:cover;box-shadow:0 0 30px rgba(212,168,67,.35)}}
.hm-label-hero h1{{font-family:var(--font-d);color:#fff;font-size:clamp(2rem,6vw,3.6rem);letter-spacing:.12em;margin:0}}
.hm-lh-artists{{display:grid;grid-template-columns:1fr 1fr;gap:1.4rem;max-width:980px;margin:0 auto}}
.hm-lh-artist{{position:relative;display:flex;flex-direction:column;justify-content:flex-end;min-height:440px;border-radius:18px;overflow:hidden;text-decoration:none;color:#fff;padding:1.4rem;text-align:left;isolation:isolate}}
.hm-lh-artist img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;transition:transform .5s}}
.hm-lh-artist::after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(0,0,0,0) 35%,rgba(0,0,0,.88) 100%)}}
.hm-lh-artist:hover img{{transform:scale(1.04)}}
.hm-lh-dm{{border:2px solid rgba(255,45,123,.6);box-shadow:0 0 34px rgba(255,45,123,.25)}}
.hm-lh-jt{{border:2px solid rgba(26,255,240,.65);box-shadow:0 0 34px rgba(26,255,240,.25)}}
.hm-lh-name{{font-family:var(--font-d);font-size:clamp(1.5rem,3.4vw,2.3rem);letter-spacing:.06em;line-height:1.1}}
.hm-lh-sub{{font-size:1rem;opacity:.9;margin:.25rem 0 .2rem}}
.hm-lh-genre{{font-size:.78rem;letter-spacing:.16em;text-transform:uppercase;font-weight:700}}
.hm-lh-dm .hm-lh-genre,.hm-lh-dm .hm-lh-go{{color:#ff5a9e}}
.hm-lh-jt .hm-lh-genre,.hm-lh-jt .hm-lh-go{{color:#1afff0}}
.hm-lh-go{{margin-top:.7rem;font-weight:800}}
.hm-lh-cta{{margin-top:2rem;display:inline-block}}
@media(max-width:700px){{.hm-lh-artists{{grid-template-columns:1fr}}.hm-lh-artist{{min-height:380px}}}}
</style>'''
s = re.sub(r'<!-- Hero with Lainey Wilson rapid photo montage -->\s*<section class="hero">.*?</section>', LABEL_HERO, s, count=1, flags=re.S)
# head: label first, keep both artist names for search
T = "Howling Moon Music — The Dogmother &amp; El Jefe Tribal (JT)"
D = "Howling Moon Music is home to The Dogmother (Valentina Talor) — Southwest Country Soul — and El Jefe Tribal (JT). Listen free, build a bundle, support the artists."
s = re.sub(r'<title>[^<]*</title>', f'<title>{T}</title>', s, 1)
s = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + D, s, 1)
for k in ("og:title", "og:description"):
    s = re.sub(rf'(<meta property="{k}" content=")[^"]*', r'\g<1>' + (T if k.endswith("title") else D), s, 1)
s = re.sub(r'(<meta name="twitter:title" content=")[^"]*', r'\g<1>' + T, s, 1)
s = re.sub(r'(<meta name="twitter:description" content=")[^"]*', r'\g<1>' + D, s, 1)
label_ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Howling Moon Music", "url": "https://howlingmoonmusic.com/", "logo": LOGO,
            "description": D, "member": [
              {"@type": "MusicGroup", "name": "The Dogmother", "alternateName": "Valentina Talor", "url": "https://howlingmoonmusic.com/the-dogmother.html"},
              {"@type": "MusicGroup", "name": "El Jefe Tribal", "alternateName": "JT", "url": "https://howlingmoonmusic.com/el-jefe-tribal.html"}]}
s = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">\n  ' + json.dumps(label_ld, ensure_ascii=False) + '\n  </script>', s, 1, flags=re.S)
# nav: label name + both artists
s = s.replace('<span>The Dogmother</span>\n    </a>\n    <ul class="nav__links">', '<span>Howling Moon Music</span>\n    </a>\n    <ul class="nav__links">', 1)
s = s.replace('<li><a href="#about">About</a></li>', '<li><a href="/the-dogmother.html">The Dogmother</a></li>\n      <li><a href="/el-jefe-tribal.html">El Jefe Tribal</a></li>', 1)
s = s.replace('<a href="#about" onclick="closeMob()">About</a>', '<a href="/the-dogmother.html" onclick="closeMob()">The Dogmother</a>\n  <a href="/el-jefe-tribal.html" onclick="closeMob()">El Jefe Tribal</a>', 1)
# artist cards: names + photos link to each artist page; her card gets the same "meet" link JT's has
s = s.replace('<img src="' + DM_IMG + '" alt="The DogMother - Valentina Talor">\n        <h2>The DogMother</h2>',
              '<a href="/the-dogmother.html"><img src="' + DM_IMG + '" alt="The DogMother - Valentina Talor"></a>\n        <h2><a href="/the-dogmother.html" style="color:inherit;text-decoration:none">The DogMother</a></h2>', 1)
s = s.replace('<p class="pink-accent">Complicated. Scarred. Still standing.</p>',
              '<p class="pink-accent">Complicated. Scarred. Still standing.</p>\n        <p><a href="/the-dogmother.html" style="color:#d4a843;font-weight:700;text-decoration:none">Every album by The Dogmother &rarr;</a></p>', 1)
s = s.replace('<img src="' + JT_IMG + '" alt="El Jefe Tribal (JT) - Featured Artist">\n        <h2>El Jefe Tribal</h2>',
              '<a href="/el-jefe-tribal.html"><img src="' + JT_IMG + '" alt="El Jefe Tribal (JT) - Featured Artist"></a>\n        <h2><a href="/el-jefe-tribal.html" style="color:inherit;text-decoration:none">El Jefe Tribal</a></h2>', 1)
p.write_text(s)
print("homepage converted; montage left:", s.count('id="montage"'), "| artist links:", s.count('/the-dogmother.html'), s.count('/el-jefe-tribal.html'))
