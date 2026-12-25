import json, os, re

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
IN = os.path.join(BASE, "cand4")
OUT = os.path.join(BASE, "out4")

META = {
    "AEIS": ("AEIS_10-K_2025-12-31.txt", "2025-12-31"),
    "CLFD": ("CLFD_10-K_2026-09-30.txt", "2026-09-30"),
    "CEVA": ("CEVA_10-K_2025-12-31.txt", "2025-12-31"),
    "SEDG": ("SEDG_10-K_2025-12-31.txt", "2025-12-31"),
    "AXTI": ("AXTI_10-K_2025-12-31.txt", "2025-12-31"),
    "LFUS": ("LFUS_10-K_2025-12-27.txt", "2025-12-27"),
}

def win(text, name, anchor=None, maxlen=400):
    a = 0
    if anchor:
        a = text.find(anchor)
        if a < 0:
            raise ValueError("anchor not found: %r" % anchor)
    m = re.compile(r'(?<![A-Za-z0-9])' + re.escape(name) + r'(?![A-Za-z0-9])').search(text, a)
    if not m:
        raise ValueError("name not found: %r (anchor %r)" % (name, anchor))
    p, L = m.start(), len(name)
    s = max(0, p - 150)
    if s > 0:
        sp = text.find(' ', s, p)
        if sp != -1:
            s = sp + 1
    e = min(len(text), s + maxlen)
    if e < len(text):
        sp = text.rfind(' ', p + L, e)
        if sp != -1:
            e = sp
    q = text[s:e]
    assert len(q) <= maxlen and name in q, name
    return q

def ceva_licensees(text):
    m = re.search(r"Our publicly announced licensees include companies such as (.*?)\.\s", text)
    body = m.group(1).replace(", and Yamaha", ", Yamaha")
    return [x.strip() for x in re.split(r",\s+(?:and\s+)?", body) if x.strip()]

# Row spec: (target, relation, direction, quote_spec)
# quote_spec: str  -> explicit verbatim substring (checked)
#             ("W", name, anchor_or_None) -> window around name (verbatim)
ROWS = {}

ROWS["AEIS"] = [
    ("Airity Technologies, Inc.", "acquirer_of", "filer_owns",
     "On June 20, 2024, we acquired 100 % of the issued and outstanding shares of capital stock of Airity Technologies, Inc."),
    ("Artesyn Embedded Technologies, Inc.", "acquirer_of", "filer_owns",
     "Stock Purchase Agreement by and among Advanced Energy Industries, Inc., Artesyn Embedded Technologies, Inc., Pontus Intermediate Holdings II, LLC and Pontus Holdings, LLC, dated May 14, 2019"),
    ("SL Power Electronics Corporation", "acquirer_of", "filer_owns",
     "Stock Purchase Agreement, dated April 1, 2022, by and among SL Power Electronics Corporation, SL Delaware Holdings, Inc., Steel Partners Holdings L.P., AEI US Subsidiary, LLC and Advanced Energy Industries, Inc."),
    ("HSBC Bank USA, N.A.", "lender_or_financing", "other",
     "Credit Agreement, dated as of May 8, 2025, among Advanced Energy Industries, Inc., as the borrower, the guarantors party thereto, HSBC Bank USA, N.A., as the administrative agent, and the lenders party thereto."),
]

