import json, os, sys

CAND = "/tmp/claude-0/s/701532693709/scratchpad/cand4"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/out4"

DEFAULT_DIR = {
    "supplier": "filer_buys_from",
    "component_supplier": "filer_buys_from",
    "foundry": "filer_buys_from",
    "contract_manufacturer": "filer_buys_from",
    "assembly_test_packaging": "filer_buys_from",
    "customer": "filer_sells_to",
    "distributor": "filer_sells_to",
    "subsidiary": "filer_owns",
    "investee": "filer_owns",
    "acquirer_of": "filer_owns",
    "competitor": "peer",
    "partner": "peer",
    "joint_venture": "peer",
}

# Each entry: (target, relation, quote[, direction override])
ROWS = {}

# ---------------- LASR (nLIGHT) ----------------
Q_LASR_CUST = "Our top customers include BAE Systems, KORD Technologies, Mazak, Northrop Grumman, QinetiQ Limited, Raytheon Technologies, and the U.S. Government."
Q_LASR_SUB = "The accompanying consolidated financial statements include the accounts of nLIGHT, Inc. and our wholly owned subsidiaries Arbor Photonics, LLC, nLIGHT Cayman Ltd., nLIGHT Laser Technology (Shanghai) Co. Ltd, nLIGHT Oy (Finland), nLIGHT Korea Inc., nLIGHT GmbH, nLIGHT DEFENSE Systems Inc., and nLIGHT Europe S.r.l."
ROWS["LASR"] = [
    ("BAE Systems", "customer", Q_LASR_CUST),
    ("KORD Technologies", "customer", Q_LASR_CUST),
    ("Mazak", "customer", Q_LASR_CUST),
    ("Northrop Grumman", "customer", Q_LASR_CUST),
    ("QinetiQ Limited", "customer", Q_LASR_CUST),
    ("Raytheon Technologies", "customer", Q_LASR_CUST),
    ("Arbor Photonics, LLC", "subsidiary", Q_LASR_SUB),
    ("nLIGHT Cayman Ltd.", "subsidiary", Q_LASR_SUB),
    ("nLIGHT Laser Technology (Shanghai) Co. Ltd", "subsidiary", Q_LASR_SUB),
    ("nLIGHT Oy (Finland)", "subsidiary", Q_LASR_SUB),
    ("nLIGHT Korea Inc.", "subsidiary", Q_LASR_SUB),
    ("nLIGHT GmbH", "subsidiary", Q_LASR_SUB),
    ("nLIGHT DEFENSE Systems Inc.", "subsidiary", Q_LASR_SUB),
    ("nLIGHT Europe S.r.l.", "subsidiary", Q_LASR_SUB),
    ("Dutton Aspen LLC", "other", "10.21 North Park Industrial Center Amended and Restated Lease Agreement, dated April 1, 2010, by and between the registrant and Dutton Aspen LLC (as successor in interest to Aspen North Park L.L.C.)", "other"),
    ("Longmont Diagonal Investments, LP", "other", "10.22 Lease Agreement, dated July 3, 2014, by and between Nutronics, Inc. and Longmont Diagonal Investments, LP, as amended by the First Amendment to Lease, dated as of August 4, 2016, and the Second Amendment to Lease, dated as of November 2, 2016", "other"),
    ("GCC Longmont Holdings, Limited Partnership", "other", "10.25 Third Amendment to Lease, by and between Nutronics, Inc. and GCC Longmont Holdings, Limited Partnership, dated July 1, 2020", "other"),
    ("Sharp Electronics Corporation", "other", "10.23 Purchase and Sale Agreement with Joint Closing Instructions between nLIGHT, Inc. and Sharp Electronics Corporation, dated March 13, 2020", "other"),
]

