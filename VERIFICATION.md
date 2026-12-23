# Verification and handoff

Current status, December 16, 2026: the official site is live at https://apbiomech2027.org/ on Cloudflare. The GitHub demonstration is retained. The dated sections below record earlier checks; the final deployment section supersedes their historical domain and approval status.

## Passed

- Astro/TypeScript diagnostics: **38 files, 0 errors, 0 warnings, 0 hints**.
- **8 automated tests**: Bali midnight countdown target; upcoming/live/ended boundaries; project/apex URL helpers; HTTPS-only external portal destinations; approved-profile and asset requirements; programme/date/fee data validity; 2025 lead-time preservation; separation of fee estimates and confirmed fees.
- Static production build: **41 HTML pages**, covering all primary and dropdown navigation destinations, announcement detail, legal-status pages, and custom 404.
- Build scan with `/apbiomech2027/`: internal navigation, document/image/CSS targets, CSS font URLs, anchors, one H1 per page, English language metadata, preview noindex, sitemap coverage, and custom 404.
- Production-equivalent build with `SITE_URL=https://apbiomech2027.org` and `BASE_PATH=/`: 41-page link/asset/metadata scan passed. This did not publish or configure the domain. Final local build restored the default GitHub preview configuration.
- Browser: desktop visual inspection at 1440px; tablet homepage layout at 768px with two-column quick access and no horizontal overflow; 390px programme layout with no horizontal overflow.
- Browser interactions: About dropdown ArrowDown focuses the first item; Escape closes it and restores toggle focus; mobile hamburger and Registration dropdown reach Registration Portal; Day 3 selects the November 18 preparation state; unavailable CMT, registration, and document actions remain disabled.
- No console errors or warnings were reported on the inspected homepage and abstract pages.

## Limits and remaining inputs

- The original banner and three supplied logo files are now installed. The PNG is preserved unchanged, with a build-generated WebP. Separate destination and venue photographs are not included; no unapproved stock photography was added.
- Nusa Dua Beach Hotel & Spa is the user-selected venue. Fee and deadline estimates are explicitly provisional, with source links and the adjustment method visible. Actual 2027 fees, billing currency, tax treatment, deadlines, meeting-room allocation, room rates, profiles, programme, contact, policies, documents, and portals remain pending approval.
- Updated desktop (1440px) and phone (390px) screenshots were inspected with the official artwork. All three header logos load; the mobile banner renders at 375 × 222 pixels with its full composition and a separate readable date/location line. The phone page has no horizontal overflow. Browser checks confirmed the reference fee amounts, a disabled registration button, the official venue link, and no console errors.
- Lighthouse was not run; no score is claimed. Repeat accessibility, performance, visual review, and production smoke checks after official assets and content arrive.
- CMT, external registration/payment, and official-domain DNS remain unconfigured. GitHub Pages HTTPS and Actions deployment are used only for the authorized committee demonstration.
- Direct reference-site and subpage requests returned gateway errors. Search-indexed reference content was reviewed for structure only.

## Run and publish

Use Node.js 24 with npm. From the repository root, run `npm ci` then `npm run dev`. Visit the printed `/apbiomech2027/` URL. Run the checks documented in `README.md` before any update.

When authorized, put this directory's contents at the root of the `apbiomech2027` GitHub repository, enable Pages with GitHub Actions, and push to `main`. The included workflow checks, builds, uploads, and deploys. Keep the development/noindex status until official launch approval. Full instructions are in `README.md`, `WEBSITE_MAINTENANCE.md`, and `DOMAIN_MIGRATION.md`.

## November 24 update provenance

