// Reads which boxes are ticked on photos of a printed card checklist, using Claude's vision.
// Only signed-in group members may call it. Requires the ANTHROPIC_API_KEY secret.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "npm:@supabase/supabase-js@2.119.2";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { ...cors, "Content-Type": "application/json" } });

const MODEL = "claude-sonnet-5-5";
const MAX_IMAGES = 6;
const MAX_IMAGE_B64 = 6_000_000; // ~4.5 MB per image after the browser shrinks it

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  try {
    const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_ANON_KEY")!, {
      global: { headers: { Authorization: req.headers.get("Authorization") ?? "" } },
    });
    const { data: isMember, error: memErr } = await sb.rpc("is_member");
    if (memErr || !isMember) return json({ error: "Join the group before importing photos." }, 403);

    const apiKey = Deno.env.get("ANTHROPIC_API_KEY");
    if (!apiKey) return json({ error: "Photo import isn't switched on yet: the ANTHROPIC_API_KEY secret is missing in Supabase." }, 503);

    const { images, numbers, setName } = await req.json();
    if (!Array.isArray(images) || !images.length || images.length > MAX_IMAGES) return json({ error: `Send 1 to ${MAX_IMAGES} photos.` }, 400);
    if (!Array.isArray(numbers) || !numbers.length || numbers.length > 2000) return json({ error: "Missing card numbers." }, 400);
    for (const im of images) {
      if (typeof im?.data !== "string" || im.data.length > MAX_IMAGE_B64 || !["image/jpeg", "image/png", "image/webp"].includes(im.type))
        return json({ error: "One of the photos is too large or not an image." }, 400);
    }
    const valid = new Set(numbers.map(String));
    const canon = new Map([...valid].map((n) => [n.toUpperCase(), n]));

    const prompt = `These ${images.length > 1 ? "photos show" : "photo shows"} a printed trading card checklist${setName ? ` ("${String(setName).slice(0, 80)}")` : ""}. The photos may overlap or show close-ups of the same sheet. Each row has a card number, a small checkbox, and a card name.

Find every card whose checkbox has been marked by hand: a tick, cross, slash, scribble, or filled-in box. Ignore empty boxes, and ignore the printed ☒ symbol in each column header. If the same card appears in several photos, count it once.

Valid card numbers: ${[...valid].join(", ")}

Reply with only JSON, no other text, in this shape:
{"ticked": ["4", "15"], "unsure": ["57"]}
"ticked" lists the numbers you are confident are marked. "unsure" lists numbers where you can't tell whether the box is marked (blurry, glare, cut off). Use the card numbers exactly as printed.`;

    const content = [
      ...images.map((im: { type: string; data: string }) => ({ type: "image", source: { type: "base64", media_type: im.type, data: im.data } })),
      { type: "text", text: prompt },
    ];
    const r = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: { "x-api-key": apiKey, "anthropic-version": "2023-06-01", "content-type": "application/json" },
      body: JSON.stringify({ model: MODEL, max_tokens: 4000, messages: [{ role: "user", content }] }),
    });
    if (!r.ok) {
      const t = await r.text();
      console.error("anthropic error", r.status, t.slice(0, 500));
      return json({ error: r.status === 401 ? "The Anthropic API key in Supabase isn't valid." : "The photo reader is busy or failed. Try again in a minute." }, 502);
    }
    const out = await r.json();
    const text: string = (out.content ?? []).filter((b: { type: string }) => b.type === "text").map((b: { text: string }) => b.text).join("");
    const m = text.match(/\{[\s\S]*\}/);
    if (!m) return json({ error: "Couldn't read a result from the photo. Try a clearer picture." }, 502);
    const parsed = JSON.parse(m[0]);
    const clean = (a: unknown) => [...new Set((Array.isArray(a) ? a : []).map((x) => canon.get(String(x).trim().replace(/^#/, "").toUpperCase())).filter((x): x is string => !!x))];
    const ticked = clean(parsed.ticked);
    const unsure = clean(parsed.unsure).filter((x) => !ticked.includes(x));
    return json({ ticked, unsure });
  } catch (e) {
    console.error(e);
    return json({ error: "Something went wrong reading the photo." }, 500);
  }
});