S1 = "Competitors to our FieldSmart product lines include, but are not limited to, Corning Cabling Systems, Inc., OFS (Furukawa Electric North America, Inc.), AFL Telecommunications (a subsidiary of Fujikura Ltd.), Nokia, Hexatronics Group, Amphenol, and CommScope, Inc."
S2 = "Competitors to our CraftSmart and FiberFlex active cabinet product lines include Emerson Network Power (a subsidiary of Vertiv Co.), and Charles Industries, Ltd. (a subsidiary of Amphenol)."
S3 = "Competitors to FieldShield product lines include products offered by PPC Broadband (a subsidiary of Belden, Inc.), and Emtelle UK Limited."
S4 = "Competitors to our NOVA platform include Corning, CommScope, Panduit Corp., Legrand, and AFL, among others."
ROWS["CLFD"] = [
    ("Corning Cabling Systems, Inc.", "competitor", "peer", S1),
    ("OFS (Furukawa Electric North America, Inc.)", "competitor", "peer", S1),
    ("AFL Telecommunications", "competitor", "peer", S1),
    ("Nokia", "competitor", "peer", S1),
    ("Hexatronics Group", "competitor", "peer", S1),
    ("Amphenol", "competitor", "peer", S1),
    ("CommScope, Inc.", "competitor", "peer", S1),
    ("Emerson Network Power", "competitor", "peer", S2),
    ("Charles Industries, Ltd.", "competitor", "peer", S2),
    ("PPC Broadband", "competitor", "peer", S3),
    ("Emtelle UK Limited", "competitor", "peer", S3),
    ("Panduit Corp.", "competitor", "peer", S4),
    ("Legrand", "competitor", "peer", S4),
    ("Nestor Cables", "other", "other",
     "Additionally, $1,012,000 of cash was used in connection with the disposition of the Nestor Cables business, representing transaction-related costs directly associated with the sale."),
    ("Prisma Shelter, S. de R.L. de C.V.", "other", "other",
     "10.26 Lease Agreement dated April 4, 2024, by and among Prisma Shelter, S. de R.L. de C.V., Clearfield, Inc., and Banco Actinver"),
]

CEVA_CPU = "We compete with CPU IP or configurable CPU IP providers (offering DSP configured CPU and/or DSP acceleration and/or connectivity capabilities to their IP), such as Arm, Cadence, GlobalFoundries and the RISC-V open source."
CEVA_INH = "We compete with custom ASIC providers and internal engineering teams at companies such as Marvell, Broadcom, ST, and NXP that may design programmable DSP core products and signal processing cores in-house and therefore not license our technologies."
CEVA_GW = "We hold significant goodwill on our balance sheet related to a number of strategic transactions over the years, including, for example, with respect to Parthus Technologies plc, our RivieraWaves business, Hillcrest and Spatial Audio assets, and, most recently, a design team in Greece."
CEVA_IMM = "For example, in the third quarter of 2022, we recorded $3.6 million of impairment of intangible assets with respect to Immervision technology acquired in August 2019, as we decided to cease the development of this product line."
ROWS["CEVA"] = [
    ("UNISOC", "customer", "filer_sells_to",
     "Sales to UNISOC (formerly Spreadtrum Communications, Inc.), accounted for 15% and 15% of our total revenues for 2025 and 2024, respectively."),
    ("Arm", "competitor", "peer", CEVA_CPU),
    ("Cadence", "competitor", "peer", CEVA_CPU),
    ("GlobalFoundries", "competitor", "peer", CEVA_CPU),
    ("Marvell", "competitor", "peer", CEVA_INH),
    ("Broadcom", "competitor", "peer", CEVA_INH),
    ("ST", "competitor", "peer", CEVA_INH),
    ("NXP", "competitor", "peer", CEVA_INH),
    ("Parthus Technologies plc", "acquirer_of", "filer_owns", CEVA_GW),
    ("RivieraWaves", "acquirer_of", "filer_owns", CEVA_GW),
    ("Immervision", "acquirer_of", "filer_owns", CEVA_IMM),
]

