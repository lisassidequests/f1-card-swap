# F1 Card Swap

A small shared tracker for Formula 1 trading cards. Each friend logs how many of each card they have. The page then matches one person's spares against another's missing cards to suggest trades.

- Static single page (`index.html`), deployed on Vercel. There is no build step.
- Supabase handles storage and live updates.
- There are no accounts. Each browser gets an anonymous Supabase identity that it remembers.
  - **New person:** needs an invite code from someone already in a group (people can't sign up without one). They enter a display name, a 4-digit PIN and the code, and get a personal ID such as `LISA-7K2`.
  - **New device:** enter the personal ID and PIN. Five wrong PINs lock that ID for 15 minutes. Personal IDs are visible only to their owner.
  - **"Not you?"** unlinks only this device.
- **Groups:** a person can be in many groups. You see the collections of anyone you share at least one group with. Trades cover all your groups, and you can filter by group. Each member has their own invite code for each group (`/?invite=code` pre-fills it). The person who created a group can rename it, remove people, and reset its invite codes.

Requires **Authentication → Sign In / Providers → Allow anonymous sign-ins** to be on in Supabase.

## Tables
- `members`: display name and personal ID (only the owner can read the ID, via `my_profile()`)
- `member_secrets`: bcrypt PIN hashes and the lockout counter (no client access)
- `devices`: links anonymous auth users to members
- `groups`, `group_members`: who is in which group, and who invited them
- `invites`: personal invite codes per member per group (no direct client access)
- `sets`: shared checklists, visible to every member (`cards` is a JSON array of `{n, name, s?, d?, v?}`)
- `inventory`: one row per member per set

## Admin (Supabase SQL editor)

    -- reset someone's PIN to 0000 (look them up by personal ID)
    update member_secrets set pin_hash = extensions.crypt('0000', extensions.gen_salt('bf')), failed_attempts = 0, locked_until = null
    where member_id = (select id from members where personal_id = 'LISA-7K2');

    -- find a forgotten personal ID
    select display_name, personal_id from members where display_name ilike '%name%';

## Ready-made checklists
`presets/turbo-attax-2026.json` holds all 413 cards of 2026 Topps Turbo Attax, each with a section (`s`) and optional details (`d`). It was built by `data/build_tta2026.py`. Add a preset to `PRESETS` in `index.html` to offer it in the app.

## Import ticks from a photo
The `read-checklist` Supabase Edge Function (source in `supabase/functions/`) sends the photos to Claude, which reads which boxes are ticked. Members then review the list before anything is marked. It requires an `ANTHROPIC_API_KEY` secret: in Supabase, go to Edge Functions → Secrets.
