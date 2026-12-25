import json, os
BASE = "/tmp/claude-0/s/701532693709/scratchpad"
REL = {"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","customer","distributor","licensor","licensee","partner","joint_venture","investee","subsidiary","acquirer_of","acquired_by","lender_or_financing","litigation_counterparty","competitor","other"}
DIR = {"filer_buys_from","filer_sells_to","filer_owns","owned_by","peer","other"}
src = {"AEIS":"AEIS_10-K_2025-12-31.txt","CLFD":"CLFD_10-K_2026-09-30.txt","CEVA":"CEVA_10-K_2025-12-31.txt","SEDG":"SEDG_10-K_2025-12-31.txt","AXTI":"AXTI_10-K_2025-12-31.txt","LFUS":"LFUS_10-K_2025-12-27.txt"}
for t, fn in src.items():
    text = open(os.path.join(BASE,"cand4",fn),encoding="utf-8").read()
    rows = [json.loads(l) for l in open(os.path.join(BASE,"out4",t+".jsonl"),encoding="utf-8")]
    errs = []
    keys=set()
    for r in rows:
        if r["quote"] not in text: errs.append("notsub:"+r["target"])
        if len(r["quote"])>400: errs.append("long:"+r["target"])
        if r["relation"] not in REL: errs.append("rel:"+r["relation"])
        if r["direction"] not in DIR: errs.append("dir:"+r["direction"])
        if (r["target"],r["relation"]) in keys: errs.append("dup:"+r["target"])
        keys.add((r["target"],r["relation"]))
    print(t, len(rows), "errors:", errs or "none")
