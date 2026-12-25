import json, re, os, sys

BASE = '/tmp/claude-0/s/701532693709/scratchpad'
CAND = BASE + '/cand2/'
OUT = BASE + '/out2/'

RELS = {'supplier', 'foundry', 'assembly_test_packaging', 'contract_manufacturer', 'component_supplier',
        'customer', 'distributor', 'licensor', 'licensee', 'partner', 'joint_venture', 'investee', 'subsidiary',
        'acquirer_of', 'acquired_by', 'lender_or_financing', 'litigation_counterparty', 'competitor', 'other'}
DIRS = {'filer_buys_from', 'filer_sells_to', 'filer_owns', 'owned_by', 'peer', 'other'}

rows = {t: [] for t in ['AOSL', 'SMTC', 'COHR', 'GM', 'MKSI', 'SWKS', 'TSEM', 'ICHR']}


def add(tk, targets, rel, dirn, q, cert='stated'):
    if isinstance(targets, str):
        targets = [targets]
    for x in targets:
        rows[tk].append(dict(target=x, relation=rel, direction=dirn, quote=q, certainty=cert))


# ---------------- AOSL ----------------
aJV1 = "We hold a minority equity interest in a power semiconductor packaging, testing and 12-inch wafer fabrication facility (the “JV Company”) in the LiangJiang New Area of Chongqing, China, which provides us with significant level of foundry and packaging capacity to enable us to develop and manufacture our products."
aJV2 = "The JV Company supplies 12-inch wafers and provides assembly and testing services to AOS."
aJV3 = "In addition, the JV Company handles a portion of our packaging and testing requirement."
aCQ = "On March 29, 2016, we formed a joint venture (the “JV Company”) with two investment funds owned by the Municipality of Chongqing (the “Chongqing Funds”)"
aCompA = "Our major competitors in power discretes include Infineon Technologies AG, ON Semiconductor Corp., STMicroelectronics N.V., Toshiba Corporation, Diodes Incorporated and Vishay Intertechnology, Inc."
aCompB = "Our major competitors for our power ICs include Monolithic Power Systems, Inc., ON Semiconductor Corp., Richtek Technology Corp., Semtech Corporation, Texas Instruments Inc. and Vishay Intertechnology, Inc."
aOEM = "We have established direct relationships with key OEMs, including Dell Inc., Hewlett-Packard Company, Samsung Group, and Stanley Black & Decker, Inc., most of whom we serve through our distributors and ODMs."
aODM = "Our ODM customers include Compal Electronics, Inc., Foxconn, Quanta Computer Incorporated, Wistron Corporation and Delta Electronics."
aIAN = "Since then, we have released or are designing in several multiphase controller families serving Intel, AMD and NVIDIA."
aDist = "As of June 30, 2026, 2025 and 2024, our two largest distributors were WPG Holdings Limited, or WPG, and Promate Electronic Co. Ltd., or Promate."
aFront = "Non-Exclusive Distributor Agreement dated as of July 27, 2010 between Alpha & Omega Semiconductor (Hong Kong) Limited and Frontek Technology Corporation"
aSHH = "Foundry Agreement dated as of January 10, 2002 between the Registrant and Shanghai Hua Hong NEC Electronics Company, Limited"
aST = "The Company is amortizing intangible assets of patents and technology rights related to a license agreement with STMicroelectronics International N.V."
aHSBC = "entered into a factoring agreement with the Hongkong and Shanghai Banking Corporation Limited (“HSBC”), whereby the Borrower assigns certain of its accounts receivable with recourse."
aJireh = "In September 2021, Jireh Semiconductor Incorporated (“Jireh”), one of the Company’s wholly-owned subsidiaries, entered into a financing arrangement agreement with a company (“Lender”) for the lease and purchase of a machinery equipment manufactured by a supplier."

add('AOSL', 'JV Company', 'investee', 'filer_owns', aJV1)
add('AOSL', 'JV Company', 'foundry', 'filer_buys_from', aJV2)
add('AOSL', 'JV Company', 'assembly_test_packaging', 'filer_buys_from', aJV3)
add('AOSL', 'Chongqing Funds', 'joint_venture', 'peer', aCQ)
add('AOSL', ['Infineon Technologies AG', 'ON Semiconductor Corp.', 'STMicroelectronics N.V.', 'Toshiba Corporation',
             'Diodes Incorporated', 'Vishay Intertechnology, Inc.'], 'competitor', 'peer', aCompA)
