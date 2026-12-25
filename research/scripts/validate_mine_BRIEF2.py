import json, sys, os, importlib.util

SCR = "/tmp/claude-0/s/701532693709/scratchpad"
CAND = os.path.join(SCR, "cand2")
OUT = os.path.join(SCR, "out2")
RELS = {"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","customer","distributor","licensor","licensee","partner","joint_venture","investee","subsidiary","acquirer_of","acquired_by","lender_or_financing","litigation_counterparty","competitor","other"}
DIRS = {"filer_buys_from","filer_sells_to","filer_owns","owned_by","peer","other"}

for ticker in sys.argv[1:]:
    spec = importlib.util.spec_from_file_location("rows_" + ticker, os.path.join(SCR, f"rows_{ticker}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    fname = [f for f in os.listdir(CAND) if f.startswith(ticker + "_")]
    assert len(fname) == 1, fname
    text = open(os.path.join(CAND, fname[0]), encoding="utf-8").read()
    parts = text.splitlines()[0].lstrip("# ").split()
    form, period = parts[1], parts[3]

    seen, rows, errs = set(), [], []
    for i, (target, rel, direc, quote, cert) in enumerate(mod.ROWS):
        if quote not in text:
            errs.append(f"{ticker} row {i} {target}: quote NOT FOUND")
        if len(quote) > 400:
            errs.append(f"{ticker} row {i} {target}: quote too long {len(quote)}")
        if rel not in RELS: errs.append(f"{ticker} row {i}: bad relation {rel}")
        if direc not in DIRS: errs.append(f"{ticker} row {i}: bad direction {direc}")
        if cert not in ("stated", "conditional"): errs.append(f"{ticker} row {i}: bad certainty")
        if (target, rel) in seen: errs.append(f"{ticker} row {i}: duplicate {(target, rel)}")
        seen.add((target, rel))
        rows.append({"source": ticker, "target": target, "relation": rel, "direction": direc,
                     "quote": quote, "form": form, "period": period, "certainty": cert})
    if errs:
        print("\n".join(errs))
        continue
    with open(os.path.join(OUT, f"{ticker}.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{ticker}: {len(rows)} rows written, form={form}, period={period}")
