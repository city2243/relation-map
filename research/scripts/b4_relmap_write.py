import json, os, sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
CAND = os.path.join(BASE, "cand4")
OUT = os.path.join(BASE, "out4")
os.makedirs(OUT, exist_ok=True)

HDR = {
    "CTS": ("2025-12-31", "CTS_10-K_2025-12-31.txt"),
    "PI": ("2025-12-31", "PI_10-K_2025-12-31.txt"),
    "OSIS": ("2026-06-30", "OSIS_10-K_2026-06-30.txt"),
    "AVNW": ("2026-07-03", "AVNW_10-K_2026-07-03.txt"),
    "OLED": ("2025-12-31", "OLED_10-K_2025-12-31.txt"),
    "ADTN": ("2025-12-31", "ADTN_10-K_2025-12-31.txt"),
    "KOPN": ("2025-12-27", "KOPN_10-K_2025-12-27.txt"),
}

# ---------- quotes ----------
Q = {}
# CTS
Q["cts_dist"] = "Our key distribution partners include large global and regional distributors such as Avnet, Inc., Digi-Key Electronics, Master Electronics, Future Electronics, and TTI, Inc."
Q["cts_cred"] = "Credit Agreement by and among CTS Corporation, and its subsidiary CTS Denmark Holding A/S, the Lenders from time to time parties thereto, and Wells Fargo Bank N.A, as L/C Issuer Swing Line Lender and Administrative Agent dated November 24, 2025 (incorporated by reference to Exhibit 10.1 to the Form 8-K filed with the SEC on November 24, 2025)."
Q["cts_syq"] = "As reported in our Quarterly Report on Form 10-Q for the quarterly period ended March 31, 2025, the Company identified immaterial prior period errors in the consolidated financial statements related to the acquisition of SyQwest, LLC (“SyQwest”) as well as the foreign currency impact on certain long-term debt payments."
# PI
Q["pi_tsmc"] = "Taiwan Semiconductor Manufacturing Company Limited, or TSMC, manufactures our endpoint IC wafers primarily in Taiwan and has been our supplier since 2003."
Q["pi_sub"] = "We use multiple subcontractors to post-process the wafers including Stars Microelectronics (Thailand) Public Company Limited, or Stars, Chipbond Technology Corporation, or Chipbond, and Unisem Group, or Unisem."
Q["pi_plexus"] = "Plexus Corp., or Plexus, manufactures our readers and gateways in Asia and has been our supplier since 2005."
Q["pi_microchip"] = "On December 22, 2025, we signed a goods and services agreement with Microchip Technology Incorporated, of which a member of our board of directors holds both an executive leadership and board of directors position."
Q["pi_nxp_comp"] = "From 2019 to 2023, we engaged in active patent litigation against our primary endpoint IC competitor, NXP Semiconductors N.V., or NXP."
Q["pi_nxp_lit"] = "In response, NXP filed a suit against us in federal court in Delaware, later transferred to Washington, countersued us in Texas, and filed three lawsuits against our subsidiary in China."
Q["pi_nxp_xl"] = "Settlement and Patent Cross-License Agreement, dated as of March 13, 2024, by and among Impinj, Inc., NXP Semiconductors N.V. and NXP USA, Inc."
Q["pi_intel"] = "License Agreement, dated July 3, 2008, between the registrant and Intel Corporation"
Q["pi_sylebra"] = "Letter Agreement, dated as of June 20, 2018, among Impinj, Inc., Sylebra HK Company Limited, Sylebra Capital Management and Daniel P. Gibson"
Q["pi_voy"] = "Contingent Consideration — The contingent consideration liability is related to our acquisition of Voyantic Oy (see Note 6: Goodwill and Intangible Assets)."
# OSIS
Q["osis_jv"] = "In 1994, we, together with an unrelated company, formed ECIL-Rapiscan Security Products Limited, a joint venture organized under the laws of India."
# AVNW
Q["av_comp"] = "Our principal competitors include business units of large mobile and IP network infrastructure manufacturers such as Ericsson, Huawei, ZTE, Nokia Corporation and GE Vernova, as well as a number of smaller transport and access specialist companies such as Ceragon Networks Ltd. and Cambium Networks Corporation."
Q["av_nec_sup"] = "The Manufacturing and Supply Agreement included arrangements for NEC to manufacture and supply Pasolink products on behalf of and to the Company and its customers."
Q["av_nec_lic"] = "The licensing agreements include arrangements where the Company will grant NEC a non-exclusive license to certain Pasolink trademarks in Japan, and NEC will grant the Company a non-exclusive, worldwide (excluding Japan) license to certain NEC IP, including mobile backhaul-related patents."
Q["av_nec_acq"] = "NEC’s requests for arbitration assert breach of contract claims arising out of the Company’s 2023 acquisition of NEC’s wireless backhaul business under the Master Sale of Business Agreement (“MSBA”) and certain linked agreements entered into pursuant to the MSBA to govern the ongoing post-closing relationship between the parties."
Q["av_nec_lit"] = "On August 13, 2025 and October 21, 2025, NEC filed requests for arbitration under the Rules of Arbitration of the International Chamber of Commerce against the Company, and certain of its subsidiaries, Aviat U.S., Inc. and Aviat Networks (S) Pte. Ltd. (“Aviat Singapore”)."
Q["av_irvine"] = "Lease Agreement, dated June 8, 2016, between the Company , through its wholly owned subsidiary Aviat U.S., Inc., and The Irvine Company LLC"
Q["av_steel"] = "Letter Agreement, dated as of January 11, 2015, among th e C ompany , Steel Partners Holdings L.P., Lone Star Value Management, LLC and certain other parties"
Q["av_india"] = "In March 2016, an enforcement action by the Indian Department of Revenue, Ministry of Finance was brought against Aviat’s subsidiary Aviat Networks (India) Private Limited (“Aviat India”)"
Q["av_telsima"] = "In November 2017, the Indian Department of Revenue, Ministry of Finance also initiated a similar action against Telsima Communications Private Limited (“Telsima India”), a subsidiary of the Company"
# ADTN
Q["ad_c1"] = "In the Subscriber Solutions category, our primary competitors include Calix, Ciena, Nokia, eero, RAD, and a growing number of Asian based ODM's selling direct to carriers."
Q["ad_c2"] = "In our Access & Aggregation solutions category, key competitors include Nokia, Calix, Vecima, Harmonic and Microchip."
Q["ad_c3"] = "Main competitors of our Optical Networking solutions portfolio are Ciena, Cisco, Ekinops, Nokia, Smartoptics and Ribbon Communications."
Q["ad_c4"] = 'Within our key target markets, we also compete less often with designated "high-risk vendors" such as Huawei and ZTE Corporation.'
Q["ad_se"] = "Adtran Networks SE, a European stock corporation incorporated under the laws of the EU and Germany, and a majority-owned subsidiary of the Company"
Q["ad_gmbh"] = "Adtran GmbH Adtran Gesellschaft mit beschränkter Haftung; Limited liability subsidiary of Adtran, Inc. in Germany"
Q["ad_adva"] = "Furthermore, effective June 8, 2023, ADVA Optical Networking SE (“ADVA”), a subsidiary of ADTRAN Holdings, Inc., changed its name to Adtran Networks SE."
Q["ad_adtraninc"] = "after which ADTRAN, Inc. became a wholly-owned direct subsidiary of ADTRAN Holdings, Inc."
Q["ad_wf"] = "On July 18, 2022, ADTRAN, Inc., as the borrower, and ADTRAN Holdings, Inc. entered into a credit agreement with a syndicate of banks, including Wells Fargo Bank, National Association, as administrative agent (“Administrative Agent”), and the other lenders named therein (“Credit Agreement”), which has since been amended six times."
# KOPN
Q["k_kei"] = "Following the transaction, the Company no longer has a controlling financial interest in Kopin Europe Ltd., and the Company’s 51 % equity interest is accounted for as an equity-method investment within the scope of ASC 323."
Q["k_theon"] = "Under the terms of the Agreements, Theon acquired a 49% interest in Kopin’s subsidiary, Kopin Europe Ltd. for $8.0 million and the parties entered into a licensing and development agreement and funding agreements relating to the joint development of military products."
Q["k_pref"] = "In addition, Theon purchased $7.0 million worth of shares of Series A Convertible Preferred Stock, par value $0.01 per share, of the Company (the “Preferred Stock”)."
Q["k_solos"] = "On September 30, 2019, we entered into an Asset Purchase Agreement with Solos Technology Limited (“Solos Technology”), pursuant to which we sold and licensed certain assets of our Solos product line and Whisper Audio (“Whisper”) technology."
Q["k_solosinc"] = "As consideration for the transaction, we received 1,172,000 common shares representing a 20.0% equity stake in Solos Technology’s parent company, Solos Incorporation (“Solos Inc.”)."
Q["k_lenovo"] = "We acquired an equity interest in Lenovo New Vision in the first quarter of 2018 for $1.0 million and the contribution of certain intellectual property."
Q["k_ksl"] = "We terminated operations of our subsidiary, Kopin Software Ltd., in the third quarter of 2019 and are in the process of liquidating it."
Q["k_lst_lic"] = "Pursuant to the LST Agreements, the Company issued a license to LST for certain technology associated with our Organic Light Emitting Technology, transferred in-process development contracts with two customers and accounts receivables that the Company had previously determined were not collectible."
Q["k_lst_eq"] = "As consideration for the transaction, the Company received 18,000,000 common shares representing a 20.0% equity stake in LST."
Q["k_real_cust"] = "The Company and RealWear have entered into agreements where the Company have agreed to supply display modules to RealWear, and license certain intellectual property to RealWear."
Q["k_real_eq"] = "The Company has an equity investment in RealWear Inc."
Q["k_hmd_eq"] = "The Company has an equity investment in HMDmd, a medical device company."
Q["k_hmd_cust"] = "Industrial and medical markets are growing, with customers like HMDmD, expanding our customer base."
Q["k_gcs"] = "In 2000 Kopin Corporation acquired 525,000 shares of Global Communication Semiconductors, Inc. (“GCS”) for $ 1,050,000 ."
Q["k_def"] = "Our primary market is defense, with significant customers including Collins Aerospace and DRS Network & Imaging Systems LLC."
Q["k_stifel"] = "The Company also entered into a Placement Agency Agreement (the “Placement Agency Agreement”) with Stifel, Nicolaus & Company, Incorporated, LLC (the “Placement Agent”), dated June 10, 2025 and amended on September 23, 2025, pursuant to which the Placement Agent acted as the exclusive placement agent for the Company in connection with the Placement (as defined in the Placement Agency Agreement)."
# OLED
Q["o_cust"] = "In 2025, our largest customers for our PHOLED materials included Samsung Display Co., Ltd. (SDC), LG Display Co., Ltd. (LG Display), BOE Technology Group Co., Ltd. (BOE), Tianma Micro-electronics Co., Ltd. (Tianma), Visionox Technology, Inc. (Visionox) and Wuhan China Star Optoelectronics Semiconductor Display Technology Co., Ltd. (CSOT)."
Q["o_sdc"] = "On December 2, 2022, we entered into a commercial patent license agreement with Samsung Display Co., Ltd. (SDC), replacing a previous license agreement that had been in place since 2018."
Q["o_lg"] = "In 2015, we entered into an OLED patent license agreement and an OLED commercial supply agreement with LG Display Co., Ltd. (LG Display)."
Q["o_boe"] = "In 2023, we entered into new long-term, multi-year agreements with BOE Technology Group Co., Ltd. (BOE)."
Q["o_tianma"] = "In 2025, we entered into long-term, multi-year OLED patent license and material purchase agreements with Tianma Micro-electronics Co., Ltd. (Tianma)."
Q["o_vis"] = "In 2024, we entered into new long-term, multi-year agreements with Visionox Technology, Inc. (Visionox)."
Q["o_csot"] = "In 2020, we entered into long-term, multi-year agreements with CSOT."
Q["o_lic"] = "Other licensed customers of our technology in 2025 included AU Optronics Corporation (AU Optronics), Kaneka Corporation, Pioneer Corporation, and OLEDWorks L.L.C."
Q["o_ppg"] = "Our manufacturing partner of over 25 years, PPG, continues to manufacture our materials for us, using proprietary manufacturing processes and know-how, which materials we then qualify to our exacting product specifications and resell on a just-in-time basis to OLED device manufacturers."
Q["o_ppgscm"] = "In February 2021, we entered into an amendment to the PPG agreement extending the term of the agreement and specifying operation and maintenance services that will be provided by PPG affiliate, PPG SCM Ireland Limited (PPG SCM), to UDC Ireland at our manufacturing site in Shannon, Ireland"
Q["o_merck"] = "In October 2025, UDC Ireland entered into an Intellectual Property Sales Agreement with Merck KGaA. Under this agreement, UDC Ireland agreed to acquire from Merck KGaA all of its rights, title and interest to more than 300 of its OLED-related patents and patent applications in exchange for cash payments totaling $50 million."
Q["o_compmat"] = "In addition, other material manufacturers, such as Sumitomo, Idemitsu Kosan Co., Ltd. (Idemitsu Kosan), Merck KGaA, Kyulux Inc., Summer Sprout Technology, UIV OLED, Aglaia Tech, Jilin OLED Photoelectric Materials Co., Ltd., and Nanjing Topto Semiconductor Materials Co., Ltd. are selling or sampling competing OLED materials to customers"
Q["o_comphost"] = "the competitive landscape includes many well-established companies such as Solus Advanced Materials Co., Ltd., Dow Chemical, Duksan Neolux Co., Ltd., Idemitsu Kosan, Merck KGaA, NSCC, Beijing Sineva Technology Co., Ltd., China Ray, Lumilan, Eternal Material Technology (EMT) and Samsung SDI Co. Ltd."
Q["o_acq"] = "From time to time we acquire patents and other intellectual property that we believe provide strategic business opportunities, such as the patent and technology portfolio we acquired from Motorola Solutions, Inc. (f/k/a Motorola, Inc.) (Motorola) in 2011, Fujifilm Corporation in 2012 and the following portfolios from BASF, and Merck KGaA:"
Q["o_basf"] = "Amortization costs primarily relate to technology acquired from Merck KGaA, Darmstadt, Germany (Merck KGaA) and BASF SE (BASF)."
Q["o_adesis_acq"] = "As a result of the Adesis acquisition, the Company recorded $ 15.5 million of goodwill."
Q["o_subs"] = "We have also formed or acquired other wholly-owned subsidiaries, including Universal Display Corporation Hong Kong, Limited (2008), Universal Display Corporation Korea, Y.H. (2010), Universal Display Corporation Japan GK (2011), UDC Ireland Limited (2012), Universal Display Corporation China, Ltd. (2016), Adesis, Inc. (2016)"
Q["o_udcv"] = "Our wholly-owned subsidiary, UDC Ventures LLC, is a corporate venture capital entity that funds companies we believe are developing innovative products and technologies that may be synergistic or complementary to our business and/or business strategies or which may otherwise provide favorable investment opportunities."
Q["o_ovjp"] = "In June 2020, we formed a wholly-owned subsidiary, OVJP Corporation (OVJP Corp), operating in California, in order to advance the commercialization of our proprietary Organic Vapor Jet Printing (OVJP) technology, which we now refer to as Universal Vapor Jet Printing (UVJP)."
Q["o_uvjc"] = "In December 2024, we relocated the research and development for UVJP to our newly formed subsidiary, Universal Vapor Jet Corporation Pte. Ltd. (UVJC) in Singapore."
Q["o_chengdu"] = "Universal Vapor Jet Corporation Pte. Ltd. (2024), and UDC Chengdu OLED Technology, Ltd. (2025)"
Q["o_omm"] = "UDC Ventures LLC (2019), OLED Material Manufacturing Limited (2020), OVJP Corporation (2020)"
Q["o_udcinc"] = "UDC, Inc. functions as an operating subsidiary of ours and has certain overlapping officers and directors."
Q["o_princ"] = "Under the current license agreement among the Company, Princeton and USC, the universities have granted the Company worldwide, exclusive license rights, with rights to sublicense, to make, have made, use, lease and/or sell products and to practice processes based on patent applications and issued patents arising out of research performed by the universities for the Company."
Q["o_usc"] = "The Company also makes payments under the current research agreement with USC on a quarterly basis as actual expenses are incurred."

