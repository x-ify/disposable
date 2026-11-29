"""Offline preparation checks; these do not prove agent behavior or a live deployment."""
from pathlib import Path
import json,subprocess,sys,tempfile
ROOT=Path(__file__).resolve().parents[1]
def run(*args):return subprocess.run([sys.executable,str(ROOT/'scripts/prepare.py'),*args],capture_output=True,text=True)
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    for kind,names in [('guide',['index.html','style.css','app.js']),('example',['index.html'])]:
        target=root/kind;r=run('--kind',kind,'--output',str(target));assert r.returncode==0,r.stderr
        assert sorted(p.name for p in target.iterdir())==sorted(names)
        snapshots={p.name:p.read_bytes() for p in target.iterdir()}
        r=run('--kind',kind,'--output',str(target));assert r.returncode==2
        assert {p.name:p.read_bytes() for p in target.iterdir()}==snapshots
    guide=(root/'guide/index.html').read_text();js=(root/'guide/app.js').read_text()
    assert 'style.css' in guide and 'app.js' in guide
    assert 'content-view' not in guide and 'cards/' not in guide and 'assets/pages-' not in js
    assert 'role="status"' in (root/'example/index.html').read_text()
print(json.dumps({'checks':7,'passed':True,'scope':'offline file preparation and non-overwrite; agent behavior and GitHub deployment unverified'}))
