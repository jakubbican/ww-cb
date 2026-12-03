"""Parse kanoe.cz year pages into a flat JSON index of events and result links."""
import re, json, glob, os, html as H

out = []
for f in sorted(glob.glob('years/*.html')):
    y = int(os.path.basename(f)[:4])
    h = open(f, encoding='utf-8', errors='ignore').read()
    i = h.find('Kalendář akcí')
    if i < 0:
        continue
    body = h[i:]
    end = body.find('swks-footer')
    if end > 0:
        body = body[:end]
    # split by event header links
    parts = re.split(r'(?=<a [^>]*href="/zavody/slalom-sjezd\?link=\d+")', body)
    for p in parts[1:]:
        m = re.match(r'<a [^>]*href="/zavody/slalom-sjezd\?link=(\d+)"', p)
        lid = m.group(1)
        text = H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' | ', p)))
        links = re.findall(r'href="([^"]+)"', p)
        res = [l for l in links if 'csk-vysledky' in l or l.lower().endswith(('.pdf', '.xls', '.xlsx', '.htm', '.html', '.txt', '.doc'))]
        res = [l for l in res if 'kalendarcsk' not in l]
        out.append({'year': y, 'link': lid, 'text': text[:600], 'results': sorted(set(res))})
json.dump(out, open('index.json', 'w'), ensure_ascii=False, indent=0)
print(len(out), 'events;', sum(len(e['results']) for e in out), 'result links')
from collections import Counter
c = Counter(e['year'] for e in out)
r = Counter(e['year'] for e in out if e['results'])
print(' '.join(f"{y}:{c[y]}/{r[y]}" for y in sorted(c)))
