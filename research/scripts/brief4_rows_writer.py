#!/usr/bin/env python3
"""BRIEF4 row writer: builds out4/{TICKER}.jsonl for CSIQ, IPGP, SNX, KLIC, DGII, PXLW.

Each quote is checked as an exact substring of its input file and must be <= 400 chars.
Rows failing the check are reported and dropped (never written).
"""
import json
import os
import sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
CAND = os.path.join(BASE, "cand4")
OUT = os.path.join(BASE, "out4")

RELS = {"supplier", "foundry", "assembly_test_packaging", "contract_manufacturer",
        "component_supplier", "customer", "distributor", "licensor", "licensee",
        "partner", "joint_venture", "investee", "subsidiary", "acquirer_of",
        "acquired_by", "lender_or_financing", "litigation_counterparty",
        "competitor", "other"}
DIRS = {"filer_buys_from", "filer_sells_to", "filer_owns", "owned_by", "peer", "other"}


def r(target, relation, direction, quote, certainty="stated"):
    return dict(target=target, relation=relation, direction=direction,
                quote=quote, certainty=certainty)


# ---------------------------------------------------------------- PXLW
PXLW_Q_TIANSUI = ("On January 6, 2026 (the “Closing Date”), the Company completed the previously "
                  "announced sale (the “Sale”) of all of the shares of common stock of Pixelworks "
                  "Semiconductor Technology (Shanghai) Co., Ltd. (“PWSH”) held by Pixelworks "
                  "Semiconductor Technology Company, LLC, a wholly owned subsidiary of the Company "
                  "(“Pixelworks LLC”), to Tiansui Xinyuan Technology (Shanghai) Co., Ltd.")
PXLW_Q_COMP_A = ("These competitive solutions could come from several sources, including companies "
                 "that provide solutions for other post-processing needs (such as Dolby Laboratories, "
                 "Inc., Epic Games, Inc., Unity Technologies, Adobe Inc., Soluciones Gráficas por "
                 "Ordenador S.L. (SGO), The Foundry Visionmongers Limited, and Autodesk, Inc.)")
PXLW_Q_COMP_B = ("as well as visual effects studios that use digital effects to reduce artifacts before "
                 "they are created (such as Wētā FX, DNEG Plc, Pixar Animation Studios, Digital Domain, "
                 "and Industrial Light & Magic (ILM))")
PXLW_ROWS = [
    r("Tiansui Xinyuan Technology (Shanghai) Co., Ltd.", "other", "filer_sells_to", PXLW_Q_TIANSUI),
    r("VeriSilicon Microelectronics (Shanghai) Co., Ltd.", "other", "other",
      "Each Selling Shareholder and VeriSilicon Microelectronics (Shanghai) Co., Ltd. (collectively, "
      "the “Minority Shareholders”) and Pixelworks LLC also entered into Support Agreements (the "
      "“Support Agreements”), and Pixelworks LLC, PWSH and each of the Minority Shareholders entered "
      "into a Termination and Release Agreement (the “Release Agreement”), in each case dated October 14, 2025."),
] + [r(t, "competitor", "peer", PXLW_Q_COMP_A) for t in [
    "Dolby Laboratories, Inc.", "Epic Games, Inc.", "Unity Technologies", "Adobe Inc.",
    "Soluciones Gráficas por Ordenador S.L. (SGO)", "The Foundry Visionmongers Limited", "Autodesk, Inc."]
] + [r(t, "competitor", "peer", PXLW_Q_COMP_B) for t in [
    "Wētā FX", "DNEG Plc", "Pixar Animation Studios", "Digital Domain", "Industrial Light & Magic (ILM)"]
] + [
    r("Frame Shadow Technology (Shanghai) Co., Ltd.", "subsidiary", "filer_owns",
      "Pixelworks has one remaining subsidiary in China, Frame Shadow Technology (Shanghai) Co., Ltd. "
      "(formerly called Mucheng Huai Management Consulting (Shanghai) Co., Ltd), which is a research and development center."),
]

