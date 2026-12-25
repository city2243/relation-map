import json, os, re, sys
BASE = "/tmp/claude-0/s/701532693709/scratchpad"
CAND = BASE + "/cand2"
OUT = BASE + "/out2"
RELS = {"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","customer","distributor","licensor","licensee","partner","joint_venture","investee","subsidiary","acquirer_of","acquired_by","lender_or_financing","litigation_counterparty","competitor","other"}
DIRS = {"filer_buys_from","filer_sells_to","filer_owns","owned_by","peer","other"}

def build(ticker, fname, form, period, quotes, rows):
    path = os.path.join(CAND, fname)
    text = open(path, encoding="utf-8").read()
    out, seen, errs = [], set(), []
    for (target, rel, dirn, cert, qkey) in rows:
        q = quotes[qkey]
        key = (target, rel)
        if key in seen:
            continue
        seen.add(key)
        if rel not in RELS or dirn not in DIRS or cert not in ("stated","conditional"):
            errs.append(("BAD_ENUM", target, rel, dirn, cert)); continue
        if len(q) > 400:
            errs.append(("TOO_LONG", target, len(q))); continue
        if q not in text:
            errs.append(("NOT_SUBSTRING", target, qkey)); continue
        if target not in q:
            errs.append(("TARGET_NOT_IN_QUOTE", target, qkey)); continue
        out.append({"source": ticker, "target": target, "relation": rel, "direction": dirn,
                    "quote": q, "form": form, "period": period, "certainty": cert})
    with open(os.path.join(OUT, ticker + ".jsonl"), "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return len(out), errs

# ---------------- GPRO ----------------
GQ = {
 "comp_main": "We compete against established, well-known camera manufacturers such as Canon Inc. and Nikon Corporation, as well as large, diversified electronics companies such as, Samsung Electronics Co. and Sony Corporation and specialty companies such as Garmin Ltd., the Ricoh Company, Ltd., Arashi Vision Inc. (Insta360), and SZ DJI Technology Co., Ltd.",
 "comp_apple_google": "Our Quik mobile app, and subscription and service offerings, may not be as compelling a solution as those offered by other companies, such as Apple, Inc. and Google, although the Quik mobile app supports content from other platforms including content from iOS and Android.",
 "comp_adobe": "Our mobile app and subscription offerings may not be as compelling as those offered by other companies, such as Apple, Adobe, or Google, although the mobile application supports content from other platforms including content from iOS and Android.",
 "aws": "Additionally, we rely on third parties such as Amazon Web Services to provide software and enterprise services.",
}
GPRO_ROWS = [
 ("Canon Inc.","competitor","peer","stated","comp_main"),
 ("Nikon Corporation","competitor","peer","stated","comp_main"),
 ("Samsung Electronics Co.","competitor","peer","stated","comp_main"),
 ("Sony Corporation","competitor","peer","stated","comp_main"),
 ("Garmin Ltd.","competitor","peer","stated","comp_main"),
 ("Ricoh Company, Ltd.","competitor","peer","stated","comp_main"),
 ("Arashi Vision Inc.","competitor","peer","stated","comp_main"),
 ("SZ DJI Technology Co., Ltd.","competitor","peer","stated","comp_main"),
 ("Apple, Inc.","competitor","peer","stated","comp_apple_google"),
 ("Google","competitor","peer","stated","comp_apple_google"),
 ("Adobe","competitor","peer","stated","comp_adobe"),
 ("Amazon Web Services","supplier","filer_buys_from","stated","aws"),
]

# ---------------- NTAP ----------------
NQ = {
 "partners": "Collaborations with technology leaders such as NVIDIA, Cisco, Microsoft, and a broad network of channel partners enable us to deliver integrated, best-in-class solutions tailored to diverse customer needs.",
 "lntl": "Other non-current assets as of April 24, 2026 and April 25, 2025 include $ 98 million and $ 92 million, respectively, for our 49 % non-controlling equity interest in Lenovo NetApp Technology Limited (LNTL), a China-based entity that we formed with Lenovo (Beijing) Information Technology Ltd. in fiscal 2019.",
 "lntl_dist": "LNTL is integral to our sales channel strategy in China, acting as a distributor of",
 "lenovo_cust": "our offerings to customers headquartered there, and involved in certain OEM sales to Lenovo.",
 "spot": "For example, we sold Spot by NetApp, our cloud optimization and management software business, to Flexera Software LLC in fiscal 2025.",
 "spain": "Senior Executive Employment Contract by and between NetApp Sales Spain S.L., a subsidiary of the Company, and Cesar Cernuda, effective January 1, 2021",
}
NTAP_ROWS = [
 ("NVIDIA","partner","peer","stated","partners"),
 ("Cisco","partner","peer","stated","partners"),
 ("Microsoft","partner","peer","stated","partners"),
 ("Lenovo NetApp Technology Limited","joint_venture","filer_owns","stated","lntl"),
 ("Lenovo (Beijing) Information Technology Ltd.","joint_venture","peer","stated","lntl"),
 ("LNTL","distributor","filer_sells_to","stated","lntl_dist"),
 ("Lenovo","customer","filer_sells_to","stated","lenovo_cust"),
 ("Flexera Software LLC","other","filer_sells_to","stated","spot"),
 ("NetApp Sales Spain S.L.","subsidiary","filer_owns","stated","spain"),
]

# ---------------- CRDO ----------------
CQ = {
 "comp": "Our principal competitors with respect to our products include Broadcom Ltd., Marvell Technology, Inc. (Marvell) and Astera Labs, Inc. (Astera), as well as various cable and optical transceiver suppliers.",
 "oracle": "We partnered with Oracle to develop our ZeroFlap Optics that helps address the reliability issues known as Link Flap which plague commodity options in AI data centers enabling faster AI cluster turn on and time to first revenue.",
 "tsmc": "In fiscal year 2026, we exclusively used Taiwan Semiconductor Manufacturing Company Limited (TSMC) for semiconductor wafer production.",
 "pkg": "including Amkor Technology Inc. (Amkor) and Advanced Semiconductor Engineering, Inc. (ASE) for packaging our IC products, King Yuan Electronics Company (KYEC) and Sigurd Microelectronics Corp. (Sigurd) for testing our IC products and BizLink Technology, Inc. (BizLink) for manufacturing our AEC products.",
 "dust": "In May 2026, the Company acquired 100 % of the equity interest in DustPhotonics Ltd., a leading developer of silicon photonics photonic integrated circuit technology for optical connectivity, for a total purchase consideration of $ 770 million cash and approximately 0.8 million shares of the Company’s ordinary shares.",
 "hyper": "In connection with the Hyperlume acquisition, the Company issued 87 thousand RSUs under its 2021 long-term incentive plan in replacement for the unvested options under Hyperlume’s equity incentive plan.",
 "gs": "In October 2025, the Company entered into an equity distribution agreement with Goldman Sachs & Co. LLC related to the sale from time to time of the Company’s ordinary shares for an aggregate offering price of up to $ 750 million (the ATM Offering).",
}
CRDO_ROWS = [
 ("Broadcom Ltd.","competitor","peer","stated","comp"),
 ("Marvell Technology, Inc.","competitor","peer","stated","comp"),
 ("Astera Labs, Inc.","competitor","peer","stated","comp"),
 ("Oracle","partner","peer","stated","oracle"),
 ("Taiwan Semiconductor Manufacturing Company Limited","foundry","filer_buys_from","stated","tsmc"),
 ("Amkor Technology Inc.","assembly_test_packaging","filer_buys_from","stated","pkg"),
 ("Advanced Semiconductor Engineering, Inc.","assembly_test_packaging","filer_buys_from","stated","pkg"),
 ("King Yuan Electronics Company","assembly_test_packaging","filer_buys_from","stated","pkg"),
 ("Sigurd Microelectronics Corp.","assembly_test_packaging","filer_buys_from","stated","pkg"),
 ("BizLink Technology, Inc.","contract_manufacturer","filer_buys_from","stated","pkg"),
 ("DustPhotonics Ltd.","acquirer_of","filer_owns","stated","dust"),
 ("Hyperlume","acquirer_of","filer_owns","stated","hyper"),
 ("Goldman Sachs & Co. LLC","lender_or_financing","other","stated","gs"),
]

# ---------------- SLAB ----------------
SQ = {
 "ti": "On February 4, 2026, we entered into an Agreement and Plan of Merger (the “Merger Agreement”) with Texas Instruments Incorporated, a Delaware corporation (“Parent”), and Caldwell Merger Corp., a Delaware corporation and wholly-owned direct subsidiary of Parent (“Merger Subsidiary”),",
 "comp": "We compete with Espressif, Infineon, MediaTek, Microchip, Nordic Semiconductor, NXP, Qualcomm, Renesas, STMicroelectronics, Synaptics, Telink, Texas Instruments and others.",
 "foundry": "We currently partner primarily with Taiwan Semiconductor Manufacturing Co. (“TSMC”) and Semiconductor Manufacturing International Corporation (“SMIC”) to manufacture the majority of our semiconductor wafers.",
 "dist": "Two of our distributors who sell to our customers, Arrow Electronics and Edom Technology, represented 28% and 21% of our revenues during fiscal 2025, respectively.",
 "walden": "In fiscal 2023, the Company sold its ownership in Walden Technology Ventures III, a limited partnership, and recognized the loss in the Consolidated Statement of Operations.",
}
SLAB_ROWS = [
 ("Texas Instruments Incorporated","acquired_by","owned_by","conditional","ti"),
 ("Espressif","competitor","peer","stated","comp"),
 ("Infineon","competitor","peer","stated","comp"),
 ("MediaTek","competitor","peer","stated","comp"),
 ("Microchip","competitor","peer","stated","comp"),
 ("Nordic Semiconductor","competitor","peer","stated","comp"),
 ("NXP","competitor","peer","stated","comp"),
 ("Qualcomm","competitor","peer","stated","comp"),
 ("Renesas","competitor","peer","stated","comp"),
 ("STMicroelectronics","competitor","peer","stated","comp"),
 ("Synaptics","competitor","peer","stated","comp"),
 ("Telink","competitor","peer","stated","comp"),
 ("Texas Instruments","competitor","peer","stated","comp"),
 ("Taiwan Semiconductor Manufacturing Co.","foundry","filer_buys_from","stated","foundry"),
 ("Semiconductor Manufacturing International Corporation","foundry","filer_buys_from","stated","foundry"),
 ("Arrow Electronics","distributor","filer_sells_to","stated","dist"),
 ("Edom Technology","distributor","filer_sells_to","stated","dist"),
 ("Walden Technology Ventures III","other","other","stated","walden"),
]

# ---------------- NTGR ----------------
NGQ = {
 "dist": "We sell directly to our distributors, the largest of which are TD SYNNEX, Ingram Micro, Inc., and D&H Distributing Company.",
 "retail": "Our largest retailers include Amazon.com, Inc, Best Buy Co., Inc., Wal-Mart Inc. and their respective affiliates.",
 "dmr": "Our DMRs include companies such as CDW Corporation and Insight Corporation, and our MSPs include members of our registered NETGEAR Solution Partner program.",
 "dmr2": "Our DMRs include CDW Corporation, Insight Corporation, and PC Connection in domestic markets.",
 "retail2": "Our retail channel includes traditional and online retail locations both domestically and internationally, such as Amazon.com (worldwide), Best Buy, Wal-Mart, Staples, Office Depot, Target, Electra (Sweden), Fnac Darty (Europe), JB HiFi (Australia), Elkjop (Norway), and Boulanger (France).",
 "att": "We sell a substantial portion of our products through traditional and online retailers, including Best Buy Co., Inc., Amazon.com, Inc. and their affiliates, wholesale distributors, including Ingram Micro, Inc. and TD Synnex, and service providers, such as AT&T.",
 "mfg": "Our primary manufacturers are Cloud Network Technology (more commonly known as Hon Hai Precision or Foxconn Corporation), Delta Electronics Incorporated, Senao Networks, Inc., and Pegatron Corporation, all of which are headquartered in Taiwan.",
 "tw": "We also manufacture in Haiphong, Vietnam at a facility owned by Shenzhen Gongjin Electronics Co., Ltd. (more commonly known as T&W), which is headquartered in China.",
 "sw": "For example, we license software from Bitdefender for our NETGEAR Armor cybersecurity services offering and we license software from Circle Media Labs, Inc., a wholly owned subsidiary of Aura, for our parental controls service offering.",
 "exium": "On June 16, 2025, the Company acquired Exium Inc. (“Exium”), a cybersecurity company focused on developing and delivering Secure Access Service Edge (SASE) platforms, as part of its continued investment in cloud-based solutions for advanced business connectivity.",
 "svc": "within the service provider markets, companies such as Actiontec, Airties, Arcadyan, ARRIS, ASUS, AVM, Compal Broadband, D-Link, Eero (owned by Amazon), Franklin, Google, Hitron, Huawei, Inseego, Nokia, Orbic, Plume, Sagem, Sercomm, Sonim, SMC Networks, TP-Link, Ubee, Vantiva (formerly Technicolor), ZTE and Zyxel.",
 "local": "Other competitors include numerous local vendors such as Xiaomi in China, AVM in Germany and Buffalo in Japan.",
 "cons": "Our principal competitors in the consumer market include ARRIS, ASUS, D-Link, Eero (owned by Amazon), and TP-Link.",
 "bus": "Our principal competitors in the business market include Arista, Cisco Systems, D-Link, Extreme Networks, Fortinet, Haiwei, Hewlett-Packard Enterprise, Ruckus Networks, TP-Link, and Ubiquiti.",
 "sp": "Our principal competitors in the service provider market include Compal, Franklin, Huawei, Inseego, Nokia, Orbic, Sonim, TP-Link, and ZTE.",
 "pot": "Our potential competitors also include other consumer electronics vendors, including Apple, LG Electronics, Microsoft, Panasonic, Sony, Toshiba and Vizio,",
 "gen": "Our potential competitors include other consumer electronics vendors, including Apple, Gen Digital (formerly NortonLifelock), LG Electronics, McAfee, Microsoft, Panasonic, Sony, Toshiba and Vizio,",
 "dell": "For example, Dell sells networking products primarily targeted at larger businesses or enterprises while Amazon primarily only sells WiFi mesh systems.",
 "amzn": "Similarly, Cisco Systems is well recognized as a leader in providing networking products to businesses, while Amazon competes in the consumer WiFi product market, and has substantially greater financial resources than we do.",
}
NTGR_ROWS = [
 ("TD SYNNEX","distributor","filer_sells_to","stated","dist"),
 ("Ingram Micro, Inc.","distributor","filer_sells_to","stated","dist"),
 ("D&H Distributing Company","distributor","filer_sells_to","stated","dist"),
 ("Amazon.com, Inc","customer","filer_sells_to","stated","retail"),
 ("Best Buy Co., Inc.","customer","filer_sells_to","stated","retail"),
 ("Wal-Mart Inc.","customer","filer_sells_to","stated","retail"),
 ("CDW Corporation","customer","filer_sells_to","stated","dmr"),
 ("Insight Corporation","customer","filer_sells_to","stated","dmr"),
 ("PC Connection","customer","filer_sells_to","stated","dmr2"),
 ("Staples","customer","filer_sells_to","stated","retail2"),
 ("Office Depot","customer","filer_sells_to","stated","retail2"),
 ("Target","customer","filer_sells_to","stated","retail2"),
 ("Electra","customer","filer_sells_to","stated","retail2"),
 ("Fnac Darty","customer","filer_sells_to","stated","retail2"),
 ("JB HiFi","customer","filer_sells_to","stated","retail2"),
 ("Elkjop","customer","filer_sells_to","stated","retail2"),
 ("Boulanger","customer","filer_sells_to","stated","retail2"),
 ("AT&T","customer","filer_sells_to","stated","att"),
 ("Cloud Network Technology","contract_manufacturer","filer_buys_from","stated","mfg"),
 ("Delta Electronics Incorporated","contract_manufacturer","filer_buys_from","stated","mfg"),
 ("Senao Networks, Inc.","contract_manufacturer","filer_buys_from","stated","mfg"),
 ("Pegatron Corporation","contract_manufacturer","filer_buys_from","stated","mfg"),
 ("Shenzhen Gongjin Electronics Co., Ltd.","contract_manufacturer","filer_buys_from","stated","tw"),
 ("Bitdefender","licensor","filer_buys_from","stated","sw"),
 ("Circle Media Labs, Inc.","licensor","filer_buys_from","stated","sw"),
 ("Exium Inc.","acquirer_of","filer_owns","stated","exium"),
 ("ARRIS","competitor","peer","stated","cons"),
 ("ASUS","competitor","peer","stated","cons"),
 ("D-Link","competitor","peer","stated","cons"),
 ("Eero","competitor","peer","stated","cons"),
 ("TP-Link","competitor","peer","stated","cons"),
 ("Arista","competitor","peer","stated","bus"),
 ("Cisco Systems","competitor","peer","stated","bus"),
 ("Extreme Networks","competitor","peer","stated","bus"),
 ("Fortinet","competitor","peer","stated","bus"),
 ("Haiwei","competitor","peer","stated","bus"),
 ("Hewlett-Packard Enterprise","competitor","peer","stated","bus"),
 ("Ruckus Networks","competitor","peer","stated","bus"),
 ("Ubiquiti","competitor","peer","stated","bus"),
 ("Compal","competitor","peer","stated","sp"),
 ("Franklin","competitor","peer","stated","sp"),
 ("Huawei","competitor","peer","stated","sp"),
 ("Inseego","competitor","peer","stated","sp"),
 ("Nokia","competitor","peer","stated","sp"),
 ("Orbic","competitor","peer","stated","sp"),
 ("Sonim","competitor","peer","stated","sp"),
 ("ZTE","competitor","peer","stated","sp"),
 ("Actiontec","competitor","peer","stated","svc"),
 ("Airties","competitor","peer","stated","svc"),
 ("Arcadyan","competitor","peer","stated","svc"),
 ("AVM","competitor","peer","stated","svc"),
 ("Compal Broadband","competitor","peer","stated","svc"),
 ("Google","competitor","peer","stated","svc"),
 ("Hitron","competitor","peer","stated","svc"),
 ("Plume","competitor","peer","stated","svc"),
 ("Sagem","competitor","peer","stated","svc"),
 ("Sercomm","competitor","peer","stated","svc"),
 ("SMC Networks","competitor","peer","stated","svc"),
 ("Ubee","competitor","peer","stated","svc"),
 ("Vantiva (formerly Technicolor)","competitor","peer","stated","svc"),
 ("Zyxel","competitor","peer","stated","svc"),
 ("Xiaomi","competitor","peer","stated","local"),
 ("Buffalo","competitor","peer","stated","local"),
 ("Dell","competitor","peer","stated","dell"),
 ("Amazon","competitor","peer","stated","amzn"),
 ("Apple","competitor","peer","stated","pot"),
 ("LG Electronics","competitor","peer","stated","pot"),
 ("Microsoft","competitor","peer","stated","pot"),
 ("Panasonic","competitor","peer","stated","pot"),
 ("Sony","competitor","peer","stated","pot"),
 ("Toshiba","competitor","peer","stated","pot"),
 ("Vizio","competitor","peer","stated","pot"),
 ("Gen Digital","competitor","peer","stated","gen"),
 ("McAfee","competitor","peer","stated","gen"),
]

# ---------------- ASX ----------------
AQ = {
 "tsmc_alliance": "Since 1997, we have maintained a strategic alliance with Taiwan Semiconductor Manufacturing Company Limited, or TSMC, one of the largest dedicated semiconductor foundries in the world.",
 "tsmc_comp": "For example, TSMC has offered advanced packaging technologies such as integrated fan-out (the “InFO”) technology.",
 "substrate": "Raw materials such as IC substrates are prone to supply shortages since such materials are produced by a limited number of suppliers, such as Kinsus Interconnect Technology Corporation, Nan Ya Printed Circuit Board Corporation, and Unimicron Technology Corporation.",
 "pkg_equip": "We purchase our packaging equipment from major international manufacturers, including All Ring Tech Co., Ltd., Marketech lnternational Corp., Grand Process Technology Corporation, Tokyo Electron Limited, and Lam Research Corporation.",
 "testers": "We purchase testers from major international manufacturers, primarily Teradyne, Inc., Tokyo Electron Limited, and Advantest Corporation.",
 "licensors": "We have also entered into various non-exclusive technology license agreements with other companies involved in the semiconductor manufacturing process, including Infineon Technologies AG, TDK Corporation, and DECA Technologies Inc.",
 "ctrl": "ASEH directly controls ASE Group, SPIL Group, USI Group, ASE Social Enterprise Co., Ltd., and ASE Global Integrated Solutions Co., Ltd.",
 "ase_sub": "ASE is our wholly owned subsidiary.",
 "asetw_sub": "ASE Test Taiwan is our wholly owned subsidiary.",
 "spil_sub": "Siliconware Precision Industries Co., Ltd., which was established on May 17, 1984, is our wholly owned subsidiary.",
 "usi_sub": "In 2010, upon several acquisitions through cash and stock tender offer, Universal Scientific Industrial became our subsidiary.",
 "faf": "In 2020 and 2023, USI Shanghai completed the acquisition of FAFG and Hirschmann, respectively.",
 "hcc": "For example, in 2023, we acquired HCC Group to expand our automotive wireless business,",
 "infineon_grp": "in 2024, we acquired Infineon Group’s manufacturing subsidiaries in the Philippines and South Korea to expand power chip module packaging and testing and lead frame packaging,",
 "adi": "and in March 2026, the board of directors of ASE Malaysia resolved to acquire Analog Devices’s manufacturing subsidiaries in Malaysia to enhance supply chain resilience and manufacturing diversity.",
 "ise": "Throughout our history, we have similarly undertaken several mergers and acquisitions, including the acquisitions of SPIL Group, Motorola’s semiconductor assembly and test sites, ISE Labs, EEMS Test Singapore, and Infineon’s manufacturing subsidiaries in the Philippines and South Korea.",
 "eugen": "In January 2026, we obtained control over EugenLight Technologies.",
 "goodcare": "As described in Management’s Annual Report on Internal Control Over Financial Reporting, management excluded from its assessment the internal control over financial reporting at Goodcare Holdings Inc. and its subsidiaries (collectively the “GOODCARE”), and HydroTron Power Co., Ltd. (the “HydroTron”), which were acquired in 2025,",
 "infineon_ph": "Mr. Hew joined the Company in connection with the acquisition of Infineon Technologies Power Semitech Co., Ltd. in August 2024.",
 "hungching": "“Hung Ching” or “HC” are to Hung Ching Development & Construction Co. Ltd., a company incorporated under the laws of the R.O.C. Hung Ching is our equity method investee;",
 "wise": "In 2021, ASEH and Beijing Wise Road Asset Management Co., Ltd. (the “Wise Road Capital”) entered into a Sale and Purchase Agreement by which ASEH to sell shares and equity interests in GAPT Holding Limited",
 "hk_ascend": "The board of directors of Global Advanced Packaging Technology Limited resolved to settle the acquisition of 16.48 % shareholding of Hong Kong United Ascend Holdings Limited by using the remaining proceeds of US$ 380,000 thousand from the disposal of subsidiaries in 2021.",
 "cypress": "In February 2024, ASE and ASE (Korea) Inc. entered into share purchase agreements with Cypress Semiconductor Technology Ltd. and Infineon Technologies AG to acquire 100 % shareholdings of ASEPCAYMAN and CHE, respectively.",
 "te": "The SPV then acquired the automotive wireless business (hereunder, the “Target Business”) carved out from an unrelated party, TE Connectivity Ltd.",
 "ample": "In March 2023, the board of directors of USISH resolved to establish a special purpose vehicle (“SPV”, of which 75.1 % ownership is owned by USISH’s wholly-owned subsidiary, Universal Global Technology Co., Limited (“UGT”), and 24.9 % ownership is owned by an unrelated party, Ample Trading, Co., Ltd. (“Ample Trading”)).",
 "nxp": "Equity Interests Transfer Agreement dated August 6, 2007 by and among NXP B.V., NXP Semiconductors Suzhou Ltd. and J&R Holding Limited relating to our acquisition of 60% of ASEN, our joint venture with NXP Semiconductors",
 "pwrchip": "Joint Venture Agreement dated July 14, 2006 among ASE and Powerchip Semiconductor Corp. relating to the establishment of, and our investment of 60.0% in, PowerASE",
 "citi": "Syndicated Loan Agreement in the amount of NT$24,750 million dated March 3, 2008 among ASE, Citibank, N.A., Taipei Branch and the banks and banking institutions listed on Schedule I thereto",
 "mega": "Syndicated Loan Agreement in the amount of NT$90,000 million dated April 30, 2018 among ASE Technology Holding Co., Ltd. and Bank of Taiwan, Mega International Commercial Bank, Citibank, N.A., Taipei Branch, and banks and banking institutions listed on Schedule I thereto",
}
ASX_ROWS = [
 ("Taiwan Semiconductor Manufacturing Company Limited","partner","peer","stated","tsmc_alliance"),
 ("TSMC","competitor","peer","stated","tsmc_comp"),
 ("Kinsus Interconnect Technology Corporation","supplier","filer_buys_from","stated","substrate"),
 ("Nan Ya Printed Circuit Board Corporation","supplier","filer_buys_from","stated","substrate"),
 ("Unimicron Technology Corporation","supplier","filer_buys_from","stated","substrate"),
 ("All Ring Tech Co., Ltd.","supplier","filer_buys_from","stated","pkg_equip"),
 ("Marketech lnternational Corp.","supplier","filer_buys_from","stated","pkg_equip"),
 ("Grand Process Technology Corporation","supplier","filer_buys_from","stated","pkg_equip"),
 ("Tokyo Electron Limited","supplier","filer_buys_from","stated","pkg_equip"),
 ("Lam Research Corporation","supplier","filer_buys_from","stated","pkg_equip"),
 ("Teradyne, Inc.","supplier","filer_buys_from","stated","testers"),
 ("Advantest Corporation","supplier","filer_buys_from","stated","testers"),
 ("Infineon Technologies AG","licensor","filer_buys_from","stated","licensors"),
 ("TDK Corporation","licensor","filer_buys_from","stated","licensors"),
 ("DECA Technologies Inc.","licensor","filer_buys_from","stated","licensors"),
 ("ASE Group","subsidiary","filer_owns","stated","ctrl"),
 ("USI Group","subsidiary","filer_owns","stated","ctrl"),
 ("ASE Social Enterprise Co., Ltd.","subsidiary","filer_owns","stated","ctrl"),
 ("ASE Global Integrated Solutions Co., Ltd.","subsidiary","filer_owns","stated","ctrl"),
 ("ASE","subsidiary","filer_owns","stated","ase_sub"),
 ("ASE Test Taiwan","subsidiary","filer_owns","stated","asetw_sub"),
 ("Siliconware Precision Industries Co., Ltd.","subsidiary","filer_owns","stated","spil_sub"),
 ("Universal Scientific Industrial","subsidiary","filer_owns","stated","usi_sub"),
 ("FAFG","acquirer_of","filer_owns","stated","faf"),
 ("HCC Group","acquirer_of","filer_owns","stated","hcc"),
 ("Infineon Group","other","filer_buys_from","stated","infineon_grp"),
 ("Analog Devices","other","filer_buys_from","conditional","adi"),
 ("ISE Labs","acquirer_of","filer_owns","stated","ise"),
 ("EEMS Test Singapore","acquirer_of","filer_owns","stated","ise"),
 ("EugenLight Technologies","acquirer_of","filer_owns","stated","eugen"),
 ("Goodcare Holdings Inc.","acquirer_of","filer_owns","stated","goodcare"),
 ("HydroTron Power Co., Ltd.","acquirer_of","filer_owns","stated","goodcare"),
 ("Infineon Technologies Power Semitech Co., Ltd.","acquirer_of","filer_owns","stated","infineon_ph"),
 ("Hung Ching Development & Construction Co. Ltd.","investee","filer_owns","stated","hungching"),
 ("Hong Kong United Ascend Holdings Limited","investee","filer_owns","stated","hk_ascend"),
 ("Beijing Wise Road Asset Management Co., Ltd.","other","filer_sells_to","stated","wise"),
 ("Cypress Semiconductor Technology Ltd.","other","filer_buys_from","stated","cypress"),
 ("TE Connectivity Ltd.","other","filer_buys_from","stated","te"),
 ("Ample Trading, Co., Ltd.","joint_venture","peer","stated","ample"),
 ("NXP Semiconductors","joint_venture","peer","stated","nxp"),
 ("Powerchip Semiconductor Corp.","joint_venture","peer","stated","pwrchip"),
 ("Citibank, N.A., Taipei Branch","lender_or_financing","other","stated","citi"),
 ("Bank of Taiwan","lender_or_financing","other","stated","mega"),
 ("Mega International Commercial Bank","lender_or_financing","other","stated","mega"),
]

JOBS = [
 ("GPRO","GPRO_10-K_2025-12-31.txt","10-K","2025-12-31",GQ,GPRO_ROWS),
 ("NTAP","NTAP_10-K_2026-04-24.txt","10-K","2026-04-24",NQ,NTAP_ROWS),
 ("CRDO","CRDO_10-K_2026-05-02.txt","10-K","2026-05-02",CQ,CRDO_ROWS),
 ("SLAB","SLAB_10-K_2026-01-03.txt","10-K","2026-01-03",SQ,SLAB_ROWS),
 ("NTGR","NTGR_10-K_2025-12-31.txt","10-K","2025-12-31",NGQ,NTGR_ROWS),
 ("ASX","ASX_20-F_2025-12-31.txt","20-F","2025-12-31",AQ,ASX_ROWS),
]
for t, fn, form, per, q, rows in JOBS:
    n, errs = build(t, fn, form, per, q, rows)
    print(t, "rows written:", n, "errors:", errs)
