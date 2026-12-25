import json, re, os
BASE = "/tmp/claude-0/s/701532693709/scratchpad"
CAND = os.path.join(BASE, "cand")
OUT = os.path.join(BASE, "out")

def load(fname):
    with open(os.path.join(CAND, fname), encoding="utf-8") as f:
        text = f.read()
    m = re.search(r"period (\d{4}-\d{2}-\d{2})", text.splitlines()[0])
    period = m.group(1)
    form = "10-K" if "10-K" in fname else "10-Q"
    return text, period, form

rows = {"NVDA": [], "AAPL": [], "AMD": [], "AVGO": []}
def add(t, fname, target, relation, direction, quote, certainty="stated"):
    rows[t].append(dict(fname=fname, target=target, relation=relation,
                        direction=direction, quote=quote, certainty=certainty))

# ---------------- NVDA ----------------
K = "NVDA_10-K_2026-01-25.txt"
q_found = "We utilize foundries, such as Taiwan Semiconductor Manufacturing Company Limited, or TSMC, and Samsung Electronics Co., Ltd., or Samsung, to produce our semiconductor wafers."
add("NVDA", K, "Taiwan Semiconductor Manufacturing Company Limited", "foundry", "filer_buys_from", q_found)
add("NVDA", K, "Samsung Electronics Co., Ltd.", "foundry", "filer_buys_from", q_found)
q_mem = "We purchase memory from SK Hynix Inc., Micron Technology, Inc., and Samsung."
add("NVDA", K, "SK Hynix Inc.", "component_supplier", "filer_buys_from", q_mem)
add("NVDA", K, "Micron Technology, Inc.", "component_supplier", "filer_buys_from", q_mem)
add("NVDA", K, "Samsung", "component_supplier", "filer_buys_from", q_mem)
q_cm = "We engage with independent subcontractors and contract manufacturers such as Hon Hai Precision Industry Co., Ltd., Wistron Corporation, and Fabrinet to perform assembly, testing and packaging of our final products."
add("NVDA", K, "Hon Hai Precision Industry Co., Ltd.", "assembly_test_packaging", "filer_buys_from", q_cm)
add("NVDA", K, "Wistron Corporation", "assembly_test_packaging", "filer_buys_from", q_cm)
add("NVDA", K, "Fabrinet", "assembly_test_packaging", "filer_buys_from", q_cm)
add("NVDA", K, "OpenAI", "partner", "other",
    "We are finalizing an investment and partnership agreement with OpenAI. There is no assurance that we will enter into an investment and partnership agreement with OpenAI or that a transaction will be completed.",
    "conditional")
add("NVDA", K, "Microsoft", "partner", "other",
    "Under our agreement with Microsoft for the Xbox, if someone makes an offer to purchase at least 30% of our outstanding common stock, Microsoft may have first and last rights of refusal to purchase the stock.")
add("NVDA", K, "Intel", "investee", "filer_owns",
    "The change in Other income, net, compared to fiscal year 2025, was primarily driven by unrealized gains in non-marketable and publicly-held equity securities, including gains from our previously announced investment in Intel’s common stock.")
add("NVDA", K, "Mellanox", "acquirer_of", "filer_owns",
    "Our acquisition of Mellanox in 2020 expanded our offerings to include networking, enabled our platforms to be data center scale, and led to the introduction of a new processor class – the data processing unit, or DPU.")
K2 = "NVDA_10-Q_2026-10-25.txt"
add("NVDA", K2, "SB Energy Corp.", "lender_or_financing", "other",
    "SB Energy Corp. credit support guarantees – In the third quarter of fiscal year 2027, we entered into guarantees with SB Energy Corp., or SB Energy, capped at a total of $ 105 billion, to provide credit support on a land, power, and shell buildout with subsidiaries of SB Energy that are deemed to be VIEs")
add("NVDA", K2, "OpenAI Group PBC", "customer", "filer_sells_to",
    "on behalf of a customer, an affiliate of OpenAI Group PBC, or OpenAI, related to leases for approximately 4.25 gigawatts of IT load in the aggregate at SB Energy’s PORTS Technology")
add("NVDA", K2, "Poolside, Inc.", "licensee", "other",
    "In August 2026, we entered into a non-exclusive license agreement with Poolside, Inc. and hired certain employees.")
add("NVDA", K2, "Megaspeed", "litigation_counterparty", "other",
    "For example, in December 2025, the U.S. Attorney’s Office for the Northern District of California served NVIDIA with a grand jury subpoena seeking information concerning Megaspeed and related entities and individuals.")