# ---------- rows: (ticker, target, relation, direction, quote_key, certainty) ----------
R = []
def add(t, tgt, rel, d, qk, cert="stated"):
    R.append((t, tgt, rel, d, qk, cert))

# CTS
for n in ["Avnet, Inc.", "Digi-Key Electronics", "Master Electronics", "Future Electronics", "TTI, Inc."]:
    add("CTS", n, "distributor", "filer_sells_to", "cts_dist")
add("CTS", "Wells Fargo Bank N.A", "lender_or_financing", "other", "cts_cred")
add("CTS", "CTS Denmark Holding A/S", "subsidiary", "filer_owns", "cts_cred")
add("CTS", "SyQwest, LLC", "acquirer_of", "filer_owns", "cts_syq")

# PI
add("PI", "TSMC", "foundry", "filer_buys_from", "pi_tsmc")
add("PI", "Stars Microelectronics (Thailand) Public Company Limited", "assembly_test_packaging", "filer_buys_from", "pi_sub")
add("PI", "Chipbond Technology Corporation", "assembly_test_packaging", "filer_buys_from", "pi_sub")
add("PI", "Unisem Group", "assembly_test_packaging", "filer_buys_from", "pi_sub")
add("PI", "Plexus Corp.", "contract_manufacturer", "filer_buys_from", "pi_plexus")
add("PI", "Microchip Technology Incorporated", "other", "other", "pi_microchip")
add("PI", "NXP Semiconductors N.V.", "competitor", "peer", "pi_nxp_comp")
add("PI", "NXP Semiconductors N.V.", "litigation_counterparty", "other", "pi_nxp_lit")
add("PI", "NXP Semiconductors N.V.", "partner", "other", "pi_nxp_xl")
add("PI", "Intel Corporation", "partner", "other", "pi_intel")
add("PI", "Sylebra HK Company Limited", "other", "other", "pi_sylebra")
add("PI", "Voyantic Oy", "acquirer_of", "filer_owns", "pi_voy")

