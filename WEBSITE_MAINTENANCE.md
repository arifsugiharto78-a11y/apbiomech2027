# Website maintenance

Readability sizing is centralized in `src/styles/readability.css`, loaded after the original design styles. The owner requested a smaller, balanced reading scale: body text 16 px, lead text 18 px, controls and secondary links 15 px, and supporting labels 14 px at default browser settings. Form labels and inputs are 16 px, including on phones. Main headings scale from 30 to 40 px; section headings from 26 to 36 px. The compact header retains its 28 px wordmark, 13 px subtitle and 13–14 px desktop navigation. All top-level links stay visible from 768 px, wrapping on tablets as needed; narrower phones use the hamburger with 15 px links and 44 px submenu buttons. Sizes use rem units so browser text preferences continue to work. The phone header scrolls with the page to leave more room for reading.

All paths below are relative to the repository root. Edit JSON with double quotes, no comments, and no trailing commas. Use `null` for unconfirmed values. Commit only committee-approved public information. The website is static; changes appear after a new build/deployment.

## 1. Update central conference information

Edit `src/data/conference.json`. This controls the name, dates, Bali time zone, location, host, faculty, association, contact email, domain, preview URL, portal URLs, launch status, welcome paragraphs, document paths, logos, and photography.

- `email`: approved secretariat email or `null`; the header, contact page, and footer update together.
- `socialMedia`: approved objects with `label` and HTTPS `url`.
- `welcome`: three editable paragraphs; preserve committee approval.
- `launchStatus`: keep `"development"` until an official launch is approved. `"official"` removes preview labelling and changes robots/indexing. This is separate from deployment authorization.
- `githubPreviewUrl`: actual GitHub Pages URL after the repository owner is known.

Do not change `officialDomain` to claim ownership or activate DNS. It records the future intended domain only.

## 2. Add an announcement

Create `src/content/announcements/your-announcement-slug.md`. The filename becomes its URL. Example structure (replace every bracketed field with approved information):

```md
---
title: "[Approved announcement title]"
date: "2027-01-15"
category: "Programme update"
summary: "[Approved short summary]"
approved: false
---

[Approved announcement text.]
```

The date above is an example, not a conference deadline. Categories can include call for abstracts, registration, speaker announcements, deadline extensions, programme updates, and sponsorship. Change `approved` to `true` only when ready to publish. Unapproved announcements generate no page and do not appear in listings. Announcements sort newest first. The homepage shows up to three. Remove or replace the existing website-preview notice at official launch.

## 3. Modify important dates

Edit `src/data/dates.json`. The approved `date` field remains null until committee approval. Provisional values live in separate `estimatedDate` or `estimatedLabel` fields, with their 2025 `referenceDate`. The method and source links are in `src/data/planning.json`. Replace `date: null` with an approved `YYYY-MM-DD` date or ISO timestamp to supersede an estimate; confirmed dates are displayed without the Estimated badge. Clear the estimate fields if no longer needed. The approximate programme milestone uses only a label, never a fabricated exact day. Dates are displayed in `Asia/Makassar`.

The final conference row reads the date label from central configuration rather than using its own date. If conference dates change, update `conference.json` and the explicit programme-day list in `programme.json` together.

## 4. Add committee members

Edit `src/data/committee.json`. It begins as an empty array. Example record schema:

```json
[
  {
    "name": "[Approved full name]",
    "position": "[Approved academic position]",
    "institution": "[Approved institution]",
    "country": "[Country]",
    "image": "images/committee/approved-member.jpg",
    "role": "Conference Chair",
    "biography": "[Approved short biography]",
    "approved": false
  }
]
```

Upload the actual photograph first, then set `approved: true`. Set `image: null` when no approved photograph is available. Supported roles: `Conference Chair`, `Co-Chair`, `Organizing Committee`, `International Scientific Committee`, `Local Scientific Committee`, `Advisory Committee`, and `Conference Secretariat`. Scientific committee roles appear on the Scientific Committee page; the other roles appear on the Organizing Committee page.

## 5. Add keynote or invited speakers

Edit `src/data/speakers.json`:

```json
[
  {
    "name": "[Approved full name]",
    "title": "[Approved academic title]",
    "institution": "[Institution]",
    "country": "[Country]",
    "image": "images/speakers/approved-speaker.jpg",
    "category": "keynote",
    "talk": "[Approved presentation title]",
    "biography": "[Approved short biography]",
    "approved": false
  }
]
```

