#!/usr/bin/env python3
"""CEO 12/11 corrections: (1) song name is "Me & My Dog, Spurs" (was "Me & My Dog | Spurs") sitewide — display text only,
slugs/URLs/audio paths unchanged; (2) Rodeo Cowboy: JT does not sing on it -> credit Valentina only. Idempotent."""
import re, json, pathlib
W = pathlib.Path(__file__).resolve().parents[2]
PAT = [("MY DOG | SPURS", "MY DOG, SPURS"), ("My Dog | Spurs", "My Dog, Spurs"),
       ("MY%20DOG%20%7C%20SPURS", "MY%20DOG%2C%20SPURS"), ("My%20Dog%20%7C%20Spurs", "My%20Dog%2C%20Spurs")]
n = 0
for f in list(W.glob("*.html")) + list(W.glob("songs/*.html")) + list(W.glob("moods/*.html")) + [W/"site-data.js", W/"song-data.json", W/"_tools/jt/xlist.json"]:
    s = f.read_text(); o = s
    for a, b in PAT: s = s.replace(a, b)
    if s != o: f.write_text(s); n += 1
print("spurs title files changed:", n)
# Rodeo Cowboy credit
f = W/"songs/rodeo-cowboy.html"; s = f.read_text()
s = re.sub(r'<p class="song-artist">.*?</p>', '<p class="song-artist"><a href="/the-dogmother.html" style="color:inherit;text-decoration:underline">Valentina</a> &middot; Howling Moon Music</p>', s, count=1, flags=re.S)
f.write_text(s)
for fn in ("site-data.js", "song-data.json"):
    f = W/fn; s = f.read_text()
    s2 = re.sub(r'("slug": "rodeo-cowboy"(?:(?!"slug").)*?"vocalist": )"JT & Valentina"', r'\1"Valentina"', s, count=1, flags=re.S)
    if s2 == s:  # key order may differ (vocalist before slug)
        s2 = re.sub(r'("vocalist": )"JT & Valentina"((?:(?!"vocalist").)*?"slug": "rodeo-cowboy")', r'\1"Valentina"\2', s, count=1, flags=re.S)
    f.write_text(s2); print(fn, "rodeo vocalist fixed:", s2 != s)
