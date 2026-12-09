# F1 Card Swap

A small shared tracker for Formula 1 trading cards. Each friend logs how many of each card they have. The page then matches one person's spares against another's missing cards to suggest trades.

- Static single page (`index.html`), deployed on Vercel. There is no build step.
- Supabase handles storage and live updates.
- There are no accounts. Each browser gets an anonymous Supabase identity that it remembers.
  - **New person:** enters a display name, a 4-digit PIN and the group's join code.
  - **Existing person on a new device:** enters their name and PIN. Five wrong PINs lock that name for 15 minutes.
  - **"Not you?"** unlinks only this device. The collection stays with the member.

Requires **Authentication → Sign In / Providers → Allow anonymous sign-ins** to be on in Supabase.

## Tables
- `members`: one row per person, with their display name (unique, case-insensitive)
- `member_secrets`: bcrypt PIN hashes and the lockout counter (no client access)
- `devices`: links anonymous auth users to members
- `sets`: shared checklists (`cards` is a JSON array of `{n, name, v?}`)
- `inventory`: one row per member per set (`counts` maps card keys to quantities)
- `app_config`: the join code (no client access)

Row-level security lets every member read members, sets and inventory, and lets each person write only their own inventory.

## Admin (Supabase SQL editor)

    -- change the join code
    update app_config set join_code = 'new-code' where id = 1;

    -- reset someone's PIN to 0000
    update member_secrets set pin_hash = extensions.crypt('0000', extensions.gen_salt('bf')), failed_attempts = 0, locked_until = null
    where member_id = (select id from members where lower(display_name) = lower('Name'));

## Ready-made checklists
`presets/turbo-attax-2026.json` holds all 413 cards of 2026 Topps Turbo Attax, each with a section (`s`) and optional details (`d`). It was built by `data/build_tta2026.py`. Add a preset to `PRESETS` in `index.html` to offer it in the app.

## Import ticks from a photo
The `read-checklist` Supabase Edge Function (source in `supabase/functions/`) sends the photos to Claude, which reads which boxes are ticked. Members then review the list before anything is marked. It requires an `ANTHROPIC_API_KEY` secret: in Supabase, go to Edge Functions → Secrets.