- Venue: [official hotel website](https://www.nusaduahotel.com/), selected by the user.
- Fee benchmark and most deadlines: [2025 registration page](https://www.apbiomec2025.auckland.ac.nz/registration/), using the search-indexed content because direct fetches returned gateway errors.
- Acceptance notification and author registration: [2025 submissions page](https://www.apbiomec2025.auckland.ac.nz/submissions/), likewise indexed.
- Shift method: retain the interval before the conference start (November 18, 2025 → November 16, 2027). Approximate mid-August remains approximate. Use July 30 from the registration table/key dates when resolving the source’s conflicting early-bird date.
- File-copy verification compares source and destination SHA-256 values for all four supplied branding assets.

## December 15, 2026 revision validation

- Astro check: 54 files, no errors, warnings or hints. All 23 automated tests pass, including the WITA cutoff conversion to 22:59 WIB and removal of withdrawn milestones.
- Static builds and link/asset scans pass for both the project base and root deployment: 38 HTML pages. The final build uses the existing GitHub Pages project base.
- Browser review: desktop 1440 px, tablet 768 px, phone 390 px and narrow 320 px. No horizontal page overflow; matching breadcrumb text box heights and top positions on shared rows, with natural wrapping for longer mobile trails. The full shared header remains a single line.
- The guidelines show five sections, a three-item submission checklist, June 23 acceptance notification and the shared 23:59 WITA notice. Mobile navigation opens, expands Abstract Submission and reaches Submission Guidelines.
- Registration remains DEMO and the CMT URL remains unset. External cutoff configuration and boundary checks cannot be verified until those portals are supplied; the required 23:59 WITA / 22:59 WIB setup is documented. No unapproved 2025 word limits, talk durations or poster dimensions were adopted.

## December 16, 2026 conference poster

- A3 portrait PDF: 297 x 420 mm, one page, embedded Inter regular/semibold/bold fonts, text matched to current conference facts and theme status, and clickable website links.
- JPEG: 3508 x 4961 pixels with 300 x 300 dpi metadata. QR code independently decoded to https://apbiomech2027.org, selected by the owner for the poster. The source PDF was rendered with Poppler and its entire page visually inspected after the final typography adjustment.
- Original APAB and ITB logos are separate from the venue photo; ITB SVG source unchanged. The PDF/JPEG both show Nusa Dua Beach Hotel & Spa - Handwritten Collection, 16-19 November 2027, and the website's full proposed theme with its pending status.
- Astro check: 57 files, no errors, warnings or hints. All 23 existing tests pass. Poster source facts, asset hashes and export hashes pass verification; builds block stale poster facts.
- Homepage poster downloads reviewed at desktop 1440 px and phone 390 px: no horizontal overflow, single-column phone card and approximately 50 px high download buttons. Browser PDF download succeeded. Public downloads are the reviewed exports; local delivery and temporary render folders are excluded from Git/publication inventory.

## Updated owner-reference poster (December 16, 2026)

The active poster is now based on AP Biomech2027updated.pdf, as subsequently requested by the owner. The original temple photo, introduction, icons and nine topic panels are retained. Selected name fields, theme/status, institution marks, venue, website and QR code are revised. The FTMD wordmark is removed under the standing ITB-only instruction. The old location underline was removed to keep the venue text clear. Export checks also require all nine topic headings to survive and the superseded uppercase conference label to be absent from searchable text.

## Latest poster status and logo correction

The regenerated PDF page text contains neither the theme heading nor pending-approval wording, and contains no separately typeset university or faculty text. The reference APAB / ITB / FTMD logo image streams were compared with the exported PDF and match exactly. The final single-page poster was rendered and visually inspected; QR decoding, clickable PDF website links, conference facts and all nine topic headings passed export validation.

## Confirmed-content release and Cloudflare preparation

- Owner confirmed populated content on December 16, 2026. Confirmed timetable values, USD international fees, theme/topics, welcome and award categories render without proposal labels. Missing data remains explicitly forthcoming; registration is DEMO.
- Astro check and all 23 tests passed. Both production-domain and GitHub preview builds are verified separately. The Cloudflare release contains 39 HTML pages; the ZIP contains 137 static files. Canonicals, Open Graph URLs, Event metadata, links, sitemap and robots use the official root domain. Production preview banners are absent and indexing metadata is index/follow.
- Browser checks at 1440 px and 390 px: no horizontal page overflow, correctly labelled confirmed fees and dates, nine topics and full theme without pending notices. The phone fee table scrolls inside its own region. Original website logos load; the full conference header stays on one line.
- The poster was regenerated to match the confirmed topic status and its complete rendered page inspected; QR and PDF content validation passed.
- Initial DNS checks returned Cloudflare nameservers with no website answer. The deployment section below records the subsequent authenticated migration.

## Official Cloudflare deployment, December 16, 2026

- Created static Worker apbiomech2027 through the supplied authenticated personal dashboard; no existing Workers or Pages projects were present. Version 32bd1577 is 100% Ready, deployed at 07:07:47 UTC from the verified release built at GitHub commit d605edd89083f97d199f67a3a8bd7f1afe520e29.
- Verified the workers.dev site before binding apbiomech2027.org through the existing zone. The official homepage loads over HTTPS with its correct canonical, index/follow metadata, no preview banner, and no broken images.
- Universal SSL is active. Enabled Always Use HTTPS and independently verified HTTP 301 to the HTTPS apex. No www binding or new GitHub access grant was added.
- At 07:13 UTC, HTTP checks fetched all 137 release files: 39 HTML pages and 98 assets. Every response matched the packaged SHA-256 content, including PDF/JPEG poster downloads, fonts, scripts, sitemap and robots. Zero errors. A nonexistent nested route returns status 404 and the conference custom error page.
- Default GitHub preview remains published through its existing Actions workflow. Official Cloudflare updates currently require a verified static upload; Git integration is not configured. See DOMAIN_MIGRATION.md.
- Registration remains DEMO, with no live participant collection or payment processing.

## December 17 MoM revision, applied December 23, 2026

- Read AP_Biomech_2027_Daftar_Revisi_Website_20261217.docx. All four requested revisions are applied: venue suffix removed, navigation spacing corrected, Poster at a Glance closing withdrawn, and the exact eleven topics published through shared data.
- Astro check: 60 files, zero errors/warnings/hints. All 23 tests pass, including the withdrawn milestone check. GitHub build and static link/asset/metadata scans pass for 39 pages; publication inventory contains no private office documents or detected credentials.
- Browser checks: 1200px and 1440px desktop, 768px tablet and 390px phone. No horizontal overflow. Desktop items no longer shrink under their labels; gaps measure 10px at 1200px and 14.8px at 1440px. ArrowDown opens the programme menu and focuses its first link; Escape closes it and restores toggle focus. The mobile topic page shows all eleven supplied headings and the shared conference name stays on one line.
- Regenerated A3 PDF, 3508 x 4961 JPEG and thumbnail. All eleven exact headings and venue/name/date/theme text pass extraction checks, withdrawn topic names and venue suffix are absent, website QR independently decodes correctly, and the full Poppler-rendered page was visually inspected. The original reference photo, introduction and logo strip are retained; the topic grid now uses eleven numbered panels. posterFacts includes topic data to prevent stale downloads.
- Published GitHub commit 840f2bbf78efc6ffd3a59751f5c240e94ccaf308; Actions run 51270567017 passed. Updated the existing Cloudflare Worker through static upload, version 1bd61f9f, 100% Ready at 06:56:03 UTC. At 06:56:55 UTC all 137 official-site responses matched the verified release bytes, including posters; custom 404 and HTTP-to-HTTPS 301 passed with zero errors. Live browser checks confirmed all four revisions. Default local dist was restored to the separate GitHub profile after packaging.
