# F1 Card Swap

A small shared tracker for Formula 1 trading cards. Each friend logs how many of each card they have. The page then matches one person's spares against another's missing cards to suggest trades.

- Static single page (`index.html`), deployed on Vercel. There is no build step.
- Supabase handles storage, sign-in (email + password) and live updates.
- New members need the group's join code. It is stored in the `app_config` table, which only the Supabase dashboard can read.

## Tables
- `profiles`: one row per member, with their display name
- `sets`: shared checklists (`cards` is a JSON array of `{n, name, v?}`)
- `inventory`: one row per member per set (`counts` maps card keys to quantities)

Row-level security lets every member read everything, and lets each person write only their own inventory.

To change the join code, run this in the Supabase SQL editor:

    update app_config set join_code = 'new-code' where id = 1;
