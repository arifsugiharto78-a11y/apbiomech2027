# APBiomech 2027 development guidance

- Static Astro website. Keep all pages pre-rendered; no SSR or payment processing. The owner authorized the participant registration form and separate Google Apps Script/private Sheets backend templates on November 25, 2026. Keep DEMO active; do not collect real participants or activate LIVE without explicit committee authorization.
- Conference facts and external portal URLs belong in `src/data/conference.json`. Use null for unconfirmed details. Never fabricate people, logos, prices, deadlines, sponsorship, or venue information.
- User-requested planning estimates are permitted when clearly labelled. Store estimates separately from approved fee/date fields, retain source URLs and currency, and document the adjustment method. Do not infer tax rules or membership discounts from the previous conference.
- The official banner must remain intact. `npm run build` creates WebP without modifying the supplied PNG. Never substitute another banner or crop embedded text or logos.
- The user explicitly approved a separate conference-name variant: `apbiomech2027-hero-updated.png`. It reads `14th APBiomech`; the original supplied PNG is retained. APAB is the association only. Preserve both assets and their documented provenance.
- The owner requested ITB-only host branding on November 26, 2026. Use the supplied ITB seal for the host institution, omit the combined FTMD ITB logo, and write the full faculty name without its acronym. The active `apbiomech2027-hero-itb.png` is a separate authorized variant removing the FTMD wordmark; retain the earlier banner assets as provenance.
- Only publish approved profiles and content. Keep proposed topics clearly labelled until approved.
- All internal URLs must use `withBase` from `src/utils/url.ts`. Test `/apbiomech2027/` and `/`.
- Maintain accessible native controls, visible focus, semantic headings, keyboard dropdowns, and reduced-motion support. Use minimal client JavaScript.
- Before handoff: `npm run check`, `npm test`, `npm run build`, `npm run verify`; inspect desktop and mobile layouts when a browser is available.
- Keep `launchStatus: "development"`, noindex, and preview labelling until committee approval. No CNAME, domain purchase, account setup, or public deployment without authorization.
- Maintain `README.md`, `WEBSITE_MAINTENANCE.md`, and `DOMAIN_MIGRATION.md` when configuration or content workflows change.

- The November 30 review, applied December 2, supersedes the earlier name label: formal `The 14th Asian-Pacific Conference on Biomechanics (APBiomech 2027)`, compact `APBiomech 2027`. The separately authorized `apbiomech2027-hero-reviewed.png` is active; retain all earlier banners.
- Registration opens January 2027, with no exact day/time. Store the month as `2027-01`; never assume January 1 or enable LIVE automatically. Regular participant fees include gala dinner admission, Student fees exclude it, for international and Indonesian participants in both periods. Accompanying-person access and separate student dinner tickets remain unknown.
- Official theme, final abstract template from Nada, and edition logo are still pending in the review. Keep explicit pending notices, preserve proposed topic labels, and do not invent or activate these assets.

- The December 9 v2 review supersedes earlier name and schedule directions: formal The 14th Asian-Pacific Conference on Biomechanics; compact AP Biomech 2027 (with a space). The active hero is responsive HTML over apbiomech2027-hero-background.png; keep Conference on Biomechanics on one desktop line and retain prior artwork.
- Chair name: Professor Andi Isra Mahyuddin only, with no additional qualifications. Signature closes On behalf of the Local Organizing Committee.
- January 18 registration opening remains proposed; keep date null and estimatedDate populated until approval. June 23 acceptance notifications are supplied as instructed. The December 15 review removes the September presenter closing and July full-keynote milestones. Preserve chronological order, retained dates and DEMO safeguards.
- The Intelligent, Innovative, and Inclusive Future theme remains proposed (topics.theme is null); display its full proposed wording with the pending status. Award categories and certificate/plaque recognition remain proposed. No fellowship information is to be displayed. Yamaguchi Medal follows APAB rules.

- Keep the shared header’s full conference name on one line on every page. Header.astro renders conference.name once as conference-header-title; the header grid gives it a full row on small screens. Keep the mobile sizing rules so it fits without clipping.

- The owner requires original APAB and ITB files as separate image elements, never merged into the background photo. Active sources are apab-original.png and itb-original.svg, copied byte-for-byte from the supplied content package. The ITB source was named .png but contains SVG; only its extension changed. Hero.astro clips the legacy bottom strip out of the visible artwork and renders a separate white branding/date band. Preserve original logo pixels and SVG paths.

- The December 15 review supersedes earlier schedule/time-zone guidance. All deadlines are at 23:59 WITA (UTC+8), including abstract submission and registration deadlines. planning.json is the shared policy (Asia/Makassar). If an external portal uses WIB, configure 22:59 WIB on the same date and verify at activation. No portal is currently configured, so do not claim cutoff enforcement.
- SubmissionGuidelines.astro contains the supplied five-section English draft. Keep the acceptance date at June 23, 2027. The deleted presenter deadline must not be referenced; accepted authors still need to register. Final template, word limits, talk/discussion durations and poster dimensions remain pending. Do not import unapproved 2025 rules; the referenced appendix was absent from the supplied December 15 document.
- Breadcrumb links and current-page spans share vertical padding and flex alignment; preserve readable wrapping on narrow screens.

- The December 16 poster uses the website's shared facts through scripts/poster-facts.mjs, with the owner-selected officialDomain as its printed address and QR destination. Keep the proposed-theme status until approved. Run scripts/create-poster.py after relevant conference/theme/logo/photo edits, inspect its render, and commit the reviewed public exports plus src/generated/poster.json. Build verifies these facts and hashes before publication. Domain activation is not part of poster publication.

- The owner subsequently selected AP Biomech2027updated.pdf as the poster design base. Preserve its temple photo, introduction and nine topic panels. Regeneration now requires --source pointing to the local reference PDF; source filename/hash are recorded without publishing the original. The updated name, theme/status, venue, URL/QR and original APAB/ITB marks are the bounded revision areas.