add('AOSL', ['Monolithic Power Systems, Inc.', 'Richtek Technology Corp.', 'Semtech Corporation',
             'Texas Instruments Inc.'], 'competitor', 'peer', aCompB)
add('AOSL', ['Dell Inc.', 'Hewlett-Packard Company', 'Samsung Group', 'Stanley Black & Decker, Inc.'],
    'customer', 'filer_sells_to', aOEM)
add('AOSL', ['Compal Electronics, Inc.', 'Foxconn', 'Quanta Computer Incorporated', 'Wistron Corporation',
             'Delta Electronics'], 'customer', 'filer_sells_to', aODM)
add('AOSL', ['Intel', 'AMD', 'NVIDIA'], 'customer', 'filer_sells_to', aIAN)
add('AOSL', ['WPG Holdings Limited', 'Promate Electronic Co. Ltd.'], 'distributor', 'filer_sells_to', aDist)
add('AOSL', 'Frontek Technology Corporation', 'distributor', 'filer_sells_to', aFront)
add('AOSL', 'Shanghai Hua Hong NEC Electronics Company, Limited', 'foundry', 'filer_buys_from', aSHH)
add('AOSL', 'STMicroelectronics International N.V.', 'licensor', 'other', aST)
add('AOSL', 'Hongkong and Shanghai Banking Corporation Limited', 'lender_or_financing', 'other', aHSBC)
add('AOSL', 'Jireh Semiconductor Incorporated', 'subsidiary', 'filer_owns', aJireh)

# ---------------- SMTC ----------------
sHieFo = "On March 3, 2026, we completed the acquisition of HieFo Corporation in an all-cash transaction representing a total purchase consideration of approximately $34.0 million"
sSW = "In connection with the Sierra Wireless Acquisition, the Company acquired approximately $ 4.1 million of fully reserved U.S. research credit carryforwards."
sUSB = "The 2030 Notes were issued pursuant to an indenture, dated October 10, 2025, by and among the Company, the subsidiary guarantors party thereto and U.S. Bank Trust Company, National Association, as trustee"
sJPM = "First Amendment to Third Amended and Restated Credit Agreement, dated as of February 24, 2023, by and among Semtech Corporation, the subsidiary guarantors, JPMorgan Chase Bank, N.A., as administrative agent, and certain lenders party thereto"
sHarman = 'On March 25, 2022, Harman Becker Automotive Systems GmbH and several of its affiliates (collectively "Harman") filed a complaint against certain Sierra Entities in the District Court of Munich, Germany.'

add('SMTC', 'HieFo Corporation', 'acquirer_of', 'other', sHieFo)
add('SMTC', 'Sierra Wireless', 'acquirer_of', 'other', sSW)
add('SMTC', 'U.S. Bank Trust Company, National Association', 'lender_or_financing', 'other', sUSB)
add('SMTC', 'JPMorgan Chase Bank, N.A.', 'lender_or_financing', 'other', sJPM)
add('SMTC', 'Harman Becker Automotive Systems GmbH', 'litigation_counterparty', 'other', sHarman)

# ---------------- COHR ----------------
cNV1 = "The non-exclusive agreement includes a multi-billion-dollar purchase commitment with NVIDIA, as well as future access and capacity rights for advanced laser and optical networking products."
cNV2 = "On March 2, 2026, the Company entered into a multi-year strategic agreement with NVIDIA to advance the development of advanced optics technologies, including manufacturing capacity and research and development, to enable next-generation AI infrastructure."
cNV3 = "On March 2, 2026, the Company entered into a Securities Purchase Agreement (the “Purchase Agreement”) with NVIDIA Corporation (“NVIDIA”), pursuant to which the Company issued and sold 7,788,161 shares of Common Stock at a price of $ 256.80 per share, for aggregate gross proceeds of $ 2 billion."
cHuawei = "the Bureau of Industry and Security of the U.S. Department of Commerce (“BIS”) has issued final rules under the EAR that restrict access by Huawei Technologies Co. Ltd. and certain of its affiliates (collectively, “Huawei”) to items produced domestically and abroad from certain U.S. technology, software, and equipment."
cDenso = "On December 4, 2023, Silicon Carbide LLC (“Silicon Carbide”), one of the Company’s subsidiaries, completed (i) the sale of 16,666,667 Class A Common Units to Denso Corporation (“Denso”) for $ 500,000,000 pursuant to an Investment Agreement"
cMELCO = "(ii) the sale of 16,666,667 Class A Common Units to Mitsubishi Electric Corporation (“MELCO”) for $ 500,000,000 pursuant to an Investment Agreement"
cSiC = "On December 4, 2023, the Company completed two investment agreements under which Silicon Carbide LLC, a Company subsidiary, received $1.0 billion cash in exchange for 25% of the equity of that entity."
cCoh = "We assumed the remaining balances of three term loans with the closing of the acquisition of Coherent, Inc., two of which were repaid prior to June 30, 2024."
cT1 = "The tax holiday related to Coherent Malaysia Sdn. Bhd. expired for certain business lines during the fiscal year ended June 30, 2026, and will expire for other business lines on July 31, 2028."
cT2 = "The tax holiday related to certain business lines of II-VI Laser Enterprise Philippines, Inc. expired during the fiscal year ended June 30, 2026, while the tax holiday for other business lines will expire in December 2027."
cT3 = "The 100% tax holiday related to Silicon Carbide Vietnam Limited Liability Company expired during the fiscal year ended June 30, 2026; however, a 50% tax holiday remains in effect through June 30, 2030."
cT4 = "Similarly, the tax holiday related to certain business lines of Coherent Vietnam (Dong Nai) Company Limited expired during the fiscal year ended June 30, 2026; however, a 50% tax holiday remains in effect through June 30, 2030."
cT5 = "In addition, the tax holiday related to certain business lines of Coherent Singapore Pte. Ltd. expired during the fiscal year ended June 30, 2026."

