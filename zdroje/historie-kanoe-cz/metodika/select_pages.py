"""Decide which page images each extractor must view, and write batch manifests.
usage: python3 select_pages.py <category: lipno|A|B> <batch_page_budget>
Per PDF: page 1 always (header: organizer, officials, place); every candidate page; every page whose OCR looks poor
(for lipno/A only — for B only candidate pages + poor pages are too many, so B gets candidates + p1)."""
import json, glob, os, re, sys

cat, budget = sys.argv[1], int(sys.argv[2])
cand = json.load(open('cand.json'))
WORD = re.compile(r'\b[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ][a-záčďéěíňóřšťúůýž]{2,}\b')

def poor(txt):
    lines = [l for l in txt.splitlines() if l.strip()]
    if len(lines) < 5:
        return True
    good = sum(1 for l in lines if len(WORD.findall(l)) >= 2)
    return good / len(lines) < 0.35

done = set()
for f in glob.glob('batches/*.json'):
    for it in json.load(open(f)):
        done.add(it['pdf'])

items = []
for name, v in cand.items():
    if name in done:
        continue
    e = v['event'][0] if v['event'] else {}
    c = 'lipno' if e.get('lipno') else ('A' if e.get('catA') else 'B')
    if c != cat:
        continue
    pages = set(['p-1', 'p-01', 'p-001'])
    pages = {p for p in pages if os.path.exists(f'ocr/{name}/{p}.png')}
    pages |= set(v['pages'].keys())
    poor_pages = []
    for t in sorted(glob.glob(f'ocr/{name}/p-*.txt')):
        pg = os.path.basename(t)[:-4]
        if poor(open(t, encoding='utf-8', errors='ignore').read()):
            poor_pages.append(pg)
    if cat in ('lipno', 'A') or len(poor_pages) <= 4:
        pages |= set(poor_pages)
    items.append({'pdf': name, 'year': e.get('year'), 'event': e.get('name'), 'org_calendar': e.get('org'),
                  'link': e.get('link'), 'npages': v['npages'],
                  'view_pages': sorted(pages, key=lambda p: int(p.split('-')[1])),
                  'poor_pages': poor_pages,
                  'ocr_hits': v['pages']})
items.sort(key=lambda x: (x['year'] or 0, x['pdf']))
os.makedirs('batches', exist_ok=True)
batch, cost, n = [], 0, len(glob.glob('batches/*.json'))
for it in items:
    c = len(it['view_pages'])
    if batch and cost + c > budget:
        json.dump(batch, open(f'batches/b{n:03d}_{cat}.json', 'w'), ensure_ascii=False, indent=1); n += 1
        batch, cost = [], 0
    batch.append(it); cost += c
if batch:
    json.dump(batch, open(f'batches/b{n:03d}_{cat}.json', 'w'), ensure_ascii=False, indent=1)
print(cat, len(items), 'pdfs;', sum(len(i['view_pages']) for i in items), 'page views')
