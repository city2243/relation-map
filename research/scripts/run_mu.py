import sys
sys.path.insert(0, "/tmp/claude-0/s/701532693709/scratchpad")
from relhelp import build

K = "MU_10-K_2026-09-03.txt"
COMP = ("We face intense competition in the semiconductor memory and storage markets from a number of companies, including "
        "Samsung Electronics Co., Ltd.; SK hynix Inc.; Kioxia Holdings Corporation; Sandisk Corporation; "
        "ChangXin Memory Technologies, Inc. (“CXMT”); and Yangtze Memory Technologies Co., Ltd. (“YMTC”).")

rows = []
for name in ["Samsung Electronics Co., Ltd.", "SK hynix Inc.", "Kioxia Holdings Corporation", "Sandisk Corporation",
             "ChangXin Memory Technologies, Inc.", "Yangtze Memory Technologies Co., Ltd."]:
    rows.append({"file": K, "target": name, "relation": "competitor", "direction": "peer",
                 "quote": COMP, "certainty": "stated"})

rows += [
    {"file": K, "target": "Powerchip Semiconductor Manufacturing Corporation", "relation": "other", "direction": "filer_buys_from",
     "quote": "In March 2026, we completed the acquisition of a wafer fabrication facility in Tongluo, Miaoli County, Taiwan, from Powerchip Semiconductor Manufacturing Corporation for total cash consideration of $ 1.80 billion.",
     "certainty": "stated"},
    {"file": K, "target": "Yangtze Memory Technologies Company, Ltd.", "relation": "litigation_counterparty", "direction": "other",
     "quote": "On November 9, 2023, Yangtze Memory Technologies Company, Ltd. (“YMTC”) filed a patent infringement complaint against Micron and one of its subsidiaries in the U.S. District Court for the Northern District of California (“N.D. Cal.”).",
     "certainty": "stated"},
    {"file": K, "target": "Samsung Electronics Co., Ltd.", "relation": "litigation_counterparty", "direction": "other",
     "quote": "On June 25, 2026, certain individuals and businesses filed a putative class action complaint in N.D. Cal. against Micron, Samsung Electronics Co., Ltd. and one of its subsidiaries, and SK hynix Inc. and one of its subsidiaries, on behalf of a putative class of purchasers of DRAM products",
     "certainty": "stated"},
    {"file": K, "target": "SK hynix Inc.", "relation": "litigation_counterparty", "direction": "other",
     "quote": "On June 25, 2026, certain individuals and businesses filed a putative class action complaint in N.D. Cal. against Micron, Samsung Electronics Co., Ltd. and one of its subsidiaries, and SK hynix Inc. and one of its subsidiaries, on behalf of a putative class of purchasers of DRAM products",
     "certainty": "stated"},
    {"file": K, "target": "Netlist", "relation": "litigation_counterparty", "direction": "other",
     "quote": "On October 5, 2026, Netlist and Micron agreed to dismiss all litigation claims against one another pursuant to settlement and license agreements.",
     "certainty": "stated"},
    {"file": K, "target": "Micron Semiconductor France SAS", "relation": "subsidiary", "direction": "filer_owns",
     "quote": "three complaints against Micron and various combinations of subsidiaries, including MEL, MSP, MSG, and Micron Semiconductor France SAS",
     "certainty": "stated"},
]
build("MU", rows)
