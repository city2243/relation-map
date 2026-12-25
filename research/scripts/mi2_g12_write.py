import json, os
BASE = '/tmp/claude-0/s/701532693709/scratchpad'
IN = os.path.join(BASE, 'mi2_in', 'g12.jsonl')
OUT_DIR = os.path.join(BASE, 'mi2_out')
OUT = os.path.join(OUT_DIR, 'g12.jsonl')

rows = [
    {"id": "M1210", "target": "Upsher-Smith Laboratories, LLC", "relation": "investee",
     "status": "completed_or_decided",
     "quote": "取得最終Upsher-Smith Laboratories, LLC.之公司全數股權"},
    {"id": "M0829", "target": "REAL TECH HOLDINGS LIMITED", "relation": "share_buyer",
     "status": "completed_or_decided",
     "quote": "分別出售予關係人REAL TECH HOLDINGS LIMITED及非關係人Ample Trading,CO., Ltd."},
    {"id": "M0241", "target": "Competition Team Ireland Limited", "relation": "investee",
     "status": "completed_or_decided",
     "quote": "取得Competition Team Ireland Limited股份"},
]

recs = {}
for l in open(IN, encoding='utf-8'):
    r = json.loads(l)
    recs[r['id']] = r

ENUM_REL = {"investee","divested","share_seller","share_buyer","acquirer_of","acquired_by",
            "merger_party","joint_venture_partner","contract_counterparty","litigation_counterparty"}
ENUM_ST = {"completed_or_decided","proposed","terminated","unknown"}

os.makedirs(OUT_DIR, exist_ok=True)
seen = set()
kept = []
for row in rows:
    r = recs.get(row['id'])
    if r is None:
        print('DROP no record', row['id']); continue
    ok = True
    if row['relation'] not in ENUM_REL or row['status'] not in ENUM_ST: print('DROP enum', row); continue
    if len(row['quote']) > 200: print('DROP long', row['id']); continue
    if row['target'] not in row['quote']: print('DROP target-not-in-quote', row['id']); continue
    if not (row['quote'] in r['text'] or row['quote'] in r['title']): print('DROP quote-not-in-text/title', row['id']); continue
    if row['quote'] in r['head'] and row['quote'] not in r['text']: print('DROP quote-only-in-head', row['id']); continue
    key = (row['id'], row['target'], row['relation'])
    if key in seen: print('DROP dup', key); continue
    already = [a.lower() for a in r.get('already', [])]
    if any(row['target'].lower() in a and row['relation'] in a for a in already):
        print('DROP already', key); continue
    seen.add(key); kept.append(row)

with open(OUT, 'w', encoding='utf-8') as f:
    for row in kept:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
print('input records:', len(recs), 'rows written:', len(kept))
