# Cloudflare migration to apbiomech2027.org

The owner requested Cloudflare migration preparation on December 16, 2026 and confirmed the existing populated content. The GitHub demo remains at https://arifsugiharto78-a11y.github.io/apbiomech2027/. No Cloudflare deployment or DNS binding has been changed during preparation: the supplied dashboard requires sign-in.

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

## Create the deployment from the supplied dashboard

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

## DNS observed during preparation

The domain's nameservers are etienne.ns.cloudflare.com and karina.ns.cloudflare.com. No apex A answer was returned during the initial December 16 check. Account ownership, existing project bindings and remaining DNS records must be inspected in the authenticated dashboard before cutover. This observation does not claim a domain binding or certificate is already configured.

## GitHub preview and rollback

The default npm run build retains the GitHub origin and /apbiomech2027/ base, preview notice and noindex. npm run build:cloudflare creates the production-domain version in the same dist directory; the two builds are separate outputs. The packaging script copies the Cloudflare output into its own release folder before the local dist is restored for demo checks.

The existing GitHub deployment is retained as a reference and fallback. Roll back Cloudflare through the previous verified deployment if needed. Do not point a domain at a deleted or unbound project, remove unrelated DNS/email records, or activate the registration backend as part of a hosting rollback.

## Current official references

- Static Astro on Workers: https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/
- Dashboard Git deployment: https://developers.cloudflare.com/workers/get-started/dashboard/
- Workers custom domains: https://developers.cloudflare.com/workers/configuration/routing/custom-domains/
- Pages Direct Upload alternative: https://developers.cloudflare.com/pages/get-started/direct-upload/

These instructions describe the prepared configuration. Cloudflare deployment remains pending dashboard sign-in and verification.
