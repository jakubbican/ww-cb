"""Scan OCR text pages; list pages + matching lines mentioning České Budějovice clubs or Lipno/Loučovice.
Output: cand.json {pdfname: {"event":..., "pages": {"p-01": [lines...]}, "header": first lines of p1}}"""
import re, glob, os, json

PAT = re.compile(
    r"bud[ěeé]j|budej|bud\.|č\.\s?b\b|c\.\s?b\b|čb\b|č\.\s?bud|š\.\s?č|šk\.?\s?č|škoda\s*č|skoda\s*c"
    r"|lipn|loučov|loucov|kohin|koh-i|slavoj\s*č|skvs|sk\s?vs|dynamo\s*č|stadion\s*č|motor\s*č|rh\s*č|loko\s*č",
    re.I)
# known false positives
FP = re.compile(r"lipník|lipnik|bud[ěe]jovic[eí]?\s*–?\s*praha", re.I)

m = json.load(open('file2event.json'))
out = {}
for d in sorted(glob.glob('ocr/*/')):
    name = os.path.basename(d.rstrip('/'))
    if not os.path.exists(d + '.done'):
        continue
    pages = {}
    header = ''
    for t in sorted(glob.glob(d + 'p-*.txt')):
        pg = os.path.basename(t)[:-4]
        lines = open(t, encoding='utf-8', errors='ignore').read().splitlines()
        if not header:
            header = '\n'.join(l for l in lines[:12] if l.strip())
        hits = [l.strip() for l in lines if PAT.search(l) and not FP.search(l)]
        if hits:
            pages[pg] = hits
    ev = m.get(name + '.pdf', [{}])
    out[name] = {'event': ev, 'npages': len(glob.glob(d + 'p-*.txt')), 'pages': pages, 'header': header}
json.dump(out, open('cand.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), 'pdfs;', sum(len(v['pages']) for v in out.values()), 'candidate pages;',
      sum(sum(len(x) for x in v['pages'].values()) for v in out.values()), 'lines')