add('COHR', 'NVIDIA', 'customer', 'filer_sells_to', cNV1)
add('COHR', 'NVIDIA', 'partner', 'other', cNV2)
add('COHR', 'NVIDIA Corporation', 'other', 'other', cNV3)
add('COHR', 'Huawei Technologies Co. Ltd.', 'other', 'other', cHuawei)
add('COHR', 'Denso Corporation', 'other', 'other', cDenso)
add('COHR', 'Mitsubishi Electric Corporation', 'other', 'other', cMELCO)
add('COHR', 'Silicon Carbide LLC', 'subsidiary', 'filer_owns', cSiC)
add('COHR', 'Coherent, Inc.', 'acquirer_of', 'other', cCoh)
add('COHR', 'Coherent Malaysia Sdn. Bhd.', 'subsidiary', 'filer_owns', cT1)
add('COHR', 'II-VI Laser Enterprise Philippines, Inc.', 'subsidiary', 'filer_owns', cT2)
add('COHR', 'Silicon Carbide Vietnam Limited Liability Company', 'subsidiary', 'filer_owns', cT3)
add('COHR', 'Coherent Vietnam (Dong Nai) Company Limited', 'subsidiary', 'filer_owns', cT4)
add('COHR', 'Coherent Singapore Pte. Ltd.', 'subsidiary', 'filer_owns', cT5)

# ---------------- GM ----------------
gUltium = "Our EV portfolio takes advantage of integrated supply chain development, including battery cell production from Ultium Cells Holdings LLC (a joint venture with LG Energy Solution) in plants in Warren, Ohio and Spring Hill, Tennessee."
gUltJV = "Equity earnings related to Ultium Cells Holdings LLC, an equally owned joint venture with LG Energy Solution (LGES), are presented in Automotive and other cost of sales as this entity is integral to the operations of our business by providing battery cells for our EVs."
gLGES = "After further investigation into the manufacturing processes at our battery supplier, LGES, and disassembling battery packs, we determined that the risk of battery cell defects was not confined to the initial recall population."
gLGE = "LG Electronics, Inc. and LGES (collectively, LG), have agreed to reimburse GM for certain costs and expenses associated with the recall."
gSGM = "SGM is a joint venture we established with Shanghai Automotive Industry Corporation (SAIC) ( 50 %)."
gChina = "Includes sales by the Automotive China Joint Ventures (Automotive China JVs): SAIC General Motors Sales Co., Ltd. (SGMS) and SAIC GM Wuling Automobile Co., Ltd. (SGMW)."
gCruise = "GM Cruise Holdings LLC (Cruise Holdings), our wholly-owned subsidiary, has refocused from robotaxi development to developing our automated driving systems for personal vehicles."
gLA = "$(0.3) billion investment in Lithium Americas in the years ended December 31, 2024 and 2023"
gUltLoan = "In May 2025, we loaned $1.8 billion to Ultium Cells LLC to facilitate full voluntary prepayment of loans Ultium Cells LLC received"
gStell = "In 2017, we sold the Opel/Vauxhall Business to PSA Group, now Stellantis N.V. (Stellantis), under a Master Agreement (the Agreement)."
gBanque = "We also sold the European financing subsidiaries and branches to Banque PSA Finance S.A. and BNP Paribas Personal Finance S.A."
gARC = "equipped with driver front airbag inflators manufactured by ARC Automotive, Inc. (ARC)"
gDelphi = "approximately 52 million frontal driver and passenger airbag inflators manufactured by ARC and Delphi Automotive Systems LLC over a roughly 20-year period contain a safety-related defect and must be recalled."
gCiti = "JPMorgan Chase Bank, N.A., as administrative agent, and Citibank, N.A., as syndication agent"