# ---------------------------------------------------------------- DGII
DGII_ROWS = [
    r("Disruptive Technologies", "acquirer_of", "filer_owns",
      "On September 30, 2026, we entered into a definitive agreement to acquire Disruptive Technologies, "
      "a Norway-based provider of advanced sensing technology that is expected to further enhance the "
      "capabilities of SmartSense by Digi.", certainty="conditional"),
    r("Particle Industries, Inc.", "acquirer_of", "filer_owns",
      "The Company completed the acquisition of Particle Industries, Inc. (“Particle”) for $49.4 million on January 27, 2026."),
    r("Jolt Software, Inc.", "acquirer_of", "filer_owns",
      "that we acquired in the fourth quarter of fiscal 2025 through our acquisition of Jolt Software, Inc."),
    r("Ventus Wireless, LLC", "acquirer_of", "filer_owns",
      "acquired via our November 2021 acquisition of Ventus Wireless, LLC and affiliated entities"),
] + [r(t, "distributor", "filer_sells_to",
       "Our larger distributors, by sales volume, include Arrow Electronics, Avnet, Bressner, Digi-Key, "
       "Express Systems, Ingram Micro, MiTac, Mouser Electronics, TD Synnex and World Wide Technology.")
     for t in ["Arrow Electronics", "Avnet", "Bressner", "Digi-Key", "Express Systems", "Ingram Micro",
               "MiTac", "Mouser Electronics", "TD Synnex", "World Wide Technology"]] + [
    r(t, "partner", "peer",
      "Among others, relationships include: AT&T, AWS, Braemec, Google, KORE, NXP, Orange, Qualcomm, "
      "Silicon Laboratories, STMicro, T-Mobile, Telus, Verizon, Vodafone and various other cellular carriers worldwide.")
    for t in ["AT&T", "AWS", "Braemec", "Google", "KORE", "NXP", "Orange", "Qualcomm", "Silicon Laboratories",
              "STMicro", "T-Mobile", "Telus", "Verizon", "Vodafone"]
]

# ---------------------------------------------------------------- KLIC
KLIC_ROWS = [
    r(t, "competitor", "peer",
      "Our major equipment competitors are ASM Pacific Technology, Hesse GmbH, Han's Laser Technology Co., Ltd., "
      "BE Semiconductor Industries N.V., Hanwha Precision Machinery Co., Ltd., Hanmi Semiconductor Co., Ltd., and Nordson Corporation.")
    for t in ["ASM Pacific Technology", "Hesse GmbH", "Han's Laser Technology Co., Ltd.",
              "BE Semiconductor Industries N.V.", "Hanwha Precision Machinery Co., Ltd.",
              "Hanmi Semiconductor Co., Ltd.", "Nordson Corporation"]
] + [
    r(t, "competitor", "peer",
      "Our significant consumables competitors are PECO Co., Ltd., Disco Corporation, Small Precision Tools Co., Ltd. "
      "and Chaozhou Three-Circle (Group) Co., Ltd.")
    for t in ["PECO Co., Ltd.", "Disco Corporation", "Small Precision Tools Co., Ltd.",
              "Chaozhou Three-Circle (Group) Co., Ltd."]
] + [
    r("Haoseng Industrial Co., Ltd", "customer", "filer_sells_to",
      "Sales to our ten largest customers comprised 64.5% and 54.8% of our net revenue for fiscal 2026 and "
      "fiscal 2025, respectively, and in fiscal 2026, Haoseng Industrial Co., Ltd comprised 16.1% of our net revenue."),
    r("Resonac Holdings Corporation", "partner", "peer",
      "We continue to expand technology partnerships with key customers and through engagements with institutions "
      "and consortiums, including the UCLA Center for Heterogeneous Integration and Performance Scaling (“CHIPS”) "
      "and the “US-Joint” semiconductor consortium led by Resonac Holdings Corporation."),
]