Use `category: "keynote"` or `"invited"`. Set `approved: true` after approval. Approved speakers appear on the homepage and in their respective listings. Biography text is displayed with a native keyboard-accessible disclosure.

## 6. Upload photographs and official logos

Put photographs in `public/images/speakers/` or `public/images/committee/`. Use concise lowercase filenames without spaces. Use rights-cleared images, ideally compressed JPEG or WebP, with adequate resolution. Paths in JSON start with `images/`, without `public/` or a leading slash. For portraits, provide a square-friendly image; cards use a square crop. This does not apply to the official banner, which is never cropped.

The active supplied logos are APAB, ITB, and Masyarakat Biomekanika Indonesia. Per the owner's November 26, 2026 instruction, use the standalone ITB logo as `kind: "host"`; do not display the combined FTMD ITB logo. Write “Faculty of Mechanical and Aerospace Engineering” without its acronym. Earlier branding assets remain for provenance. The active banner is `apbiomech2027-hero-itb.png`, with its edit recorded in `public/images/branding/BANNER_UPDATE.md`. Use supplied logo files without redrawing their marks. Put files in `public/images/branding/`, then add to `conference.json`:

```json
"logos": [
  { "name": "[Official institution name]", "image": "images/branding/official-logo.png" }
]
```

Do not redraw institutional marks or use a wordmark as a substitute official logo. The header uses text identities while files are unavailable.

For Bali photographs, use `public/images/bali/` and add records to `baliPhotos` in `conference.json` with `image`, descriptive `alt`, and `credit`. Only approved photographs are rendered; no stock-image placeholders are included.

## 7. Upload the abstract template and other documents

Put approved files in `public/documents/`. In `conference.json`, set:

```json
"abstractTemplate": "documents/apbiomech2027-abstract-template.docx",
"sponsorshipProspectus": "documents/apbiomech2027-sponsorship-prospectus.pdf",
"programmeDownload": "documents/apbiomech2027-programme.pdf"
```

These are target-path examples, not files included in this preview. Only use paths for files actually uploaded. Download buttons remain disabled when a path is null or the file does not exist. Never use the previous conference's template as the official 2027 template.

Update `src/data/pages.ts` with approved abstract word limits, formatting, review criteria, presentation duration, poster size, and acceptance instructions. Do not infer these from previous events.

## 8. Update registration fees

Edit src/data/registration.json. International estimates are stored in estimatedEarlyBird and estimatedRegular and displayed directly in planningCurrency (USD). Keep approved fee fields and currency null until approved. Indonesian and accompanying-person estimates remain null. The benchmark records the supplied 2027 draft; previousPlanningReference preserves the superseded NZD/IDR planning context without applying that conversion.

Update the accompanying introductions, inclusions, taxes, eligibility, payment information, and cancellation policy in `src/data/pages.ts`. Do not activate registration until the service, privacy terms, fees, and policies are approved.

## 9. Activate Microsoft CMT submission

In `src/data/conference.json`, set `cmtUrl` to the exact committee-approved HTTPS conference portal and `submissionOpen` to `true`. Both are required. The site links out in a new tab and does not store abstract data. Set the flag back to `false` to close the action. Update approved guidelines, deadlines, the abstract template, and an announcement in the same change.

## 10. Activate registration

Participant form usability is maintained in the existing RegistrationForm/RegistrationField components and registration-form.css: centered 900 px panel, 32 px desktop/16 px phone padding, two columns above 700 px, single column below, 48 px standard controls, and 8 px borders. Hints follow the controls so paired input boxes align. Email, institution and department span both columns. Participation uses native radios; presenter and student sections remain conditional. Country/region dropdown values use CLDR codes and status choices come from the shared core. Re-run prepare:registration after changing shared options. DEMO keeps autofill off to discourage real details; approved TEST/LIVE uses field-specific name, country, phone and institution autofill. The acknowledgment displays Pending Payment with no payment request.

