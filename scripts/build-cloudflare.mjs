import {spawnSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
const conference=JSON.parse(readFileSync('src/data/conference.json','utf8'));
const env={...process.env,SITE_URL:conference.officialDomain,BASE_PATH:'/',PUBLIC_SITE_MODE:'official',ASTRO_TELEMETRY_DISABLED:'1'};
for(const args of [
  ['scripts/verify-poster.mjs'],
  ['scripts/prepare-registration.mjs'],
  ['scripts/prepare-assets.mjs'],
  ['node_modules/astro/astro.js','build'],
  ['scripts/verify-build.mjs']
]){
  const result=spawnSync(process.execPath,args,{env,stdio:'inherit'});
  if(result.error)throw result.error;
  if(result.status!==0)process.exit(result.status||1);
}
console.log(`Cloudflare release prepared for ${conference.officialDomain}/. No deployment or DNS change performed.`);
