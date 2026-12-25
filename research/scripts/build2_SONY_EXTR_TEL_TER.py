import json, os

BASE = "/tmp/claude-0/s/701532693709/scratchpad/cand2/"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/out2/"
ALLOWED_REL = {"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","customer","distributor","licensor","licensee","partner","joint_venture","investee","subsidiary","acquirer_of","acquired_by","lender_or_financing","litigation_counterparty","competitor","other"}
ALLOWED_DIR = {"filer_buys_from","filer_sells_to","filer_owns","owned_by","peer","other"}

TICKERS = {
 "EXTR": ("EXTR_10-K_2026-06-30.txt", "10-K", "2026-06-30", []),
 "TEL":  ("TEL_10-K_2026-09-25.txt", "10-K", "2026-09-25", []),
 "TER":  ("TER_10-K_2025-12-31.txt", "10-K", "2025-12-31", []),
 "SONY": ("SONY_20-F_2026-03-31.txt", "20-F", "2026-03-31", []),
}

def R(t, rel, d, q, c="stated"):
    return (t, rel, d, q, c)

# ---------------- EXTR ----------------
q_partner = "We have active alliance, OEM and strategic relationships with Barco NV, Ericsson Enterprise AB, Lenovo, Motorola Solutions, Schneider Electric, and Verizon"
q_dist = "Extreme maintains distribution agreements with our largest distributors, Westcon Group Inc., TD Synnex Corporation and Jenne Inc. on substantially the same material terms as we generally enter into with each of our distribution partners."
q_odm = "We rely upon original design manufacturers (“ODM”), such as Alpha Networks, Inc., Lite-On Technology Corporation, Quanta Computer Inc., Senao Networks, Inc., Sercomm Corporation and Wistron Neweb Corporation to manufacture, support and ship our products"
q_c1 = "dominated primarily by Cisco Systems Inc., Hewlett Packard Enterprise Company, and Huawei Technologies Co. Ltd."
q_c2 = "To a lesser extent, Extreme competes with products and solutions from Arista Networks, Inc., RUCKUS Networks, Fortinet, Inc., and Ubiquiti Inc."
q_mala = "On April 15, 2021, Mala Technologies Ltd. (“Mala”) filed a patent infringement lawsuit against the Company and its Irish and German subsidiaries in the District Court in Dusseldorf, Germany."
q_aero = "The Company also performed, in June 2020, a separate IRC section 382 analysis with respect to the NOLs and tax credits acquired from Aerohive"
EXTR = [R(t,"partner","peer",q_partner) for t in ["Barco NV","Ericsson Enterprise AB","Lenovo","Motorola Solutions","Schneider Electric","Verizon"]]
EXTR += [R(t,"distributor","filer_sells_to",q_dist) for t in ["Westcon Group Inc.","TD Synnex Corporation","Jenne Inc."]]
EXTR += [R(t,"contract_manufacturer","filer_buys_from",q_odm) for t in ["Alpha Networks, Inc.","Lite-On Technology Corporation","Quanta Computer Inc.","Senao Networks, Inc.","Sercomm Corporation","Wistron Neweb Corporation"]]
EXTR += [R(t,"competitor","peer",q_c1) for t in ["Cisco Systems Inc.","Hewlett Packard Enterprise Company","Huawei Technologies Co. Ltd."]]
EXTR += [R(t,"competitor","peer",q_c2) for t in ["Arista Networks, Inc.","RUCKUS Networks","Fortinet, Inc.","Ubiquiti Inc."]]
EXTR += [R("Mala Technologies Ltd.","litigation_counterparty","other",q_mala)]
EXTR += [R("Aerohive","acquirer_of","filer_owns",q_aero)]
TICKERS["EXTR"] = (*TICKERS["EXTR"][:3], EXTR)

# ---------------- TEL ----------------
q_tel_comp = "The Industrial Solutions segment competes primarily against Amphenol, Molex, Hubbell, JST, Integer Holdings, and Korea Electric Terminal (KET)."
TEL = [R(t,"competitor","peer",q_tel_comp) for t in ["Amphenol","Molex","Hubbell","JST","Integer Holdings","Korea Electric Terminal (KET)"]]
TEL += [R("Richards Manufacturing Co.","acquirer_of","filer_owns","During fiscal 2025, we acquired 100% of Richards Manufacturing Co. (“Richards Manufacturing”), a U.S.-based producer of overhead and underground electrical and gas distribution products, for cash of approximately $2.3 billion, net of cash acquired.")]
TEL += [R("Tyco Electronics Group S.A.","subsidiary","filer_owns","*Issued by Tyco Electronics Group S.A., an indirect wholly-owned subsidiary of TE Connectivity plc")]
TEL += [R("TE Connectivity Switzerland Ltd.","subsidiary","filer_owns","As discussed above, our senior notes, commercial paper, and Credit Facility are issued by TEGSA and are fully and unconditionally guaranteed on an unsecured basis by TEGSA’s parent, TE Connectivity Switzerland Ltd., and its parent, TE Connectivity plc.")]
TICKERS["TEL"] = (*TICKERS["TEL"][:3], TEL)