# OSIS
add("OSIS", "ECIL-Rapiscan Security Products Limited", "joint_venture", "filer_owns", "osis_jv")

# AVNW
for n in ["Ericsson", "Huawei", "ZTE", "Nokia Corporation", "GE Vernova", "Ceragon Networks Ltd.", "Cambium Networks Corporation"]:
    add("AVNW", n, "competitor", "peer", "av_comp")
add("AVNW", "NEC", "supplier", "filer_buys_from", "av_nec_sup")
add("AVNW", "NEC", "licensor", "other", "av_nec_lic")
add("AVNW", "NEC", "acquirer_of", "filer_owns", "av_nec_acq")
add("AVNW", "NEC", "litigation_counterparty", "other", "av_nec_lit")
add("AVNW", "Aviat U.S., Inc.", "subsidiary", "filer_owns", "av_irvine")
add("AVNW", "Aviat Networks (S) Pte. Ltd.", "subsidiary", "filer_owns", "av_nec_lit")
add("AVNW", "Aviat Networks (India) Private Limited", "subsidiary", "filer_owns", "av_india")
add("AVNW", "Telsima Communications Private Limited", "subsidiary", "filer_owns", "av_telsima")
add("AVNW", "The Irvine Company LLC", "other", "other", "av_irvine")
add("AVNW", "Steel Partners Holdings L.P.", "other", "other", "av_steel")
add("AVNW", "Lone Star Value Management, LLC", "other", "other", "av_steel")