add('GM', 'Ultium Cells Holdings LLC', 'supplier', 'filer_buys_from', gUltium)
add('GM', 'Ultium Cells Holdings LLC', 'investee', 'filer_owns', gUltJV)
add('GM', 'LG Energy Solution', 'joint_venture', 'peer', gUltJV)
add('GM', 'LGES', 'supplier', 'filer_buys_from', gLGES)
add('GM', 'LG Electronics, Inc.', 'other', 'other', gLGE)
add('GM', 'SGM', 'joint_venture', 'filer_owns', gSGM)
add('GM', 'Shanghai Automotive Industry Corporation (SAIC)', 'joint_venture', 'peer', gSGM)
add('GM', 'SAIC General Motors Sales Co., Ltd.', 'investee', 'filer_owns', gChina)
add('GM', 'SAIC GM Wuling Automobile Co., Ltd.', 'investee', 'filer_owns', gChina)
add('GM', 'GM Cruise Holdings LLC', 'subsidiary', 'filer_owns', gCruise)
add('GM', 'Lithium Americas', 'investee', 'filer_owns', gLA)
add('GM', 'Ultium Cells LLC', 'lender_or_financing', 'other', gUltLoan)
add('GM', 'Stellantis N.V.', 'other', 'filer_sells_to', gStell)
add('GM', ['Banque PSA Finance S.A.', 'BNP Paribas Personal Finance S.A.'], 'other', 'filer_sells_to', gBanque)
add('GM', 'ARC Automotive, Inc.', 'component_supplier', 'filer_buys_from', gARC)
add('GM', 'Delphi Automotive Systems LLC', 'component_supplier', 'filer_buys_from', gDelphi)
add('GM', ['JPMorgan Chase Bank, N.A.', 'Citibank, N.A.'], 'lender_or_financing', 'other', gCiti)

# ---------------- MKSI ----------------
mQ1 = "In PSD, Trumpf Group, Lumentum Holdings Inc., IPG Photonics Corporation, EdgeWave GmbH and Amplitude Laser Group offer products that compete with our laser products."
mQ2 = "Coherent Corp., Excelitas Technologies Corp., Jenoptik AG and Thorlabs, Inc. offer products that compete with our laser and photonics products."
mQ3 = "Sigma Koki Co., Ltd. and PI miCos GmbH offer products that compete with our photonics products."
mQ4 = "Our laser-based systems for PCB manufacturing primarily compete with laser-based systems provided by Via Mechanics, Ltd., EO Technics Co., Ltd. and Mitsubishi Electric Corporation."
mEL = "Such regulatory changes include the addition by BIS of China-based Huawei Technologies Co., Ltd. (“Huawei”), Semiconductor Manufacturing International Corporation (“SMIC”), Yangtze Memory Technologies Corp (“YMTC”), NAURA Technology Group, Piotech, Inc. and many of their respective affiliates onto its Entity List."
mAtotech = "Our most recent acquisition of Atotech Limited (“Atotech”) in August 2022 (the “Atotech Acquisition”) significantly increased our size"
mNewport = "Spectra-Physics, which we acquired as part of our acquisition of Newport Corporation (“Newport”) in April 2016"
mCredit = "the Company entered into a credit agreement with JPMorgan Chase Bank, N.A., as administrative agent and collateral agent, Barclays Bank PLC, and the lenders from time to time party thereto (the “Credit Agreement”)."

add('MKSI', ['Trumpf Group', 'Lumentum Holdings Inc.', 'IPG Photonics Corporation', 'EdgeWave GmbH',
             'Amplitude Laser Group'], 'competitor', 'peer', mQ1)
