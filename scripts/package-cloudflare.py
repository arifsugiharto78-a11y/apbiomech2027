"""Package only the verified Cloudflare static build; no source or private backend."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import zipfile

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/cloudflare'

subprocess.run(['node','scripts/build-cloudflare.mjs'],cwd=ROOT,check=True)
OUT.mkdir(parents=True,exist_ok=True)
assets=OUT/'apbiomech2027-site'
assets.mkdir(exist_ok=True)
# Remove only stale files inside this explicitly named, generated release directory.
assert assets.resolve().is_relative_to((ROOT/'output').resolve())
for file in assets.rglob('*'):
    if file.is_file():
        file.unlink()
files=sorted(p for p in (ROOT/'dist').rglob('*') if p.is_file())
manifest=[]
for source in files:
    relative=source.relative_to(ROOT/'dist')
    assert source.stat().st_size<25*1024*1024, f'Cloudflare asset too large: {relative}'
    target=assets/relative
    target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(source,target)
    manifest.append({'path':relative.as_posix(),'bytes':source.stat().st_size,'sha256':hashlib.sha256(source.read_bytes()).hexdigest()})
archive=OUT/'apbiomech2027-cloudflare-upload.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for item in manifest:
        z.write(assets/item['path'],item['path'])
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert 'index.html' in z.namelist() and '404.html' in z.namelist()
    assert not any(p.startswith(('src/','backend/','node_modules/','.git/')) for p in z.namelist())
(OUT/'release-manifest.json').write_text(json.dumps({'origin':'https://apbiomech2027.org','base':'/','files':manifest,'archiveSha256':hashlib.sha256(archive.read_bytes()).hexdigest()},indent=2)+'\n',encoding='utf8',newline='\n')
for name in ['DOMAIN_MIGRATION.md','CONTENT_STATUS.md']:
    shutil.copyfile(ROOT/name,OUT/name)
print(json.dumps({'folder':str(assets),'zip':str(archive),'files':len(manifest),'zipBytes':archive.stat().st_size},indent=2))
