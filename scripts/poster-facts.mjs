import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
const root=path.resolve(fileURLToPath(new URL('..',import.meta.url)));
const read=name=>JSON.parse(readFileSync(path.join(root,'src/data',`${name}.json`),'utf8'));
export function posterFacts(){
  const c=read('conference'),t=read('topics'),p=read('publicity');
  const start=new Date(c.start),end=new Date(c.end);
  const format=options=>new Intl.DateTimeFormat('en-GB',{...options,timeZone:c.timeZone});
  return {
    name:c.name,abbreviation:c.abbreviation,
    dateLabel:`${format({day:'numeric'}).format(start)}-${format({day:'numeric',month:'long',year:'numeric'}).format(end)}`,
    location:c.location,venueName:c.venue.name,venueShortName:c.venue.shortName,
    host:c.host,faculty:c.faculty,
    theme:t.theme||t.proposedTheme,themeApproved:!!t.theme,
    themeHeading:p.showThemeHeading?(t.theme?'Conference Theme':'Proposed Conference Theme'):'',
    themeStatus:p.showThemeStatus&&!t.theme?'Pending final approval from the Organizing Committee':'',
    topics:t.items,
    topicsStatus:t.approved?'':'Proposed topics | Subject to Scientific Committee approval',
    websiteUrl:c[p.websiteSource],
    useReferenceLogos:p.useReferenceLogos===true,
    logos:p.useReferenceLogos?[]:c.logos.filter(logo=>['association','host'].includes(logo.kind)).map(({name,image})=>({name,image})),
    outputs:{pdf:p.posterPdf,jpeg:p.posterJpeg,preview:p.posterPreview}
  };
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))console.log(JSON.stringify(posterFacts()));