ROWS["SEDG"] = [
    ("Wevo Energy Ltd.", "acquirer_of", "filer_owns",
     "In April 2024, we completed the acquisition of all outstanding shares in Wevo Energy Ltd., (formerly known as Weev Energy B.F Ltd)"),
    ("Jabil Inc.", "contract_manufacturer", "filer_buys_from",
     ("W", "Jabil Inc.", "We currently contract to have our solar products manufactured by")),
    ("Flex Ltd.", "contract_manufacturer", "filer_buys_from",
     ("W", "Flex Ltd.", "We currently contract to have our solar products manufactured by")),
    ("Sungrow Power Supply Co., Ltd.", "competitor", "peer",
     "Our DC optimized residential system competes principally with solutions from traditional inverter and battery manufacturers, such as Sungrow Power Supply Co., Ltd., Huawei Technologies Co. Ltd., Sigenergy Technology Co., Ltd., and SMA Solar Technology AG., as well as from other, mostly Chinese inverter manufacturers."),
    ("Huawei Technologies Co. Ltd.", "competitor", "peer",
     "Our DC optimized residential system competes principally with solutions from traditional inverter and battery manufacturers, such as Sungrow Power Supply Co., Ltd., Huawei Technologies Co. Ltd., Sigenergy Technology Co., Ltd., and SMA Solar Technology AG., as well as from other, mostly Chinese inverter manufacturers."),
    ("Sigenergy Technology Co., Ltd.", "competitor", "peer",
     "Our DC optimized residential system competes principally with solutions from traditional inverter and battery manufacturers, such as Sungrow Power Supply Co., Ltd., Huawei Technologies Co. Ltd., Sigenergy Technology Co., Ltd., and SMA Solar Technology AG., as well as from other, mostly Chinese inverter manufacturers."),
    ("SMA Solar Technology AG.", "competitor", "peer",
     "Our DC optimized residential system competes principally with solutions from traditional inverter and battery manufacturers, such as Sungrow Power Supply Co., Ltd., Huawei Technologies Co. Ltd., Sigenergy Technology Co., Ltd., and SMA Solar Technology AG., as well as from other, mostly Chinese inverter manufacturers."),
    ("Tesla Inc.", "competitor", "peer",
     "In the North American residential market, we compete with manufacturers such as Tesla Inc. with traditional string-based solutions, as well as microinverter manufacturers such as Enphase Energy, Inc."),
    ("Enphase Energy, Inc.", "competitor", "peer",
     "In the North American residential market, we compete with manufacturers such as Tesla Inc. with traditional string-based solutions, as well as microinverter manufacturers such as Enphase Energy, Inc."),
    ("Ampt, LLC", "litigation_counterparty", "other",
     "For example, in July 2022, we were served with a complaint by Ampt, LLC filed with the International Trade Commission pursuant to Section 337 of the Tariff Act of 1930, as amended and the District Court for the District of Delaware alleging patent infringement against the Company and its subsidiary SolarEdge Technologies Ltd."),
    ("Stellantis", "customer", "filer_sells_to",
     "In October 2023, the Company decided to discontinue its LCV e-Mobility activity related to the supply of products to its sole customer, Stellantis."),
    ("Azrieli Group Ltd.", "other", "other",
     "In November 2025, we amended our agreement with Azrieli Group Ltd., the developer of our new campus, to reduce the leased area by approximately 40%."),
    ("Ivy Energy, Inc", "investee", "filer_owns",
     ("W", "Ivy Energy, Inc", "NOTE 3: INVESTMENT IN PRIVATELY-HELD COMPANY")),
    ("Stardust Solution, Inc", "investee", "filer_owns",
     ("W", "Stardust Solution, Inc", "NOTE 3: INVESTMENT IN PRIVATELY-HELD COMPANY")),
    ("Ampeers", "investee", "filer_owns",
     "The Company accounted for its investment in Ampeers using the equity method of accounting in accordance with ASC 323"),
    ("SolarEdge Technologies Ltd.", "subsidiary", "filer_owns",
     "SolarEdge Technologies Ltd., our Israeli subsidiary (\"Israeli Subsidiary\") was eligible for certain tax benefits"),
    ("SolarEdge Technologies Korea Co., Ltd.", "subsidiary", "filer_owns",
     "During December 2025, the Company decided to undertake actions necessary to substantially complete the liquidation process of SolarEdge Technologies Korea Co., Ltd."),
]

