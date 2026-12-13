"""Optional static package checks; no external dependencies. Run from any directory."""
from pathlib import Path
import hashlib, re
root = Path(__file__).resolve().parents[1]
read = lambda p: (root / p).read_text(encoding="utf-8")
manifest = read('MANIFEST.md')
rows = re.findall(r'^\| `([^`]+)` \| (\d+) \| `([0-9a-f]{64})` \|$', manifest, re.M)
actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name != 'MANIFEST.md' and '__pycache__' not in p.parts}
assert len(rows) == len(actual) and {p for p,_,_ in rows} == actual
for path, size, sha in rows:
    b = (root/path).read_bytes(); assert len(b) == int(size) and hashlib.sha256(b).hexdigest() == sha, path
print(f'Manifest: {len(rows)}/{len(rows)} exact files')
protocol = read('system/MANAGEMENT_PROTOCOL.md').strip()
skill = read('skills/aiph-project-integration/SKILL.md').split('---\n',2)[2].strip()
template = read('templates/AIPH.md')
a0,a1,b0,b1 = ('<!-- AIPH:PART_A:START -->','<!-- AIPH:PART_A:END -->','<!-- AIPH:PART_B:START -->','<!-- AIPH:PART_B:END -->')
def block(s, first,last):
    assert s.count(first)==s.count(last)==1 and s.index(first)<s.index(last)
    return s[s.index(first):s.index(last)+len(last)]
fixed=block(template,a0,a1)
assert skill in fixed and protocol in fixed
for path in ('examples/ATLAS/AIPH.md','examples/LUMEN/AIPH.md'):
    s=read(path); assert block(s,a0,a1)==fixed
    old_b=block(s,b0,b1); new_a=fixed.replace('Common framework (fixed)','Common framework (synthetic upgrade test)',1)
    upgraded=s.replace(fixed,new_a,1); assert block(upgraded,b0,b1)==old_b and block(upgraded,a0,a1)==new_a
print('Portable blocks: full rules, 2/2 examples, 2/2 simulated Part B preservation')
for t in ('STATE','HANDOFF','DECISION','RESEARCH','TASK','RUN'):
    m=re.search(r'^### '+t+r'\n((?:[1-8]\. .*\n){8})',protocol,re.M); assert m,t
print('Record templates: six types / 48 numbered sections')
# Markdown relative links (not arbitrary code-path prose)
links=0
for p in root.rglob('*.md'):
    for link in re.findall(r'\[[^\]\n]+\]\(([^)\s]+)\)',p.read_text(encoding='utf-8')):
        if '://' in link or link.startswith('#'): continue
        target=link.split('#',1)[0]; assert (p.parent/target).exists(), (p,link); links+=1
print(f'Relative Markdown links: {links} resolved')
print('Static checks only; no runtime, approval, license or privacy guarantee.')
