#!/usr/bin/env python3
"""Build the public Money Alphabet Preview subset from reviewed outlines."""
import argparse, json, string, hashlib
from pathlib import Path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

HERE=Path(__file__).resolve().parent
SAFE=set("BCDEFGHKNOPRSTWY")
WITHHELD=set("AIJLMQUVXZ")

def build(output):
    data=json.loads((HERE/'glyphs.json').read_text(encoding='utf-8'))
    lock=json.loads((HERE/'outline-lock.json').read_text(encoding='utf-8'))
    for c,digest in lock['entries'].items():
        actual=hashlib.sha256(json.dumps(data[c],sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
        if actual!=digest: raise ValueError(f'Locked glyph changed: {c!r}')
    for name,digest in lock['files'].items():
        if hashlib.sha256((HERE/name).read_bytes()).hexdigest()!=digest: raise ValueError(f'Locked reference changed: {name}')
    assert set(data)&set(string.ascii_uppercase)==SAFE
    assert set(data).isdisjoint(WITHHELD)
    assert all(v["kind"] in {"unicode-outline","punctuation","space"} for v in data.values())
    names={c:('space' if c==' ' else 'money_'+c if c in string.ascii_uppercase else f'uni{ord(c):04X}') for c in data}
    order=['.notdef']+list(names.values())
    fb=FontBuilder(1000,isTTF=True); fb.setupGlyphOrder(order)
    cmap={ord(c):name for c,name in names.items()}
    cmap.update({ord(c.lower()):names[c] for c in sorted(SAFE)})
    fb.setupCharacterMap(cmap)
    glyphs={'.notdef':TTGlyphPen(None).glyph()}; metrics={'.notdef':(500,0)}
    for c,info in data.items():
        p=TTGlyphPen(None)
        if info['path']: parse_path(info['path'],Cu2QuPen(p,1.0,reverse_direction=False))
        g=p.glyph(); g.recalcBounds(None)
        n=names[c]; glyphs[n]=g; metrics[n]=(info['advance'],getattr(g,'xMin',0))
    fb.setupGlyf(glyphs); fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=850,descent=-250,lineGap=100)
    fb.setupNameTable({'familyName':'Money Alphabet Preview','designer':'Masoud Najafzadeh (concept and glyph selection; AI-assisted development)','styleName':'Regular','uniqueFontIdentifier':'MoneyAlphabetPreview-0.1.0','fullName':'Money Alphabet Preview Regular','psName':'MoneyAlphabetPreview-Regular','version':'Version 0.100','licenseDescription':'SIL Open Font License 1.1; see LICENSE and Noto-license.txt.','licenseInfoURL':'https://openfontlicense.org/open-font-license-official-text/','copyright':'Portions derived from Noto, Copyright 2010, 2012–2020 Google Inc.; 2015–2020 Google LLC. Modified subset: Money Alphabet project, 2026.'})
    fb.setupOS2(sTypoAscender=850,sTypoDescender=-250,sTypoLineGap=100,usWinAscent=950,usWinDescent=250,sCapHeight=700,sxHeight=700,fsSelection=0x40,fsType=0)
    fb.setupPost(); fb.setupMaxp()
    fb.font['head'].fontRevision=0.1
    pairs=json.loads((HERE/'kerning.json').read_text(encoding='utf-8'))
    lines=['languagesystem DFLT dflt;', 'languagesystem latn dflt;', 'feature kern {']
    lines.extend(f'  pos {names[p[0]]} {names[p[1]]} {v};' for p,v in sorted(pairs.items()))
    lines.append('} kern;')
    addOpenTypeFeaturesFromString(fb.font, '\n'.join(lines))
    output.parent.mkdir(parents=True,exist_ok=True); fb.save(str(output))
    with TTFont(output) as font:
        m=font.getBestCmap(); assert all(ord(c) in m for c in SAFE)
        assert all(ord(c) not in m and ord(c.lower()) not in m for c in WITHHELD)
        assert len({m[ord(c)] for c in SAFE})==16
        assert all(m[ord(c)]==m[ord(c.lower())] for c in SAFE)
        assert all(font['glyf'][m[ord(c)]].numberOfContours>0 for c in SAFE)
    print('PASS: 16 unique letter glyphs, 32 letter mappings, nonempty outlines.')
    print('Created:',output.resolve())
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--output',type=Path,default=HERE/'output'/'MoneyAlphabetPreview-Regular.ttf'); build(p.parse_args().output)