# ---------------- ATOM (Atomera) ----------------
ROWS["ATOM"] = [
    ("Applied Materials", "other", "One of these tools is an Applied Materials Centura reactor which handles both 200mm and 300mm wafers. This dual-chamber tool is leased from Applied Materials and is located in a cleanroom in the same facility where we lease office space in Tempe, Arizona.", "other"),
    ("Lawrence Semiconductor", "other", "Our other epi tool is a 200mm ASM Epsilon reactor leased from Lawrence Semiconductor in Tempe Arizona.", "other"),
    ("Synopsys", "partner", "Our customers and partners include foundries, integrated device manufacturers, or IDMs, fabless semiconductor manufacturers, OEMs that manufacture epitaxial deposition tools (also known as epi machines), wafer manufacturers, and electronic design automation software companies, such as Synopsys."),
    ("Oppenheimer & Co. Inc.", "lender_or_financing", "On May 31, 2022, we entered into an Equity Distribution Agreement with Oppenheimer & Co. Inc. and Craig-Hallum Capital Group LLC (\u201cCraig-Hallum\u201d), as agents, under which we offered and sold, from time to time at our sole discretion, shares of our common stock in an at the market offering to or through the agents, having aggregate offering proceeds of up to $50.0 million (the \u201c2022 ATM\u201d).", "other"),
    ("Craig-Hallum Capital Group LLC", "lender_or_financing", "On May 31, 2022, we entered into an Equity Distribution Agreement with Oppenheimer & Co. Inc. and Craig-Hallum Capital Group LLC (\u201cCraig-Hallum\u201d), as agents, under which we offered and sold, from time to time at our sole discretion, shares of our common stock in an at the market offering to or through the agents, having aggregate offering proceeds of up to $50.0 million (the \u201c2022 ATM\u201d).", "other"),
    ("750 University, LLC", "other", "10.8 Third Amendment to Lease Agreement dated December 19, 2025 between 750 University, LLC and the Registrant Filed electronically herewith", "other"),
]

# ---------------- POWL (Powell Industries) ----------------
Q_POWL_SUB = "Our major subsidiaries, all of which are wholly owned, include Powell Electrical Systems, Inc.; Powell Canada Inc.; Powell (UK) Limited; and Powell Industries International Limited."
ROWS["POWL"] = [
    ("Remsdaq Limited", "acquirer_of", "For example, in August 2025, we acquired Remsdaq Limited (Remsdaq), which included approximately $3 million of acquired technology."),
    ("Powell Electrical Systems, Inc.", "subsidiary", Q_POWL_SUB),
    ("Powell Canada Inc.", "subsidiary", Q_POWL_SUB),
    ("Powell (UK) Limited", "subsidiary", Q_POWL_SUB),
    ("Powell Industries International Limited", "subsidiary", Q_POWL_SUB),
    ("Bank of America, N.A.", "lender_or_financing", "On October 4, 2023, we entered into a third amendment (the Third Amendment) to our credit agreement with Bank of America, N.A. (as amended, the U.S. Revolver).", "other"),
    ("Texas Capital Bank", "lender_or_financing", "The Third Amendment, which added Texas Capital Bank as Syndication Agent and a lender, increased the amount of the revolving line of credit from $125.0 million to $150.0 million and extended the expiry date to October 4, 2028.", "other"),
]

# ---------------- KE (Kimball Electronics) ----------------
Q_KE_HELVOET = "On June 26, 2026, we entered into a definitive agreement to acquire the shares of Helvoet Polymer Technologies B.V. and Helvoet Rubber & Plastics Technologies (India) Pvt. Ltd. (collectively referred to as \u201cHelvoet\u201d) from Hydratec Industries N.V."
Q_KE_COMP = "Our competition includes EMS companies such as Benchmark Electronics, Inc., Flex Ltd., Jabil Inc., Plexus Corp., and Sanmina Corporation as well as specialized providers of medical device manufacturing, drug delivery solutions, and precision molded plastics."
ROWS["KE"] = [
    ("Helvoet Polymer Technologies B.V.", "acquirer_of", Q_KE_HELVOET),
    ("Helvoet Rubber & Plastics Technologies (India) Pvt. Ltd.", "acquirer_of", Q_KE_HELVOET),
    ("Hydratec Industries N.V.", "other", Q_KE_HELVOET, "other"),
    ("Kimball Electronics Netherlands, B.V.", "subsidiary", "Share Purchase Agreement of Helvoet Polymer Technologies B.V. and Helvoet Rubber & Plastics Technologies (India) Pvt. Ltd. between Hydratec Industries N.V., as Seller, and Kimball Electronics Netherlands, B.V., a wholly owned subsidiary of Kimball Electronics, Inc., as Purchaser, dated as of June 26, 2026"),
    ("Benchmark Electronics, Inc.", "competitor", Q_KE_COMP),
    ("Flex Ltd.", "competitor", Q_KE_COMP),
    ("Jabil Inc.", "competitor", Q_KE_COMP),
    ("Plexus Corp.", "competitor", Q_KE_COMP),
    ("Sanmina Corporation", "competitor", Q_KE_COMP),
]

