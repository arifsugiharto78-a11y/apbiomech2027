import conference from '../data/conference.json';

// Cloudflare's root-domain build is prepared independently of the GitHub preview.
export const officialSite = import.meta.env.PUBLIC_SITE_MODE === 'official' || conference.launchStatus === 'official';
