# Cloudflare migration to apbiomech2027.org

The owner confirmed existing populated content and requested migration on December 16, 2026. The official website is now live at https://apbiomech2027.org/. The GitHub demo remains at https://arifsugiharto78-a11y.github.io/apbiomech2027/.

## Current deployed release

- Version: 1bd61f9f, 100% Ready, deployed December 23, 2026 at 06:56:03 UTC to the existing apbiomech2027 Worker and https://apbiomech2027.org/.
- Release source: GitHub main at 840f2bbf78efc6ffd3a59751f5c240e94ccaf308. Applies AP_Biomech_2027_Daftar_Revisi_Website_20261217.docx: venue suffix removed, eleven exact topics, withdrawn Poster at a Glance deadline, and corrected desktop navigation spacing. PDF/JPEG poster downloads are synchronized.
- Independent live verification at 06:56:55 UTC: all 137 static files match the packaged release, 39 HTML pages and 98 assets; custom missing-route 404 and HTTP-to-HTTPS 301 pass. Browser checks show eleven topics, no old venue suffix or withdrawn deadline, correct canonical, no broken images and no desktop horizontal overflow.
- GitHub Actions run 51270567017 succeeded. The GitHub demo remains separate and registration stays DEMO. No domain, backend, payment or Git-integration settings changed for this update.

## Initial deployment record

- Cloudflare account: the owner's personal account, matching the supplied dashboard.
- Worker: apbiomech2027; static assets only, created through Upload your static files.
- Release source: GitHub main at d605edd89083f97d199f67a3a8bd7f1afe520e29.
- Version: 32bd1577, 100% Ready, deployed December 16, 2026 at 07:07:47 UTC.
- Worker URL: https://apbiomech2027.arif-sugiharto78.workers.dev/.
- Production custom domain: apbiomech2027.org, bound through the existing zone. Nameservers were retained; no www binding was added.
- Universal SSL is active; Always Use HTTPS is enabled and HTTP returns 301 to HTTPS.
- Live verification at 07:13 UTC: all 137 files (39 HTML pages and 98 assets) match the verified release bytes, including poster downloads, sitemap and robots. Missing routes return the custom 404 with status 404.
- Registration remains DEMO and payments remain inactive.

## Subsequent updates

The repository remains the source of record. Continue committing and pushing each reviewed update to GitHub. The GitHub Actions demo deploys automatically; this Cloudflare project currently uses manual static uploads and is not connected to Git.

For an official-site update, run the checks, regenerate affected poster exports when required, then run python scripts/package-cloudflare.py. In this existing Worker's deployment controls, upload the contents of output/cloudflare/apbiomech2027-site, with index.html at the upload root. Verify the official domain after deployment and record its version. Do not upload the default GitHub dist: it contains the project base and preview metadata.

Automatic Cloudflare deployments can be configured later using the Git build settings below. Connecting GitHub requires the owner to approve a new repository access grant; no such grant was added for this deployment.

## Prepared build

- Repository: https://github.com/arifsugiharto78-a11y/apbiomech2027
- Branch: main; project root is the repository root.
- Node: 24.
- Build command: npm run build:cloudflare.
- Deploy command for a Workers Git build: npx wrangler deploy.
- Static output: dist.
- Target origin: https://apbiomech2027.org; base path: /.
- The build sets PUBLIC_SITE_MODE=official, removes preview banners and preview noindex, and generates official-domain canonicals, social metadata, structured data, sitemap and robots.txt.
- No Cloudflare adapter or SSR is needed. wrangler.jsonc serves static assets and uses the custom 404 page.
- Registration remains DEMO. Publishing the site does not enable collection, payments or CMT submission.

## Git deployment reference settings

1. Sign in to the Cloudflare account linked by the owner. Verify the selected account and the apbiomech2027.org zone before creating anything.
2. Open Workers & Pages. Inspect existing projects first; reuse an intended existing conference project rather than creating a duplicate.
3. For a new project, prefer Workers with a Git connection to the personal repository above. Limit any requested GitHub installation to this repository. The account owner should complete any new permission grant.
4. Use the build/deploy settings above. Deploy first to the provided workers.dev address and inspect Home, direct nested routes, the custom 404, registration demo, fees and poster downloads.
5. After the preview is verified, add apbiomech2027.org through the Worker's Domains & Routes / Custom Domain flow. Select the existing zone. Inspect any proposed record replacement; retain unrelated email and verification records. Do not change nameservers: DNS already returns Cloudflare nameservers.
6. Verify the apex HTTPS certificate, all paths, assets and canonical metadata. Add www only after checking existing records, and redirect it to the apex through Cloudflare's supported redirect settings.
7. Record the Worker/project name, preview URL, deployment/version and domain binding in this document after the dashboard work is complete.

## Prepared static upload alternative

Run python scripts/package-cloudflare.py using the local Python runtime. It builds and verifies the root-domain version, then creates:

- output/cloudflare/apbiomech2027-site/ - static files only.
- output/cloudflare/apbiomech2027-cloudflare-upload.zip - index.html at ZIP root.
- output/cloudflare/release-manifest.json - per-file and archive SHA-256 hashes.

The ZIP is compatible with Pages dashboard Direct Upload if that is the project type already in use. Pages Direct Upload cannot later be switched to Git integration in place; choose a Git project for automatic updates. Current Cloudflare guidance recommends Workers for new static sites. The static folder is also usable with Workers Static Assets through the prepared Wrangler config. Use the dashboard's actual available project flow after sign-in rather than assuming a specific existing project.

The archive excludes source code, Git history, node_modules, credentials, the editorial inbox and the private backend templates. Each static asset is checked against Cloudflare's 25 MiB asset limit. The content inventory is in CONTENT_STATUS.md and is copied beside the archive, not into the public site.

## DNS before migration

The domain's nameservers are etienne.ns.cloudflare.com and karina.ns.cloudflare.com. No apex A answer was returned during the initial December 16 check. After sign-in, the account had no Workers or Pages projects. The static Worker was created, verified, and bound to the existing apex zone; the official HTTPS site is now verified live.

## GitHub preview and rollback

The default npm run build retains the GitHub origin and /apbiomech2027/ base, preview notice and noindex. npm run build:cloudflare creates the production-domain version in the same dist directory; the two builds are separate outputs. The packaging script copies the Cloudflare output into its own release folder before the local dist is restored for demo checks.

The existing GitHub deployment is retained as a reference and fallback. Roll back Cloudflare through the previous verified deployment if needed. Do not point a domain at a deleted or unbound project, remove unrelated DNS/email records, or activate the registration backend as part of a hosting rollback.

## Current official references

- Static Astro on Workers: https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/
- Dashboard Git deployment: https://developers.cloudflare.com/workers/get-started/dashboard/
- Workers custom domains: https://developers.cloudflare.com/workers/configuration/routing/custom-domains/
- Pages Direct Upload alternative: https://developers.cloudflare.com/pages/get-started/direct-upload/

The live release above supersedes earlier preparation-only status. Future content and backend activation remain separate decisions.
