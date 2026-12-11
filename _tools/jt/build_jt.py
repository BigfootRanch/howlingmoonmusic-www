import re, json, html, uuid, sys
W='/private/tmp/claude-501/s/532170850389/scratchpad/www'
J='/private/tmp/claude-501/s/532170850389/scratchpad/jt'
SITE='https://howlingmoonmusic.com'
import sys as _sys, urllib.parse
_sys.path.insert(0, W+'/_tools/jt')
from jt_singles import SINGLES
JTPHOTO='https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/photos/gallery/IMG_7308.jpeg'
COVER='https://vwedcmdtsvktbirlgvdb.supabase.co/storage/v1/object/public/howls-music/singles/el-jefe-tribal/nobodys-safe-cover-1200.jpg'
COVER_DEFAULT='https://vwedcmdtsvktbirlgvdb.supabase.co/storage/v1/object/public/howls-music/singles/el-jefe-tribal/el-jefe-tribal-logo-cover-1200.jpg'  # CEO 12/11: singles without their own cover use the El Jefe Tribal logo
PREV='https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/previews/howls-music/singles/el-jefe-tribal/'
MAS='/Users/valentina/Music/HOWLING-MOON-MASTERS/FAFO-JT/'
E_BADGE='<span title="Explicit" aria-label="Explicit" style="display:inline-flex;align-items:center;justify-content:center;width:1.15em;height:1.15em;font-size:.7em;font-weight:800;border:1.5px solid currentColor;border-radius:3px;vertical-align:middle;margin-left:.4em;opacity:.85">E</span>'
def TH(t): return t.replace("'", "&rsquo;").replace("&", "&amp;").replace("&amp;rsquo;", "&rsquo;")
def clean_lyrics(raw):
    out=[]
    for l in raw.replace('\\n','\n').split('\n'):
        s=l.strip()
        if s in ('Lyrics','Less','\u2e3b') or s.startswith('['): continue
        lab=re.sub(r'\s*\(.*?\)\s*','',s[:-1]) if s.endswith(':') else ''
        if lab and lab==lab.upper() and re.search('[A-Z]',lab): continue   # VERSE 1: / CHANT (crowd scream): / FINAL HOOK (viral cut):
        s=re.sub(r'^\((?:Crowd chant|Crowd|Chant):\s*', '(', s)   # (Crowd chant: WHOOP!) -> (WHOOP!)
        out.append(s)
    return re.sub(r'\n{3,}','\n\n','\n'.join(out)).strip()
X=json.load(open(W+'/_tools/jt/xlist.json'))
X=[x for x in X if x['slug'] not in ('pussy-juice','spurs','rodeo-cowboy')]  # CEO 12/11: Rodeo Cowboy is not a JT song
def clean_title(h): return html.unescape(re.sub('<[^>]+>','',h or '')).upper()
def sub(pat,rep,s,count=1,flags=re.S):
    n=len(re.findall(pat,s,flags))
    assert n>=1, ('NOMATCH',pat[:60])
    return re.sub(pat,rep,s,count=count if count else 0,flags=flags)
T_GHOST=open(W+'/songs/ghost-wanted-dead-or-alive.html').read()

def build_song(S):
    COVER=S.get('cover', COVER_DEFAULT)
    SLUG=S['slug']; TITLE=S['title']; T=TH(TITLE); AUD=PREV+S['audio']; SEO=S['seo']
    STORY=[p for p in S['story'] if p!='DRAFT']
    secs=round(S['dur']); ISO=f"PT{secs//60}M{secs%60}S"
    DISC_HTML=f"""<p style="color:#d4ae48;font-weight:800;letter-spacing:.06em;margin-bottom:.6rem">DISCLAIMER:</p>
<p style="color:#f3ede2">Any resemblance to actual persons, events, rumors, arrests, witch hunts, public celebrations, or people unusually invested in someone else&rsquo;s downfall is purely coincidental.</p>
<p style="color:#f3ede2;margin-top:.8rem">If you hear {T} and think,<br>&ldquo;Wait&hellip; is this about us?&rdquo;<br>Interesting.<br>But entirely coincidental. &#x1F47B;&#x1F607;</p>"""
    txt=clean_lyrics(open(MAS+S['folder']+'/lyrics.txt').read())
    stanzas=[st for st in txt.split('\n\n') if st.strip()]
    # lyrics box is white-space:pre-line, so no newline after <br> (each line would break twice)
    LYR_HTML=''.join('<p class="lyrics-stanza" style="margin:0 0 1.4rem">'+'<br>'.join(html.escape(x) for x in st.split('\n'))+'</p>' for st in stanzas)
    open(J+f'/{SLUG}-lyrics-clean.txt','w').write(txt+'\n')
    t=T_GHOST; head_end=t.index('</head>')
    kw=TITLE.title().replace("'S","'s")
    head=f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{T} — El Jefe Tribal (JT) | Howling Moon Music</title>
  <meta name="description" content="{html.escape(SEO)}">
  <meta name="keywords" content="{html.escape(kw,quote=False)}, El Jefe Tribal, JT, Howling Moon Music, hip hop, rap, outlaw, new single, {html.escape(kw,quote=False)} lyrics">
  <meta name="author" content="El Jefe Tribal">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{SITE}/songs/{SLUG}.html">
  <meta property="og:title" content="{T} — El Jefe Tribal">
  <meta property="og:description" content="{html.escape(SEO)}">
  <meta property="og:type" content="music.song">
  <meta property="og:url" content="{SITE}/songs/{SLUG}.html">
  <meta property="og:image" content="{COVER}">
  <meta property="og:site_name" content="Howling Moon Music">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{T} — El Jefe Tribal">
  <meta name="twitter:description" content="{html.escape(SEO)}">
  <meta name="twitter:image" content="{COVER}">
  <link rel="icon" href="https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/branding/howling-moon-logo.png">
  <link rel="stylesheet" href="../css/jt-theme.css">
  <script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"MusicRecording","name":TITLE,"url":f"{SITE}/songs/{SLUG}.html","genre":"Hip Hop/Rap","duration":ISO,"image":COVER,"byArtist":{"@type":"MusicGroup","name":"El Jefe Tribal","alternateName":"JT","url":f"{SITE}/el-jefe-tribal.html"},"recordLabel":{"@type":"Organization","name":"Howling Moon Music"},"inAlbum":{"@type":"MusicAlbum","name":TITLE,"albumReleaseType":"https://schema.org/SingleRelease"}},ensure_ascii=False)}</script>