# ---------------------------------------------------------------- IPGP
IPGP_Q_COMP = ("These include public and private companies such as Coherent, Inc., JPT Opto-Electronics Co. Ltd., "
               "Laserline GmbH, Lumentum Holdings Inc., Maxphotonics Co., Ltd., MKS Instruments, Inc., nLight, Inc., "
               "Trumpf GmbH + Co. KG, and Wuhan Raycus Fiber Laser Technologies Co. Ltd., as well as other smaller competitors.")
IPGP_Q_TRUMPF = ('In December 2024, affiliates of Trumpf SE & Co. KG filed two different patent lawsuits in two different '
                 'Unified Patent Courts ("UPC") located in Germany against IPG Laser GmbH & Co. KG, our German subsidiary, '
                 'alleging infringement of two patents granted by the European Patent Office by our adjustable mode beam lasers.')
IPGP_Q_IRE = ('On August 29, 2024, we completed the sale of our Russian subsidiary, Scientific and Technical Association '
              '“IRE-Polus”, pursuant to a share purchase agreement with a purchaser entity associated with Softline Projects LLC '
              'and existing management of IRE-Polus for $51.1 million.')
IPGP_ROWS = [
    r(t, "competitor", "peer", IPGP_Q_COMP) for t in [
        "Coherent, Inc.", "JPT Opto-Electronics Co. Ltd.", "Laserline GmbH", "Lumentum Holdings Inc.",
        "Maxphotonics Co., Ltd.", "MKS Instruments, Inc.", "nLight, Inc.", "Trumpf GmbH + Co. KG",
        "Wuhan Raycus Fiber Laser Technologies Co. Ltd."]
] + [
    r("Trumpf SE & Co. KG", "litigation_counterparty", "other", IPGP_Q_TRUMPF),
    r("IPG Laser GmbH & Co. KG", "subsidiary", "filer_owns", IPGP_Q_TRUMPF),
    r("Genesis Systems Group, LLC", "subsidiary", "filer_owns",
      "Our subsidiary Genesis Systems Group, LLC also provides laser and non-laser robotic welding and automation solutions."),
    r("Miller Electric Mfg. LLC", "partner", "peer",
      "In 2023, we entered into a strategic partnership with Miller Electric Mfg. LLC, a leading worldwide manufacturer of "
      "arc welding products, to further promote laser solutions for handheld welding applications."),
    r("Clean‐Lasersysteme GmbH", "acquirer_of", "filer_owns",
      'During the fourth quarter of 2024, the Company acquired 100 % of the shares of Clean‐Lasersysteme GmbH ("cleanLASER"), '
      'a leader in laser cleaning systems for $ 66,738 , net of cash acquired.'),
    r("Scientific and Technical Association “IRE-Polus”", "other", "filer_sells_to", IPGP_Q_IRE),
    r("Softline Projects LLC", "other", "filer_sells_to", IPGP_Q_IRE),
]

# ---------------------------------------------------------------- SNX
SNX_Q_DIST = ("We compete against several international distributors, including Ingram Micro Holding Corporation, "
              "Arrow Electronics, Inc. and Westcon-Comstor, as well as regional distributors including ScanSource, Inc., "
              "ALSO Holding, Esprinet, VSTECS Holdings Ltd. and Synnex Technology International Corp. "
              "(a separate and unrelated entity from the Company).")
SNX_Q_HYPER = ("We also compete against companies who participate within the hyperscale computing infrastructure market "
               "including Jabil Inc., Celestica, Flex Ltd., Quanta Computer Inc. and Wiwynn Corporation.")
SNX_Q_SUPP = "We have distribution agreements with most of our suppliers, including Apple Inc. and HP Inc."
SNX_Q_FINE = ("In March 2020, the Competition Authority imposed fines on the Company, on another distributor, and on Apple, "
              "finding that the Company entered into an anticompetitive agreement with Apple regarding volume allocations of Apple products.")
