import json, glob, os
BASE = '/tmp/claude-0/s/701532693709/scratchpad'
RELS = {"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","customer","distributor","licensor","licensee","partner","joint_venture","investee","subsidiary","acquirer_of","acquired_by","lender_or_financing","litigation_counterparty","competitor","other"}
DIRS = {"filer_buys_from","filer_sells_to","filer_owns","owned_by","peer","other"}
CERTS = {"stated","conditional"}

def emit(ticker, rows):
    """rows: list of (target, relation, direction, quote, certainty)."""
    path = glob.glob(f'{BASE}/cand4/{ticker}_*.txt')[0]
    text = open(path, encoding='utf-8').read()
    header = text.split('\n')[:2]
    form = header[0].split()[2]
    period = header[0].split('period ')[1].split(' ')[0]
    errs, out, seen = [], [], set()
    for (target, rel, d, q, c) in rows:
        if rel not in RELS: errs.append(f'bad rel {rel}'); continue
        if d not in DIRS: errs.append(f'bad dir {d}'); continue
        if c not in CERTS: errs.append(f'bad cert {c}'); continue
        if len(q) > 400: errs.append(f'quote too long {target}'); continue
        if q not in text: errs.append(f'QUOTE NOT FOUND for {target}: {q[:60]}'); continue
        key = (target, rel)
        if key in seen: continue
        seen.add(key)
        out.append({"source": ticker, "target": target, "relation": rel, "direction": d,
                    "quote": q, "form": form, "period": period, "certainty": c})
    if errs:
        print('\n'.join(errs)); raise SystemExit(1)
    op = f'{BASE}/out4/{ticker}.jsonl'
    with open(op, 'w', encoding='utf-8') as f:
        for o in out: f.write(json.dumps(o, ensure_ascii=False) + '\n')
    print(ticker, 'rows', len(out), 'form', form, 'period', period)
