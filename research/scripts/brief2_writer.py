import json, os, sys, importlib.util

SCR = "/tmp/claude-0/s/701532693709/scratchpad"
CAND = os.path.join(SCR, "cand2")
OUT = os.path.join(SCR, "out2")
SPEC = os.path.join(SCR, "specs2")

RELS = {"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","customer","distributor","licensor","licensee","partner","joint_venture","investee","subsidiary","acquirer_of","acquired_by","lender_or_financing","litigation_counterparty","competitor","other"}
DIRS = {"filer_buys_from","filer_sells_to","filer_owns","owned_by","peer","other"}

ticker = sys.argv[1]
spec = importlib.util.spec_from_file_location("rows_" + ticker, os.path.join(SPEC, f"{ticker}.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

fname = [f for f in os.listdir(CAND) if f.startswith(ticker + "_") and f.endswith(".txt")]
assert len(fname) == 1, fname
fname = fname[0]
text = open(os.path.join(CAND, fname), encoding="utf-8").read()
hdr = text.splitlines()[0]
parts = hdr.lstrip("# ").split()
form = parts[1]
period = parts[3]

seen = set()
rows = []
errs = []
for i, (target, rel, direc, quote, cert) in enumerate(mod.ROWS):
    if quote not in text:
        errs.append(f"row {i} {target}: quote NOT FOUND")
    if len(quote) > 400:
        errs.append(f"row {i} {target}: quote too long {len(quote)}")
    if rel not in RELS: errs.append(f"row {i}: bad relation {rel}")
    if direc not in DIRS: errs.append(f"row {i}: bad direction {direc}")
    if cert not in ("stated", "conditional"): errs.append(f"row {i}: bad certainty")
    key = (target, rel)
    if key in seen: errs.append(f"row {i}: duplicate {key}")
    seen.add(key)
    rows.append({"source": ticker, "target": target, "relation": rel, "direction": direc,
                 "quote": quote, "form": form, "period": period, "certainty": cert})

if errs:
    print("\n".join(errs))
    sys.exit(1)

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, f"{ticker}.jsonl"), "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(f"{ticker}: {len(rows)} rows written, form={form}, period={period}")
