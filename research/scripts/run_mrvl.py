import sys
sys.path.insert(0, "/tmp/claude-0/s/701532693709/scratchpad")
from relhelp import build

K = "MRVL_10-K_2026-01-31.txt"
Q1 = "MRVL_10-Q_2026-05-02.txt"
Q2 = "MRVL_10-Q_2026-08-01.txt"
Q3 = "MRVL_10-Q_2026-10-31.txt"

rows = [
    {"file": K, "target": "XConn Technologies Holdings, Ltd.", "relation": "acquirer_of", "direction": "filer_owns",
     "quote": "we completed the previously announced acquisition of XConn Technologies Holdings, Ltd. (“XConn”)",
     "certainty": "stated"},
    {"file": K, "target": "Celestial AI, Inc.", "relation": "acquirer_of", "direction": "filer_owns",
     "quote": "On February 2, 2026, we completed our acquisition of Celestial AI, Inc. and on February 10, 2026, we completed our acquisition of XConn Technologies.",
     "certainty": "stated"},
    {"file": K, "target": "Infineon Technologies AG", "relation": "other", "direction": "filer_sells_to",
     "quote": "on August 14, 2025, the Company sold its automotive ethernet business to Infineon Technologies AG for $2.5 billion in an all-cash transaction.",
     "certainty": "stated"},
    {"file": K, "target": "JP Morgan Chase Bank, N.A", "relation": "lender_or_financing", "direction": "other",
     "quote": "On December 7, 2020, the Company entered into a term loan credit agreement with a lending syndicate led by JP Morgan Chase Bank, N.A (the “2024 and 2026 Term Loan Agreement”) in order to finance the acquisition of Inphi Corporation (“Inphi”).",
     "certainty": "stated"},
    {"file": K, "target": "Inphi Corporation", "relation": "acquirer_of", "direction": "filer_owns",
     "quote": "in order to finance the acquisition of Inphi Corporation (“Inphi”).",
     "certainty": "stated"},
    {"file": Q2, "target": "Taiwan Semiconductor Manufacturing Company Limited", "relation": "foundry", "direction": "filer_buys_from",
     "quote": "Taiwan Semiconductor Manufacturing Company Limited (\"TSMC\") is currently our sole source foundry for all of our advanced process-node wafers.",
     "certainty": "stated"},
    {"file": Q1, "target": "NVIDIA Corporation", "relation": "partner", "direction": "peer",
     "quote": "During the first quarter of fiscal 2027, Marvell and NVIDIA Corporation (“NVIDIA”) announced a strategic partnership to connect our custom XPUs and compatible scale-up networking with NVIDIA’s AI infrastructure ecosystem.",
     "certainty": "stated"},
    {"file": Q1, "target": "NVIDIA Corporation", "relation": "other", "direction": "other",
     "quote": "On March 31, 2026, we completed the issuance of Series A Convertible Preferred Stock to NVIDIA for an aggregate purchase price of $2.0 billion.",
     "certainty": "stated"},
    {"file": Q3, "target": "Eximietas Design LLC", "relation": "acquirer_of", "direction": "filer_owns",
     "quote": "On October 7, 2026, the Company completed the acquisition of Eximietas Design LLC (“Eximietas”), a silicon design services firm based in the U.S. and India, for a total purchase consideration of $ 111.1 million.",
     "certainty": "stated"},
    {"file": Q3, "target": "Lumentum Holdings Inc.", "relation": "acquirer_of", "direction": "filer_owns",
     "quote": "Subsequent to quarter end, on November 1, 2026, the Company entered into an Agreement and Plan of Merger (“Merger Agreement”) to acquire Lumentum Holdings Inc. (“Lumentum”), a provider of high-performance lasers, optical transceivers, optical circuit switching (“OCS”) and specialized compound semiconductor manufacturing.",
     "certainty": "conditional"},
]
build("MRVL", rows)
