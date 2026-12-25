import json, os
BASE = "/tmp/claude-0/s/701532693709/scratchpad"
CAND = os.path.join(BASE, "cand")
OUT = os.path.join(BASE, "out")

_cache = {}
def src(fname):
    if fname not in _cache:
        with open(os.path.join(CAND, fname), encoding="utf-8") as f:
            _cache[fname] = f.read()
    return _cache[fname]

def row(source, target, relation, direction, quote, fname, form, period, certainty="stated"):
    assert quote in src(fname), (fname, target, quote[:70])
    assert len(quote) <= 400, (target, len(quote))
    return {"source": source, "target": target, "relation": relation, "direction": direction,
            "quote": quote, "form": form, "period": period, "certainty": certainty}

DK = "DELL_10-K_2026-01-30.txt"; DP = "2026-01-30"
HK = "HPQ_10-K_2026-10-31.txt"; HP_ = "2026-10-31"

dell = [
 row("DELL","VMware","distributor","filer_buys_from",
     "On March 25, 2024, we terminated our Commercial Framework Agreement with VMware, whereby we acted as a distributor of VMware standalone products and services.",
     DK,"10-K",DP),
 row("DELL","Secureworks","subsidiary","other",
     "as well as the accounts of Secureworks, which, as indicated in Note 1 of the Notes to the Consolidated Financial Statements, was majority-owned by Dell Technologies until its sale on February 3, 2025.",
     DK,"10-K",DP),
 row("DELL","Sophos Inc.","other","other",
     "On February 3, 2025, Secureworks was acquired by Sophos Inc., an affiliate of Thoma Bravo, L.P.",
     DK,"10-K",DP),
 row("DELL","Silver Lake Partners","other","owned_by",
     "and certain investment funds affiliated with Silver Lake Partners (the “SLP stockholders”) collectively held common stock representing approximately 91.7% of the total voting power of our outstanding common stock as of March 9, 2026.",
     DK,"10-K",DP),
 row("DELL","Comenity Capital Bank","lender_or_financing","other",
     "On October 4, 2023, the Company established a new consumer revolving financing program with Comenity Capital Bank, a subsidiary of Bread Financial Holdings, Inc. (“Bread”), under which transactions are originated, owned, serviced, and collected by Bread.",
     DK,"10-K",DP),
 row("DELL","Bread Financial Holdings, Inc.","lender_or_financing","other",
     "On October 4, 2023, the Company established a new consumer revolving financing program with Comenity Capital Bank, a subsidiary of Bread Financial Holdings, Inc. (“Bread”), under which transactions are originated, owned, serviced, and collected by Bread.",
     DK,"10-K",DP),
 row("DELL","Dell Financial Services","subsidiary","filer_owns",
     "The Company’s wholly-owned subsidiary Dell Financial Services and its affiliates (“DFS”) act as a lessor to provide equipment financing to customers through a variety of lease arrangements.",
     DK,"10-K",DP),
 row("DELL","Dell International L.L.C.","subsidiary","filer_owns",
     "The Company’s outstanding senior notes (“Senior Notes”) are registered, unsecured, and issued by Dell International L.L.C. and EMC Corporation (the “Issuers”), both of which are wholly-owned subsidiaries of Dell Technologies Inc.",
     DK,"10-K",DP),
 row("DELL","EMC Corporation","subsidiary","filer_owns",
     "The Company’s outstanding senior notes (“Senior Notes”) are registered, unsecured, and issued by Dell International L.L.C. and EMC Corporation (the “Issuers”), both of which are wholly-owned subsidiaries of Dell Technologies Inc.",
     DK,"10-K",DP),
 row("DELL","EMC Corporation","acquirer_of","filer_owns",
     "In connection with our acquisition by merger of EMC Corporation in 2016, all of the tangible and intangible assets and liabilities were accounted for and recognized at fair value on the transaction date.",
     DK,"10-K",DP),
 row("DELL","Denali Intermediate, Inc.","subsidiary","filer_owns",
     "The Senior Notes are guaranteed on a joint and several unsecured basis by Dell Technologies Inc. and its wholly-owned subsidiaries, Denali Intermediate, Inc. and Dell Inc. (collectively, the “Guarantors”).",
     DK,"10-K",DP),
 row("DELL","Dell Inc.","subsidiary","filer_owns",
     "The Senior Notes are guaranteed on a joint and several unsecured basis by Dell Technologies Inc. and its wholly-owned subsidiaries, Denali Intermediate, Inc. and Dell Inc. (collectively, the “Guarantors”).",
     DK,"10-K",DP),
]

canon_q = "For example, we rely on Canon for certain laser printer engines and laser toner cartridges and certain key suppliers for application specific integrated circuits (“ASICs”)."
proc_q = "We also rely on Intel, AMD, and NVIDIA, or other suppliers to provide us with a sufficient supply of processors for the majority of our PCs and workstations."
cust_q = "Two customers, TD Synnex Corp and Ingram Micro, Inc., accounted for 11 % and 10% of HP’s net revenue for fiscal year 2026, respectively."
ps_q = "Our primary competitors include Acer Inc., Apple Inc., ASUSTeK Computer Inc., Dell Technologies Inc., Huawei Technologies Co., Ltd., Lenovo Group Limited, Logitech International S.A., Microsoft Corporation, Samsung Electronics Co., Ltd., and Toshiba Corporation."
pr_q = "Our primary competitors include Brother Industries, Ltd., Canon Inc., Pantum International Limited, Seiko Epson Corporation, The Ricoh Company Ltd., and Xerox Corporation."

hpq = [
 row("HPQ","Canon","component_supplier","filer_buys_from", canon_q, HK,"10-K",HP_),
 row("HPQ","Intel","component_supplier","filer_buys_from", proc_q, HK,"10-K",HP_),
 row("HPQ","AMD","component_supplier","filer_buys_from", proc_q, HK,"10-K",HP_),
 row("HPQ","NVIDIA","component_supplier","filer_buys_from", proc_q, HK,"10-K",HP_),
 row("HPQ","TD Synnex Corp","customer","filer_sells_to", cust_q, HK,"10-K",HP_),
 row("HPQ","Ingram Micro, Inc.","customer","filer_sells_to", cust_q, HK,"10-K",HP_),
 row("HPQ","Hewlett Packard Enterprise","other","other",
     "We and Hewlett Packard Enterprise entered into a separation and distribution agreement and various other agreements in connection with the separation of the two businesses.",
     HK,"10-K",HP_),
 row("HPQ","Hewlett-Packard India Sales Private Limited","subsidiary","filer_owns",
     "issued notices to Hewlett-Packard India Sales Private Limited (“HP India”), a subsidiary of HP",
     HK,"10-K",HP_),
]
for t in ["Acer Inc.","Apple Inc.","ASUSTeK Computer Inc.","Dell Technologies Inc.","Huawei Technologies Co., Ltd.",
          "Lenovo Group Limited","Logitech International S.A.","Microsoft Corporation","Samsung Electronics Co., Ltd."]:
    hpq.append(row("HPQ", t, "competitor", "peer", ps_q, HK,"10-K",HP_))
for t in ["Brother Industries, Ltd.","Canon Inc.","Pantum International Limited","Seiko Epson Corporation",
          "The Ricoh Company Ltd.","Xerox Corporation"]:
    hpq.append(row("HPQ", t, "competitor", "peer", pr_q, HK,"10-K",HP_))
assert sum(1 for r in hpq if r["relation"]=="competitor") == 15

for tk, rows in (("DELL", dell), ("HPQ", hpq)):
    with open(os.path.join(OUT, f"{tk}.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(tk, len(rows))
