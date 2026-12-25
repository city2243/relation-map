import json, sys
SCR = "/tmp/claude-0/s/701532693709/scratchpad"
def emit(ticker, form, period, src_file, rows):
    text = open(f"{SCR}/cand4/{src_file}", encoding="utf-8").read()
    out = []
    for r in rows:
        assert len(r["quote"]) <= 400, (ticker, r["target"], len(r["quote"]))
        assert r["quote"] in text, (ticker, r["target"], "QUOTE NOT FOUND")
        obj = {"source": ticker, "target": r["target"], "relation": r["relation"],
               "direction": r["direction"], "quote": r["quote"], "form": form,
               "period": period, "certainty": r.get("certainty", "stated")}
        out.append(json.dumps(obj, ensure_ascii=False))
    with open(f"{SCR}/out4/{ticker}.jsonl", "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    return len(out)

ARW_rows = [
 {"target":"Marubun Corporation","relation":"joint_venture","direction":"filer_owns",
  "quote":"The company owns a 50 % interest in two joint ventures with Marubun Corporation (collectively “Marubun/Arrow”) and a 50 % interest in one other joint venture. These investments are accounted for using the equity method."},
 {"target":"Arrow EMEA Funding Corp B.V.","relation":"subsidiary","direction":"filer_owns",
  "quote":"The consolidated financial statements of Arrow Electronics, Inc. (the “company” or “Arrow”) include the accounts of the company, its majority-owned subsidiaries, and Arrow EMEA Funding Corp B.V. (see Note 4). All significant intercompany transactions are eliminated."},
]
lend_q = "Fifth Amended and Restated Credit Agreement dated as of June 27, 2025, among Arrow Electronics, Inc. and certain of its subsidiaries, as borrowers; the lenders from time to time parties thereto; JPMorgan Chase Bank, N.N. as administrative agent; and Bank of America, N.A., BNP Paribas, ING Bank N.V., Dublin Branch, and Mizhuho Bank, Ltd. As syndication agents"
for t in ["JPMorgan Chase Bank, N.N.","Bank of America, N.A.","BNP Paribas","ING Bank N.V.","Mizhuho Bank, Ltd."]:
    ARW_rows.append({"target":t,"relation":"lender_or_financing","direction":"other","quote":lend_q})
print("ARW", emit("ARW","10-K","2025-12-31","ARW_10-K_2025-12-31.txt",ARW_rows))

VICR_q1 = "We reach and serve customers through several sales channels: a direct sales force; independent, authorized non-stocking distributors in Europe and Asia; and four authorized stocking distributors world-wide: Arrow Electronics, Inc., Digi-Key Corporation, Avnet Electronics, and Mouser Electronics, Inc."
VICR_rows = [{"target":t,"relation":"distributor","direction":"filer_sells_to","quote":VICR_q1}
             for t in ["Arrow Electronics, Inc.","Digi-Key Corporation","Avnet Electronics","Mouser Electronics, Inc."]]
VICR_rows += [
 {"target":"Vicor Japan Company, Ltd.","relation":"subsidiary","direction":"filer_owns",
  "quote":"Vicor Japan Company, Ltd. (“VJCL”), our 92.5%-owned Japanese subsidiary, which is engaged in sales and customer support activities exclusively for the sale of certain products customized by VJCL for the Japanese market, is headquartered in Tokyo, Japan."},
 {"target":"VICR Securities Corporation","relation":"subsidiary","direction":"filer_owns",
  "quote":"Our wholly-owned subsidiary, VICR Securities Corporation, also is located in Andover, Massachusetts."},
 {"target":"Freedom Power Systems, Inc.","relation":"subsidiary","direction":"filer_owns",
  "quote":"Our two Vicor Custom Power tm subsidiaries, Freedom Power Systems, Inc. and Northwest Power, Inc., are located in Cedar Park, Texas, and Milwaukie, Oregon, respectively."},
 {"target":"Northwest Power, Inc.","relation":"subsidiary","direction":"filer_owns",
  "quote":"Our two Vicor Custom Power tm subsidiaries, Freedom Power Systems, Inc. and Northwest Power, Inc., are located in Cedar Park, Texas, and Milwaukie, Oregon, respectively."},
 {"target":"Crest Collaborative of Andover, MA","relation":"partner","direction":"peer",
  "quote":"We also partner with a range of non-profit organizations and have had notable success in our collaboration for over two decades with the Crest Collaborative of Andover, MA, a local advocacy agency, in providing enriching employment opportunities for individuals with disabilities."},
]
print("VICR", emit("VICR","10-K","2025-12-31","VICR_10-K_2025-12-31.txt",VICR_rows))