# ---------------- TER ----------------
q_ter_quantifi = "On May 31, 2025, we acquired privately held Quantifi Photonics (“Quantifi”), a leader in PIC test solutions for a total purchase price of $127.2 million."
q_ter_infineon_1 = "On January 31, 2025, we acquired Infineon Technologies AG's (“Infineon”) automated test equipment technology and associated development team (“AET”) based in Regensburg, Germany for a total purchase price of 17.6 million Euros, equivalent to $18.3 million."
q_ter_infineon_2 = "AET adds resources and expertise to our company and strengthens the relationship between us and this key customer."
q_flex = "We depend on Flex Ltd. (“Flex”) to manufacture and test our FLEX and J750 family of products from its facility in Malaysia"
q_plexus = "Plexus Corp. (“Plexus”) to manufacture and test our FLEX and Magnum products from its facilities in Malaysia and Thailand"
q_sam = "SAM Meerkat to manufacture and test our storage test family of products from its facilities in Malaysia and Thailand"
q_rob1 = "Competitors in our Robotics segment include manufacturers of traditional industrial robots such as KUKA Robotics Corporation, ABB, FANUC, Staubli and Yaskawa Electric Corporation"
q_rob2 = "companies with emerging collaborative robot offerings such as Techman, Doosan, Jaka, and AUBO Robotics"
q_rob3 = "manufacturers of autonomous mobile robots in the material handling space such as Omron, Rockwell Automation, Junion, HikRobot, Agilox, and KION"
q_sol = "Standard Manufacturing Agreement entered into as of November 24, 2003 by and between Teradyne and Solectron."
q_fc = "Sixth Amendment to Standard Manufacturing Agreement, dated as of July 27, 2009, by and between Teradyne and Flextronics Corporation."
q_fsm = "Eighth Amendment to Standard Manufacturing Agreement, dated as of April 13, 2012, by and between Teradyne and Flextronics Sales & Marketing North Asia (L) LTD."
TER = [R("Quantifi Photonics","acquirer_of","filer_owns",q_ter_quantifi)]
TER += [R("Infineon Technologies AG","customer","filer_sells_to",q_ter_infineon_1 + " " + q_ter_infineon_2)]
TER += [R("Infineon Technologies AG","acquirer_of","other",q_ter_infineon_1)]
TER += [R("Flex Ltd.","contract_manufacturer","filer_buys_from",q_flex)]
TER += [R("Plexus Corp.","contract_manufacturer","filer_buys_from",q_plexus)]
TER += [R("SAM Meerkat","contract_manufacturer","filer_buys_from",q_sam)]
TER += [R(t,"competitor","peer",q_rob1) for t in ["KUKA Robotics Corporation","ABB","FANUC","Staubli","Yaskawa Electric Corporation"]]
TER += [R(t,"competitor","peer",q_rob2) for t in ["Techman","Doosan","Jaka","AUBO Robotics"]]
TER += [R(t,"competitor","peer",q_rob3) for t in ["Omron","Rockwell Automation","Junion","HikRobot","Agilox","KION"]]
TER += [R("Solectron","contract_manufacturer","filer_buys_from",q_sol)]
TER += [R("Flextronics Corporation","contract_manufacturer","filer_buys_from",q_fc)]
TER += [R("Flextronics Sales & Marketing North Asia (L) LTD","contract_manufacturer","filer_buys_from",q_fsm)]
TICKERS["TER"] = (*TICKERS["TER"][:3], TER)