AXTI_SUB_ANCHOR = "The consolidated financial statements include the accounts of AXT"
ROWS["AXTI"] = [
    ("Nanjing JinMei Gallium Co., Ltd.", "subsidiary", "filer_owns", ("W", "Nanjing JinMei Gallium Co., Ltd.", AXTI_SUB_ANCHOR)),
    ("Beijing BoYu Semiconductor Vessel Craftwork Technology Co., Ltd.", "subsidiary", "filer_owns", ("W", "Beijing BoYu Semiconductor Vessel Craftwork Technology Co., Ltd.", AXTI_SUB_ANCHOR)),
    ("Beijing Tongmei Xtal Technology Co., Ltd.", "subsidiary", "filer_owns", ("W", "Beijing Tongmei Xtal Technology Co., Ltd.", AXTI_SUB_ANCHOR)),
    ("AXT-Tongmei, Inc.", "subsidiary", "filer_owns",
     "As of June 30, 2021, AXT-Tongmei, Inc., a wholly owned subsidiary of AXT, was assigned to Tongmei."),
    ("Baoding Tongmei Xtal Technology Co., Ltd.", "subsidiary", "filer_owns", ("W", "Baoding Tongmei Xtal Technology Co., Ltd.", AXTI_SUB_ANCHOR)),
    ("ChaoYang Tongmei Xtal Technology Co., Ltd.", "subsidiary", "filer_owns", ("W", "ChaoYang Tongmei Xtal Technology Co., Ltd.", AXTI_SUB_ANCHOR)),
    ("ChaoYang LiMei Semiconductor Technology Co., Ltd.", "subsidiary", "filer_owns", ("W", "ChaoYang LiMei Semiconductor Technology Co., Ltd.", AXTI_SUB_ANCHOR)),
    ("ChaoYang XinMei High Purity Semiconductor Materials Co., Ltd.", "subsidiary", "filer_owns", ("W", "ChaoYang XinMei High Purity Semiconductor Materials Co., Ltd.", AXTI_SUB_ANCHOR)),
    ("ChaoYang JinMei Gallium Ltd.", "subsidiary", "filer_owns", ("W", "ChaoYang JinMei Gallium Ltd.", AXTI_SUB_ANCHOR)),
    ("ChaoYang ShuoMei High Purity Semiconductor Materials Co., Ltd.", "subsidiary", "filer_owns", ("W", "ChaoYang ShuoMei High Purity Semiconductor Materials Co., Ltd.", AXTI_SUB_ANCHOR)),
    ("MaAnShan JinMei Gallium Ltd.", "subsidiary", "filer_owns", ("W", "MaAnShan JinMei Gallium Ltd.", AXTI_SUB_ANCHOR)),
    ("Xiaoyi XingAn", "joint_venture", "filer_owns", ("W", "Xiaoyi XingAn", "Equity in Income of Unconsolidated Joint Venture Companies")),
    ("JiYa Semiconductor Material Co. Ltd.", "joint_venture", "filer_owns", ("W", "JiYa Semiconductor Material Co. Ltd.", "Equity in Income of Unconsolidated Joint Venture Companies")),
    ("Hitachi Metals", "licensor", "filer_buys_from", ("W", "Hitachi Metals", "In 2015, we acquired")),
    ("Sumitomo Electric Industries", "competitor", "peer", ("W", "Sumitomo Electric Industries", "Our primary competition in the market")),
    ("Japan Energy", "competitor", "peer", ("W", "Japan Energy", "Our primary competition in the market")),
    ("Freiberger Compound Materials", "competitor", "peer", ("W", "Freiberger Compound Materials", "Our primary competition in the market")),
    ("Umicore", "competitor", "peer", ("W", "Umicore", "Our primary competition in the market")),
    ("China Crystal Technology Corp.", "competitor", "peer", ("W", "China Crystal Technology Corp.", "Our primary competition in the market")),
    ("Vital Materials", "competitor", "peer", ("W", "Vital Materials", "Our primary competition in the market")),
]

