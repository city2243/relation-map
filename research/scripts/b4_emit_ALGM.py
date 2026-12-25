import json
SCR = "/tmp/claude-0/s/701532693709/scratchpad"
def emit(ticker, form, period, src_file, rows):
    text = open(f"{SCR}/cand4/{src_file}", encoding="utf-8").read()
    out, seen = [], set()
    for r in rows:
        key = (r["target"], r["relation"])
        assert key not in seen, key; seen.add(key)
        assert len(r["quote"]) <= 400, (ticker, r["target"], len(r["quote"]))
        assert r["quote"] in text, (ticker, r["target"], "QUOTE NOT FOUND")
        out.append(json.dumps({"source": ticker, "target": r["target"], "relation": r["relation"],
            "direction": r["direction"], "quote": r["quote"], "form": form, "period": period,
            "certainty": r.get("certainty", "stated")}, ensure_ascii=False))
    with open(f"{SCR}/out4/{ticker}.jsonl", "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    return len(out)
def R(t, rel, d, q, c="stated"):
    return {"target": t, "relation": rel, "direction": d, "quote": q, "certainty": c}

q_polar = "We also maintain manufacturing relationships with Polar Semiconductor, LLC (“Polar”) in North America and various internal and external assembly and test partners across Asia to provide customers with flexibility in supply chain configurations."
q_fab = "Our primary fab partners currently include UMC, PSL, Tower and TSMC."
q_psl = "Immediately following the PSL Closing and associated completion of the recapitalization and reorganization transactions contemplated by the Limited Partnership Agreement, the Company’s ownership of PSL Parent was approximately 10.2%."
q_board = "Mr. D’Antilio currently serves on the board of directors of Polar as a representative of Allegro."
q_sanken_c = "For the fiscal year ended March 29, 2024, Sanken Electric Co., Ltd. (“Sanken”) accounted for 0.6 % of total net sales."
q_sanken_d = "On March 30, 2023, the Company entered into a termination of the distribution agreement with Sanken (the “Termination Agreement”)."
q_sanken_p = "At the PSL Closing, the Company, Sanken and Subscriber entered into an amended and restated limited partnership agreement (the “Limited Partnership Agreement”) with Polar Semiconductor GP I, LLC."
q_crocus = "On August 7, 2023, the Company entered into an Agreement and Plan of Merger (the “Merger Agreement”) with Crocus Technology International Corp., (“Crocus”). Pursuant to the terms and conditions of the Merger Agreement, on October 31, 2023 (the “Closing Date”), the Company acquired all of the outstanding equity interests of Crocus."
q_phil = "The Company, through its wholly owned subsidiary, Allegro MicroSystems Philippines, Inc., has a defined benefit pension plan, which is a noncontributory plan that covers substantially all employees of this subsidiary."
q_lp = "Amended and Restated Limited Partnership Agreement of Polar Semiconductor, L.P. by and among Polar Semiconductor, LP, Polar Semiconductor GP I, LLC, Allegro MicroSystems, Inc., Sanken Electric Co., Ltd, and PS Investment Aggregator, LP"
ALGM = [
 R("Polar Semiconductor, LLC","foundry","filer_buys_from",q_polar),
 R("UMC","foundry","filer_buys_from",q_fab),
 R("PSL","foundry","filer_buys_from",q_fab),
 R("Tower","foundry","filer_buys_from",q_fab),
 R("TSMC","foundry","filer_buys_from",q_fab),
 R("PSL Parent","investee","filer_owns",q_psl),
 R("Polar Semiconductor, LLC","other","other",q_board),
 R("Sanken Electric Co., Ltd.","customer","filer_sells_to",q_sanken_c),
 R("Sanken Electric Co., Ltd.","distributor","filer_sells_to",q_sanken_d),
 R("Sanken Electric Co., Ltd.","partner","peer",q_sanken_p),
 R("PS Investment Aggregator, LP","partner","peer",q_lp),
 R("Crocus Technology International Corp.","acquirer_of","filer_owns",q_crocus),
 R("Allegro MicroSystems Philippines, Inc.","subsidiary","filer_owns",q_phil),
]
print("ALGM", emit("ALGM","10-K","2026-03-27","ALGM_10-K_2026-03-27.txt",ALGM))
