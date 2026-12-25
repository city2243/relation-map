import json, os, sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
IN_DIR = os.path.join(BASE, "cand3")
OUT_DIR = os.path.join(BASE, "out3")
ALLOWED_REL = {"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","customer","distributor","licensor","licensee","partner","joint_venture","investee","subsidiary","acquirer_of","acquired_by","lender_or_financing","litigation_counterparty","competitor","other"}
ALLOWED_DIR = {"filer_buys_from","filer_sells_to","filer_owns","owned_by","peer","other"}

ROWS = {}

ROWS["LRCX"] = dict(
    file="LRCX_10-K_2026-06-28.txt", form="10-K", period="2026-06-28",
    rows=[
     ("Micron Technology, Inc.", "customer", "filer_sells_to", "stated",
      "Our most significant customers during the fiscal years ending June 28, 2026, June 29, 2025, and June 30, 2024 included Micron Technology, Inc., Samsung Electronics Company, Ltd., SK hynix Inc., and Taiwan Semiconductor Manufacturing Company."),
     ("Samsung Electronics Company, Ltd.", "customer", "filer_sells_to", "stated",
      "Our most significant customers during the fiscal years ending June 28, 2026, June 29, 2025, and June 30, 2024 included Micron Technology, Inc., Samsung Electronics Company, Ltd., SK hynix Inc., and Taiwan Semiconductor Manufacturing Company."),
     ("SK hynix Inc.", "customer", "filer_sells_to", "stated",
      "Our most significant customers during the fiscal years ending June 28, 2026, June 29, 2025, and June 30, 2024 included Micron Technology, Inc., Samsung Electronics Company, Ltd., SK hynix Inc., and Taiwan Semiconductor Manufacturing Company."),
     ("Taiwan Semiconductor Manufacturing Company", "customer", "filer_sells_to", "stated",
      "Our most significant customers during the fiscal years ending June 28, 2026, June 29, 2025, and June 30, 2024 included Micron Technology, Inc., Samsung Electronics Company, Ltd., SK hynix Inc., and Taiwan Semiconductor Manufacturing Company."),
     ("Johnson Controls International plc", "other", "other", "stated",
      "Mr. Archer has served as a member of the board of directors of Johnson Controls International plc since March 2024, where he is a member of the governance and sustainability committee."),
     ("Novellus", "acquirer_of", "filer_owns", "stated",
      "Prior to our acquisition of Novellus in June 2012, Mr. Varadarajan was senior vice president and general manager of Novellus’ PECVD and Electrofill Business Units."),
    ])