The owner-authorized participant form now lives at `registration/portal/`. Configure it in `src/data/registration-system.json`; keep DEMO active by default. The legacy `registrationUrl` and `registrationOpen` flags do not activate this form. Follow `REGISTRATION_SYSTEM.md` and `GOOGLE_APPS_SCRIPT_SETUP.md` for the separate private TEST backend, shared validation build, acknowledgment email and LIVE approval guards. Use the selected personal Google account; do not substitute the connected university account. No API secrets, participant rows or database identifiers belong in GitHub. The committee must explicitly approve LIVE collection and privacy/terms before activation. Payment is independently disabled.

## 11. Add sponsors and exhibitors

Upload approved artwork under `public/images/sponsors/` and edit `src/data/sponsors.json`:

```json
[
  {
    "name": "[Approved sponsor]",
    "category": "Gold",
    "image": "images/sponsors/approved-sponsor.png",
    "url": "https://example.com/",
    "approved": false
  }
]
```

Replace the illustrative external URL. Set `approved: true` only after approval. Supported categories are exactly `Supporting institutions`, `Platinum`, `Gold`, `Silver`, and `Exhibitors`. Empty categories are hidden. Sponsors appear on the homepage and Sponsors and Exhibitors page. Institutional host and association areas remain separate.

## 12. Update scientific topics and programme

Edit `src/data/topics.json`. Keep `approved: false` while topics are proposed; change it only after approval. Add or replace strings in `items`.

Edit `src/data/programme.json`. `days` defines date buttons. `sessionTypes` documents expected categories. Add approved records to `entries` using this schema:

```json
{
  "id": "[unique-session-id]",
  "date": "2027-11-16",
  "time": "09:00",
  "endTime": "10:00",
  "title": "[Approved session title]",
  "type": "Keynote lecture",
  "topic": "Computational biomechanics",
  "location": "[Confirmed room]",
  "speakers": ["[Approved speaker name]"],
  "approved": false
}
```

The times are schema examples, not announced sessions. Set each approved record to `approved: true` and then `published: true` at the top of the file to display the schedule. Date, type, and topic filters activate when published entries exist. Times are Bali local time. Keep entries in chronological order. Topic strings should match `topics.json`. Pending schedules retain a clearly labelled preparation message.

## 13. Replace the official homepage banner

The original user-supplied banner is retained. The active user-approved name variant is controlled by `banner` in `src/data/conference.json`, currently `public/images/branding/apbiomech2027-hero-updated.png`. To switch to another approved file, upload it and update that configuration path. The retained original is:

`public/images/branding/apbiomech2027-hero.png`

Run `npm run build`. This retains the original PNG, creates a quality-92 WebP, and updates `src/generated/assets.json` automatically. The hero switches from the labelled text preview to the complete official banner. The image has intrinsic dimensions, keeps its aspect ratio, uses no text overlays, and shows separate date/location text on phones. A visually hidden H1 preserves accessibility. Do not crop, recompose, edit, or replace the official art.

## 14. Publish a content update through GitHub

1. Obtain committee approval for the content and permission to publish.
2. In GitHub, open the relevant file and use the pencil icon, or use **Add file → Upload files** for approved media.
3. Preserve JSON/Markdown formatting. Describe the change in the commit message. Prefer a branch and pull request for review; merge to `main` after approval.
4. The Actions workflow runs `npm ci`, type checking, tests, build, and link checks. It deploys automatically after a successful push to `main` once Pages is enabled.
5. Inspect the completed workflow and published site. Test the edited content, phone view, keyboard navigation, downloads, and external actions.

For local editing, use the commands in `README.md`. A failed validation prevents the deployment job. To undo an incorrect update, revert its commit and allow the workflow to publish the correction. Do not delete the repository or change domain settings as a rollback.

## 15. Launch review

Before replacing `development` with `official`, confirm the original banner and logos, all committee-approved facts and policies, accessible media, portal URLs, document files, contact details, and final hosting configuration. Update preview wording throughout content. Preview noindex is not authentication or privacy protection. Domain activation is a separate authorized operation described in `DOMAIN_MIGRATION.md`.

## Venue information

