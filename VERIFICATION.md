# Verification and handoff

Reviewed November 25, 2026. Status: committee demonstration published through the owner-authorized personal GitHub repository. The official domain remains inactive. See GitHub Actions for deployment status and the final handoff report for live verification.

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