"""
    body=t[head_end:]
    body=body.replace('<span>The Dogmother</span>','<span>Howling Moon Music</span>')
    body=sub(r'<div class="song-hero-art song-hero-video".*?</div></div>\s*\n',f'<div class="song-hero-art"><img src="{COVER}" alt="{T} — El Jefe Tribal — Single Cover" loading="eager"></div>\n',body)
    body=sub(r'<h1 class="song-title">.*?</h1>',f'<h1 class="song-title">{T}{E_BADGE}</h1>',body)
    body=sub(r'<p class="song-artist">.*?</p>','<p class="song-artist"><a href="/el-jefe-tribal.html" style="color:inherit;text-decoration:underline">El Jefe Tribal</a> (JT) &middot; Howling Moon Music</p>',body)
    body=sub(r'<div class="song-details">.*?</div>',f'<div class="song-details"><span class="detail-item">Single: <strong>{T}</strong></span> <span style="color:var(--tm)">&middot;</span> <span class="detail-item">2026</span></div>',body)
    body=sub(r'<div class="song-tags">.*?</div>','<div class="song-tags">\n          <span class="badge">Hip Hop / Rap</span>\n          <span class="badge">Outlaw</span>\n        </div>',body)
    js_t=TITLE.replace("'","\\'")
    body=body.replace("title:'Ghost Wanted Dead or Alive by The DogMother'",f"title:'{js_t} by El Jefe Tribal'").replace("title:'Ghost Wanted Dead or Alive by The Dogmother'",f"title:'{js_t} by El Jefe Tribal'")
    body=sub(r'<p class="section-vibe">Hit play\. Turn it up\. Let the desert take you\.</p>',f'<p class="section-vibe">{S["vibe"]}</p>',body)
    body=sub(r'<strong id="playLabel">.*?</strong>',f'<strong id="playLabel">Play {T}</strong>',body)
    body=sub(r'<audio id="songAudio" preload="none" src="[^"]+"></audio>',f'<audio id="songAudio" preload="none" src="{AUD}"></audio>',body)
    body=sub(r'<h2>Show Her You Mean It</h2>','<h2>Back the Artist</h2>',body)
    body=body.replace('pre=ghost-wanted-dead-or-alive',f'pre={SLUG}')
    body=sub(r'\s*<a href="https://buy\.stripe\.com/bJe5kFddUcrDdbI09cd7q0o".*?</a>','',body)
    enc_url=f'https%3A%2F%2Fhowlingmoonmusic.com%2Fsongs%2F{SLUG}.html'
    body=body.replace('https://howlingmoonmusic.com/songs/ghost-wanted-dead-or-alive.html',f'https://howlingmoonmusic.com/songs/{SLUG}.html')
    body=body.replace('https%3A%2F%2Fhowlingmoonmusic.com%2Fsongs%2Fghost-wanted-dead-or-alive.html',enc_url)
    body=body.replace('%22Ghost%20Wanted%20Dead%20or%20Alive%22%20by%20The%20Dogmother%20just%20hit%20me.',urllib.parse.quote(f'"{TITLE}" by El Jefe Tribal just hit me.',safe='.'))
    body=body.replace('Ghost%20Wanted%20Dead%20or%20Alive%20by%20The%20Dogmother',urllib.parse.quote(f'{TITLE} by El Jefe Tribal',safe=''))
    body=sub(r'(<section class="song-section" id="stream">).*?(</section>)',lambda m:m.group(1)+f'\n    <h2>Stream It</h2>\n    <p class="section-vibe">{T} is coming to Spotify, Apple Music and everywhere you stream. Play it right here first.</p>\n  '+m.group(2),body)
    body=sub(r'(<div class="story-text">).*?(</div>\s*</div>\s*</section>)',lambda m:m.group(1)+'\n'+'\n'.join(f'      <p>{p}</p>' for p in STORY)+'\n      '+m.group(2),body)
    body=sub(r'(<div class="lyrics-content">).*?(</div>\s*</section>)',lambda m:m.group(1)+'\n'+LYR_HTML+'\n'+m.group(2),body)
    body=sub(r'(<!-- AROUND THE FIRE)',f"""<!-- DISCLAIMER (CEO default: Ghost Wanted Dead or Alive disclaimer) -->
  <section class="song-section" id="disclaimer" style="text-align:center">
    <div style="max-width:620px;margin:0 auto;padding:1.6rem 1.3rem;border:1px solid rgba(212,174,72,.35);border-radius:14px;background:rgba(0,0,0,.35);color:#f3ede2;font-size:1rem;line-height:1.75">
{DISC_HTML}
    </div>
  </section>

  \\1""",body)
    more=''.join(f"""        <a href="{o['slug']}.html" class="more-song-card">
          <h4>{TH(o['title'])}</h4>
          <p>El Jefe Tribal single</p>
        </a>