# ---------------- TTMI (TTM Technologies) ----------------
Q_TT_AD = "Our principal competitors for our A&D segment include BAE Systems plc, Curtiss-Wright Corporation, Leonardo DRS, Inc., Mercury Systems, Inc., and Sanmina Corporation."
Q_TT_COM = "Our principal competitors for our Commercial segment include AT&S (Austria Technologie & Systemtechnik Aktiengesellschaft), Founder Technology Group Co., Ltd., Gold Circuit Electronics Ltd., Isu Petasys Co., Ltd., Kinwong Electronic Co. Ltd., Unimicron Technology Corp., Victory Giant Technology Co., Ltd., and WUS Printed Circuit Co., Ltd."
Q_TT_RF = "Our principal competitors for our RF&S Components segment include Advanced Micro Devices, Inc., IDT Corporation, MACOM Technology Solutions Holdings, Inc., Microchip Technology Incorporated, Qorvo, Inc., and Silicon Laboratories Inc."
Q_TT_ABL = "the several Lenders from time to time parties thereto, JPMorgan Chase Bank, N.A., as Administrative Agent, Barclays Bank PLC, Bank of America, N.A. and Truist Securities, Inc. as Syndication Agents, and HSBC Securities (USA) Inc., as Documentation Agent"
Q_TT_SYN = "Barclays Bank PLC, Bank of America, N.A. and Truist Securities, Inc. as Syndication Agents, and HSBC Securities (USA) Inc., as Documentation Agent"
Q_TT_ASIA = "Amended & Restated Facility Agreement, dated as of June 14, 2023, by and among TTM Technologies China Limited and TTM Technologies Trading (Asia) Company Limited, as borrowers, TTM Technologies (Asia Pacific) Limited and other parties as guarantors, The Hong Kong and Shanghai Banking Corporation Limited and Barclays Bank PLC as original lenders"
ROWS["TTMI"] = [
    ("BAE Systems plc", "competitor", Q_TT_AD),
    ("Curtiss-Wright Corporation", "competitor", Q_TT_AD),
    ("Leonardo DRS, Inc.", "competitor", Q_TT_AD),
    ("Mercury Systems, Inc.", "competitor", Q_TT_AD),
    ("Sanmina Corporation", "competitor", Q_TT_AD),
    ("AT&S (Austria Technologie & Systemtechnik Aktiengesellschaft)", "competitor", Q_TT_COM),
    ("Founder Technology Group Co., Ltd.", "competitor", Q_TT_COM),
    ("Gold Circuit Electronics Ltd.", "competitor", Q_TT_COM),
    ("Isu Petasys Co., Ltd.", "competitor", Q_TT_COM),
    ("Kinwong Electronic Co. Ltd.", "competitor", Q_TT_COM),
    ("Unimicron Technology Corp.", "competitor", Q_TT_COM),
    ("Victory Giant Technology Co., Ltd.", "competitor", Q_TT_COM),
    ("WUS Printed Circuit Co., Ltd.", "competitor", Q_TT_COM),
    ("Advanced Micro Devices, Inc.", "competitor", Q_TT_RF),
    ("IDT Corporation", "competitor", Q_TT_RF),
    ("MACOM Technology Solutions Holdings, Inc.", "competitor", Q_TT_RF),
    ("Microchip Technology Incorporated", "competitor", Q_TT_RF),
    ("Qorvo, Inc.", "competitor", Q_TT_RF),
    ("Silicon Laboratories Inc.", "competitor", Q_TT_RF),
    ("Viasystems Group, Inc.", "acquirer_of", "As a result of our acquisition of Viasystems Group, Inc., the NOLs acquired were subject to this limitation."),
    ("JPMorgan Chase Bank, N.A.", "lender_or_financing", Q_TT_ABL, "other"),
    ("Barclays Bank PLC", "lender_or_financing", Q_TT_SYN, "other"),
    ("Bank of America, N.A.", "lender_or_financing", Q_TT_SYN, "other"),
    ("Truist Securities, Inc.", "lender_or_financing", Q_TT_SYN, "other"),
    ("HSBC Securities (USA) Inc.", "lender_or_financing", Q_TT_SYN, "other"),
    ("The Hong Kong and Shanghai Banking Corporation Limited", "lender_or_financing", Q_TT_ASIA, "other"),
]

