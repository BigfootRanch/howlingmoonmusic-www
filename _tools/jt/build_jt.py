import re, json, html, uuid, sys
W='/private/tmp/claude-501/s/532170850389/scratchpad/www'
J='/private/tmp/claude-501/s/532170850389/scratchpad/jt'
SITE='https://howlingmoonmusic.com'
AUD='https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/previews/howls-music/singles/el-jefe-tribal/NOBODYS-SAFE-128.mp3'
COVER='https://vwedcmdtsvktbirlgvdb.supabase.co/storage/v1/object/public/howls-music/singles/el-jefe-tribal/nobodys-safe-cover-1200.jpg'
JTPHOTO='https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/photos/gallery/IMG_7308.jpeg'
SLUG='nobodys-safe'; TITLE="NOBODY'S SAFE"; T_H=html.escape(TITLE)
E_BADGE='<span title="Explicit" aria-label="Explicit" style="display:inline-flex;align-items:center;justify-content:center;width:1.15em;height:1.15em;font-size:.7em;font-weight:800;border:1.5px solid currentColor;border-radius:3px;vertical-align:middle;margin-left:.4em;opacity:.85">E</span>'
SEO="NOBODY'S SAFE is the debut single from El Jefe Tribal (JT) on Howling Moon Music — a ring-bell, chain-snapping callout to every keyboard gangster hiding behind a screen. Listen free."
DISC_HTML='''<p style="color:#d4ae48;font-weight:800;letter-spacing:.06em;margin-bottom:.6rem">DISCLAIMER:</p>
<p style="color:#f3ede2">Any resemblance to actual persons, events, rumors, arrests, witch hunts, public celebrations, or people unusually invested in someone else&rsquo;s downfall is purely coincidental.</p>
<p style="color:#f3ede2;margin-top:.8rem">If you hear NOBODY&rsquo;S SAFE and think,<br>&ldquo;Wait&hellip; is this about us?&rdquo;<br>Interesting.<br>But entirely coincidental. &#x1F47B;&#x1F607;</p>'''
STORY=["They screenshot him. They circulated it.",
 "They spent whole days investigating a man they&rsquo;d never say one word to in person.",
 "So he quit turning the other cheek.",
 "NOBODY&rsquo;S SAFE is JT&rsquo;s first single as El Jefe Tribal &mdash; a former bull rider with a voice like whiskey poured over gravel, standing in the middle of the ring and calling out every keyboard gangster who ever hid behind a screen.",
 "No apologies. No explanations. Just one demand, said loud enough to rattle the chains:",
 "<em>You WILL acknowledge me.</em>"]

# ---------- lyrics: strip section labels / junk ----------
raw=open('/Users/valentina/Music/HOWLING-MOON-MASTERS/FAFO-JT/01-NOBODYS-SAFE/lyrics.txt').read()
lines=[l.rstrip() for l in raw.replace('\\n','\n').split('\n')]
out=[]
for l in lines:
    s=l.strip()
    if s in ('Lyrics','Less') or (s.startswith('[') and s.endswith(']')): continue
    out.append(s)
txt='\n'.join(out); txt=re.sub(r'\n{3,}','\n\n',txt).strip()
stanzas=[st for st in txt.split('\n\n') if st.strip()]
# lyrics box is white-space:pre-line, so no newline after <br> (each line would break twice)
LYR_HTML=''.join('<p class="lyrics-stanza" style="margin:0 0 1.4rem">'+'<br>'.join(html.escape(x) for x in st.split('\n'))+'</p>' for st in stanzas)
open(J+'/nobodys-safe-lyrics-clean.txt','w').write(txt+'\n')

# ---------- cross-list songs ----------
X=json.load(open(J+'/xlist.json'))
X=[x for x in X if x['slug'] not in ('pussy-juice','spurs')]
def clean_title(h): return html.unescape(re.sub('<[^>]+>','',h or '')).upper()