# ADTN
for n in ["Calix", "Ciena", "Nokia", "eero", "RAD"]:
    add("ADTN", n, "competitor", "peer", "ad_c1")
for n in ["Vecima", "Harmonic", "Microchip"]:
    add("ADTN", n, "competitor", "peer", "ad_c2")
for n in ["Cisco", "Ekinops", "Smartoptics", "Ribbon Communications"]:
    add("ADTN", n, "competitor", "peer", "ad_c3")
for n in ["Huawei", "ZTE Corporation"]:
    add("ADTN", n, "competitor", "peer", "ad_c4")
add("ADTN", "Adtran Networks SE", "subsidiary", "filer_owns", "ad_se")
add("ADTN", "Adtran GmbH", "subsidiary", "filer_owns", "ad_gmbh")
add("ADTN", "ADVA Optical Networking SE", "subsidiary", "filer_owns", "ad_adva")
add("ADTN", "ADTRAN, Inc.", "subsidiary", "filer_owns", "ad_adtraninc")
add("ADTN", "Wells Fargo Bank, National Association", "lender_or_financing", "other", "ad_wf")

# KOPN
add("KOPN", "Kopin Europe Ltd.", "investee", "filer_owns", "k_kei")
add("KOPN", "Theon International Plc", "partner", "other", "k_theon")
add("KOPN", "Theon International Plc", "other", "other", "k_pref")
add("KOPN", "Solos Technology Limited", "partner", "other", "k_solos")
add("KOPN", "Solos Incorporation", "investee", "filer_owns", "k_solosinc")
add("KOPN", "Lenovo New Vision", "investee", "filer_owns", "k_lenovo")
add("KOPN", "Kopin Software Ltd.", "subsidiary", "filer_owns", "k_ksl")
add("KOPN", "Lightning Silicon Technology, Inc", "licensor", "filer_sells_to", "k_lst_lic")
add("KOPN", "Lightning Silicon Technology, Inc", "investee", "filer_owns", "k_lst_eq")
add("KOPN", "RealWear Inc.", "customer", "filer_sells_to", "k_real_cust")
add("KOPN", "RealWear Inc.", "investee", "filer_owns", "k_real_eq")
add("KOPN", "HMDmd", "investee", "filer_owns", "k_hmd_eq")
add("KOPN", "HMDmD", "customer", "filer_sells_to", "k_hmd_cust")
add("KOPN", "Global Communication Semiconductors, Inc.", "investee", "filer_owns", "k_gcs")
add("KOPN", "Collins Aerospace", "customer", "filer_sells_to", "k_def")
add("KOPN", "DRS Network & Imaging Systems LLC", "customer", "filer_sells_to", "k_def")
add("KOPN", "Stifel, Nicolaus & Company, Incorporated, LLC", "other", "other", "k_stifel")

