"""Verify subset boundaries and exact compiled metrics; build a temporary font only."""
import json, string, tempfile
from pathlib import Path
from fontTools.ttLib import TTFont
from build import build, HERE, SAFE, WITHHELD

def main():
    data=json.loads((HERE/'glyphs.json').read_text(encoding='utf-8'))
    coverage=json.loads((HERE/'coverage.json').read_text(encoding='utf-8'))
    pairs=json.loads((HERE/'kerning.json').read_text(encoding='utf-8'))
    assert set(data)&set(string.ascii_uppercase)==SAFE
    assert not set(data)&WITHHELD
    assert len(pairs)==coverage['kerning_pairs']
    assert all(len(k)==2 and set(k)<=SAFE for k in pairs)
    assert {p.stem for p in (HERE/'glyphs').glob('*.svg')}==SAFE
    with tempfile.TemporaryDirectory() as td:
        out=Path(td)/'preview.ttf'; build(out)
        with TTFont(out) as f:
            cmap=f.getBestCmap(); assert sum(n in cmap for n in range(32,127))==coverage['printable_ascii_mappings']==75
            assert all(ord(c) not in cmap and ord(c.lower()) not in cmap for c in WITHHELD)
            assert all(cmap[ord(c)]==cmap[ord(c.lower())] for c in SAFE)
            assert all(f['hmtx'][cmap[ord(c)]][0]==data[c]['advance'] for c in SAFE)
            assert f['name'].getDebugName(1)=='Money Alphabet Preview'
            assert f['OS/2'].fsType==0
            assert 'GPOS' in f
    print('PASS: subset boundary, 75 printable ASCII mappings, metrics, family, embedding flags and GPOS.')
if __name__=='__main__': main()
