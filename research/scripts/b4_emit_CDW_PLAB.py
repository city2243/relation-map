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

# ---- CDW ----
vq = "We offer more than 100,000 products and services from more than 1,000 vendor partners, including well-established companies such as Adobe, APC, Apple, Amazon Web Services, Broadcom Inc., Cisco, Dell Technologies, Google, Hewlett Packard Enterprise, HP Inc., IBM, Intel, Lenovo, Microsoft, NetApp, Nutanix, Nvidia, Palo Alto Networks, Pure Storage, and Samsung"
CDW = [{"target":t,"relation":"supplier","direction":"filer_buys_from","quote":vq} for t in
  ["Adobe","APC","Apple","Amazon Web Services","Broadcom Inc.","Cisco","Dell Technologies","Google","Hewlett Packard Enterprise","HP Inc.","IBM","Intel","Lenovo","Microsoft","NetApp","Nutanix","Nvidia","Palo Alto Networks","Pure Storage","Samsung"]]
dq = "In addition, purchases from two wholesale distributors, Ingram Micro and TD SYNNEX, represent over 25% of our total purchases."
CDW += [{"target":"Ingram Micro","relation":"distributor","direction":"filer_buys_from","quote":dq},
        {"target":"TD SYNNEX","relation":"distributor","direction":"filer_buys_from","quote":dq}]
CDW += [{"target":"Mission","relation":"acquirer_of","direction":"filer_owns",
         "quote":"On November 27, 2024, the Company completed its acquisition of Mission through a purchase of all the issued and outstanding equity interests for a base purchase price of $ 330 million."}]
cq = "Credit Agreement, dated as of December 17, 2025, by and among CDW LLC, CDW Finance Holdings Limited, the guarantors party thereto, the lenders party thereto, JPMorgan Chase Bank, N.A., as administrative agent, Wells Fargo Commercial Distribution Finance, LLC, as floorplan funding agent"
CDW += [{"target":"JPMorgan Chase Bank, N.A.","relation":"lender_or_financing","direction":"other","quote":cq},
        {"target":"Wells Fargo Commercial Distribution Finance, LLC","relation":"lender_or_financing","direction":"other","quote":cq}]
sq = "Parent has two 100% owned subsidiaries, CDW LLC and CDW Finance Corporation."
CDW += [{"target":"CDW LLC","relation":"subsidiary","direction":"filer_owns","quote":sq},
        {"target":"CDW Finance Corporation","relation":"subsidiary","direction":"filer_owns","quote":sq}]
print("CDW", emit("CDW","10-K","2025-12-31","CDW_10-K_2025-12-31.txt",CDW))

# ---- PLAB ----
comp = "Our competitors include Compugraphics International, Ltd., Dai Nippon Printing Co., Ltd (outside of Taiwan and China), Hoya Corporation, LG Innotek Co., Ltd., Shenzhen Newway Photomask Making Co., Ltd., Shenzhen Qingyi Photomask, Ltd., SK-Electronics Co., Ltd., Taiwan Mask Corporation, and Tekscend Photomask."
PL = [{"target":t,"relation":"competitor","direction":"peer","quote":comp} for t in
  ["Compugraphics International, Ltd.","Dai Nippon Printing Co., Ltd","Hoya Corporation","LG Innotek Co., Ltd.","Shenzhen Newway Photomask Making Co., Ltd.","Shenzhen Qingyi Photomask, Ltd.","SK-Electronics Co., Ltd.","Taiwan Mask Corporation","Tekscend Photomask"]]
PL += [{"target":"Xiamen American Japan Photronics Mask Co., Ltd.","relation":"joint_venture","direction":"peer",
        "quote":"PDMCX Xiamen American Japan Photronics Mask Co., Ltd., a joint venture of Photronics and DNP"},
       {"target":"Dai Nippon Printing Co., Ltd","relation":"joint_venture","direction":"peer",
        "quote":"Joint Venture Operating Agreement dated November 20, 2013, between the Company and Dai Nippon Printing Co., Ltd."},
       {"target":"Dai Nippon Printing Co., Ltd","relation":"other","direction":"other",
        "quote":"Outsourcing Agreement dated November 20, 2013, among the Company, Dai Nippon Printing Co., Ltd and Photronics Semiconductor Mask Corporation"},
       {"target":"Photronics Semiconductor Mask Corporation","relation":"other","direction":"other",
        "quote":"License Agreement dated November 20, 2013, between the Company and Photronics Semiconductor Mask Corporation"},
       {"target":"Industrial and Commercial Bank of China Limited Xiamen Xiang’an Branch","relation":"lender_or_financing","direction":"other",
        "quote":"Working Capital Loan Agreement between Industrial and Commercial Bank of China Limited Xiamen Xiang’an Branch and Photronics DNP Mask Corporation Xiamen effective as of November 7, 2018"},
       {"target":"Bank of America, N.A.","relation":"lender_or_financing","direction":"other",
        "quote":"On December 1, 2026, Photronics, Inc., as borrower, and our subsidiaries Photronics Texas Allen Inc., and Photronics Idaho, Inc., as guarantors, entered into a credit agreement (“Credit Agreement”) with Bank of America, N.A., as administrative agent, swingline lender and letter of credit agent and such other lenders as have or may thereafter become a party to the Credit Agreement."},
       {"target":"Photronics Texas Allen Inc.","relation":"subsidiary","direction":"filer_owns",
        "quote":"On December 1, 2026, Photronics, Inc., as borrower, and our subsidiaries Photronics Texas Allen Inc., and Photronics Idaho, Inc., as guarantors, entered into a credit agreement (“Credit Agreement”) with Bank of America, N.A., as administrative agent, swingline lender and letter of credit agent and such other lenders as have or may thereafter become a party to the Credit Agreement."},
       {"target":"Photronics Idaho, Inc.","relation":"subsidiary","direction":"filer_owns",
        "quote":"On December 1, 2026, Photronics, Inc., as borrower, and our subsidiaries Photronics Texas Allen Inc., and Photronics Idaho, Inc., as guarantors, entered into a credit agreement (“Credit Agreement”) with Bank of America, N.A., as administrative agent, swingline lender and letter of credit agent and such other lenders as have or may thereafter become a party to the Credit Agreement."},
       {"target":"Photronics Singapore PTE. LTD.","relation":"subsidiary","direction":"filer_owns",
        "quote":"In January 2018, Photronics, Inc., through its wholly-owned subsidiary Photronics Singapore PTE. LTD."},
]
print("PLAB", emit("PLAB","10-K","2026-10-31","PLAB_10-K_2026-10-31.txt",PL))