LFUS_L236 = ["LFUS LLC", "Littelfuse Commercial Vehicle, LLC", "Iron Merger Co., Inc.", "IXYS Merger Co., LLC", "SymCom, Inc."]
LFUS_L238 = ["Hartland Controls Holding Corp.", "Hartland Controls, L.L.C.", "IXYS Buckeye, LLC", "IXYS Integrated Circuits Division, LLC", "IXYS Long Beach, Inc.", "IXYS USA, LLC", "IXYS, LLC", "Littelfuse Holding, LLC", "Littelfuse International Holding, LLC", "Littelfuse Mexico Holding LLC", "Monolith Semiconductor Inc.", "Pele Technology, Inc.", "Reaction Tech RE, LLC", "Reaction Technology Epi, LLC", "Reaction Technology Incorporated", "Zilog, Inc."]
LFUS_ARROW_DIST = "The fulfillment of these products is primarily through our broad line distribution partners"
ROWS["LFUS"] = [
    ("Basler Electric Company", "acquirer_of", "filer_owns",
     'On December 11, 2025, the Company completed the acquisition of Basler Electric Company ("Basler").'),
    ("Elmos Semiconductor SE", "other", "filer_buys_from",
     ("W", "Elmos Semiconductor SE", "On December 31, 2024, the Company completed the acquisition of a 200mm wafer fab")),
    ("Western Automation Research and Development Limited", "acquirer_of", "filer_owns",
     ("W", "Western Automation Research and Development Limited", "Western Automation: On February 3, 2023")),
    ("C&K Switches", "acquirer_of", "filer_owns", ("W", "C&K Switches", "C&K Switches")),
    ("Embed Ltd.", "acquirer_of", "filer_owns", ("W", "Embed Ltd.", "Embed: On April 12, 2022")),
    ("Carling Technologies", "acquirer_of", "filer_owns", ("W", "Carling Technologies", "Carling Technologies: On November 30, 2021")),
    ("Hartland Controls", "acquirer_of", "filer_owns", ("W", "Hartland Controls", "Hartland Controls: On January 28, 2021")),
    ("IXYS", "acquirer_of", "filer_owns", ("W", "IXYS", "Pursuant to our acquisition of IXYS")),
    ("Littelfuse GmbH", "subsidiary", "filer_owns", ("W", "Littelfuse GmbH", "MANUFACTURING The Company")),
] + [
    (t, "subsidiary", "filer_owns", ("W", t, "Subsidiary Guaranty Agreement, dated as of January 16, 2018")) for t in LFUS_L236
] + [
    (t, "subsidiary", "filer_owns", ("W", t, "Subsidiary Guaranty Agreement, dated July 18, 2022")) for t in LFUS_L238
] + [
    ("Polytronics Technology Corporation Ltd.", "investee", "filer_owns",
     "As of December 27, 2025, the Company has an investment in Polytronics Technology Corporation Ltd."),
    ("Powersem GmbH", "investee", "filer_owns",
     "The Company owns 45 % of the outstanding equity of Powersem GmbH, a module manufacturer based in Germany"),
    ("EB-Tech Co., Ltd.", "investee", "filer_owns", ("W", "EB-Tech Co., Ltd.", "EB-Tech Co., Ltd.: The Company owns")),
    ("Automated Technology (Phil), Inc.", "investee", "filer_owns", ("W", "Automated Technology (Phil), Inc.", "Automated Technology (Phil), Inc. : The Company")),
    ("Automated Technology (Phil), Inc.", "assembly_test_packaging", "filer_buys_from", ("W", "Automated Technology (Phil), Inc.", "Automated Technology (Phil), Inc. : The Company")),
    ("Arrow Electronics, Inc.", "customer", "filer_sells_to",
     "Sales to Arrow Electronics, Inc., which were reported in our Electronics, Transportation, and Industrial segments, were 9.5%, 9.4%, and 11.2% of consolidated net sales in 2025, 2024, and 2023, respectively."),
    ("Arrow Electronics, Inc.", "distributor", "filer_sells_to", ("W", "Arrow Electronics, Inc.", LFUS_ARROW_DIST)),
    ("Future Electronics", "distributor", "filer_sells_to", ("W", "Future Electronics", LFUS_ARROW_DIST)),
    ("TTI, Inc.", "distributor", "filer_sells_to", ("W", "TTI, Inc.", LFUS_ARROW_DIST)),
    ("Digi-Key", "distributor", "filer_sells_to", ("W", "Digi-Key", LFUS_ARROW_DIST)),
    ("Mouser", "distributor", "filer_sells_to", ("W", "Mouser", LFUS_ARROW_DIST)),
    ("Eaton Corporation", "competitor", "peer", ("W", "Eaton Corporation", "In the Electronics segment, the Company")),
    ("Bourns Inc.", "competitor", "peer", ("W", "Bourns Inc.", "In the Electronics segment, the Company")),
    ("TDK", "competitor", "peer", ("W", "TDK", "In the Electronics segment, the Company")),
    ("ON Semiconductor Corporation", "competitor", "peer", ("W", "ON Semiconductor Corporation", "In the Electronics segment, the Company")),
    ("Infineon Technologies", "competitor", "peer", ("W", "Infineon Technologies", "In the Electronics segment, the Company")),
    ("STMicroelectronics NV", "competitor", "peer", ("W", "STMicroelectronics NV", "In the Electronics segment, the Company")),
    ("Semtech Corporation", "competitor", "peer", ("W", "Semtech Corporation", "In the Electronics segment, the Company")),
    ("Vishay Intertechnology Inc.", "competitor", "peer", ("W", "Vishay Intertechnology Inc.", "In the Electronics segment, the Company")),
    ("Pacific Engineering", "competitor", "peer", ("W", "Pacific Engineering", "In the Transportation segment, the Company")),
    ("MTA (Meccanotecnica Codognese)", "competitor", "peer", ("W", "MTA (Meccanotecnica Codognese)", "In the Transportation segment, the Company")),
    ("Amphenol Corporation", "competitor", "peer", ("W", "Amphenol Corporation", "In the Transportation segment, the Company")),
    ("Sensata Technologies Holding NV", "competitor", "peer", ("W", "Sensata Technologies Holding NV", "In the Transportation segment, the Company")),
    ("TE Connectivity Ltd.", "competitor", "peer", ("W", "TE Connectivity Ltd.", "In the Transportation segment, the Company")),
    ("GE Multilin", "competitor", "peer", ("W", "GE Multilin", "In the Industrial segment, the Company")),
    ("Mersen", "competitor", "peer", ("W", "Mersen", "In the Industrial segment, the Company")),
]