add('MKSI', ['Coherent Corp.', 'Excelitas Technologies Corp.', 'Jenoptik AG', 'Thorlabs, Inc.'], 'competitor', 'peer', mQ2)
add('MKSI', ['Sigma Koki Co., Ltd.', 'PI miCos GmbH'], 'competitor', 'peer', mQ3)
add('MKSI', ['Via Mechanics, Ltd.', 'EO Technics Co., Ltd.', 'Mitsubishi Electric Corporation'], 'competitor', 'peer', mQ4)
add('MKSI', ['Huawei Technologies Co., Ltd.', 'Semiconductor Manufacturing International Corporation',
             'Yangtze Memory Technologies Corp', 'NAURA Technology Group', 'Piotech, Inc.'], 'other', 'other', mEL)
add('MKSI', 'Atotech Limited', 'acquirer_of', 'other', mAtotech)
add('MKSI', 'Newport Corporation', 'acquirer_of', 'other', mNewport)
add('MKSI', ['JPMorgan Chase Bank, N.A.', 'Barclays Bank PLC'], 'lender_or_financing', 'other', mCredit)

# ---------------- SWKS ----------------
wComp = "Our competitors vary by product line and end market and include Analog Devices, Broadcom, Cirrus Logic, Infineon Technologies, MACOM Technology Solutions, Monolithic Power Systems, Murata Manufacturing, NXP Semiconductors, Qualcomm, Renesas Electronics, SiTime, Texas Instruments, and other diversified and specialized semiconductor suppliers."
wApple = "Apple, through sales to multiple distributors and contract manufacturers for multiple applications including smartphones, tablets, desktop and notebook computers, watches, and other devices, constituted more than ten percent of our net revenue."
wQorvo = "In addition, on October 5, 2026, we completed the acquisition of Qorvo, pursuant to two merger transactions involving cash-and-stock consideration (the “Mergers”)."
wDenso = "On June 20, 2025, Denso Corporation filed patent infringement litigation against the Company in the U.S. (United States District Court for the Central District of California) and on June 20, 2025 and October 31, 2025, Denso Corporation filed patent infringement litigation against the Company in Japan (Civil Division of the Osaka District Court)."
wSiLabs = "On July 26, 2021, the Company borrowed $ 1.0 billion in aggregate principal amount of term loans (the “Term Loans”) under the Term Loan Facility to finance a portion of the purchase price for the acquisition of the Infrastructure and Automotive business of Silicon Laboratories Inc."

add('SWKS', ['Analog Devices', 'Broadcom', 'Cirrus Logic', 'Infineon Technologies', 'MACOM Technology Solutions',
             'Monolithic Power Systems', 'Murata Manufacturing', 'NXP Semiconductors', 'Qualcomm',
             'Renesas Electronics', 'SiTime', 'Texas Instruments'], 'competitor', 'peer', wComp)
add('SWKS', 'Apple', 'customer', 'filer_sells_to', wApple)
add('SWKS', 'Qorvo', 'acquirer_of', 'other', wQorvo)
add('SWKS', 'Denso Corporation', 'litigation_counterparty', 'other', wDenso)
add('SWKS', 'Silicon Laboratories Inc.', 'acquirer_of', 'other', wSiLabs)

# ---------------- TSEM ----------------
tJazz = "As a result of the merger, Jazz Technologies became a wholly-owned subsidiary of Tower and was subsequently renamed"
tNTCJ = "with the other 49 % of TPSCo’s shares held by Nuvoton Technology Corporation Japan (“NTCJ”)"
tTPSCo = "its 51 % owned subsidiary, Tower Partners Semiconductor Co., Ltd. (“TPSCo”), an independent semiconductor foundry"
tTSIT = "(iii) its wholly-owned subsidiary Tower Semiconductor Italy S.r.l. (“TSIT”), incorporated in 2021"
tST = "incorporated in 2021 following the collaborative arrangement signed in 2021 with ST Microelectronics S.r.l (“ST”)"
tTSSA = "(2) Tower Semiconductor San Antonio, Inc. (“TSSA”)"
tMaxim = "acquired a factory in San Antonio, Texas, from Maxim Integrated Products Inc. (“Maxim”)"
tNatSemi = "“Fab 1” means the factory located in Migdal Haemek, Israel, which Tower acquired from National Semiconductor, Inc."
tIntel = "In September 2023, Tower and Intel signed an agreement under which Intel has committed to build a capacity corridor at Tower’s instructions, in order for Intel to manufacture wafers for Tower’s customers in Intel’s 300mm facility in New Mexico, USA."
tIntelDis = "Recently, Intel has expressed its intention not to perform under the agreement and the parties are presently in a mediation process."
tGF = "We compete most directly in the specialty segment with foundries such as GlobalFoundries (mainly"
tGFlit = "In March 2026, GlobalFoundries filed three lawsuits against the Company in the U.S. International Trade Commission"
tComp = "Corporation (TSMC), United Microelectronics Corporation (UMC), and Semiconductor Manufacturing International Corp. (SMIC)."
tJA = "In September 2023, TPSCo entered into a term loan agreement with JA Mitsui Leasing Ltd. for an additional 3.5 billion JPY"
tLend = "The lenders of the 2024 JPY Loan are a consortium of financial institutions consisting of (i) JA Mitsui Leasing, Ltd., (ii) Mitsubishi HC Capital Inc. and (iii) BOT lease Co. Ltd"