# ---------- song page from the Ghost template ----------
t=open(W+'/songs/ghost-wanted-dead-or-alive.html').read()
head_end=t.index('</head>')
head=f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>NOBODY&rsquo;S SAFE — El Jefe Tribal (JT) | Howling Moon Music</title>
  <meta name="description" content="{html.escape(SEO)}">
  <meta name="keywords" content="Nobody's Safe, El Jefe Tribal, JT, Howling Moon Music, hip hop, rap, outlaw, new single, Nobody's Safe lyrics">
  <meta name="author" content="El Jefe Tribal">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{SITE}/songs/{SLUG}.html">
  <meta property="og:title" content="NOBODY&rsquo;S SAFE — El Jefe Tribal">
  <meta property="og:description" content="{html.escape(SEO)}">
  <meta property="og:type" content="music.song">
  <meta property="og:url" content="{SITE}/songs/{SLUG}.html">
  <meta property="og:image" content="{COVER}">
  <meta property="og:site_name" content="Howling Moon Music">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="NOBODY&rsquo;S SAFE — El Jefe Tribal">
  <meta name="twitter:description" content="{html.escape(SEO)}">
  <meta name="twitter:image" content="{COVER}">
  <link rel="icon" href="https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/branding/howling-moon-logo.png">
  <link rel="stylesheet" href="../css/jt-theme.css">
  <script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"MusicRecording","name":TITLE,"url":f"{SITE}/songs/{SLUG}.html","genre":"Hip Hop/Rap","duration":"PT5M14S","image":COVER,"byArtist":{"@type":"MusicGroup","name":"El Jefe Tribal","alternateName":"JT","url":f"{SITE}/el-jefe-tribal.html"},"recordLabel":{"@type":"Organization","name":"Howling Moon Music"},"inAlbum":{"@type":"MusicAlbum","name":TITLE,"albumReleaseType":"https://schema.org/SingleRelease"}},ensure_ascii=False)}</script>