# CEVA licensee rows (window quotes around each name inside the licensee list)
for n in ceva_licensees(open(os.path.join(IN, META["CEVA"][0]), encoding="utf-8").read()):
    ROWS["CEVA"].append((n, "licensee", "filer_sells_to", ("W", n, "Our publicly announced licensees include")))

def build(ticker):
    fn, period = META[ticker]
    text = open(os.path.join(IN, fn), encoding="utf-8").read()
    out, seen = [], set()
    for target, rel, direc, qspec in ROWS[ticker]:
        key = (target, rel)
        if key in seen:
            continue
        seen.add(key)
        if isinstance(qspec, tuple):
            q = win(text, qspec[1], qspec[2]) if qspec[0] == "W" else None
        else:
            q = qspec
        if q not in text or len(q) > 400:
            raise SystemExit("BAD QUOTE %s %s: %r" % (ticker, target, q[:80]))
        out.append({
            "source": ticker,
            "target": target,
            "relation": rel,
            "direction": direc,
            "quote": q,
            "form": "10-K",
            "period": period,
            "certainty": "stated",
        })
    path = os.path.join(OUT, ticker + ".jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return path, len(out)

if __name__ == "__main__":
    for t in ["AEIS", "CLFD", "CEVA", "SEDG", "AXTI", "LFUS"]:
        p, n = build(t)
        print(t, n, p)
