# Conference content status

The owner confirmed the existing populated content on December 16, 2026. The theme, scientific topics, timetable, international USD fees, published chair/welcome content and listed award categories now appear without proposal labels.

## Confirmed and published

- The 14th Asian-Pacific Conference on Biomechanics; AP Biomech 2027.
- November 16-19, 2027, Bali, Indonesia.
- Nusa Dua Beach Hotel & Spa - Handwritten Collection.
- Theme: Advancing Biomechanics for an Intelligent, Innovative, and Inclusive Future.
- Nine scientific topics, as supplied.
- Registration opening January 18; abstracts open February 22 and close May 23; acceptance notifications June 23; early bird closing July 28; Poster at a Glance and regular registration closing November 8, 2027. All deadlines: 23:59 WITA (UTC+8).
- International Regular: USD 500 early bird / USD 600 regular. International Student: USD 300 / USD 350.
- Regular gala dinner admission included; student admission excluded.
- Conference Chair: Professor Andi Isra Mahyuddin; published welcome message and photograph.
- Award categories: Best Oral Presentation, Best Poster Presentation, Best Extended Abstract.

## Inputs still needed

| Content | Required input | Where to maintain it |
| --- | --- | --- |
| Secretariat | Public email, phone/contact person | src/data/conference.json |
| Scientific submissions | Microsoft CMT conference URL | src/data/conference.json |
| Abstract template | Final downloadable file and formatting/word limits | public/downloads; conference.json; pages.ts |
| Speakers | Confirmations, lecture titles, positions, biographies, photographs | src/data/speakers.json |
| Committee | Additional organizing/scientific/advisory members | src/data/committee.json |
| Programme | Session times, speakers, rooms and activities | src/data/programme.json |
| Presentations | Talk/discussion duration, poster size/orientation, upload/display instructions | src/data/pages.ts |
| Local and accompanying fees | Indonesian Regular/Student and accompanying-person prices | src/data/registration.json |
| Payment | Payment instructions/provider and final operational process | Registration pages and separate backend |
| Policies | Refund/cancellation terms, live registration privacy/terms and responsible contact | pages.ts and registration-system.json |
| Registration backend | Personal Google account deployment, private database and explicit LIVE authorization | REGISTRATION_SYSTEM.md; GOOGLE_APPS_SCRIPT_SETUP.md |
| Gala dinner extras | Accompanying-person admission and any separate student ticket | src/data/registration.json |
| Sponsorship | Contributions, benefits, enquiry contact and final prospectus | Sponsorship pages and conference.json |
| Travel/logistics | Conference room rates/codes, shuttles, meeting-room allocation, social events and invitation-letter process | Travel pages |
| Awards | Eligibility, selection criteria and detailed Yamaguchi Medal announcement | src/data/awards.json |
| Edition logo | Final AP Biomech 2027 edition logo, if required | src/data/conference.json |

Missing information is described as forthcoming; no missing person, price, contact, policy or portal has been invented. Registration remains DEMO, with no payment processing or real participant collection.

## Cloudflare migration state

- A root-domain production build and a static upload ZIP are prepared separately from the GitHub preview.
- The domain has Cloudflare nameservers (etienne.ns.cloudflare.com and karina.ns.cloudflare.com). No apex A record was returned during the December 16 check.
- The supplied dashboard requires sign-in in the available browser. No Cloudflare account resources, DNS records, custom-domain bindings or deployments have yet been changed by this migration preparation.
