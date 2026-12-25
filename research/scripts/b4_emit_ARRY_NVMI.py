import json
SCR = "/tmp/claude-0/s/701532693709/scratchpad"
def emit(ticker, form, period, src_file, rows):
    text = open(f"{SCR}/cand4/{src_file}", encoding="utf-8").read()
    out, seen = [], set()
    for r in rows:
        key = (r["target"], r["relation"])
        assert key not in seen, key; seen.add(key)
        assert len(r["quote"]) <= 400, (ticker, r["target"], len(r["quote"]))
        assert r["quote"] in text, (ticker, r["target"], "QUOTE NOT FOUND")
        out.append(json.dumps({"source": ticker, "target": r["target"], "relation": r["relation"],
            "direction": r["direction"], "quote": r["quote"], "form": form, "period": period,
            "certainty": r.get("certainty", "stated")}, ensure_ascii=False))
    with open(f"{SCR}/out4/{ticker}.jsonl", "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    return len(out)

def R(t, rel, d, q, c="stated"):
    return {"target": t, "relation": rel, "direction": d, "quote": q, "certainty": c}

# ---- ARRY (10-K 2025) ----
q_comp1 = "Our principal tracker competitors include Nextpower Inc. (f/k/a Nextracker, Inc.), PV Hardware and GameChange Solar."
q_comp2 = "We also compete with manufacturers of fixed-tilt mounting systems and engineered foundations, including UNIRAC, Inc. and Terrasmart (f/k/a RBI Solar Inc.), a subsidiary of Gibraltar Industries, Inc."
q_apa = "management excluded from its assessment the internal control over financial reporting at APA Solar, LLC, which was acquired on August 14, 2025"
q_sun = "On August 14, 2025 (the “Closing Date”), the Company, through its indirect wholly owned subsidiary STINorland USA, Inc., a California corporation (“Buyer”), completed the APA Acquisition, pursuant to the terms of the equity purchase agreement, dated as of June 17, 2025, by and among the Company, Buyer, APA, SunHoldings, LLC, an Ohio limited liability company (“Seller”)"
q_sti = "On the Closing Date, our wholly owned subsidiary STINorland USA, Inc., a California corporation, the Buyer, completed the APA Acquisition, pursuant to the terms of the Purchase Agreement."
ARRY = [
 R("Nextpower Inc. (f/k/a Nextracker, Inc.)","competitor","peer",q_comp1),
 R("PV Hardware","competitor","peer",q_comp1),
 R("GameChange Solar","competitor","peer",q_comp1),
 R("UNIRAC, Inc.","competitor","peer",q_comp2),
 R("Terrasmart (f/k/a RBI Solar Inc.)","competitor","peer",q_comp2),
 R("APA Solar, LLC","acquirer_of","filer_owns",q_apa),
 R("SunHoldings, LLC","other","other",q_sun),
 R("STINorland USA, Inc.","subsidiary","filer_owns",q_sti),
 R("Array Tech, Inc. (f/k/a Array Technologies, Inc.)","subsidiary","filer_owns","Array Tech, Inc. (f/k/a Array Technologies, Inc.) (the “Borrower”), a New Mexico corporation and wholly-owned subsidiary of the Company"),
 R("ATI Investment Sub, Inc.","subsidiary","filer_owns","the Company’s wholly-owned subsidiary ATI Investment Sub, Inc., as holdings (“Holdings”)"),
 R("Goldman Sachs Bank USA","lender_or_financing","other","by and among the Borrower, the Company’s wholly-owned subsidiary ATI Investment Sub, Inc., as holdings (“Holdings”), Goldman Sachs Bank USA, as administrative agent and collateral agent"),
 R("ATI Investment Parent, LLC","other","owned_by","Array Technologies, Inc. (the “Company”), formerly ATI Intermediate Holdings, LLC, is a Delaware corporation formed in December 2018 as a wholly owned subsidiary of ATI Investment Parent, LLC (“Former Parent”)."),
 R("STI","acquirer_of","filer_owns","Through global expansion and the acquisition of STI, the Company has a significant presence in Spain and Brazil."),
 R("GDC Sunshine LLC","other","other","In May 2024, the Company entered into a triple net lease (“NNN term lease”) with GDC Sunshine LLC (“Lessor”) for 13 1/2 years"),
]
print("ARRY", emit("ARRY","10-K","2025-12-31","ARRY_10-K_2025-12-31.txt",ARRY))

# ---- NVMI (20-F 2025) ----
n_c1 = "We compete mainly with Onto Innovation Inc., and KLA Corp., which manufacture and sell CD, thin films and chemical metrology and process control systems."
n_c2 = "In addition, we compete with process equipment manufacturers, such as ASML Holdings N.V., LAM Research, and Applied Materials Inc., which develop (or may acquire companies which develop) in-situ sensors and metrology products."
n_c3 = "The recent acquisition of Sentronics and the expansion of our portfolio in the wafer level packaging and specialty markets, positions us in direct competition with companies such as Merck and Camtek."
n_cust = "Until 2008, most of our products were sold to PEMs such as Applied Materials, Inc. and Ebara Corp., which later sold these products to semiconductor manufacturers."
n_rev = "In April 2015, we acquired ReVera Inc., a privately held company headquartered in Santa Clara, California, which develops, manufactures and sells stand-alone metrology tools for measurements of thin-films and composition applications in the semiconductor industry, and on December 31, 2017, we merged ReVera into its parent company, Nova Measuring Instruments, Inc."
n_sub = "China Nova Measuring Instruments Singapore Pte Ltd Singapore Sentronics Metrology GmbH* Germany *A wholly owned subsidiary of Nova Measuring Instruments GmbH."
NVMI = [
 R("Onto Innovation Inc.","competitor","peer",n_c1),
 R("KLA Corp.","competitor","peer",n_c1),
 R("ASML Holdings N.V.","competitor","peer",n_c2),
 R("LAM Research","competitor","peer",n_c2),
 R("Applied Materials Inc.","competitor","peer",n_c2),
 R("Merck","competitor","peer",n_c3),
 R("Camtek","competitor","peer",n_c3),
 R("Applied Materials, Inc.","customer","filer_sells_to",n_cust),
 R("Ebara Corp.","customer","filer_sells_to",n_cust),
 R("ReVera Inc.","acquirer_of","filer_owns",n_rev),
 R("Nova Measuring Instruments, Inc.","subsidiary","filer_owns",n_rev),
 R("Sentronics","acquirer_of","filer_owns","Following the acquisition of Sentronics in January 2025, we expanded our technology offering."),
 R("Nova Measuring Instruments Singapore Pte Ltd","subsidiary","filer_owns",n_sub),
 R("Sentronics Metrology GmbH","subsidiary","filer_owns",n_sub),
 R("Nova Measuring Instruments GmbH","subsidiary","filer_owns",n_sub),
 R("Ceragon Networks Ltd.","other","other","Mr. Hadar serves as a director on the board of directors and as chairman of the compensation committee of Ceragon Networks Ltd. (Nasdaq: CRNT) since 2021."),
 R("ZOOZ Power Ltd.","other","other","Additionally, Mr. Cohen serves as Chairman of ZOOZ Power Ltd. (TASE: ZOOZ) and as a director of Cognyte Software Ltd. (Nasdaq: CGNT) as well as on the board of directors of Cortica Ltd., and Sight Diagnostics."),
 R("Cognyte Software Ltd.","other","other","Additionally, Mr. Cohen serves as Chairman of ZOOZ Power Ltd. (TASE: ZOOZ) and as a director of Cognyte Software Ltd. (Nasdaq: CGNT) as well as on the board of directors of Cortica Ltd., and Sight Diagnostics."),
 R("Cortica Ltd.","other","other","Additionally, Mr. Cohen serves as Chairman of ZOOZ Power Ltd. (TASE: ZOOZ) and as a director of Cognyte Software Ltd. (Nasdaq: CGNT) as well as on the board of directors of Cortica Ltd., and Sight Diagnostics."),
 R("Sight Diagnostics","other","other","Additionally, Mr. Cohen serves as Chairman of ZOOZ Power Ltd. (TASE: ZOOZ) and as a director of Cognyte Software Ltd. (Nasdaq: CGNT) as well as on the board of directors of Cortica Ltd., and Sight Diagnostics."),
 R("Eyecuracy Ltd.","other","other","Mr. Cohen serves as director of Eyecuracy Ltd., and of Claro Ltd., both private companies, served as the Chief Executive Officer of EyeWay Vision Ltd., a private company until November 2024, and has served as a director of Gezuntech therapeutics, a private company until January 2025."),
 R("Claro Ltd.","other","other","Mr. Cohen serves as director of Eyecuracy Ltd., and of Claro Ltd., both private companies, served as the Chief Executive Officer of EyeWay Vision Ltd., a private company until November 2024, and has served as a director of Gezuntech therapeutics, a private company until January 2025."),
 R("Audiocodes Ltd.","other","other","Ms. Simon is currently a board member of Audiocodes Ltd., a public company traded on Nasdaq and TASE, Nice Ltd., a public company traded on Nasdaq and TASE."),
 R("Nice Ltd.","other","other","Ms. Simon is currently a board member of Audiocodes Ltd., a public company traded on Nasdaq and TASE, Nice Ltd., a public company traded on Nasdaq and TASE."),
 R("FMR LLC","other","owned_by","The information is based upon Amendment no. 5 to Schedule 13G/A filed with the SEC by FMR LLC, and subsidiaries on August 6, 2025 regarding holdings as of June 30, 2025."),
]
print("NVMI", emit("NVMI","20-F","2025-12-31","NVMI_20-F_2025-12-31.txt",NVMI))