# ---------------- LCID (Lucid) ----------------
Q_LC_AM_PART = "In June 2023, we entered into an agreement (the \u201cImplementation Agreement\u201d) with Aston Martin Lagonda Global Holdings plc (together with its subsidiaries, \u201cAston Martin\u201d), under which we and Aston Martin have established a long-term strategic technology and supply arrangement."
Q_LC_UBER_PART = "In 2025, Lucid formed a partnership with Uber Technologies, Inc. (\u201cUber\u201d) and Nuro, Inc. (\u201cNuro\u201d) to launch a next-generation autonomous robotaxi leveraging Lucid Gravity\u2019s advanced technology platform, redundant electrical and controls architectures, and long range, which together make it an ideal fit for use in a scalable robotaxi offering."
Q_LC_NVDA = "our ability to enter into or maintain partnerships with original equipment manufacturers, vendors and technology providers, including our ability to realize the anticipated benefits of our partnerships with Aston Martin, Uber, Nuro, and NVIDIA;"
ROWS["LCID"] = [
    ("Aston Martin Lagonda Global Holdings plc", "partner", Q_LC_AM_PART),
    ("Aston Martin", "customer", "Aston Martin has also committed to an effective minimum spend with the Company on powertrain components of $ 225 million."),
    ("Aston Martin", "investee", "On November 6, 2023, in connection with the commencement of the Strategic Technology Arrangement, the Company received technology access fees in 28,352,273 ordinary shares of Aston Martin and the first cash installment of $ 33.0 million."),
    ("Uber Technologies, Inc.", "partner", Q_LC_UBER_PART),
    ("Uber", "customer", "Under the VPA, Uber and its designated fleet operators have agreed to purchase a minimum commitment of 20,000 (the \u201cMinimum Quantity Guarantee\u201d) Lucid Gravity vehicles that have been modified to include certain autonomous driving hardware and other features (the \u201cLucid Gravity Plus vehicles\u201d)."),
    ("Nuro, Inc.", "partner", Q_LC_UBER_PART),
    ("NVIDIA", "partner", Q_LC_NVDA),
    ("SMB Holding Corporation", "other", "In connection with our partnership with Uber and Nuro announced in July 2025, and the closing of a $300 million strategic investment from SMB Holding Corporation (\u201cSMB\u201d), a subsidiary of Uber, we have agreed to deploy a minimum of 20,000 robotaxis.", "other"),
    ("Nikola Corporation", "acquirer_of", "We also acquired select assets and assumed leases for certain facilities previously belonging to Nikola Corporation, including Nikola\u2019s former Coolidge manufacturing facility.", "other"),
    ("Atieva, Inc.", "subsidiary", "On February 22, 2021, Churchill entered into a definitive merger agreement with Atieva, Inc. in which Atieva, Inc. would become a wholly owned subsidiary of Churchill (the \u201cMerger\u201d)."),
    ("Lucid LLC", "subsidiary", "On February 27, 2022, Lucid LLC, a limited liability company established in Saudi Arabia and our subsidiary (\u201cLucid LLC\u201d) entered into the SIDF Loan Agreement."),
    ("Ayar", "other", "In March 2024, the Company entered into the Series A Subscription Agreement with Ayar.", "other"),
    ("SIDF", "lender_or_financing", "Under the SIDF Loan Agreement, SIDF has committed to provide loans (the \u201cSIDF Loans\u201d) to Lucid LLC in an aggregate principal amount of up to SAR 5.19 billion (approximately $1.4 billion); provided that SIDF may reduce the availability of SIDF Loans under the facility in certain circumstances.", "other"),
    ("GIB", "lender_or_financing", "On April 29, 2022, Lucid LLC entered into the GIB Facility Agreement with GIB, maturing on February 28, 2025.", "other"),
    ("Bank of America, N.A.", "lender_or_financing", "Credit Agreement, dated as of June 9, 2022, by and among the Company, as the Borrower Representative, the other Borrowers party thereto from time-to-time, the Lenders and Issuing Banks from time-to-time party thereto and Bank of America, N.A., as Administrative Agent, as amended", "other"),
    ("King Abdullah Financial District Development and Management Company", "other", "In July 2023, the Company entered into a lease agreement with King Abdullah Financial District Development and Management Company, a subsidiary of the PIF, which is an affiliate of Ayar, for its corporate office in Saudi Arabia.", "other"),
]