SNX_ROWS = [
    r(t, "competitor", "peer", SNX_Q_DIST) for t in [
        "Ingram Micro Holding Corporation", "Arrow Electronics, Inc.", "Westcon-Comstor", "ScanSource, Inc.",
        "ALSO Holding", "Esprinet", "VSTECS Holdings Ltd.", "Synnex Technology International Corp."]
] + [r(t, "competitor", "peer", SNX_Q_HYPER) for t in [
        "Jabil Inc.", "Celestica", "Flex Ltd.", "Quanta Computer Inc.", "Wiwynn Corporation"]
] + [
    r("Apple Inc.", "supplier", "filer_buys_from", SNX_Q_SUPP),
    r("HP Inc.", "supplier", "filer_buys_from", SNX_Q_SUPP),
    r("Apple", "litigation_counterparty", "other", SNX_Q_FINE),
    r("eBizcuss", "litigation_counterparty", "other",
      "A civil lawsuit related to this matter, alleging anticompetitive actions in association with the established "
      "distribution networks for Apple, the Company and another distributor was filed by eBizcuss."),
    r("Apptium Technologies, LLC", "acquirer_of", "filer_owns",
      'On July 1, 2025, we completed the acquisition of Apptium Technologies, LLC and its subsidiaries ("Apptium"), '
      'a software development company and provider of a cloud commerce platform that represents a critical investment '
      'in our technology solutions orchestration strategy.'),
    r("Tech Data Corporation", "subsidiary", "filer_owns",
      'On September 1, 2021, SYNNEX Corporation acquired Tech Data Corporation, a Florida corporation (“Tech Data”) through '
      'a series of mergers, which resulted in Tech Data becoming an indirect subsidiary of TD SYNNEX Corporation (collectively, the "Merger").'),
    r("Concentrix Corporation", "other", "other",
      "On December 1, 2020, the Company completed the previously announced separation of its customer experience services "
      "business (the “Separation”), in a tax-free transaction for federal income tax purposes, which was accomplished by the "
      "distribution of one hundred percent of the outstanding common stock of Concentrix Corporation (“Concentrix”)."),
    r("Citibank, N.A.", "lender_or_financing", "other",
      "The Company is party to an amended and restated credit agreement, dated as of April 16, 2024 (as amended, the "
      "“TD SYNNEX Credit Agreement”) with the lenders party thereto and Citibank, N.A., as agent,"),
]

# ---------------------------------------------------------------- CSIQ
CSIQ_Q_COMP = ("We face intense competition from a large number of module competitors, such as First Solar, Inc., "
               "LONGi Green Energy Technology Co. Ltd., Trina Solar Limited, JinkoSolar Holding Co., Limited, JA Solar Co., "
               "Limited and Tongwei Solar Co., Ltd., and battery energy storage companies such as Tesla, Inc., Fluence Energy, "
               "Inc. and Sungrow Power Supply Co., Ltd.")
CSIQ_Q_RECUR = ("“Recurrent Energy” refers to our Company’s solar power and battery energy storage project operating and "
                "development segment operated through our subsidiaries including Canadian Solar Energy Group B.V. and "
                "CSI Energy Project Technology ( SuZhou) Co., Ltd., and unless the context suggests otherwise, include Recurrent Energy B.V.;")
CSIQ_Q_GRP = ("In January 2024, Canadian Solar Energy Group B.V. and Recurrent Energy B.V., our subsidiaries, entered into a "
              "purchase and sale agreement with GRP IV UK Holdco Limited (“GRP IV”), which is managed by BlackRock, Inc.’s climate "
              "infrastructure business (“BlackRock”) to issue Series A preferred shares of Recurrent Energy B.V. (“Series A Preferred Shares”) to GRP IV.")
CSIQ_Q_LOAN = ("In 2025, RE Papago PV LLC, RE Desert Bloom LLC and Sun Dog Class B LLC obtained $ 505,949 in project financing "
               "for a battery energy storage project and solar project in Arizona, with Norddeutsche Landesbank, MUFG, CoBank and Siemens Financial Services.")
