import re, json, html, subprocess
W='/private/tmp/claude-501/s/532170850389/scratchpad/www'; J='/private/tmp/claude-501/s/532170850389/scratchpad/jt'
L='<a href="/el-jefe-tribal.html" style="color:inherit;text-decoration:underline">JT</a>'
X=[x for x in json.load(open(J+'/xlist.json')) if x['slug'] not in ('pussy-juice','spurs')]
for x in X:
    p=W+f"/songs/{x['slug']}.html"; t=open(p).read()
    m=re.search(r'<p class="song-artist">(.*?)</p>',t); a=m.group(1)
    if 'el-jefe-tribal' in a: print('already',x['slug']); continue
    if a.startswith('JT &amp;') or a.startswith('JT &middot;'): na=L+a[2:]
    elif a.startswith('Valentina'): na=re.sub(r'^(Valentina(?: Talor)?)',r'\1 feat. '+L,a)
    else: raise SystemExit('unexpected '+a)
    t=t.replace(m.group(0),f'<p class="song-artist">{na}</p>',1); open(p,'w').write(t)
    print(x['slug'],'|',html.unescape(re.sub('<[^>]+>','',na)))
# homepage JT card
p=W+'/index.html'; t=open(p).read()
old='<p class="sec-sub">Featured Artist</p>'
assert t.count(old)==1
t=t.replace(old,'<p class="sec-sub">El Jefe Tribal</p>',1)
anchor='always up for a good fight.</p>'
assert t.count(anchor)==1
t=t.replace(anchor,anchor+'\n        <p><a href="/el-jefe-tribal.html" style="color:#d4a843;font-weight:700;text-decoration:none">New single NOBODY&rsquo;S SAFE &mdash; hear every El Jefe Tribal song &rarr;</a></p>',1)
open(p,'w').write(t)
# site-data: album + song
p=W+'/site-data.js'; s=open(p).read(); pre=s[:s.index('{')]; post=s[s.rindex('}')+1:]
d=json.loads(s[s.index('{'):s.rindex('}')+1])
if not any(a['slug']=='nobodys-safe-single' for a in d['albums']):
    d['albums'].append({"id":"el-jefe-tribal-nobodys-safe-2026-12","title":"NOBODY'S SAFE (El Jefe Tribal single)","slug":"nobodys-safe-single","cover_art_url":"https://vwedcmdtsvktbirlgvdb.supabase.co/storage/v1/object/public/howls-music/singles/el-jefe-tribal/nobodys-safe-cover-1200.jpg","core_genre":"Hip Hop/Rap","sort_order":0})
if not any(x['slug']=='nobodys-safe' for x in d['songs']):
    d['songs'].append({"id":"b6c3f0de-5a1e-4d4b-9f2c-0e1f7a3c2d11","title":"NOBODY'S SAFE","slug":"nobodys-safe","album_id":"el-jefe-tribal-nobodys-safe-2026-12","genre":"Hip Hop / Rap","vocalist":"JT","description":"NOBODY'S SAFE is the debut single from El Jefe Tribal (JT) on Howling Moon Music — a ring-bell, chain-snapping callout to every keyboard gangster hiding behind a screen.","mood_tags":None,"sync_tags":None,"seo_description":"NOBODY'S SAFE is the debut single from El Jefe Tribal (JT) on Howling Moon Music. Listen free.","duration_seconds":314,"tempo_bpm":None,"key_signature":None,"explicit":True,"track_number":1,"audio_path":"singles/el-jefe-tribal/NOBODYS-SAFE-128.mp3","audio_status":"v55","isrc":None,"bmi_work_number":None,"is_public":True,"lyrics":open(J+'/nobodys-safe-lyrics-clean.txt').read().strip(),"audio_url":"https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/previews/howls-music/singles/el-jefe-tribal/NOBODYS-SAFE-128.mp3"})
open(p,'w').write(pre+json.dumps(d,ensure_ascii=False)+post)
# cache-bust site-data
t=open(W+'/index.html').read(); t2=re.sub(r'site-data\.js\?v=[0-9a-z]+','site-data.js?v=20261211a',t); open(W+'/index.html','w').write(t2); print('sitedata ref bumped',t!=t2)
# sitemap
p=W+'/sitemap.xml'; s=open(p).read()
for u in ['https://howlingmoonmusic.com/el-jefe-tribal.html','https://howlingmoonmusic.com/songs/nobodys-safe.html']:
    if u not in s: s=s.replace('</urlset>',f'  <url><loc>{u}</loc><lastmod>2026-12-11</lastmod><changefreq>weekly</changefreq><priority>0.9</priority></url>\n</urlset>')
open(p,'w').write(s)
# paid catalog
p=W+'/supabase/functions/_shared/music-catalog.ts'; s=open(p).read()
line='  { id: "nobodys-safe", title: "NOBODY\'S SAFE", url: "https://vwedcmdtsvktbirlgvdb.supabase.co/storage/v1/object/public/howls-music/singles/el-jefe-tribal/NOBODYS-SAFE-320.mp3" },\n'
if '"nobodys-safe"' not in s:
    i=s.index('export const MUSIC_CATALOG'); j=s.index('];',i)
    s=s[:j]+'  // 2026-12-11: El Jefe Tribal (JT) debut single — scrubbed + stamped 320k master.\n'+line+s[j:]
    open(p,'w').write(s)
print(subprocess.run(['node',W+'/_tools/build-music-catalog.mjs'],capture_output=True,text=True))
