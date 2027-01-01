// hm-ux — first-party UX + media event sink (owner's own analytics). v3 2027-01-01 (PR sign-in check moved to the publishable key).
// Neutrally named on purpose so content blockers don't drop it.
// 1) click/scroll/nav/exit batches  -> public.visitor_events (+ device_id stamped onto visitor_log)
// 2) media play states (audio+video) -> public.media_ingest() -> song_plays / video_plays
//    (server adds IP; geo comes from the visitor_log row for that IP, else a server-side lookup)
// 3) identity: a signed-in PuppyReports/Howls token in the BODY (never a URL) is verified against PR auth;
//    id_mint issues a short-lived opaque hint, id_redeem binds a music-site device to that account.
// Accepts text/plain bodies so navigator.sendBeacon works cross-origin with no preflight.
import { createClient } from "https://esm.sh/@supabase/supabase-js@2";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const PR_URL = "https://vwedcmdtsvktbirlgvdb.supabase.co";
// Public browser key (same one every PuppyReports page uses). The legacy anon key was disabled in Nov 2026.
const PR_ANON = "sb_publishable_00cEYev_T7vTJL-iNrL1jg_zYi2jHes";

function clientIp(req: Request): string | null {
  const xf = req.headers.get("x-forwarded-for") || "";
  const first = xf.split(",")[0].trim();
  return first || req.headers.get("cf-connecting-ip") || req.headers.get("x-real-ip") || null;
}

async function verifyPr(token: string): Promise<Record<string, unknown> | null> {
  if (!token || token.length < 20 || token.length > 4000) return null;
  try {
    const r = await fetch(PR_URL + "/auth/v1/user", { headers: { apikey: PR_ANON, Authorization: "Bearer " + token } });
    if (!r.ok) {
      // 401 = our own key was refused (a stale sign-in answers 403): say so, matching stops silently otherwise
      if (r.status === 401) console.error("hm-ux: PR auth refused our key, sign-in matching is DOWN");
      return null;
    }
    const u = await r.json();
    if (!u || !u.id) return null;
    const md = (u.user_metadata || {}) as Record<string, unknown>;
    const label = String(md.full_name || md.name || md.display_name || u.email || "").slice(0, 160);
    return { id: u.id, email: u.email || null, label, source: "pr_session" };
  } catch (_) { return null; }
}

// deno-lint-ignore no-explicit-any
async function geoFor(supa: any, ip: string | null): Promise<Record<string, unknown> | null> {
  if (!ip) return null;
  const { data } = await supa.from("visitor_log").select("city").eq("ip", ip).not("city", "is", null).limit(1);
  if (data && data.length) return null; // DB trigger copies geo from visitor_log
  try {
    const r = await fetch("http://ip-api.com/json/" + encodeURIComponent(ip) + "?fields=status,country,regionName,city,lat,lon,isp,org");
    const g = await r.json();
    if (g && g.status === "success") return { city: g.city, region: g.regionName, country: g.country, isp: g.isp, org: g.org, lat: g.lat, lng: g.lon };
  } catch (_) { /* geo is best-effort */ }
  return null;
}

function hex(n: number) { const b = new Uint8Array(n); crypto.getRandomValues(b); return Array.from(b, (x) => x.toString(16).padStart(2, "0")).join(""); }
function ok(obj: unknown) { return new Response(JSON.stringify(obj), { headers: { ...cors, "Content-Type": "application/json" } }); }

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return new Response("method", { status: 405, headers: cors });
  try {
    const raw = await req.text();
    const body = JSON.parse(raw || "{}");
    const ip = clientIp(req);
    const device_id = String(body.device_id || "").slice(0, 80);
    const session_id = String(body.session_id || "").slice(0, 120);
    const fingerprint = String(body.fingerprint || "").slice(0, 120);
    const page_url = String(body.page_url || "").slice(0, 300);
    const site = String(body.site || "").slice(0, 80);
    const supa = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
    const out: Record<string, unknown> = { ok: true };

    // --- identity hint: mint (PR side, signed in) ---
    if (body.id_mint && body.pr_token) {
      const acc = await verifyPr(String(body.pr_token));
      if (acc) {
        const token = "h_" + hex(18);
        await supa.from("identity_hints").insert({ token, pr_user_id: acc.id, pr_email: acc.email, pr_label: acc.label,
          origin_site: site || null, expires_at: new Date(Date.now() + 15 * 60 * 1000).toISOString() });
        out.hint = token;
      }
      return ok(out);
    }
    // --- identity hint: redeem (music site, binds this device) ---
    if (body.id_redeem && device_id) {
      const { data } = await supa.rpc("identity_hint_redeem", { p_token: String(body.id_redeem).slice(0, 80), p_device_id: device_id, p_site: site || null });
      out.link = data;
    }

    // --- media play states ---
    const media = Array.isArray(body.media) ? body.media.slice(0, 20) : (body.media ? [body.media] : []);
    if (media.length) {
      const acc = body.pr_token ? await verifyPr(String(body.pr_token)) : null;
      const needGeo = media.some((m: Record<string, unknown>) => Number(m.seq || 0) <= 1);
      const geo = needGeo ? await geoFor(supa, ip) : null;
      const results: unknown[] = [];
      for (const m of media) {
        const p = { ...m, device_id: m.device_id || device_id, session_id: m.session_id || session_id,
          fingerprint: m.fingerprint || fingerprint, page_url: m.page_url || page_url, site: m.site || site,
          user_agent: m.user_agent || req.headers.get("user-agent") || null };
        const { data, error } = await supa.rpc("media_ingest", { p, p_ip: ip, p_geo: geo, p_account: acc });
        results.push(error ? String(error.message) : data);
      }
      out.media = results;
    }

    // --- original UX events ---
    const events = Array.isArray(body.events) ? body.events.slice(0, 50) : [];
    const rows = events.map((e: Record<string, unknown>) => ({
      device_id, session_id, fingerprint, ip,
      page_url: String((e.page ?? page_url) || "").slice(0, 300),
      event_type: String(e.t || "event").slice(0, 24),
      target_sel: e.sel ? String(e.sel).slice(0, 120) : null,
      target_text: e.text ? String(e.text).slice(0, 120) : null,
      target_href: e.href ? String(e.href).slice(0, 300) : null,
      x: typeof e.x === "number" ? Math.round(e.x) : null,
      y: typeof e.y === "number" ? Math.round(e.y) : null,
      scroll_pct: typeof e.pct === "number" ? e.pct : (typeof e.scroll_pct === "number" ? e.scroll_pct : null),
      secs: typeof e.secs === "number" ? Math.round(e.secs) : null,
      client_ts: e.ts ? new Date(Number(e.ts)).toISOString() : null,
    }));
    if (rows.length) await supa.from("visitor_events").insert(rows);
    out.n = rows.length;

    // Stamp the durable device id (and any linked account) onto this session's visit rows.
    if (device_id && session_id) {
      await supa.from("visitor_log").update({ device_id }).eq("session_id", session_id).is("device_id", null);
      const { data: link } = await supa.from("device_identity_links").select("account_id,account_email,account_label")
        .eq("device_id", device_id).order("last_seen_at", { ascending: false }).limit(1);
      if (link && link.length) {
        await supa.from("visitor_log").update({ account_id: link[0].account_id, account_email: link[0].account_email, account_label: link[0].account_label })
          .eq("session_id", session_id).is("account_id", null);
      }
    }
    return ok(out);
  } catch (err) {
    return new Response(JSON.stringify({ ok: false, error: String(err) }), { status: 200, headers: { ...cors, "Content-Type": "application/json" } });
  }
});