CSIQ_Q_SUBS_FOOT = ("As of December 31, 2025, none of CS PowerTech Inc., Mesquite Modules Corporation, Jeffersonville PVcells "
                    "Corporation, CS Power Systems Inc., or Canadian Solar Energy Storage (USA) Inc. each of which is an operating "
                    "entity formed in connection with our U.S. strategic initiative")
CSIQ_ROWS = [
    r(t, "competitor", "peer", CSIQ_Q_COMP) for t in [
        "First Solar, Inc.", "LONGi Green Energy Technology Co. Ltd.", "Trina Solar Limited",
        "JinkoSolar Holding Co., Limited", "JA Solar Co., Limited", "Tongwei Solar Co., Ltd.",
        "Tesla, Inc.", "Fluence Energy, Inc.", "Sungrow Power Supply Co., Ltd."]
] + [
    r("Hoshine Silicon Industry Co. Ltd.", "supplier", "filer_buys_from",
      "In June 2021, the U.S. Customs and Border Protection issued a Withhold Release Order pursuant to Section 307 of the "
      "Tariff Act of 1930 on products whose upstream silica-based products (such as polysilicon) are sourced, or are suspected "
      "of being sourced, from Hoshine Silicon Industry Co. Ltd. and its subsidiaries.", certainty="conditional"),
    r("Alliance for American Solar Manufacturing and Trade", "litigation_counterparty", "other",
      "On July 17, 2025, the Alliance for American Solar Manufacturing and Trade filed petitions for antidumping and "
      "countervailing duty orders on CSPV cells and modules imported from India, Indonesia, and Laos. The Group is also defending its interests in these proceedings."),
    r("Maxeon Solar Pte. Ltd.", "litigation_counterparty", "other",
      "On March 25, 2024, Maxeon Solar Pte. Ltd., or Maxeon, filed a patent infringement lawsuit against Canadian Solar Inc. "
      "in the U.S. District Court for the Eastern District of Texas, or Texas Litigation."),
    r("Trina", "litigation_counterparty", "other",
      "On February 10, 2025, CSI Solar was notified of two lawsuits filed against it by Trina at the Jiangsu Province High Court, "
      "alleging infringement of two patents and seeking approximately RMB 1.1 billion ($153.0 million) in damages."),
    r("First Solar, Inc.", "litigation_counterparty", "other",
      "In 2025, First Solar, Inc. (“First Solar”) filed a patent infringement lawsuit against the Company in the U.S. District Court for the District of Delaware seeking injunctive relief and monetary damages."),
    r("GRP IV UK Holdco Limited", "lender_or_financing", "other", CSIQ_Q_GRP),
    r("GRP IV Rose Bidco Ltd.", "lender_or_financing", "other",
      "GRP IV subsequently assigned its rights, liabilities and obligations under the agreement to GRP IV Rose Bidco Ltd. "
      "(“Investor”), an affiliated entity that is also managed by BlackRock."),
    r("Lingang Frontier (Yangzhou) CSI New Energy Investment Fund, LP", "investee", "filer_owns",
      "In 2023, CSI Solar established Lingang Frontier (Yangzhou) CSI New Energy Investment Fund, LP."),
    r("Suzhou Financial Leasing Co., Ltd.", "investee", "filer_owns",
      "In 2015, CSI Solar jointly established Suzhou Financial Leasing Co., Ltd. One of its five board members is designated by CSI Solar."),
] + [r(t, "investee", "other",
       "In 2022, the majority interests in Marangatu Holding S.A. (“Marangatu”) and Panati Holding S.A. (“Panati”) were sold to "
       "unrelated third parties. The Company retained significant influence over Marangatu and Panati and continued to account for the investment under the equity method.")
     for t in ["Marangatu Holding S.A.", "Panati Holding S.A."]
] + [r(t, "lender_or_financing", "other", CSIQ_Q_LOAN) for t in [
        "Norddeutsche Landesbank", "MUFG", "CoBank", "Siemens Financial Services"]
] + [
    r("U.S. Bank NA", "lender_or_financing", "other",
      "In 2024, Blue Moon Energy LLC and Blue Moon Class B LLC obtained $ 164,432 in project financing for a solar project in "
      "Kentucky, with U.S. Bank NA as lead arranger."),
    r("Pacific Alliance Group", "lender_or_financing", "other",
      "In 2024, we entered an investment agreement with a subsidiary of Pacific Alliance Group, or PAG, for the issuance of "
      "$200.0 million of convertible senior secured notes due 2029."),
    r("Huzhou Gas Company Limited", "other", "other",
      "Mr. Chang is currently an independent non-executive director, chairman of the audit committee, and a member of the "
      "remuneration committee and nomination committee of Huzhou Gas Company Limited."),
    r("Fairfax Financial Holdings Limited", "other", "other",
      "She is also an independent director and member of the audit committee of Fairfax Financial Holdings Limited, a financial "
      "holding company engaged in property and casualty insurance and reinsurance and associated investment management, and its "
      "publicly-traded subsidiary, Fairfax India Holdings Corporation."),
    r("CSI Solar Co., Ltd.", "other", "other",
      "He is also the Chairman of CSI Solar, and has been serving as a director of CSI Solar since September 2020."),
    r("CS PowerTech Inc.", "subsidiary", "filer_owns",
      "“CS PowerTech” refers to CS PowerTech Inc., our majority-owned principal operating subsidiary in the United States, "
      "in which we directly and indirectly hold an aggregate of approximately 91% of the equity interests;"),
    r("CSI Solar Co., Ltd.", "subsidiary", "filer_owns",
      "“CSI Solar” refers to CSI Solar Co., Ltd., our majority-owned principal operating subsidiary incorporated in the PRC, "
      "in which we hold approximately 64% of the equity interests ;"),
    r("Canadian Solar Energy Group B.V.", "subsidiary", "filer_owns", CSIQ_Q_RECUR),
    r("Recurrent Energy B.V.", "subsidiary", "filer_owns", CSIQ_Q_RECUR),
    r("CSI Energy Project Technology ( SuZhou) Co., Ltd.", "subsidiary", "filer_owns", CSIQ_Q_RECUR),
    r("Canadian Solar Manufacturing (Thailand) Co., Ltd.", "subsidiary", "filer_owns",
      "Canadian Solar Manufacturing (Thailand) Co., Ltd. has two lots land totaling 272.8 Rai (approximately 436,000 square meters) in Thailand, with the ownership certificates obtained."),
    r("CSI Energy Storage Technology (Thailand) Co., Ltd.", "other", "other",
      "In 2025, approximately 44.1 Rai (approximately 70,560 square meters) of land was transferred to CSI Energy Storage Technology (Thailand) Co., Ltd."),
    r("Canadian Solar Manufacturing (Luoyang) Inc.", "subsidiary", "filer_owns",
      "Canadian Solar Manufacturing (Luoyang) Inc. has obtained land use rights for approximately 80,000 square meters of land in Luoyang, Henan, in 2008, on which we have built wafer manufacturing facilities of approximately 30,000 square meters."),
    r("Canadian Solar Sunenergy (Jiaxing) Co. Ltd.", "subsidiary", "filer_owns",
      "Canadian Solar Sunenergy (Jiaxing) Co. Ltd. obtained the land use right to a piece of land of approximately 165,000 square meters in Jiaxing, Zhejiang in 2018, on which CSI Solar has built module manufacturing facilities with floor area of approximately 125,000 square meters under Phase I in 2020."),
    r("Canadian Solar US Module Manufacturing Corporation", "subsidiary", "filer_owns",
      "Canadian Solar US Module Manufacturing Corporation has entered into an agreement in 2023 to lease a building, Building A, in Mesquite, Texas through December 2033, including a manufacturing floor of approximately 59,000 square meters, a mezzanine area of approximately 6,100 square meters, and an office area of approximately 4,600 square meters,"),
    r("Canadian Solar US Cell Manufacturing Corporation", "subsidiary", "filer_owns",
      "Canadian Solar US Cell Manufacturing Corporation obtained the land use right in 2024 to approximately 350,000 square meters of land in Jeffersonville, Indiana, for the planned construction of a greenfield manufacturing facility, including an office building, of approximately 90,000 square meters to produce solar cells."),
    r("Mesquite Modules Corporation", "subsidiary", "filer_owns",
      "Effective December 2025, Mesquite Modules Corporation, a subsidiary of CS PowerTech, operates the facility."),
    r("Jeffersonville PVcells Corporation", "subsidiary", "filer_owns",
      "Effective December 2025, Jeffersonville PVcells Corporation, a subsidiary of CS PowerTech, operates the facility."),
    r("Canadian Solar Manufacturing (Changshu) Inc.", "subsidiary", "filer_owns",
      "In addition, Canadian Solar Manufacturing (Changshu) Inc., a subsidiary of CSI Solar, initiated patent invalidation proceedings before China’s National Patent Office, challenging Patent 1 in August 2024 and Patent 2 in November 2024."),
    r("CS Power Systems Inc.", "subsidiary", "filer_owns", CSIQ_Q_SUBS_FOOT),
    r("Canadian Solar Energy Storage (USA) Inc.", "subsidiary", "filer_owns", CSIQ_Q_SUBS_FOOT),
]

