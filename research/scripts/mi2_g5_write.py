import json
SRC = '/tmp/claude-0/s/701532693709/scratchpad/mi2_in/g5.jsonl'
OUT = '/tmp/claude-0/s/701532693709/scratchpad/mi2_out/g5.jsonl'
rows = [
    {"id": "M1474", "target": "Humax Networks, Inc.", "relation": "investee", "status": "unknown",
     "quote": "支持Superhero Patterns, Inc.強化財務結構及參與Humax Networks, Inc.現金增資案"},
    {"id": "M0643", "target": "安瑞-KY", "relation": "investee", "status": "completed_or_decided",
     "quote": "本公司擬取得至偉科技股份有限公司100%股權，以間接取得安瑞-KY(股票代號:3664)之股權。"},
]
recs = {}
for l in open(SRC, encoding='utf-8'):
    d = json.loads(l); recs[d['id']] = d
seen = set(); good = []
for r in rows:
    d = recs[r['id']]
    key = (r['id'], r['target'], r['relation'])
    ok = (r['target'] in r['quote'] and len(r['quote']) <= 200 and
          (r['quote'] in d['text'] or r['quote'] in d['title']) and
          r['relation'] not in () and key not in seen and
          not any(r['target'] in a for a in d['already'] if r['relation'] in a))
    if ok:
        seen.add(key); good.append(r)
    else:
        print('DROP', key)
with open(OUT, 'w', encoding='utf-8') as f:
    for r in good:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print('rows written', len(good), 'records', len(recs))
