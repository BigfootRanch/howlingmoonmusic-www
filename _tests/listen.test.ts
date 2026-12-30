// node --test _tests/listen.test.ts — whole songs play, and no page hands out a song file.
import { test } from "node:test"; import assert from "node:assert/strict";
import { readdirSync, readFileSync } from "node:fs"; import { join } from "node:path";
import { playlist, songOf } from "../supabase/functions/_shared/listen.ts";
const root = join(import.meta.dirname, "..");
function* files(d: string): Generator<string> { for (const e of readdirSync(d, { withFileTypes: true })) { if (/^[._]/.test(e.name) || e.name === "supabase") continue; const p = join(d, e.name); if (e.isDirectory()) yield* files(p); else if (/\.(html|js|json)$/.test(e.name)) yield p; } }
test("only a plain song name is accepted", () => {
  assert.equal(songOf("/listen/villain-ab12cd.m3u8"), "villain-ab12cd");
  for (const bad of ["/listen/../x.m3u8", "/listen/a/b.m3u8", "/listen/A.m3u8", "/listen/.m3u8", "/listen/a.mp3", "/listen/" + "a".repeat(81) + ".m3u8"]) assert.equal(songOf(bad), null, bad);
});
test("the play list holds every piece in order and an end", () => {
  const t = playlist([15.02, 15.01, 3.5], ["https://a/0", "https://a/1", "https://a/2"]);
  assert.match(t, /TARGETDURATION:16/); assert.ok(t.trimEnd().endsWith("#EXT-X-ENDLIST"));
  assert.deepEqual(t.split("\n").filter((x) => x.startsWith("https")), ["https://a/0", "https://a/1", "https://a/2"]);
});
test("no page links to a song file anyone could save", () => {
  const bad: string[] = [];
  for (const f of files(root)) if (/object\/public\/(audio|previews)\/|howls-music\/[^"'\s]+\.(mp3|wav)/i.test(readFileSync(f, "latin1"))) bad.push(f);
  assert.deepEqual(bad, []);
});
