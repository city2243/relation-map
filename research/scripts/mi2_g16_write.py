import json
IN = '/tmp/claude-0/s/701532693709/scratchpad/mi2_in/g16.jsonl'
OUT = '/tmp/claude-0/s/701532693709/scratchpad/mi2_out/g16.jsonl'
rows_spec = [
    {"id": "M0634", "target": "Future", "relation": "investee",
     "status": "completed_or_decided", "quote": "收購Future 100%股權"},
    {"id": "M0992", "target": "YeaShin Construction Sdn. Bhd.", "relation": "investee",
     "status": "completed_or_decided", "quote": "購入子公司YeaShin Construction Sdn. Bhd.股權公告"},
    {"id": "M0028", "target": "福建福欣特殊鋼有限公司", "relation": "investee",
     "status": "completed_or_decided",
     "quote": "本公司間接持股大陸福建福欣特殊鋼有限公司為償還借款及改善財務結構辦理現金增資"},
]
recs = {}
for l in open(IN, encoding='utf-8'):
    r = json.loads(l); recs[r['id']] = r
out = []
seen = set()
for s in rows_spec:
    r = recs[s['id']]
    already = [a.rsplit(' (', 1)[0] for a in r['already']]
    assert s['target'] not in already, s
    src = r['title'] + '\n' + r['text']
    assert s['target'] in s['quote'], ('target not in quote', s)
    assert len(s['quote']) <= 200, s
    assert (s['quote'] in r['title']) or (s['quote'] in r['text']), ('quote not substring', s)
    key = (s['id'], s['target'], s['relation'])
    assert key not in seen
    seen.add(key)
    out.append(s)
with open(OUT, 'w', encoding='utf-8') as f:
    for s in out:
        f.write(json.dumps(s, ensure_ascii=False) + '\n')
print('written', len(out), 'rows;', 'input records', len(recs))
