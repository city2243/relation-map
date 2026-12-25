import json, sys
inp = '/tmp/claude-0/s/701532693709/scratchpad/mi2_in/g14.jsonl'
out = '/tmp/claude-0/s/701532693709/scratchpad/mi2_out/g14.jsonl'
rows = [
 {"id": "M0817", "target": "ADVANCED-CONNECTEK LAO SOLE CO., LTD.", "relation": "investee",
  "status": "completed_or_decided",
  "quote": "代重要子公司Grand Assets Limited公告取得ADVANCED-CONNECTEK LAO SOLE CO., LTD. 100% 股權"},
 {"id": "M0235", "target": "Famous Rise International Limited", "relation": "divested",
  "status": "completed_or_decided",
  "quote": "代子公司 Dominant Elite Holdings Limited公告處分 Famous Rise International Limited股份"},
]
recs = {}
for l in open(inp):
    r = json.loads(l); recs[r['id']] = r
seen = set(); good = []
for row in rows:
    r = recs[row['id']]
    ok = (row['quote'] in r['text'] or row['quote'] in r['title']) and row['target'] in row['quote'] and len(row['quote']) <= 200
    key = (row['id'], row['target'], row['relation'])
    if ok and key not in seen:
        seen.add(key); good.append(row)
    else:
        print('DROP', key, ok, file=sys.stderr)
with open(out, 'w') as f:
    for row in good:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
print('written', len(good), 'records in', len(recs))