ROWS["SWKS"] = dict(
    file="SWKS_10-K_2026-10-02.txt", form="10-K", period="2026-10-02",
    rows=[
     ("Apple", "customer", "filer_sells_to", "stated",
      "In each of the fiscal years ended October 2, 2026 (“fiscal 2026”), October 3, 2025 (“fiscal 2025”), and September 27, 2024 (“fiscal 2024”), Apple, through sales to multiple distributors and contract manufacturers for multiple applications including smartphones, tablets, desktop and notebook computers, watches, and other devices, constituted more than ten percent of our net revenue."),
     ("Analog Devices", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("Broadcom", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("Cirrus Logic", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("Infineon Technologies", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("MACOM Technology Solutions", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("Monolithic Power Systems", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("Murata Manufacturing", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("NXP Semiconductors", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("Qualcomm", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("Renesas Electronics", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("SiTime", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("Texas Instruments", "competitor", "peer", "stated", "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."),
     ("Qorvo, Inc.", "acquirer_of", "filer_owns", "stated",
      "On October 5, 2026, we completed the acquisition of Qorvo, Inc. (“Qorvo”), pursuant to two merger transactions involving cash-and-stock consideration (the “Mergers”)."),
     ("Qorvo, Inc.", "subsidiary", "filer_owns", "stated",
      "Pursuant to the Agreement and Plan of Merger dated October 27, 2025 (the “Merger Agreement”), Qorvo became a wholly owned subsidiary of Skyworks."),
     ("Denso Corporation", "litigation_counterparty", "other", "stated",
      "For example, in fiscal 2025, Denso Corporation filed patent infringement litigation against the Company in the U.S. (United States District Court for the Central District of California) and in Japan (Civil Division of the Osaka District Court), alleging that the Company willfully infringed Denso’s U.S. and Japanese patents relating to piezoelectric thin film"),
     ("Silicon Laboratories Inc.", "acquirer_of", "filer_owns", "stated",
      "On July 26, 2021, the Company borrowed $ 1.0 billion in aggregate principal amount of term loans (the “Term Loans”) under the Term Loan Facility to finance a portion of the purchase price for the acquisition of the Infrastructure and Automotive business of Silicon Laboratories Inc. and to pay fees and expenses incurred in connection therewith."),
     ("JPMorgan Chase Bank, N.A.", "lender_or_financing", "other", "stated",
      "Revolving Credit Agreement, dated as of May 21, 2021, among the Company, the Borrowing Subsidiaries party thereto, the lenders party thereto and JPMorgan Chase Bank, N.A., as the administrative agent"),
    ])

HT = ("ASML is one of the main shareholders of HighTechXL, together with other tech-minded partners such as Philips, research institute TNO, Brabantse Ontwikkelings Maatschappij and High Tech Campus Eindhoven.")
ZEISS = ("For Carl Zeiss SMT Holding GmbH & Co. KG, we directly receive our share in their scope 1 and 2 emissions — which is multiplied by our equity stake. Since they are also a key supplier, and to avoid double- counting, these emissions are deducted from scope 3 category 1.")
MNP = ("In 2025, the supporting original equipment manufacturer ( OEM) partners of the Make Next Platform (MNP) – ASML, Huisman, Thales and Vanderlande, together with the non-profit Stichting Technology Rating (STR)")

ROWS["ASML"] = dict(
    file="ASML_20-F_2025-12-31.txt", form="20-F", period="2025-12-31",
    rows=[
     ("Mistral AI", "investee", "filer_owns", "stated",
      "On September 9, 2025, ASML and Mistral AI announced an investment and partnership agreement for which ASML invested € 1.3 billion in Mistral AI’s Series C funding round as lead investor."),
     ("Mistral AI", "partner", "peer", "stated",
      "We believe our recent partnership with Mistral AI positions us to harness these capabilities, helping us deliver next-generation solutions and provide even stronger support for our customers."),
     ("HighTechXL", "investee", "filer_owns", "stated", HT),
     ("Philips", "partner", "peer", "stated", HT),
     ("Brabantse Ontwikkelings Maatschappij", "partner", "peer", "stated", HT),
     ("Carl Zeiss SMT Holding GmbH & Co. KG", "investee", "filer_owns", "stated", ZEISS),
     ("Carl Zeiss SMT Holding GmbH & Co. KG", "supplier", "filer_buys_from", "stated", ZEISS),
     ("Carl Zeiss AG", "joint_venture", "peer", "stated",
      "Partnership and Joint Venture Agreement, among Carl Zeiss AG, ASML Holding N.V. and Carl Zeiss SMT Holding Management GmbH, dated June 29, 2017"),
     ("Carl Zeiss SMT AG", "licensor", "other", "stated",
      "ASML/Carl Zeiss Sublicense Agreement, 2004, dated December 10, 2004, between Carl Zeiss SMT AG and ASML Holding N.V."),
     ("Carl Zeiss SMT GmbH", "partner", "peer", "stated",
      "Restated ASML – SMT Business Agreement, dated May 8, 2025, between ASML Netherlands B.V. and Carl Zeiss SMT GmbH"),
     ("Nikon Corporation", "partner", "peer", "stated",
      "Nikon-ASML Patent Cross-License Agreement, dated December 10, 2004, between ASML Holding N.V. and Nikon Corporation"),
     ("Brion", "acquirer_of", "filer_owns", "stated",
      "Jim Koonmen joined ASML in 2007 through the acquisition of Brion, where he was General Manager from 2008 until 2015."),
     ("TSMC", "customer", "filer_sells_to", "stated",
      "In November 2025, we were honored to receive the TSMC Supplier ‘Excellence in Green Manufacturing’ Award, for this and other product energy- efficiency innovations."),
     ("Mad Science", "partner", "peer", "stated",
      "The Junior Academy brings engaging and structural STEM lessons to all primary school children (ages 4–12) six times per school year for at least three school years, fully funded by ASML in partnership with Mad Science."),
     ("Huisman", "partner", "peer", "stated", MNP),
     ("Thales", "partner", "peer", "stated", MNP),
     ("Vanderlande", "partner", "peer", "stated", MNP),
    ])


def build(tk):
    spec = ROWS[tk]
    text = open(os.path.join(IN_DIR, spec["file"]), encoding="utf-8").read()
    out, seen, problems = [], set(), []
    for (target, rel, direction, cert, quote) in spec["rows"]:
        assert rel in ALLOWED_REL, (tk, rel)
        assert direction in ALLOWED_DIR, (tk, direction)
        if quote not in text:
            problems.append(("NOT_SUBSTRING", target, rel, quote[:80]))
        if len(quote) > 400:
            problems.append(("TOO_LONG", target, rel, len(quote)))
        key = (target, rel)
        if key in seen:
            problems.append(("DUP", target, rel))
        seen.add(key)
        out.append({"source": tk, "target": target, "relation": rel, "direction": direction,
                    "quote": quote, "form": spec["form"], "period": spec["period"], "certainty": cert})
    return out, problems


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    targets = sys.argv[1:] or list(ROWS)
    for tk in targets:
        out, problems = build(tk)
        if problems:
            print(tk, "PROBLEMS:")
            for p in problems:
                print("  ", p)
            continue
        path = os.path.join(OUT_DIR, tk + ".jsonl")
        with open(path, "w", encoding="utf-8") as f:
            for r in out:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(tk, "wrote", len(out), "rows to", path)
