#!/usr/bin/env python3
"""Check course coverage, IDs, questions, feedback, cards, and downloadable resources."""
import json, pathlib, collections
root=pathlib.Path(__file__).resolve().parents[1]; docs=root/'docs'
d=json.loads((docs/'assets/course.json').read_text())
assert len(d['modules'])==12 and len(d['lessons'])==48
ids={x['id'] for x in d['lessons']}; assert len(ids)==48
assert all(set(m['lessons'])<=ids and len(m['lessons'])==4 and len(m['review'])==10 for m in d['modules'])
assert all(len(l['quiz'])==3 and len(l['flashcards'])==5 and len(l['terms'])==3 for l in d['lessons'])
assert all((docs/'read'/f"{l['id']}.md").exists() and set(l['sources'])<=set(d['sources']) for l in d['lessons'])
assert len(d['flashcards'])==240 and len({c['id'] for c in d['flashcards']})==240
assert all(c['front'] and c['back'] and c['lesson'] in ids for c in d['flashcards'])
qs=[q for l in d['lessons'] for q in l['quiz']]+[q for m in d['modules'] for q in m['review']]+d['final']
assert len(qs)==324 and len({q['id'] for q in qs})==324 and len({q['prompt'] for q in qs})==324
assert all(q['feedback'] and len(set(q['options']))==3 and 0<=q['answer']<3 and all(q['options']) for q in qs)
assert collections.Counter(q['lesson'] for q in d['final'])=={f'M{i:02}':5 for i in range(1,13)}
assert len(d['capstone'])==11 and all((docs/x['file']).is_file() for x in d['capstone'])
assert (docs/'resources/novahealth-case.md').is_file()
assert (docs/'assets/course.js').read_text().startswith('window.PRIVACYLAB = ')
print('PASS: 12 modules, 48 lessons, 240 unique cards, 324 unique questions, 11 templates, all local lesson/source references valid.')