'''
body=t[head_end:]
def sub(pat,rep,s,count=1,flags=re.S):
    n=len(re.findall(pat,s,flags))
    assert n>=1, ('NOMATCH',pat[:60])
    return re.sub(pat,rep,s,count=count if count else 0,flags=flags)
body=body.replace('<span>The Dogmother</span>','<span>Howling Moon Music</span>')
body=sub(r'<div class="song-hero-art song-hero-video".*?</div></div>\s*\n',f'<div class="song-hero-art"><img src="{COVER}" alt="NOBODY&rsquo;S SAFE — El Jefe Tribal — Single Cover" loading="eager"></div>\n',body)
body=sub(r'<h1 class="song-title">.*?</h1>',f'<h1 class="song-title">NOBODY&rsquo;S SAFE{E_BADGE}</h1>',body)
body=sub(r'<p class="song-artist">.*?</p>','<p class="song-artist"><a href="/el-jefe-tribal.html" style="color:inherit;text-decoration:underline">El Jefe Tribal</a> (JT) &middot; Howling Moon Music</p>',body)
body=sub(r'<div class="song-details">.*?</div>','<div class="song-details"><span class="detail-item">Single: <strong>NOBODY&rsquo;S SAFE</strong></span> <span style="color:var(--tm)">&middot;</span> <span class="detail-item">2026</span></div>',body)
body=sub(r'<div class="song-tags">.*?</div>','<div class="song-tags">\n          <span class="badge">Hip Hop / Rap</span>\n          <span class="badge">Outlaw</span>\n        </div>',body)
body=body.replace("title:'Ghost Wanted Dead or Alive by The DogMother'","title:'NOBODY\\'S SAFE by El Jefe Tribal'").replace("title:'Ghost Wanted Dead or Alive by The Dogmother'","title:'NOBODY\\'S SAFE by El Jefe Tribal'")
body=sub(r'<p class="section-vibe">Hit play\. Turn it up\. Let the desert take you\.</p>','<p class="section-vibe">Hit play. Turn it up. Ring the bell.</p>',body)
body=sub(r'<strong id="playLabel">.*?</strong>','<strong id="playLabel">Play NOBODY&rsquo;S SAFE</strong>',body)
body=sub(r'<audio id="songAudio" preload="none" src="[^"]+"></audio>',f'<audio id="songAudio" preload="none" src="{AUD}"></audio>',body)
body=sub(r'<h2>Show Her You Mean It</h2>','<h2>Back the Artist</h2>',body)
body=body.replace('pre=ghost-wanted-dead-or-alive','pre=nobodys-safe')
body=sub(r'\s*<a href="https://buy\.stripe\.com/bJe5kFddUcrDdbI09cd7q0o".*?</a>','',body)
# share
enc_url=f'https%3A%2F%2Fhowlingmoonmusic.com%2Fsongs%2F{SLUG}.html'
body=body.replace('https://howlingmoonmusic.com/songs/ghost-wanted-dead-or-alive.html',f'https://howlingmoonmusic.com/songs/{SLUG}.html')
body=body.replace('https%3A%2F%2Fhowlingmoonmusic.com%2Fsongs%2Fghost-wanted-dead-or-alive.html',enc_url)
body=body.replace('%22Ghost%20Wanted%20Dead%20or%20Alive%22%20by%20The%20Dogmother%20just%20hit%20me.','%22NOBODY%27S%20SAFE%22%20by%20El%20Jefe%20Tribal%20just%20hit%20me.')
body=body.replace('Ghost%20Wanted%20Dead%20or%20Alive%20by%20The%20Dogmother','NOBODY%27S%20SAFE%20by%20El%20Jefe%20Tribal')
body=body.replace('https://www.tiktok.com/@thedogmothermusic" target="_blank" rel="noopener">TikTok','https://www.tiktok.com/@thedogmothermusic" target="_blank" rel="noopener">TikTok',1)
# stream: not on streaming yet
body=sub(r'(<section class="song-section" id="stream">).*?(</section>)',r'\1\n    <h2>Stream It</h2>\n    <p class="section-vibe">NOBODY&rsquo;S SAFE is coming to Spotify, Apple Music and everywhere you stream. Play it right here first.</p>\n  \2',body)
body=sub(r'(<div class="story-text">).*?(</div>\s*</div>\s*</section>)',lambda m:m.group(1)+'\n'+'\n'.join(f'      <p>{p}</p>' for p in STORY)+'\n      '+m.group(2),body)
body=sub(r'(<div class="lyrics-content">).*?(</div>\s*</section>)',lambda m:m.group(1)+'\n'+LYR_HTML+'\n'+m.group(2),body)
# disclaimer section after lyrics
body=sub(r'(<!-- AROUND THE FIRE)',f'''<!-- DISCLAIMER (CEO default: Ghost Wanted Dead or Alive disclaimer) -->
  <section class="song-section" id="disclaimer" style="text-align:center">
    <div style="max-width:620px;margin:0 auto;padding:1.6rem 1.3rem;border:1px solid rgba(212,174,72,.35);border-radius:14px;background:rgba(0,0,0,.35);color:#f3ede2;font-size:1rem;line-height:1.75">
{DISC_HTML}
    </div>
  </section>

  \\1''',body)
more=''.join(f'''        <a href="{x["slug"]}.html" class="more-song-card">
          <h4>{html.escape(clean_title(x["h1"]))}</h4>
          <p>JT on {html.escape(re.sub("<[^>]+>","",x["album"]))}</p>
        </a>
