#!/usr/bin/env python3
"""Verify content and downloadable resource parity across language editions."""
import json, pathlib, csv, collections, re
root=pathlib.Path(__file__).resolve().parents[1]; docs=root/'docs'
en=json.loads((docs/'assets/course.json').read_text())
es=json.loads((docs/'assets/course.es.json').read_text())
assert en['version']==es['version']=='0.10.0'
assert es['language']=='es-419'
assert len(es['modules'])==12 and len(es['lessons'])==48
assert [l['id'] for l in en['lessons']]==[l['id'] for l in es['lessons']]
for a,b in zip(en['modules'],es['modules']):
    assert a['id']==b['id'] and a['lessons']==b['lessons']
    assert len(a['visual'])==len(b['visual']) and len(b['review'])==10
    assert b['summary'] and b['summary']!=a['summary']
for a,b in zip(en['lessons'],es['lessons']):
    assert a['module']==b['module'] and a['sources']==b['sources']
    for k in ['title','objective','hook','body','practice','solution','deliverable','outline','visualBrief','activity']:
        assert b[k] and b[k]!=a[k],(b['id'],k)
    assert len(b['terms'])==3 and len(b['quiz'])==3 and len(b['flashcards'])==5
    assert all(t['term'] and t['definition'] for t in b['terms'])
    assert (docs/'read/es'/f"{b['id']}.md").exists()
def qs(d): return [q for l in d['lessons'] for q in l['quiz']]+[q for m in d['modules'] for q in m['review']]+d['final']
for a,b in zip(qs(en),qs(es)):
    assert a['id']==b['id'] and a['lesson']==b['lesson'] and a['answer']==b['answer'],a['id']
    assert b['prompt'] and b['feedback'] and b['prompt']!=a['prompt'] and b['feedback']!=a['feedback'],a['id']
    assert len(set(b['options']))==3 and all(b['options'])
assert len(qs(es))==len({q['id'] for q in qs(es)})==324
assert len(es['flashcards'])==len({c['id'] for c in es['flashcards']})==240
for a,b in zip(en['flashcards'],es['flashcards']):
    assert a['id']==b['id'] and a['lesson']==b['lesson']
    assert b['front'] and b['front']!=a['front'] and b['back']
for a,b in zip(en['capstone'],es['capstone']):
    assert a['id']==b['id'] and a['file']!=b['file'] and (docs/b['file']).is_file()
    with (docs/a['file']).open(encoding='utf-8-sig') as f: ac=next(csv.reader(f))
    with (docs/b['file']).open(encoding='utf-8-sig') as f: bc=next(csv.reader(f))
    assert len(ac)==len(bc) and ac!=bc
assert len(es['capstone'])==11 and (docs/'resources/es/novahealth-case.md').exists()
for d,filename in [(en,'course.js'),(es,'course.es.js')]:
    arr=(docs/'assets'/filename).read_text().removeprefix('window.PRIVACYLAB = ').strip().removesuffix(';')
    assert json.loads(arr)==d
assert 'assets/boot.js' in (docs/'index.html').read_text()
assert 'data-lang="en"' in (docs/'index.html').read_text() and 'data-lang="es"' in (docs/'index.html').read_text()
print('PASS: bilingual parity — 48 lessons, 240 cards, 324 core items, identical IDs and correct answer positions, 48 Spanish notes and 11 localized templates.')