# OLED
for n, sdc_key in [
    ("Samsung Display Co., Ltd.", "o_sdc"),
    ("LG Display Co., Ltd.", "o_lg"),
    ("BOE Technology Group Co., Ltd.", "o_boe"),
    ("Tianma Micro-electronics Co., Ltd.", "o_tianma"),
    ("Visionox Technology, Inc.", "o_vis"),
    ("Wuhan China Star Optoelectronics Semiconductor Display Technology Co., Ltd.", "o_csot"),
]:
    add("OLED", n, "customer", "filer_sells_to", "o_cust")
    add("OLED", n, "licensor", "filer_sells_to", sdc_key)
for n in ["AU Optronics Corporation", "Kaneka Corporation", "Pioneer Corporation", "OLEDWorks L.L.C."]:
    add("OLED", n, "licensor", "filer_sells_to", "o_lic")
add("OLED", "PPG", "contract_manufacturer", "filer_buys_from", "o_ppg")
add("OLED", "PPG SCM Ireland Limited", "supplier", "filer_buys_from", "o_ppgscm")
add("OLED", "Merck KGaA", "other", "filer_buys_from", "o_merck")
for n in ["Sumitomo", "Idemitsu Kosan Co., Ltd.", "Merck KGaA", "Kyulux Inc.", "Summer Sprout Technology", "UIV OLED", "Aglaia Tech", "Jilin OLED Photoelectric Materials Co., Ltd.", "Nanjing Topto Semiconductor Materials Co., Ltd."]:
    add("OLED", n, "competitor", "peer", "o_compmat")
