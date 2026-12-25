import json
recs = {json.loads(l)['id']: json.loads(l) for l in open('mi2_in/g2.jsonl')}
rows = [
  {"id": "M1212", "target": "保瑞生技",
   "relation": "divested", "status": "proposed",
   "quote": "並處分持有保瑞生技98.14%之全數股權"},
]
seen = set(); out = []
for r in rows:
    rec = recs[r['id']]
    assert r['target'] in r['quote'], ('target not in quote', r)
    assert len(r['quote']) <= 200
    assert r['quote'] in rec['text'] or r['quote'] in rec['title'], ('quote not in text/title', r)
    assert r['quote'] not in rec['head'] or r['quote'] in rec['text']
    key = (r['id'], r['target'], r['relation'])
    assert key not in seen
    seen.add(key)
    assert not any(a.startswith(r['target']) and r['relation'] in a for a in rec['already'])
    out.append(r)
with open('mi2_out/g2.jsonl', 'w') as f:
    for r in out:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print('rows written:', len(out))