# ---------------- ACMR (ACM Research) ----------------
Q_AC_SUPP = "We rely on Ninebell Co., Ltd., or Ninebell, as the principal supplier of robotic delivery system subassemblies used in our semiconductor capital equipment; Advanced Electric Co. Inc., as a key supplier of valves used in our"
Q_AC_COMP = "We consider our principal competitors to be those companies that provide wafer cleaning, electrical plating and furnace products to the global market, including Lam Research Corporation, NAURA Technology Group Co., Ltd., SCREEN Holdings Co., Ltd., SEMES Co. Ltd., Tokyo Electron Ltd. and Kokusai Semiconductor Equipment Corporation."
Q_AC_PARTNER_A = "Infotech National Emerging Industry Venture Investment Guidance Fund (LP)"
Q_AC_PARTNER_B = "Hefei Guozheng Asset Management Co, Ltd., Hefei Economic and Technological Development Zone Industrial Investment Guidance Fund Co., Ltd., ACM Research (Shanghai), Inc., Hefei Tongyi Equity Investment Partnership (LP)"
Q_AC_PARTNER_C = "ACM Research (Shanghai), Inc., Hefei Tongyi Equity Investment Partnership (LP), Shenzhen Waitan Technology Development Co., Ltd., and Beijing Shixi Qingliu Investment Co., Ltd."
ROWS["ACMR"] = [
    ("Ninebell Co., Ltd.", "supplier", Q_AC_SUPP),
    ("Advanced Electric Co. Inc.", "supplier", Q_AC_SUPP),
    ("Ninebell", "investee", "Ninebell N inebell is an equity investee of ACM (note 11) and is the Company\u2019s principal supplier of robotic delivery system subassemblies used in single-wafer cleaning equipment."),
    ("Shengyi", "supplier", "Shengyi Shengyi is an equity investee of ACM Shanghai (note 11) and is one of the Company\u2019s component suppliers in mainland China. The Company purchases components from Shengyi for production in the ordinary course of business."),
    ("Shengyi", "investee", "Shengyi Shengyi is an equity investee of ACM Shanghai (note 11) and is one of the Company\u2019s component suppliers in mainland China."),
    ("Hefei Shixi Chanheng Integrated Circuit Industry Venture Capital Fund Partnership (LP)", "investee", "In September 2019, ACM Shanghai entered into a Partnership Agreement with six other investors, as limited partners, and Beijing Shixi Qingliu Investment Co., Ltd., as general partner and manager, with respect to the formation of Hefei Shixi Chanheng Integrated Circuit Industry Venture Capital Fund Partnership (LP)"),
    ("Shanghai Syncrystalline Silicon Materials Co., Ltd.", "investee", "Pursuant to a Share Purchase Agreement dated January 2024, ACM Shanghai acquired shares of Shanghai Syncrystalline Silicon Materials Co., Ltd. (\u201cSyncrystalline\u201d) in February 2024 with amount of RMB 10 million ($ 1,423 )."),
    ("Zhongjuxin Limited Company", "investee", "Pursuant to a Share Purchase Agreement dated August 2023, ACM Shanghai acquired shares of Zhongjuxin Limited Company (\u201cZhongjuxin\u201d) in September 2023 with amount of $ 4,179 ."),
    ("Infotech National Emerging Industry Venture Investment Guidance Fund (LP)", "partner", Q_AC_PARTNER_A, "peer"),
    ("Hefei Guozheng Asset Management Co, Ltd.", "partner", Q_AC_PARTNER_B, "peer"),
    ("Hefei Economic and Technological Development Zone Industrial Investment Guidance Fund Co., Ltd.", "partner", Q_AC_PARTNER_B, "peer"),
    ("Hefei Tongyi Equity Investment Partnership (LP)", "partner", Q_AC_PARTNER_B, "peer"),
    ("Shenzhen Waitan Technology Development Co., Ltd.", "partner", Q_AC_PARTNER_C, "peer"),
    ("Beijing Shixi Qingliu Investment Co., Ltd.", "partner", "Beijing Shixi Qingliu Investment Co., Ltd., as general partner and manager", "peer"),
    ("Lam Research Corporation", "competitor", Q_AC_COMP),
    ("NAURA Technology Group Co., Ltd.", "competitor", Q_AC_COMP),
    ("SCREEN Holdings Co., Ltd.", "competitor", Q_AC_COMP),
    ("SEMES Co. Ltd.", "competitor", Q_AC_COMP),
    ("Tokyo Electron Ltd.", "competitor", Q_AC_COMP),
    ("Kokusai Semiconductor Equipment Corporation", "competitor", Q_AC_COMP),
    ("Applied Materials, Inc.", "competitor", "Principal competitors for our PECVD and Track products also include Lam Research Corporation, Applied Materials, Inc., and Suzhou Jingtuo Semiconductor Technology Co., Ltd ."),
    ("Suzhou Jingtuo Semiconductor Technology Co., Ltd.", "competitor", "Principal competitors for our PECVD and Track products also include Lam Research Corporation, Applied Materials, Inc., and Suzhou Jingtuo Semiconductor Technology Co., Ltd ."),
    ("Shanghai Lingang Industrial Zone Public Rental Housing Construction and Operation Management Co., Ltd.", "other", "In connection with the Lingang facility project, on October 28, 2020, a wholly owned subsidiary of ACM Lingang entered into Shanghai Public Rental Housing Overall Pre-Sale Contracts with Shanghai Lingang Industrial Zone Public Rental Housing Construction and Operation Management Co., Ltd. for an aggregate price to us of approximately $40 million.", "other"),
    ("China CITIC Bank", "lender_or_financing", "10.44 Unofficial English Translation of RMB Working Capital Loan Contract, entered into in January 2025, between ACM Research, Inc. and China CITIC Bank", "other"),
    ("ACM Research (Shanghai), Inc.", "subsidiary", 'ACM Research (Shanghai), Inc. ("ACM Shanghai") Mainland China, May 2005 Principal operating subsidiary 74.6 % 81.5 %'),
    ("ACM Research (Wuxi), Inc.", "subsidiary", 'ACM Research (Wuxi), Inc. ("ACM Wuxi") Mainland China, July 2011 Sales and services 74.6 % 81.5 %'),
    ("CleanChip Technologies Limited", "subsidiary", 'CleanChip Technologies Limited ("CleanChip") Hong Kong, June 2017 Trading partner between ACM Shanghai and its customers 74.6 % 81.5 %'),
    ("ACM Research Korea CO., LTD.", "subsidiary", 'ACM Research Korea CO., LTD. ("ACM Korea") Republic of Korea ("South Korea"), December 2017 Sales, marketing, R&D, production 74.6 % 81.5 %'),
    ("ACM Research (Lingang), Inc.", "subsidiary", 'ACM Research (Lingang), Inc. ("ACM Lingang") (1) Mainland China, March 2019 Management of production activities 74.6 % 81.5 %'),
    ("ACM Research (CA), Inc.", "subsidiary", 'ACM Research (CA), Inc. ("ACM California") USA, April 2019 Procurement for ACM Shanghai 74.6 % 81.5 %'),
    ("ACM Research (Cayman), Inc.", "subsidiary", 'ACM Research (Cayman), Inc. Cayman Islands, April 2019 Administrative function (inactive) 100.0 % 100.0 %'),
    ("ACM Research (Singapore) PTE. Ltd.", "subsidiary", 'ACM Research (Singapore) PTE. Ltd. ("ACM Singapore") Singapore, August 2021 Sales, marketing, business development 100.0 % 100.0 %'),
    ("ACM Research (Beijing), Inc.", "subsidiary", 'ACM Research (Beijing), Inc. ("ACM Beijing")'),
    ("Hanguk ACM CO., LTD", "subsidiary", 'Hanguk ACM CO., LTD South Korea, March 2022 Sales, services, business development 100.0 % 100.0 %'),
    ("Yusheng Micro Semiconductor (Shanghai) Co., Ltd.", "subsidiary", 'Yusheng Micro Semiconductor (Shanghai) Co., Ltd. Mainland China, June 2023 Business development 74.6 % 81.5 %'),
    ("ACM-Wooil Microelectronics (Shanghai) Co., Ltd.", "subsidiary", 'ACM-Wooil Microelectronics (Shanghai) Co., Ltd. Mainland China, June 2023 Component development and production 54.5 % 59.0 %'),
    ("ACM Research (Chengdu), Inc.", "subsidiary", 'ACM Research (Chengdu), Inc. ("ACM Chengdu") Mainland China, December 2024 Sales and services 74.6 % 81.5 %'),
    ("Shengyi Micro Semiconductor (Shanghai) Co., Ltd.", "subsidiary", 'Shengyi Micro Semiconductor (Shanghai) Co., Ltd. Mainland China, December 2024 Business development 63.4 % 69.3 %'),
]

