# La Rossa Dolci: Shopify build handoff

Client: Mandy Carpitella · Agency: ninety two · Built Dec 15, 2026

## What is in this folder
| Path | What it is |
|---|---|
| `brand/logos/` | Badge and wordmark as clean vector SVG, plus transparent PNGs (wordmark in red, white, black) |
| `brand/la-rossa-dolci-brand-sheet.pdf / .png / .html` | One-page brand sheet: logo, palette, two typefaces, voice |
| `theme/` | Custom Shopify theme (Online Store 2.0, no dependencies). Upload as a zip or push with Shopify CLI |
| `tools/products.json` | 3 products (boxes, trays, gifts) with variants and prices, ready for the `productSet` mutation |
| `tools/build_preview.py` | Rebuilds the static design preview in `preview/` from the same CSS |
| `preview/`, `preview-hub.html` | Static design preview (published privately as a Claude artifact) |

## Design decisions
- Concept: a Nonna's-kitchen pasticceria, built from her inspiration. Lace doily (Alati) as the signature graphic (`theme/assets/doily.svg`, made by `tools/make_doily.py`), oval and label signage (Giuliani, Baratti & Milano, La Poesia) for headings and the menu card, red-and-cream box lids (COUCOU, L'Appartement 4F) as product tiles until real photos arrive, and a tilted family photo album for the story.
- Navigation: centered masthead with a sticky nav bar that gains a small logo on scroll. On phones it opens a full-screen red menu in script.
- Motion is gentle (slow doily spin, cookie ticker, fade-ins) and switches off for visitors who prefer reduced motion.
- Italian accents ("I nostri dolci", "Il Nostro Menù", "Come ordinare", "La nostra storia") are decorative headings, each with an English line beside it.
- Colors: exactly her four: #C4091A, #FFFFFF, #FDEAE6, #000000.
- Type: **Pinyon Script** (accents, tagline) + **Cormorant Garamond** (everything else). Pinyon is on her own inspiration sheet and pairs with the structured serif she already uses. Both are free on Google Fonts. Swap in `theme/layout/theme.liquid` and the top of `larossa.css`.
- Menu is exactly her new 8 items. Dropped from the old preview: Coffee Cookie Twists, Cherry Almond, Pumpkin Biscotti.

## Order flow (all built into the theme)
- One cart holds boxes, trays and gifts together.
- Each box/tray/gift line takes optional "Favorites" (8 checkboxes) and "Notes" as line-item properties.
- Cart page collects, as order attributes: **Pickup date** (browser blocks anything under 7 days out), **Pickup window** (Morning/Evening), **Pickup location** (Greece/Pittsford). No street addresses anywhere.
- Pickup-only: do not set up shipping rates or delivery. Under Settings > Shipping and delivery, enable local pickup only.

## Shopify admin steps (Gino, signed in as Mandy's staff or owner)
1. Create the theme: upload `theme/` zipped (Online Store > Themes > Add theme > Upload zip). Do NOT publish before Mandy approves.
2. Products: create from `tools/products.json`; add them to a collection with handle `all` (automatic) or choose a "Cookies" collection in the Shop cards section.
3. Payments: Shopify Payments (card, Apple Pay). Add a manual payment method "Cash at pickup" under Settings > Payments > Manual payment methods.
4. Notifications: add `{{ attributes['Pickup date'] }}`, window and location to the order confirmation email template (Settings > Notifications) and the staff new-order email, so Mandy sees them.
5. Local pickup locations: add two, named only "Greece" and "Pittsford". Leave the address fields to a business address she is comfortable with, or use the Shopify-required business address only in admin (never in the theme).
6. Password: keep the storefront password on (Online Store > Preferences). The theme ships a branded password page.
7. Domain: see "Domain" below. Do not connect until Gino confirms Mandy approved.
8. After launch: have Mandy change her GoDaddy and Shopify passwords.

## Domain (do not skip)
- Her logins are in the Dec 13 email attachment, not in this folder. Gino signs in himself.
- In GoDaddy first: note what the domain currently serves (A record, CNAME `www`, forwarding, email MX records). Keep MX/TXT records for her email.
- Only after Mandy's OK: in Shopify add the domain, then in GoDaddy set A `@` to `23.227.38.65` and CNAME `www` to `shops.myshopify.com`. Remove only the old A/CNAME that serve the website.

## Limits and known gaps
- The 7-day minimum is enforced in the browser only. A stricter guarantee needs a Shopify Function or an app. Mandy still confirms every order by email.
- Daily/weekly order limit: not built (Mandy has not answered). Options when she does: inventory counts per day, an order-limit app, or a manual "sold out" toggle.
- Product photos are placeholders ("Photo coming soon" tiles). The family photos are used in Our Story only.
- Badge SVG is an automatic trace of the ChatGPT-made PNG. Edges are slightly soft up close and the small ticks of the outer ring are simplified. If she has the original high-res or vector source, retrace from that.
- The Cantucci line says "or without gluten" exactly as on her menu. Confirm what she means before it reads as a gluten-free claim.