''' for x in X if x['slug'] in ('ghost-wanted-dead-or-alive','drown-in-the-bottle','rodeo-cowboy'))
body=sub(r'(<section class="song-section" id="more">).*?(</section>)',lambda m:m.group(1)+'\n    <h2>More From JT</h2>\n    <div class="more-songs-grid">\n'+more+'    </div>\n    <p style="text-align:center;margin-top:1rem"><a href="/el-jefe-tribal.html" class="help-link">Every El Jefe Tribal song &rarr;</a></p>\n  '+m.group(2),body)
body=body.replace("var SONG_SLUG='ghost-wanted-dead-or-alive';","var SONG_SLUG='nobodys-safe';")
body=body.replace('<script src="/js/hm-video.js" defer></script>\n','')
page=head+body
for bad in ['Dogmother','DogMother','Valentina','Show Her','ghost-wanted','14.99','Let the desert','hm-video']:
    hits=[m.start() for m in re.finditer(bad,page)]
    if hits: print('LEFTOVER',bad,[page[h-60:h+40].replace('\n',' ') for h in hits][:4])
open(W+f'/songs/{SLUG}.html','w').write(page)
print('song page', len(page))

# ---- remove Dogmother social share cards from JT page ----
p=open(W+f'/songs/{SLUG}.html').read()
p=re.sub(r'\s*<a class="share-card" href="https://www\.(tiktok|instagram)\.com/[^"]*thedogmothermusic[^"]*"[^>]*>[^<]*</a>','',p)
assert 'dogmother' not in p.lower(), 'dogmother left'
open(W+f'/songs/{SLUG}.html','w').write(p)

# ---------- artist page from the NEW MEXICO NIGHTS album page ----------
a=open(W+'/new-mexico-nights.html').read()
style=a[a.index('<style>'):a.index('</style>')+8]
UNLEASHED_COVER='https://vwedcmdtsvktbirlgvdb.supabase.co/storage/v1/object/public/howls-music/unleashed-cover.png'
def thumb_for(slug):
    """CEO 12/11: each JT song shows its existing artwork, or its video still with a play badge."""
    pg=open(W+f'/songs/{slug}.html').read()
    yt=re.search(r'youtube(?:-nocookie)?\.com/embed/([A-Za-z0-9_-]{11})',pg)
    if yt: return f'https://i.ytimg.com/vi/{yt.group(1)}/hqdefault.jpg', True
    hero=re.search(r'song-hero-art"><img src="([^"]+)"',pg)
    img=hero.group(1) if hero else ''
    if not img or 'howling-moon-logo' in img: img=UNLEASHED_COVER
    return img, False
def card(num,slug,title,desc,src,extra=''):
    img,is_video=thumb_for(slug)
    badge='<span class="jt-vid-badge">&#9654; VIDEO</span>' if is_video else ''
    return f'''  <div class="track-card">
    <div class="track-top"><div class="track-num">{num}</div>
      <a class="jt-thumb" href="/songs/{slug}.html" aria-label="{title} song page"><img src="{img}" alt="{title}" loading="lazy">{badge}</a>
      <div class="track-info">
        <div class="track-title"><a href="/songs/{slug}.html">{title}</a>{extra}</div>
        <p class="track-desc">{desc}</p>
        <a class="jt-song-link" href="/songs/{slug}.html">{'Watch the video' if is_video else 'Open the song page'} &rarr;</a>
      </div>
    </div>
    <div class="track-play"><audio controls preload="metadata"><source src="{src}" type="audio/mpeg"></audio></div>
  </div>