add('TSEM', 'Jazz Technologies, Inc.', 'acquirer_of', 'other', tJazz)
add('TSEM', 'Nuvoton Technology Corporation Japan', 'joint_venture', 'peer', tNTCJ)
add('TSEM', 'Tower Partners Semiconductor Co., Ltd.', 'subsidiary', 'filer_owns', tTPSCo)
add('TSEM', 'Tower Semiconductor Italy S.r.l.', 'subsidiary', 'filer_owns', tTSIT)
add('TSEM', 'ST Microelectronics S.r.l', 'partner', 'other', tST)
add('TSEM', 'Tower Semiconductor San Antonio, Inc.', 'subsidiary', 'filer_owns', tTSSA)
add('TSEM', 'Maxim Integrated Products Inc.', 'acquirer_of', 'other', tMaxim)
add('TSEM', 'National Semiconductor, Inc.', 'acquirer_of', 'other', tNatSemi)
add('TSEM', 'Intel', 'foundry', 'filer_buys_from', tIntel)
add('TSEM', 'Intel', 'litigation_counterparty', 'other', tIntelDis)
add('TSEM', 'GlobalFoundries', 'competitor', 'peer', tGF)
add('TSEM', 'GlobalFoundries', 'litigation_counterparty', 'other', tGFlit)
add('TSEM', ['TSMC', 'United Microelectronics Corporation (UMC)', 'Semiconductor Manufacturing International Corp. (SMIC)'],
    'competitor', 'peer', tComp)
add('TSEM', 'JA Mitsui Leasing Ltd.', 'lender_or_financing', 'other', tJA)
add('TSEM', ['Mitsubishi HC Capital Inc.', 'BOT lease Co. Ltd.'], 'lender_or_financing', 'other', tLend)

# ---------------- ICHR ----------------
iCust = "We have long standing relationships with top tier OEM customers, including Lam Research, Applied Materials, and ASML which were our largest customers by sales in 2025."
iComp = "The fluid delivery subsystem market is concentrated, and we face competition from Ultra Clean Technology, with additional competition from other suppliers."

add('ICHR', ['Lam Research', 'Applied Materials', 'ASML'], 'customer', 'filer_sells_to', iCust)
add('ICHR', 'Ultra Clean Technology', 'competitor', 'peer', iComp)


# ---------------- build and validate ----------------
def header(text):
    first = text.split('\n', 1)[0]
    m = re.match(r'#\s*(\S+)\s+(\S+)\s+period\s+(\S+)', first)
    return m.group(2), m.group(3)


summary = {}
for tk, lst in rows.items():
    path = CAND + [f for f in os.listdir(CAND) if f.startswith(tk + '_')][0]
    text = open(path, encoding='utf-8').read()
    form, period = header(text)
    seen = set()
    good, bad = [], []
    for r in lst:
        key = (r['target'], r['relation'])
        problems = []
        if key in seen:
            problems.append('duplicate')
        seen.add(key)
        if r['relation'] not in RELS:
            problems.append('bad relation')
        if r['direction'] not in DIRS:
            problems.append('bad direction')
        if len(r['quote']) > 400:
            problems.append('quote too long %d' % len(r['quote']))
        if r['quote'] not in text:
            problems.append('quote NOT in file')
        if problems:
            bad.append((r['target'], r['relation'], problems))
        else:
            good.append(dict(source=tk, target=r['target'], relation=r['relation'], direction=r['direction'],
                             quote=r['quote'], form=form, period=period, certainty=r['certainty']))
    with open(OUT + tk + '.jsonl', 'w', encoding='utf-8') as f:
        for g in good:
            f.write(json.dumps(g, ensure_ascii=False) + '\n')
    summary[tk] = (len(good), bad)

for tk, (n, bad) in summary.items():
    print(tk, 'rows written:', n)
    for b in bad:
        print('   FAIL', b)