""" for o in SINGLES if o['slug']!=SLUG)
    body=sub(r'(<section class="song-section" id="more">).*?(</section>)',lambda m:m.group(1)+'\n    <h2>More From JT</h2>\n    <div class="more-songs-grid">\n'+more+'    </div>\n    <p style="text-align:center;margin-top:1rem"><a href="/el-jefe-tribal.html" class="help-link">Every El Jefe Tribal song &rarr;</a></p>\n  '+m.group(2),body)
    body=body.replace("var SONG_SLUG='ghost-wanted-dead-or-alive';",f"var SONG_SLUG='{SLUG}';")
    body=body.replace('<script src="/js/hm-video.js" defer></script>\n','')
    page=head+body
    for bad in ['Dogmother','DogMother','Valentina','Show Her','ghost-wanted','14.99','Let the desert','hm-video','DRAFT']:
        hits=[m.start() for m in re.finditer(bad,page)]
        if hits: print('LEFTOVER',SLUG,bad,[page[h-60:h+40].replace('\n',' ') for h in hits][:4])
    # remove Dogmother social share cards from JT pages
    page=re.sub(r'\s*<a class="share-card" href="https://www\.(tiktok|instagram)\.com/[^"]*thedogmothermusic[^"]*"[^>]*>[^<]*</a>','',page)
    assert 'dogmother' not in page.lower(), ('dogmother left', SLUG)
    open(W+f'/songs/{SLUG}.html','w').write(page)
    print('song page', SLUG, len(page), 'stanzas', len(stanzas))

for S_ in SINGLES: build_song(S_)
SLUG='nobodys-safe'; TITLE="NOBODY'S SAFE"; AUD=PREV+'NOBODYS-SAFE-128.mp3'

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
singles_html=''.join(f'''  <div class="track-card">
    <div class="track-top"><a class="jt-thumb" href="/songs/{o['slug']}.html" aria-label="{TH(o['title'])} song page"><img src="{o.get('cover', COVER_DEFAULT)}" alt="{TH(o['title'])} cover" loading="lazy"></a>
      <div class="track-info">
        <div class="track-title"><a href="/songs/{o['slug']}.html">{TH(o['title'])}</a>{E_BADGE}</div>
        <p class="track-desc">{o['card']}</p>
        <a class="jt-song-link" href="/songs/{o['slug']}.html">Open the song page &rarr;</a>
      </div>
    </div>
    <div class="track-play"><audio controls preload="none"><source src="{PREV+o['audio']}" type="audio/mpeg"></audio></div>
  </div>
''' for o in SINGLES)
ld={"@context":"https://schema.org","@type":"MusicGroup","name":"El Jefe Tribal","alternateName":"JT","url":f"{SITE}/el-jefe-tribal.html","image":JTPHOTO,"genre":["Hip Hop/Rap","Outlaw Country"],"recordLabel":{"@type":"Organization","name":"Howling Moon Music"},
    "track":[{"@type":"MusicRecording","name":o['title'],"url":f"{SITE}/songs/{o['slug']}.html"} for o in SINGLES]+[{"@type":"MusicRecording","name":clean_title(x['h1']),"url":f"{SITE}/songs/{x['slug']}.html"} for x in X]}
DESC=f"El Jefe Tribal is JT — former bull rider, whiskey-over-gravel voice, zero apologies. New singles {', '.join(o['title'] for o in SINGLES[:-1])} and {SINGLES[-1]['title']}, plus every Howling Moon song JT is on. Listen free."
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
{singles_html}</section>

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