'''
def short(d):
    d=html.unescape(d or ''); d=re.split(r'(?<=[.!?])\s',d)[0]; return html.escape(d)
feat=''.join(card(f'{i+1:02d}',x['slug'],html.escape(clean_title(x['h1'])),'From <strong>'+html.escape(re.sub('<[^>]+>','',x['album']))+'</strong> &mdash; '+short(x['desc']),x['audio']) for i,x in enumerate(X))
ld={"@context":"https://schema.org","@type":"MusicGroup","name":"El Jefe Tribal","alternateName":"JT","url":f"{SITE}/el-jefe-tribal.html","image":JTPHOTO,"genre":["Hip Hop/Rap","Outlaw Country"],"recordLabel":{"@type":"Organization","name":"Howling Moon Music"},
    "track":[{"@type":"MusicRecording","name":TITLE,"url":f"{SITE}/songs/{SLUG}.html"}]+[{"@type":"MusicRecording","name":clean_title(x['h1']),"url":f"{SITE}/songs/{x['slug']}.html"} for x in X]}
DESC="El Jefe Tribal is JT — former bull rider, whiskey-over-gravel voice, zero apologies. Debut single NOBODY'S SAFE, plus every Howling Moon song JT is on. Listen free."
art=f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>El Jefe Tribal (JT) — Songs, New Single NOBODY&rsquo;S SAFE | Howling Moon Music</title>
  <meta name="description" content="{html.escape(DESC)}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{SITE}/el-jefe-tribal.html">
  <meta property="og:type" content="profile">
  <meta property="og:url" content="{SITE}/el-jefe-tribal.html">
  <meta property="og:title" content="El Jefe Tribal (JT) — Howling Moon Music">
  <meta property="og:description" content="{html.escape(DESC)}">
  <meta property="og:image" content="{COVER}">
  <meta property="og:site_name" content="Howling Moon Music">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="El Jefe Tribal (JT) — Howling Moon Music">
  <meta name="twitter:description" content="{html.escape(DESC)}">
  <meta name="twitter:image" content="{COVER}">
  <link rel="icon" href="https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/branding/howling-moon-logo.png">
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;0,900;1,400&family=Inter:wght@300;400;500;600;700&family=Dancing+Script:wght@400;500;600;700&display=swap" rel="stylesheet">
  <script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
{style}
</head>
<body>

<nav class="nav">
  <div class="nav__inner">
    <a href="/" class="nav__logo">
      <img src="https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/branding/howling-moon-logo.png" alt="Howling Moon Music">
      <span>Howling Moon Music</span>
    </a>
    <ul class="nav__links">
      <li><a href="/">Home</a></li>
      <li><a href="/music.html">Music</a></li>
      <li><a href="/el-jefe-tribal.html" class="active">EL JEFE TRIBAL</a></li>
      <li><a href="/build-your-own.html">Build a Bundle</a></li>
      <li><a href="/how-to-listen.html">How to Listen</a></li>
    </ul>
    <button class="nav__toggle" id="mobBtn" aria-label="Menu" onclick="document.getElementById('mobNav').classList.add('open')">
      <span></span><span></span><span></span>
    </button>
  </div>
</nav>

<div class="mob-nav" id="mobNav">
  <a href="/" onclick="closeMob()">Home</a>
  <a href="/music.html" onclick="closeMob()">Music</a>
  <a href="/el-jefe-tribal.html" onclick="closeMob()">EL JEFE TRIBAL</a>
  <a href="/build-your-own.html" onclick="closeMob()">Build a Bundle</a>
  <a href="/how-to-listen.html" onclick="closeMob()">How to Listen</a>
  <button class="close-btn" onclick="closeMob()">Close</button>
</div>

<section class="hero">
  <div class="label">Howling Moon Music Presents</div>
  <img src="{JTPHOTO}" alt="JT — El Jefe Tribal" loading="eager" style="max-width:min(300px,78vw);margin:0 auto 1.5rem;border-radius:12px;box-shadow:0 8px 40px rgba(0,0,0,.5);position:relative;">
  <h1>EL JEFE TRIBAL</h1>
  <p class="marked">JT</p>
  <p class="subtitle" style="max-width:640px;margin:1rem auto 0;line-height:1.7">Tatted up, rough around the edges, and zero apologies. JT is a former bull rider who hung up his spurs &mdash; but that cowboy grit never left. Scars on his heart, fire in his throat, and a voice that sounds like whiskey poured over gravel.</p>
  <p class="subtitle" style="max-width:640px;margin:1rem auto 0;line-height:1.7">His songs cut deep &mdash; bad exes, parental alienation, cowboy blues, and telling people exactly where to shove it. Not politically correct. Full of sarcasm, full of truth, and always up for a good fight.</p>
</section>

<div class="flame-divider">&#x2726; &#x2726; &#x2726;</div>

<section class="tracks">
  <h2>The Singles</h2>
  <div class="intro-section">El Jefe Tribal&rsquo;s own releases on Howling Moon Music.</div>
  <div class="track-card">
    <div class="track-top"><img src="{COVER}" alt="NOBODY&rsquo;S SAFE cover" loading="lazy" style="width:72px;height:72px;border-radius:8px;object-fit:cover;flex-shrink:0;margin-right:.9rem">
      <div class="track-info">
        <div class="track-title"><a href="/songs/{SLUG}.html">NOBODY&rsquo;S SAFE</a>{E_BADGE}</div>
        <p class="track-desc">The debut single &mdash; a ring-bell, chain-snapping callout to every keyboard gangster hiding behind a screen.</p>
      </div>
    </div>
    <div class="track-play"><audio controls preload="none"><source src="{AUD}" type="audio/mpeg"></audio></div>
  </div>
</section>

<div class="flame-divider">&#x2726; &#x2726; &#x2726;</div>

<section class="tracks">
  <h2>JT on The Dogmother&rsquo;s Records</h2>
  <div class="intro-section">Before he went solo, JT rode shotgun on these Howling Moon releases.</div>
{feat}</section>

<section class="buy-section">
  <h2>Back the Artist</h2>
  <p class="buy-sub">Streaming pays fractions of a cent. Buying a song says it matters.</p>
  <a href="/downloads/my-bundle.html?tier=3&amp;pre={SLUG}" class="buy-btn" style="display:inline-block;padding:1.1rem 3.5rem;background:linear-gradient(135deg,#39ff14,#2be00f);color:#000;font-size:1.1rem;font-weight:700;border:none;border-radius:10px;text-transform:uppercase;letter-spacing:.1em;">Pick 3 Songs &mdash; $4.99</a>
  <p class="buy-note" style="margin-top:1rem;font-size:.8rem;color:var(--text-m);">Start with NOBODY&rsquo;S SAFE and add any two songs from the catalog.</p>
</section>

<div class="footer">
  Howling Moon Music &copy; 2026 &middot; All rights reserved &middot; <a href="/">howlingmoonmusic.com</a>
</div>

<script>
function closeMob(){{ document.getElementById('mobNav').classList.remove('open'); }}
</script>
<script src="/beacon.js" defer></script>
<script src="/js/hm-core.js" defer></script>
</body>
</html>
'''
JT_CSS="""<style>
/* El Jefe Tribal song cards: thumbnail + clear song-page link (CEO 12/11) */
.track-top{align-items:center}
.track-top .track-info{min-width:0;flex:1}
.jt-thumb{position:relative;flex:0 0 96px;width:96px;height:96px;border-radius:10px;overflow:hidden;border:1px solid rgba(26,255,240,.45);box-shadow:0 0 18px rgba(26,255,240,.18)}
.jt-thumb img{width:100%;height:100%;object-fit:cover;display:block}
.jt-vid-badge{position:absolute;left:6px;bottom:6px;background:#1afff0;color:#000;font:800 .62rem/1 Inter,sans-serif;letter-spacing:.08em;padding:.28rem .4rem;border-radius:4px}
.track-title a{color:inherit;text-decoration:none;border-bottom:2px solid rgba(26,255,240,.55)}
.track-title a:hover{color:#1afff0}
.jt-song-link{display:inline-block;white-space:nowrap;margin-top:.55rem;padding:.42rem .85rem;border-radius:999px;background:#1afff0;color:#000!important;font:700 .8rem/1 Inter,sans-serif;text-decoration:none}
.jt-song-link:hover{background:#8afff8}
@media(max-width:600px){.jt-thumb{flex-basis:76px;width:76px;height:76px}.track-card .track-num{display:none}.track-top{align-items:flex-start;gap:.85rem}.jt-song-link{white-space:nowrap}}
</style>
"""
art=art.replace('</head>',JT_CSS+'</head>',1)
import runpy
_jt=runpy.run_path(W+'/_tools/build-jt-theme.py')
art=_jt['swap'](art)
open(W+'/el-jefe-tribal.html','w').write(art)
print('artist page',len(art),'feat songs',len(X),[x['slug'] for x in X])