# ---------------------------------------------------------------- dataset map
FILES = {
    "PXLW": ("PXLW_10-K_2025-12-31.txt", "10-K", "2025-12-31", PXLW_ROWS),
    "DGII": ("DGII_10-K_2026-09-30.txt", "10-K", "2026-09-30", DGII_ROWS),
    "KLIC": ("KLIC_10-K_2026-10-03.txt", "10-K", "2026-10-03", KLIC_ROWS),
    "IPGP": ("IPGP_10-K_2025-12-31.txt", "10-K", "2025-12-31", IPGP_ROWS),
    "SNX": ("SNX_10-K_2025-11-30.txt", "10-K", "2025-11-30", SNX_ROWS),
    "CSIQ": ("CSIQ_20-F_2025-12-31.txt", "20-F", "2025-12-31", CSIQ_ROWS),
}


def main():
    os.makedirs(OUT, exist_ok=True)
    summary = {}
    for tk, (fname, form, period, rows) in FILES.items():
        with open(os.path.join(CAND, fname), encoding="utf-8") as fh:
            text = fh.read()
        kept, bad, seen = [], [], set()
        for row in rows:
            problems = []
            if row["relation"] not in RELS:
                problems.append("bad relation")
            if row["direction"] not in DIRS:
                problems.append("bad direction")
            if row["quote"] not in text:
                problems.append("quote not verbatim")
            if len(row["quote"]) > 400:
                problems.append("quote too long (%d)" % len(row["quote"]))
            key = (row["target"], row["relation"])
            if key in seen:
                problems.append("duplicate target/relation")
            if problems:
                bad.append((row["target"], row["relation"], problems))
                continue
            seen.add(key)
            kept.append({
                "source": tk,
                "target": row["target"],
                "relation": row["relation"],
                "direction": row["direction"],
                "quote": row["quote"],
                "form": form,
                "period": period,
                "certainty": row["certainty"],
            })
        out_path = os.path.join(OUT, tk + ".jsonl")
        with open(out_path, "w", encoding="utf-8") as fh:
            for obj in kept:
                fh.write(json.dumps(obj, ensure_ascii=False) + "\n")
        summary[tk] = (len(kept), bad)
    for tk, (n, bad) in summary.items():
        print("%s: %d rows written" % (tk, n))
        for b in bad:
            print("   REJECTED", b)


if __name__ == "__main__":
    sys.exit(main())
