// listen — lets a visitor hear a whole song without being handed the song file.
// The pieces live in the PRIVATE bucket `streams` (<song>/000.ts …, <song>/i.json = the length of each piece).
// GET /listen/<song>.m3u8 → a play list whose piece links stop working after LINK_SECONDS.
// Buying is separate: paid files come from `music-masters` through verify-music-purchase.
import { createClient } from "npm:@supabase/supabase-js@2";
import { playlist, songOf } from "../_shared/listen.ts";

const LINK_SECONDS = 6 * 60 * 60; // long enough to pause a song and come back to it
const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
const lengths = new Map<string, number[]>();
const head = { "Access-Control-Allow-Origin": "*", "Cache-Control": "no-store", "X-Robots-Tag": "noindex" };
const no = (status: number, text: string) => new Response(text, { status, headers: { ...head, "Content-Type": "text/plain" } });

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: { ...head, "Access-Control-Allow-Methods": "GET", "Access-Control-Allow-Headers": "*" } });
  if (req.method !== "GET" && req.method !== "HEAD") return no(405, "GET only");
  // Typed into the address bar, or saved with "download link as": send the person to the site instead.
  if (req.headers.get("sec-fetch-dest") === "document") return Response.redirect("https://howlingmoonmusic.com/music.html", 302);
  const song = songOf(new URL(req.url).pathname);
  if (!song) return no(404, "No such song");
  const shelf = admin.storage.from("streams");
  let d = lengths.get(song);
  if (!d) {
    const { data, error } = await shelf.download(`${song}/i.json`);
    if (error || !data) return no(404, "No such song");
    d = JSON.parse(await data.text()).d as number[];
    lengths.set(song, d);
  }
  const { data, error } = await shelf.createSignedUrls(d.map((_, i) => `${song}/${String(i).padStart(3, "0")}.ts`), LINK_SECONDS);
  if (error || !data || data.some((x) => x.error || !x.signedUrl)) return no(503, "Try again");
  return new Response(playlist(d, data.map((x) => x.signedUrl)), { headers: { ...head, "Content-Type": "application/vnd.apple.mpegurl" } });
});