# ---------------- build + verify ----------------
def build(ticker, form, period):
    src_path = os.path.join(CAND, f"{ticker}_{form}_{period}.txt")
    text = open(src_path, encoding="utf-8").read()
    out_lines, seen, problems = [], set(), []
    for item in ROWS[ticker]:
        target, rel = item[0], item[1]
        quote = item[2]
        direction = item[3] if len(item) > 3 else DEFAULT_DIR.get(rel, "other")
        key = (target, rel)
        if key in seen:
            continue
        seen.add(key)
        if quote not in text:
            problems.append(("NOT_SUBSTRING", target, rel, quote[:80]))
            continue
        if len(quote) > 400:
            problems.append(("TOO_LONG", target, rel, len(quote)))
            continue
        out_lines.append({
            "source": ticker, "target": target, "relation": rel,
            "direction": direction, "quote": quote,
            "form": form, "period": period, "certainty": "stated",
        })
    path = os.path.join(OUT, f"{ticker}.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for o in out_lines:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
    return len(out_lines), problems, path

SPEC = {
    "LASR": ("10-K", "2025-12-31"),
    "ATOM": ("10-K", "2025-12-31"),
    "POWL": ("10-K", "2026-09-30"),
    "KE": ("10-K", "2026-06-30"),
    "TTMI": ("10-K", "2025-12-29"),
    "LCID": ("10-K", "2025-12-31"),
    "ACMR": ("10-K", "2025-12-31"),
}

if __name__ == "__main__":
    for t in ["LCID", "ACMR", "TTMI", "KE", "POWL", "ATOM", "LASR"]:
        f, p = SPEC[t]
        n, probs, path = build(t, f, p)
        print(t, n, path)
        for pr in probs:
            print("   PROBLEM", pr)