The selected venue is configured in `src/data/conference.json` under `venue` (`name`, `shortName`, `url`, and `address`). Update it there so the homepage, venue cards, FAQ, and Event structured data remain consistent. The present name and address are based on the user-selected [official hotel website](https://www.nusaduahotel.com/). Conference room rates, room blocks, meeting-room allocation, and transport arrangements remain unconfirmed.

## Committee demonstration notice

The exact review notice is stored in `conference.json` under `preview.message`, with `preview.enabled: true`. Keep it enabled during committee evaluation. Set `launchStatus` to `official` only after launch approval; this removes the review notification and preview indexing restrictions. Changing the banner message alone does not change access controls or indexing. See `DEMONSTRATION_DEPLOYMENT.md` for the personal-account Pages setup and sharing instructions.

## Conference name and APAB introduction

Keep the full conference title and short display name separate from the APAB association name. The short conference label is `AP Biomech 2027`. The current hero background is `public/images/branding/apbiomech2027-hero-background.png`, with title text controlled by Hero.astro and conference.heroTitleLines; the original remains alongside it. `conference.json` controls the active `banner` and records `bannerOriginal`. Do not replace either without an approved asset. The supplied APAB text, author attribution, and official link are in `src/data/association.json`; `Association.astro` renders the full introduction and homepage summary.

The active provisional timetable is in dates.json and planning.json, selected from 05-important-dates.md. Do not regenerate it from 2025 lead times. The December 15 review sets all deadlines to 23:59 WITA (UTC+8), the same Bali time zone used by the countdown. Changes in the local editorial source folder are not imported automatically; update the normalized JSON and page content after review.

## Supplied content and imagery

The local APBiomech2027-Website-Content folder is an editorial inbox excluded from Git publication. Preserve the originals. Publish reviewed text through src/data and optimized assets through public/images. welcome.json controls the chair message and photo; conference.json includes venue.photos, baliPhotos and active logos. See CONTENT_IMPORT_REVIEW.md for decisions and withheld drafts. Never commit working documents with review comments or internal notes as public downloads.

## November 30 review decisions (applied December 2, 2026)

- REV-01: Use `The 14th Asian-Pacific Conference on Biomechanics (APBiomech 2027)` as the formal identity and `APBiomech 2027` for compact labels. Historical mentions of the APBiomech series remain unchanged. The active banner is a new text-edit variant; previous assets remain intact.
- REV-02: Secretariat footer order is faculty, then university. Host institution cards still identify ITB as the university.
- REV-03: `registration-open` in dates.json uses `month: "2027-01"`, with exact date and estimate fields null. Render it as January 2027 with `<time datetime="2027-01">`. Do not populate January 1. Abstract submission opening remains February 22, 2027 (provisional). The shared schedule utility supplies the registration opening notice. DEMO remains active until the system is ready and separately authorized.
- REV-04: ConferenceTheme.astro renders the explicit pending status on Home, About, and directly below the topics-page title. Topics are separate. Publish an official theme only when supplied and approved.
- REV-05: Both abstract download controls use conference.abstractTemplate, currently null. The final approved file from Nada is still required. The shared unavailable message and template-page guidance explain the pending state; the preparation section and FAQ link to it. Microsoft CMT remains the submission destination, with its official URL still pending.
- REV-06: GalaDinnerNote.astro uses registration.json to state that Regular participant fees include gala dinner admission and Student participant fees do not. This applies to international and Indonesian participants in both periods. Notes sit outside the horizontal table scroll region and also appear beside form categories. No accompanying-person entitlement, student dinner price or payment integration is inferred.
- REV-07: conference.conferenceLogo remains null with Pending Official Logo status. Header.astro is prepared to insert a supplied approved edition logo immediately before APAB; APAB, ITB and MBI remain. Do not use the banner or favicon as a substitute official edition logo.

## V2 review decisions (December 9, 2026; supersedes earlier review notes)

- Source: Revisi_Website_AP_Biomech_2027v2.docx. The document contains items 1–10; the heading mentions 14 directions but no additional items or supporting artwork are present.
- Name: full The 14th Asian-Pacific Conference on Biomechanics; compact AP Biomech 2027 (with a space). Historical APBiomech series names and the repository/base path stay as recorded.
- Hero: Hero.astro renders two editable title spans over apbiomech2027-hero-background.png. Keep Conference on Biomechanics on one desktop line. Mobile places the title in a separate readable blue panel. Preserve all original banner variants.
- Chair: Professor Andi Isra Mahyuddin, Conference Chair, AP Biomech 2027, On behalf of the Local Organizing Committee. Do not append academic/professional qualifications to the chair name.
- Navigation: 16 px, semibold desktop links, stronger active underline and hover feedback; a responsive menu is used when space is limited.
- Schedule: January 18 registration opening and September 6 presenter closing are proposed and stored only in estimatedDate. Presenter closing awaits Pak Eka confirmation. June 23 acceptance notifications are instructed and stored in date. Other retained milestones keep their prior provisional status. Chronological dates and weekday formatting use the shared schedule utility. Removed entries: April keynote announcement, author deadline, draft programme publication, and both late-news milestones.
- Theme: topics.theme remains null; proposedTheme and proposedThemeDescription contain the v2 wording and are rendered on Home, About and Topics with a pending final approval notice. Do not promote the proposal to the approved theme before confirmation.
- Awards: awards.json supplies three proposed categories and proposed certificate/plaque recognition. The Awards & Prizes pages omit fellowship information. The Yamaguchi Medal page links to APAB’s official award page and makes no conference-specific selection commitment.
- Files and activation: the final abstract template and edition-specific conference logo are still not supplied. DEMO and noindex stay enabled. Fee estimates and the previously supplied gala dinner rules remain in place.

## Shared header title (December 9, 2026)

The owner requested the full conference name on one line consistently across all pages. Header.astro reads conference.name into conference-header-title. The responsive header grid reserves a full title row on mobile, with font sizing checked down to 320 px. Update the central name rather than adding page-specific copies.

## Original hero logos (December 9, 2026)

APAB and ITB are now separate image elements below the hero photograph. conference.logos points to apab-original.png and itb-original.svg, which are exact byte copies of logos/logo-apab.png and logos/logo-itb.png from the supplied package. The ITB source is SVG despite its original .png filename; it is published with the correct extension without altering its contents. These original assets are shared by the header, hero and institution/association components. The legacy banner remains preserved, but hero-artwork displays only its top 1630:762 photo region; its embedded logo/date strip is excluded from the visible image. The date and location are HTML in the separate branding band. Do not regenerate, filter, blend, recolor or merge these logos into photographs.

## December 15, 2026 revision (supersedes earlier schedule and timezone notes)

Source: AP_Biomech_2027_Daftar_Revisi_Website_dan_Submission_Guidelines-15122026.docx. Home, Important Dates and Call for Abstracts share dates.json: remove the full keynote-lineup and presenter-registration-close rows; label the retained June 23 milestone “Abstract acceptance notifications”. January 18 registration opening and other retained estimates keep their existing provisional status.

planning.json controls the common policy: “All deadlines are at 23:59 WITA (UTC+8), including abstract submission and registration deadlines.” Asia/Makassar, local time 23:59 and offset +08:00 are stored separately. This applies to abstract, Poster at a Glance, early bird, presenter and regular registration cutoffs whenever approved. Any system configured in WIB must close at 22:59 WIB on the same calendar date. Check the external CMT and future registration server settings and run a synthetic boundary test before activation; displayed notices do not enforce a server cutoff. CMT remains null and registration stays DEMO with no endpoint, so external closing times have not been configured or verified.

SubmissionGuidelines.astro renders the supplied five-section English draft, with links to Topics, Presentation Guidelines, Abstract Template, Submission Portal and Registration. The draft referred to a presenter deadline that the same review removes; the published text retains the registration requirement without a deleted-date reference. Template and presentation pages share the terminology while keeping final word limits, talk/discussion durations and poster requirements pending. No 2025 rules were imported: the referenced page-3 appendix was absent from the supplied document. Breadcrumb links and current-page spans share padding and alignment through submission-update.css.

## Conference poster workflow (December 16, 2026)

scripts/poster-facts.mjs supplies the same conference name, dates, location, venue, host/faculty, theme/status, source logos used by the poster generator and its verification guard. src/data/publicity.json configures published PDF, JPEG and thumbnail paths. The printed address comes from conference.officialDomain, selected explicitly by the owner for this poster; DNS and the current GitHub preview hosting remain separate.

Generate with Python after installing scripts/poster-requirements.txt and the existing Node dependencies: python scripts/create-poster.py --source "path/to/AP Biomech2027updated.pdf". Poppler pdftoppm must be on PATH, or pass --poppler-bin with its directory. Inter fonts are converted from the site's installed WOFF files; sharp rasterises the original ITB SVG for PDF embedding without changing the SVG. Original APAB/ITB marks appear on a separate white band. The active design preserves the temple photograph, introduction and nine scientific-topic panels from the owner-supplied reference PDF. No generated logos or unapproved theme approval are introduced.

Final delivery copies are in output/pdf (ignored), intermediate font conversions/renders in tmp/pdfs (ignored), reviewed public downloads in public/downloads, and the small homepage preview in public/images/publicity. The generator checks A3 dimensions, single-page text, final JPEG resolution, a decoded QR destination and clickable PDF links before copying files to public/. Visually inspect the rendered PNG after each design change. src/generated/poster.json records source facts, image hashes and export hashes. npm run verify:poster runs on every build so an edit to relevant facts or logos requires regeneration. Python and Poppler are needed only for regeneration; CI verifies pre-generated artifacts with Node.

The owner subsequently selected AP Biomech2027updated.pdf as the design base. The generator removes only the superseded raster/live title and institution row, applies the updated formal and compact names, adds the current proposed theme in the open sky, writes the Nusa Dua venue below the date, and adds the official-domain URL and QR code. Source illustrations, introduction, photo and nine topic cards are preserved as PDF graphics. The reference document stays in the owner's local folder; its filename and SHA-256 are recorded in the manifest. Both outputs are scaled proportionally to A3. The reference PDF is required for future regeneration. Download and thumbnail URLs include export hashes so browsers receive revisions.

## Latest poster correction

The owner requested deletion of the theme heading and pending-approval line and retention of the original FTMD logo. publicity.json now sets showThemeHeading=false, showThemeStatus=false and useReferenceLogos=true. The generator retains the reference PDF's original APAB / ITB / FTMD raster streams and adds no university/faculty text block. The theme itself, conference identity, dates, venue, URL/QR, introduction and nine topic panels remain in the poster. Regenerate from the same source PDF. These are poster presentation choices and do not promote the editorial theme field to approved.

## Owner-confirmed content and deployment profiles

Populated dates are now stored in date, with estimatedDate cleared. International USD fees are stored in earlyBird/regular with estimate fields cleared; absent fees remain null. Topics/theme, populated welcome and award categories are confirmed. Do not restore historical proposal labels from earlier notes. Missing operational information is tracked in CONTENT_STATUS.md. The Cloudflare build uses PUBLIC_SITE_MODE=official through scripts/build-cloudflare.mjs; publication.ts applies that mode consistently to banners and robots metadata. No launch flag or DNS mutation is needed to prepare the independent release package. The default GitHub preview remains separate.

The official site was deployed on December 16, 2026 at https://apbiomech2027.org/ through Cloudflare Worker apbiomech2027 (initial version 32bd1577). HTTPS, its HTTP redirect and all 137 release files were verified. Keep committing and pushing reviewed updates to GitHub. The existing GitHub demo deploys automatically, but Cloudflare currently uses manual static uploads: package the official build and update the existing Worker, then verify the live release. Do not assume a GitHub push updates the official domain until Git integration is explicitly configured. See DOMAIN_MIGRATION.md. Registration remains DEMO.

## December 17 MoM revision, applied December 23, 2026

Source: AP_Biomech_2027_Daftar_Revisi_Website_20261217.docx. Venue display text and Event metadata use Nusa Dua Beach Hotel & Spa; Handwritten Collection is removed from current public content. dates.json no longer includes poster-at-glance. Keep November 8 regular registration and all other retained milestones. topics.json contains the exact eleven headings from section 2, including separate Gait and Kinesiology, Orthopedics Biomechanics, and Wearables and Sensors. Shared Topics rendering updates Home, Programme and Abstracts automatically.

review-v2.css provides explicit desktop tab gaps, compact readable labels, a desktop max-width override and non-shrinking navigation items. At 1200px the computed gap is 10px, increasing to 16px on wider screens; mobile retains full-width links and 44px menu toggles. Keep the one-line conference title and keyboard menu behavior.

The poster generator now removes the obsolete nine-card text/icons and draws eleven numbered topic panels using posterFacts.topics. The supplied photo, introduction and original logo strip are retained. Topic lists join venue/theme facts in the stale-poster build guard. Regenerate the PDF, JPEG and thumbnail together after topic changes; verify the QR, extracted text and full-page render.