# ---------------- SONY ----------------
S = []
S += [R("TCL Electronics Holdings Limited","joint_venture","peer","the establishment of a joint venture through a strategic partnership in the home entertainment field between Sony Corporation and TCL Electronics Holdings Limited and its subsidiaries (collectively, “TCL”), for which definitive agreements were signed in March 2026.","conditional")]
q_shm = "Sony Honda Mobility Inc. (“Sony Honda Mobility”), a joint venture between Sony Group Corporation and Honda Motor Co., Ltd. (“Honda”), decided to discontinue the development and launch of its electric vehicle models and downsize its business as a result of Honda’s reassessment of its automobile electrification strategy announced in March 2026."
S += [R("Sony Honda Mobility Inc.","joint_venture","peer",q_shm)]
S += [R("Honda Motor Co., Ltd.","joint_venture","peer",q_shm)]
S += [R("Sony Financial Group Inc.","investee","filer_owns","As a result of the execution, Sony Group Corporation held 16.40% of shares of common stock of SFGI, and SFGI ceased being a consolidated subsidiary, and became an affiliated company of Sony Group Corporation.")]
q_bn = "In the fiscal year ended March 31, 2026, Sony acquired shares of Bandai Namco Holdings Inc. (“Bandai Namco”) and acquired an additional equity interest in Peanuts Holdings LLC (“Peanuts Holdings”)."
S += [R("Bandai Namco Holdings Inc.","investee","filer_owns",q_bn)]
S += [R("Bandai Namco Holdings Inc.","partner","peer","Building on the strategic partnerships announced with Bandai Namco, Sony is further strengthening its position in anime and other areas.")]
S += [R("KADOKAWA Corporation","investee","filer_owns","For example, in the fiscal year ended March 31, 2025, Sony acquired additional shares of KADOKAWA Corporation.")]
S += [R("Peanuts Holdings LLC","acquirer_of","filer_owns",q_bn)]
S += [R("WildBrain Ltd.","other","other","Sony acquired an additional equity interest in Peanuts Holdings, which was owned by WildBrain Ltd., increasing Sony’s ownership stake to 80%.")]
S += [R("DHX Entertainment (USA) Inc","acquirer_of","filer_owns","As a result of the acquisition, Sony consolidated DHX Entertainment (USA) Inc, which is the parent company of Peanuts Holdings, and its subsidiaries, using the acquisition method of accounting and recorded the fair value of the identifiable assets acquired, liabilities assumed and residual goodwill.")]
S += [R("Pixo Holdings, Inc.","subsidiary","filer_owns","Sony decided to wind down the businesses operated by Pixo Holdings, Inc., a wholly-owned subsidiary of Sony within the Pictures segment")]
S += [R("Bungie","acquirer_of","filer_owns","In July 2022, Sony Interactive Entertainment LLC acquired Bungie, an independent videogame developer in the United States.")]
S += [R("Bungie, Inc.","subsidiary","filer_owns","as a result of reviewing the future projections for the business operated by Bungie, Inc. (“Bungie”), a wholly-owned subsidiary of Sony within the G&NS segment")]
S += [R("Sony Music Entertainment (Japan) Inc.","subsidiary","filer_owns","In January 1988, the joint venture became a wholly-owned subsidiary of Sony Group Corporation, and in April 1991, changed its name to Sony Music Entertainment (Japan) Inc. (“SMEJ”).")]
S += [R("Sony Pictures Entertainment Inc.","subsidiary","filer_owns","SMEJ, a wholly-owned subsidiary of Sony within the Music segment, and Sony Pictures Entertainment Inc. (“SPE”), a wholly-owned subsidiary of Sony within the Pictures segment, indirectly acquired all of the approximately")]
S += [R("Sony Life","subsidiary","filer_owns","In March 1996, Sony Life became a wholly-owned subsidiary of Sony Group Corporation.")]
S += [R("EMI","subsidiary","filer_owns","In November 2018, Sony completed the acquisition of the remaining approximately 60% equity interest in EMI, resulting in EMI becoming a wholly-owned subsidiary of Sony.")]
S += [R("Sony Mobile Communications AB","subsidiary","filer_owns","As a result of the acquisition, Sony Ericsson became a wholly-owned subsidiary of Sony and changed its name to Sony Mobile Communications AB.")]
S += [R("Sony Semiconductor Manufacturing Corporation","subsidiary","filer_owns","SSS and its subsidiary Sony Semiconductor Manufacturing Corporation undertake product research, development, design, manufacturing, marketing, sales, production, distribution and customer services")]
q_somed = "In April 2013, Sony Olympus Medical Solutions Inc. (“SOMED”), a medical business venture between Sony Group Corporation and Olympus Corporation, was established in Japan. Sony’s stake in SOMED is 51%."
S += [R("Sony Olympus Medical Solutions Inc.","joint_venture","peer",q_somed)]
S += [R("Olympus Corporation","joint_venture","peer",q_somed)]
S += [R("Telefonaktiebolaget LM Ericsson","joint_venture","peer","In October 2001, Sony Ericsson Mobile Communications AB (“Sony Ericsson”), a 50-50 joint venture company between Sony Group Corporation and Telefonaktiebolaget LM Ericsson (“Ericsson”) of Sweden, was established.")]
S += [R("Samsung Electronics Co., Ltd.","joint_venture","peer","In April 2004, S-LCD Corporation (“S-LCD”), a joint venture between Sony Group Corporation and Samsung Electronics Co., Ltd. of Korea for the manufacture of amorphous thin film transistor LCD panels, was established in Korea.")]
S += [R("Bertelsmann AG","joint_venture","peer","In August 2004, Sony combined its worldwide recorded music business, excluding its recorded music business in Japan, with the worldwide recorded music business of Bertelsmann AG (“Bertelsmann”), forming a 50-50 joint venture, SONY BMG MUSIC ENTERTAINMENT (“SONY BMG”).")]
S += [R("Taiwan Semiconductor Manufacturing Company Limited","partner","peer","SSS and Taiwan Semiconductor Manufacturing Company Limited (“TSMC”) entered into a non-binding memorandum of understanding to pursue a strategic partnership for the development and manufacturing of next-generation image sensors.","conditional")]
S += [R("Taiwan Semiconductor Manufacturing Company Limited","joint_venture","peer","Under this partnership, the two companies intend to establish a joint venture, with Sony as the majority and controlling shareholder, and plan to conduct studies toward setting up development and production lines utilizing Sony’s newly constructed fab in Koshi City, Kumamoto Prefecture.","conditional")]
q_inv = "Major investments included Japan Advanced Semiconductor Manufacturing, Inc., Rapidus Corporation and Nichia Corporation as of March 31, 2026."
S += [R(t,"investee","filer_owns",q_inv) for t in ["Japan Advanced Semiconductor Manufacturing, Inc.","Rapidus Corporation","Nichia Corporation"]]
S += [R("Spotify Technology S.A.","investee","filer_owns","Shares of Spotify Technology S.A. (“Spotify”) held by Sony are classified as equity securities required to be measured at fair value through profit or loss.")]
S += [R("GIC Private Limited","partner","peer","Following major deals to acquire the Pink Floyd and Queen catalogues, Sony Music Group announced a partnership with GIC Private Limited, to further build its music IP investments.")]
q_gau = "Crunchyroll newly adopted MyAnimeList as the platform for global fan participation in voting for the 2026 Crunchyroll Anime Awards, in partnership with Gaudiy Inc."
S += [R("Gaudiy Inc.","partner","peer",q_gau)]
S += [R("MyAnimeList","other","other",q_gau)]
q_nflx = "For television, SPE’s library of motion pictures and television programming is licensed to distributors such as broadcast television networks, digital platforms, cable networks and DBS providers. Digital platforms include subscription and advertising supported platforms (including Sony’s PlayStation, Netflix and Amazon Prime Video)."
S += [R("Netflix","customer","filer_sells_to",q_nflx)]
S += [R("Amazon Prime Video","customer","filer_sells_to",q_nflx)]
S += [R("Via Licensing Alliance LLC","licensor","filer_buys_from","are licensed by Via Licensing Alliance LLC")]
S += [R("Development Bank of Japan Inc.","other","filer_sells_to","In September 2012, Sony Group Corporation completed the sale of certain of its chemical products businesses, including Sony Chemical & Information Device Corporation (currently Dexerials Corporation) to Development Bank of Japan Inc.")]
S += [R("Murata Manufacturing Co., Ltd.","other","filer_sells_to","In September 2017, Sony transferred its battery businesses to the Murata Manufacturing Co., Ltd. Group.")]
S += [R("Japan Industrial Partners, Inc.","other","filer_sells_to","In July 2014, Sony Group Corporation sold its personal computer (“PC”) business operated under the VAIO brand to Japan Industrial Partners, Inc.")]
TICKERS["SONY"] = (*TICKERS["SONY"][:3], S)

# ---------------- build + validate ----------------
for tk, (fname, form, period, rows) in TICKERS.items():
    text = open(BASE + fname, encoding="utf-8").read()
    seen = set()
    out_lines = []
    problems = []
    for (t, rel, d, q, c) in rows:
        if rel not in ALLOWED_REL or d not in ALLOWED_DIR or c not in ("stated","conditional"):
            problems.append(("BADENUM", t, rel, d)); continue
        if q not in text:
            problems.append(("NOT_SUBSTRING", t, q[:80])); continue
        if len(q) > 400:
            problems.append(("TOO_LONG", t, len(q))); continue
        key = (t, rel)
        if key in seen:
            continue
        seen.add(key)
        obj = {"source": tk, "target": t, "relation": rel, "direction": d,
               "quote": q, "form": form, "period": period, "certainty": c}
        out_lines.append(json.dumps(obj, ensure_ascii=False))
    with open(OUT + tk + ".jsonl", "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines) + "\n")
    print(tk, "rows written:", len(out_lines), "problems:", problems)
