import json
base='/tmp/claude-0/s/701532693709/scratchpad'
rows=[json.loads(l) for l in open(base+'/mi2_in/g15.jsonl')]
byid={r['id']:r for r in rows}
new=[
 {"id":"M1476","target":"Humax Networks, Inc.","relation":"investee","status":"unknown",
  "quote":"參與Humax Networks, Inc.現金增資案"},
 {"id":"M1252","target":"Primevera","relation":"investee","status":"proposed",
  "quote":"加上簽約後19%之Primevera股權價值約779萬美元"},
 {"id":"M0674","target":"AERKOMM Inc.","relation":"contract_counterparty","status":"proposed",
  "quote":"透過本次投資，公司將與 AKOM 旗下全資子公司 AERKOMM Inc. 建立深度的戰略聯盟"},
]
out=[]; seen=set(); ok=True
for n in new:
    r=byid[n['id']]
    q=n['quote']
    if not (q in r['text'] or q in r['title']): print('FAIL substring', n['id']); ok=False; continue
    if n['target'] not in q: print('FAIL target not in quote', n['id']); ok=False; continue
    if len(q)>200: print('FAIL len', n['id']); ok=False; continue
    k=(n['id'],n['target'],n['relation'])
    if k in seen: print('DUP',k); ok=False; continue
    seen.add(k); out.append(n)
with open(base+'/mi2_out/g15.jsonl','w') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
print('ok' if ok else 'ERRORS', len(out))