for n in ["Solus Advanced Materials Co., Ltd.", "Dow Chemical", "Duksan Neolux Co., Ltd.", "NSCC", "Beijing Sineva Technology Co., Ltd.", "China Ray", "Lumilan", "Eternal Material Technology (EMT)", "Samsung SDI Co. Ltd."]:
    add("OLED", n, "competitor", "peer", "o_comphost")
add("OLED", "Motorola Solutions, Inc.", "other", "filer_buys_from", "o_acq")
add("OLED", "Fujifilm Corporation", "other", "filer_buys_from", "o_acq")
add("OLED", "BASF SE", "other", "filer_buys_from", "o_basf")
add("OLED", "Adesis, Inc.", "acquirer_of", "filer_owns", "o_adesis_acq")
for n in ["Universal Display Corporation Hong Kong, Limited", "Universal Display Corporation Korea, Y.H.", "Universal Display Corporation Japan GK", "UDC Ireland Limited", "Universal Display Corporation China, Ltd.", "Adesis, Inc."]:
    add("OLED", n, "subsidiary", "filer_owns", "o_subs")
add("OLED", "UDC Ventures LLC", "subsidiary", "filer_owns", "o_udcv")
add("OLED", "OVJP Corporation", "subsidiary", "filer_owns", "o_ovjp")
add("OLED", "Universal Vapor Jet Corporation Pte. Ltd.", "subsidiary", "filer_owns", "o_uvjc")
add("OLED", "UDC Chengdu OLED Technology, Ltd.", "subsidiary", "filer_owns", "o_chengdu")
add("OLED", "OLED Material Manufacturing Limited", "subsidiary", "filer_owns", "o_omm")
add("OLED", "UDC, Inc.", "subsidiary", "filer_owns", "o_udcinc")
add("OLED", "Princeton", "licensee", "other", "o_princ")
add("OLED", "USC", "licensee", "other", "o_princ")
add("OLED", "USC", "partner", "other", "o_usc")

# ---------- validate and write ----------
texts = {}
for t, (per, fn) in HDR.items():
    with open(os.path.join(CAND, fn), encoding="utf-8") as f:
        texts[t] = f.read()

errors = []
out = {t: [] for t in HDR}
for (t, tgt, rel, d, qk, cert) in R:
    q = Q[qk]
    if len(q) > 400:
        errors.append(f"TOO LONG {t} {tgt} {rel} len={len(q)}")
    if q not in texts[t]:
        errors.append(f"NOT SUBSTRING {t} {tgt} {rel} qk={qk}")
    out[t].append({
        "source": t,
        "target": tgt,
        "relation": rel,
        "direction": d,
        "quote": q,
        "form": "10-K",
        "period": HDR[t][0],
        "certainty": cert,
    })

if errors:
    print("\n".join(errors))
    sys.exit(1)

# de-dup on (target, relation)
for t in out:
    seen = set()
    rows = []
    for r in out[t]:
        k = (r["target"], r["relation"])
        if k in seen:
            continue
        seen.add(k)
        rows.append(r)
    out[t] = rows
    with open(os.path.join(OUT, f"{t}.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(t, len(rows))
