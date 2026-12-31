from pathlib import Path
import base64,hashlib,json,re,subprocess,tempfile,zipfile
R=Path(__file__).resolve().parent
S=R/'EPR-Public.html'
s=S.read_text(encoding='utf-8')
def decode(marker):return json.JSONDecoder().raw_decode(s[s.index(marker)+len(marker):])[0]
story=decode('window.story=');extra=decode('id.push(...')
ids=[x['n'] for x in story['slides'][:30]+extra+story['slides'][30:]]
assert ids==list(range(1,31))+list(range(46,51))+list(range(31,46))
assets=decode('window.art=')
assert len(assets)==91
for data in assets.values():
 assert data.startswith('data:image/png;base64,')
 assert base64.b64decode(data.split(',',1)[1]).startswith(b'\x89PNG\r\n\x1a\n')
assert all('خلاصهٔ آموزشی' in x['title'] for x in story['translations'].values())
assert 'SIL OPEN FONT LICENSE' in story['licenses'] and 'three.js authors' in story['licenses']
with tempfile.TemporaryDirectory() as d:
 for i,m in enumerate(re.finditer(r'<script\b([^>]*)>(.*?)</script>',s,re.S|re.I)):
  if 'src=' in m[1] or 'application/json' in m[1] or 'importmap' in m[1]:continue
  p=Path(d)/(str(i)+('.mjs' if 'module' in m[1] else '.js'));p.write_text(m[2],encoding='utf-8');subprocess.run(['node','--check',str(p)],check=True)
out=R/'dist';out.mkdir(exist_ok=True)
html=out/'EPR-Public.html';html.write_bytes(S.read_bytes())
zip_path=out/'quantum-bell-epr-v0.1.0-offline.zip'
with zipfile.ZipFile(zip_path,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for f,n in [(html,html.name),(R/'README.fa.md','README.fa.md'),(R/'THIRD-PARTY-NOTICES.txt','LICENSES/THIRD-PARTY-NOTICES.txt'),(R/'LICENSE_SCOPE.md','LICENSE_SCOPE.md'),(R/'LICENSE','LICENSE')]:
  info=zipfile.ZipInfo(n,(2026,12,31,0,0,0));info.external_attr=0o644<<16;z.writestr(info,f.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
with zipfile.ZipFile(zip_path) as z:assert z.testzip() is None and z.read(html.name)==html.read_bytes()
(out/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in (html,zip_path)))
print('PASS: 50 slide IDs and order, source previews, assets, syntax, license notices, offline archive')