# ---------------- AAPL ----------------
A = "AAPL_10-K_2026-09-26.txt"
add("AAPL", A, "Google LLC", "licensor", "other",
    "For example, the Company earns revenue from licensing arrangements with Google LLC (“Google”) and other companies to offer their search services on the Company’s platforms and applications, and certain of these arrangements are currently subject to government investigations and legal proceedings.")

# ---------------- AMD ----------------
D = "AMD_10-K_2025-12-27.txt"
add("AMD", D, "ZT Group Int’l, Inc.", "acquirer_of", "filer_owns",
    "In March 2025, we acquired ZT Group Int’l, Inc. (ZT Systems), where we retained certain intellectual property and employees associated with the design operations (ZT Design Business).")
add("AMD", D, "Sanmina Corporation", "other", "filer_sells_to",
    "In October 2025, we sold the ZT data center infrastructure manufacturing business (ZT Manufacturing Business) to Sanmina Corporation (Sanmina).")
add("AMD", D, "Sanmina Corporation", "partner", "other",
    "Sanmina will also be our preferred partner for manufacturing capabilities in building complex AI solutions.")
add("AMD", D, "OpenAI OpCo, LLC", "customer", "filer_sells_to",
    "In October 2025, we entered into a product purchase agreement with OpenAI OpCo, LLC, (OpenAI) to deploy 6 gigawatts of AMD GPUs, with the deployment of the first gigawatt of capacity powered by our AMD Instinct MI450 series products.")
q_fdry = "We utilize Taiwan Semiconductor Manufacturing Company Limited (TSMC) for the production of wafers for our HPC, FPGA and adaptive SoC products and GLOBALFOUNDRIES Inc. (GF), with respect to wafer purchases for our HPC products at the 12 nm and 14 nm technology nodes."
add("AMD", D, "Taiwan Semiconductor Manufacturing Company Limited", "foundry", "filer_buys_from", q_fdry)
add("AMD", D, "GLOBALFOUNDRIES Inc.", "foundry", "filer_buys_from", q_fdry)
q_umc = "Additionally, we utilize TSMC, United Microelectronics Corporation (UMC) and Samsung Electronics Co., Ltd. for the production of our ICs in the form of programmable logic devices."
add("AMD", D, "United Microelectronics Corporation", "foundry", "filer_buys_from", q_umc)
add("AMD", D, "Samsung Electronics Co., Ltd.", "foundry", "filer_buys_from", q_umc)
add("AMD", D, "Higon Information Technology Co., Ltd.", "joint_venture", "filer_owns",
    "We have equity interests in two joint ventures (collectively, the THATIC JV) with Higon Information Technology Co., Ltd. (THATIC), a third-party Chinese entity.")
add("AMD", D, "Tongfu Microelectronics Co., Ltd.", "joint_venture", "filer_owns",
    "The Company holds a 15 % equity interest in two joint ventures (collectively, the ATMP JV) with affiliates of Tongfu Microelectronics Co., Ltd, a Chinese joint stock company.")
q_atmp = "We are party to two ATMP joint ventures (collectively, the ATMP JVs) with Tongfu Microelectronics Co., Ltd. The ATMP JVs, Siliconware Precision Industries Ltd. (SPIL) and King Yuan Electronics Company (KYEC) provide ATMP services for our products."
add("AMD", D, "Siliconware Precision Industries Ltd.", "assembly_test_packaging", "filer_buys_from", q_atmp)
add("AMD", D, "King Yuan Electronics Company", "assembly_test_packaging", "filer_buys_from", q_atmp)
q_comp = "We expect continued competition from our primary FPGA competitors such as Altera, Lattice Semiconductor Corporation and Microsemi Corporation, and from ASSP vendors such as Broadcom Corporation, Marvell Technology Group, Ltd., Analog Devices, Texas Instruments Incorporated, NXP Semiconductors N.V., Qualcomm Incorporated and NVIDIA."
for comp in ["Altera", "Lattice Semiconductor Corporation", "Microsemi Corporation", "Broadcom Corporation",
             "Marvell Technology Group, Ltd.", "Analog Devices", "Texas Instruments Incorporated",
             "NXP Semiconductors N.V.", "Qualcomm Incorporated", "NVIDIA"]:
    add("AMD", D, comp, "competitor", "other", q_comp)
add("AMD", D, "Intel Corporation", "competitor", "other",
    "For example, Intel Corporation (Intel) uses its microprocessor market position to price its products aggressively and target our customers and channel partners with special incentives.")
add("AMD", D, "Intel Corporation", "partner", "other",
    "Patent Cross License Agreement, between Advanced Micro Devices, Inc. and Intel Corporation filed, dated November 11, 2009, as Exhibit 10.2 to AMD’s Current Report on Form 8-K dated November 17, 2009, is hereby incorporated by reference.")
