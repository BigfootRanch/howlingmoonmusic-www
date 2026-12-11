#!/usr/bin/env python3
"""CEO 12/11: link every artist mention to that artist's page. Song-page artist lines (<p class="song-artist">) and
album-page artist lines: Valentina / Valentina Talor / The Dogmother -> /the-dogmother.html ; JT -> /el-jefe-tribal.html.
Text stays exactly as written; names already inside a link are left alone (no link inside a link). Idempotent."""
import re, pathlib, sys
W = pathlib.Path(__file__).resolve().parents[2]
DM = re.compile(r'\b(Valentina Talor|Valentina|The DogMother|The Dogmother)\b')
JT = re.compile(r'\bJT\b')
STY = ' style="color:inherit;text-decoration:underline"'
def link_line(inner):
    has_dm = 'the-dogmother.html' in inner; has_jt = 'el-jefe-tribal.html' in inner
    parts = re.split(r'(<a\b[^>]*>.*?</a>)', inner, flags=re.S)
    for i, seg in enumerate(parts):
        if seg.startswith('<a'): continue
        if not has_dm:
            seg, n = DM.subn(lambda m: f'<a href="/the-dogmother.html"{STY}>{m.group(1)}</a>', seg, count=1)
            has_dm = has_dm or n > 0
        if not has_jt:
            # split again so the JT pass never touches the Dogmother link just added
            sub = re.split(r'(<a\b[^>]*>.*?</a>)', seg, flags=re.S)
            for j, t in enumerate(sub):
                if t.startswith('<a') or has_jt: continue
                t2, n = JT.subn(f'<a href="/el-jefe-tribal.html"{STY}>JT</a>', t, count=1)
                if n: sub[j] = t2; has_jt = True
            seg = ''.join(sub)
        parts[i] = seg
    return ''.join(parts)
changed = 0
files = sorted((W / "songs").glob("*.html"))
for f in files:
    s = f.read_text()
    new = re.sub(r'(<p class="song-artist">)(.*?)(</p>)', lambda m: m.group(1) + link_line(m.group(2)) + m.group(3), s, count=1, flags=re.S)
    if new != s: f.write_text(new); changed += 1
print("song pages changed:", changed, "of", len(files))

# ---- album pages: "The Dogmother Presents" eyebrow, UNLEASHED artist line, first JT mention in liner notes ----
L = '<a href="/the-dogmother.html" style="color:inherit;text-decoration:underline">The Dogmother</a>'
ALBUMS = ["unleashed", "ghost-wanted-dead-or-alive", "coconut-kisses", "new-mexico-nights", "songs-to-cry-to",
          "silent-treatment", "healing-frequencies", "healing-instrumental-frequencies"]
ach = 0
for slug in ALBUMS:
    f = W / f"{slug}.html"; s = f.read_text(); o = s
    s = s.replace('<div class="label">The Dogmother Presents</div>', f'<div class="label">{L} Presents</div>', 1)
    s = s.replace('<p class="song-artist">The Dogmother &middot;', f'<p class="song-artist">{L} &middot;', 1)
    if 'el-jefe-tribal.html' not in s:
        s = re.sub(r'(<p class="track-desc">)JT\b', r'\1<a href="/el-jefe-tribal.html" style="color:inherit;text-decoration:underline">JT</a>', s, count=1)
    if s != o: f.write_text(s); ach += 1
print("album pages changed:", ach)
