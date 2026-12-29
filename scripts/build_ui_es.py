#!/usr/bin/env python3
"""Translate the learner-facing strings while preserving the shared JS behavior."""
from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
en=(root/'docs/assets/app.js').read_text()
pairs=dict(x.split('|',1) for x in (root/'src/es-ui.tsv').read_text().splitlines() if x.strip())
# Simultaneous replacement prevents translations from being retranslated and preserves source code selectors.
missing=[x for x in pairs if x not in en]
if missing: print('Unmatched source strings:',missing)
rx=re.compile('|'.join(map(re.escape,sorted(pairs,key=len,reverse=True))))
out=rx.sub(lambda m:pairs[m[0]],en)
(root/'docs/assets/app.es.js').write_text(out)
