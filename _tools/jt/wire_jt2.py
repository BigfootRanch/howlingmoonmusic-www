# CEO 12/11 1:09 PM + 1:11 PM: Held You First gets its YouTube video (like Ghost); homepage card = EL JEFE TRIBAL main, JT sub.
import re
W='/private/tmp/claude-501/s/532170850389/scratchpad/www'
p=W+'/songs/held-you-first.html'; s=open(p).read()
if '93B3uVJcEUI' not in s:
    old='<div class="song-hero-art"><img src="https://pxcxtnabyydhbfbholvh.supabase.co/storage/v1/object/public/artwork/jt-hilltop-bw-epic.jpg" alt="Held You First — JT — Album Art" loading="lazy"></div>'
    new=('<div class="song-hero-art song-hero-video" style="width:100%;max-width:720px;margin:0 auto"><div style="position:relative;padding-top:56.25%;border-radius:16px;overflow:hidden;background:#000;box-shadow:0 8px 30px rgba(0,0,0,.6)">'
         '<iframe src="https://www.youtube-nocookie.com/embed/93B3uVJcEUI?rel=0&amp;modestbranding=1" title="Held You First — JT — official video" style="position:absolute;inset:0;width:100%;height:100%;border:0" '
         'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div></div>')
    assert old in s; s=s.replace(old,new)
    if 'hm-video.js' not in s: s=s.replace('</body>','<script src="/js/hm-video.js" defer></script>\n</body>',1)
    open(p,'w').write(s)
i=W+'/index.html'; t=open(i).read()
m=re.search(r'(<h2[^>]*>)JT(</h2>\s*<p class="sec-sub">)El Jefe Tribal(</p>)',t)
assert m, 'card not found'
t=t[:m.start()]+m.group(1)+'El Jefe Tribal'+m.group(2)+'JT'+m.group(3)+t[m.end():]
open(i,'w').write(t); print('ok')