add("AMD", D, "Broadcom Corporation", "partner", "other",
    "Intellectual Property Cross-License Agreement between Advanced Micro Devices, Inc. and Broadcom Corporation, effective as of August 25, 2008, filed as Exhibit 10.78 to AMD’s Annual Report on Form 10-K for the fiscal year ended December 30, 2023, is hereby incorporated by reference .")
add("AMD", D, "Microsoft", "partner", "other",
    "Our ability to innovate beyond the x86 instruction set controlled by Intel depends partially on Microsoft designing and developing its operating systems to run on or support our x86-based microprocessor products.")
add("AMD", "AMD_10-Q_2026-03-28.txt", "Meta Platforms, Inc.", "customer", "filer_sells_to",
    "In February 2026, we amended a master purchase agreement with Meta Platforms, Inc. (Meta) and Meta agreed to deploy up to 6 gigawatts of AMD GPUs, with the first gigawatt of capacity powered by custom AMD Instinct MI450-based GPU and 6th Gen AMD EPYC™ CPUs.")

# ---------------- AVGO ----------------
V = "AVGO_10-K_2026-11-01.txt"
add("AVGO", V, "Taiwan Semiconductor Manufacturing Company Limited", "foundry", "filer_buys_from",
    "The majority of our front-end wafer manufacturing operations is outsourced to external foundries, including Taiwan Semiconductor Manufacturing Company Limited (“TSMC”).")
q_asm = "We use third-party CMs for a significant majority of our assembly and test operations, including TSMC, Advanced Semiconductor Engineering, Inc., Foxconn Technology Group, Amkor Technology, Inc. and Siliconware Precision Industries Co., Ltd."
for t in ["Advanced Semiconductor Engineering, Inc.", "Foxconn Technology Group", "Amkor Technology, Inc.", "Siliconware Precision Industries Co., Ltd."]:
    add("AVGO", V, t, "assembly_test_packaging", "filer_buys_from", q_asm)
add("AVGO", V, "Dell", "other", "other",
    "Further, if the acquisition of VMware results in the spin-off failing to qualify as a tax-free transaction under Section 355 of the Internal Revenue Code, Dell, its affiliates and, potentially, its stockholders would incur significant tax liabilities and we may be required to indemnify Dell and its affiliates for any such tax liabilities, which could be material.",
    "conditional")
add("AVGO", V, "VMware, Inc.", "acquirer_of", "filer_owns",
    "On November 22, 2023, we completed the acquisition of VMware, Inc. (“VMware”) in a cash-and-stock transaction (the “VMware Merger”).")
q_acq = "Our more than 60 years of innovation dates back to our rich technical heritage of AT&T/Bell Labs, Lucent and Hewlett-Packard Company, and has evolved through acquisitions, including LSI Corporation, Broadcom Corporation, Brocade Communications Systems, Inc., CA, Inc., Symantec Enterprise Security, and VMware, Inc. (“VMware”)."
for t in ["LSI Corporation", "Broadcom Corporation", "Brocade Communications Systems, Inc.", "CA, Inc.", "Symantec Enterprise Security"]:
    add("AVGO", V, t, "acquirer_of", "filer_owns", q_acq)
add("AVGO", V, "Seagate Technology Holdings plc", "acquirer_of", "filer_owns",
    "On April 23, 2024, we acquired certain assets related to the design, development, and manufacture of System-on-Chip (“SoC”) operations of Seagate Technology Holdings plc for $ 600 million .")

# ---------------- validate + write ----------------
cache = {}
problems = []
for t, lst in rows.items():
    seen = set()
    out_lines = []
    for r in lst:
        if r["fname"] not in cache:
            cache[r["fname"]] = load(r["fname"])
        text, period, form = cache[r["fname"]]
        if r["quote"] not in text:
            problems.append((t, r["target"], "QUOTE NOT FOUND"))
        if len(r["quote"]) > 400:
            problems.append((t, r["target"], f"QUOTE TOO LONG {len(r['quote'])}"))
        key = (r["target"], r["relation"])
        if key in seen:
            problems.append((t, r["target"], "DUP"))
            continue
        seen.add(key)
        obj = {"source": t, "target": r["target"], "relation": r["relation"],
               "direction": r["direction"], "quote": r["quote"], "form": form,
               "period": period, "certainty": r["certainty"]}
        out_lines.append(json.dumps(obj, ensure_ascii=False))
    comp = sum(1 for l in out_lines if '"relation": "competitor"' in l)
    if comp > 15:
        problems.append((t, "competitor", f"cap {comp}"))
    if not problems or all(p[0] != t for p in problems):
        pass
    with open(os.path.join(OUT, f"{t}.jsonl"), "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines) + "\n")
    print(t, len(out_lines), "rows")

print("PROBLEMS:", problems if problems else "none")
