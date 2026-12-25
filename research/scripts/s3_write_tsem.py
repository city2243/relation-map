import json
SRC="/tmp/claude-0/s/701532693709/scratchpad/cand3/TSEM_20-F_2025-12-31.txt"
F="TSEM"; FORM="20-F"; PER="2025-12-31"
Q={}
Q["jazz"]="In 2008, we completed a merger with Jazz Technologies, Inc. (“Jazz Technologies”) and its wholly-owned subsidiary, Jazz Semiconductor, Inc. (“Jazz Semiconductor”), an independent semiconductor foundry specializing in specialty process technologies, which operates a 200mm facility we refer to as Fab 3."
Q["tpsco6"]="In March 2014, we acquired a 51% equity stake in TowerJazz Panasonic Semiconductor Co., Ltd. (“TPSCo”), a company formed by Panasonic Corporation (“Panasonic”)."
Q["ntcj_restr"]="In March 2026, we signed an agreement for the strategic restructuring of our Japan operations, under which Tower will take full ownership of Fab 7, to be held through a wholly-owned Japanese subsidiary of Tower, while NTCJ will take full ownership of Fab 5."
Q["ntcj_supply"]="As part of this restructuring, the companies will enter into mutual long-term supply agreements to ensure continued support for existing customers of both companies."
Q["tpsco40"]="Tower holds a 51% equity stake in Tower Partners Semiconductor Co., Ltd., incorporated in Japan (Nuvoton Technology Corporation Japan holds the remaining 49% stake), which operates the Uozu E and Tonami CD fabs located in Japan."
Q["sub38"]="Tower’s wholly-owned subsidiary, Tower US Holdings Inc., owns all of the shares of Tower Semiconductor NPB Holdings, Inc., which owns all of the shares of Tower Semiconductor Newport Beach, Inc. (all three companies are incorporated in Delaware), which operates our Fab 3 facility located in Newport Beach, California."
Q["sanantonio"]="Tower’s wholly-owned subsidiary, Tower US Holdings Inc., also owns all of the shares of Tower Semiconductor San Antonio, Inc., incorporated in Delaware, which operates our Fab 9 facility located in San Antonio, Texas, US."
Q["italy"]="Tower’s wholly-owned subsidiary, Tower Semiconductor Italy S.r.l., incorporated in Italy, shares capacity with ST in a 300mm facility owned by ST and located in Agrate, Italy."
Q["st"]="In 2021, we entered into an agreement with ST Microelectronics (“ST”) to share, under a collaborative arrangement, a 300mm facility with ST in Agrate, Italy, and following the entry into such agreement, Tower Semiconductor Italy S.r.l. (“TSIT”), a wholly-owned Italian subsidiary of Tower, was incorporated."
Q["intel_agr"]="In September 2023, Tower and Intel signed an agreement under which Intel has committed to build a capacity corridor at Tower’s instructions, in order for Intel to manufacture wafers for Tower’s customers in Intel’s 300mm facility in New Mexico, USA."
Q["intel_med"]="Recently, Intel has expressed its intention not to perform under the agreement and the parties are presently in a mediation process."
Q["gf_suit"]="In March 2026, GlobalFoundries filed three lawsuits against the Company in the U.S. International Trade Commission and the U.S. District Court for the Western District of Texas, alleging infringement of certain of its patents. The Company disputes these claims."
Q["comp1"]="We compete most directly in the specialty segment with foundries such as GlobalFoundries (mainly in the RF space), Vanguard Semiconductor, DongBu, X-Fab, and Hua Hong Semiconductor."
Q["comp2"]="We also compete in certain areas with pure-play, advanced technology node-driven foundry service providers that also provide specialty technologies, such as Taiwan Semiconductor Manufacturing Corporation (TSMC), United Microelectronics Corporation (UMC), and Semiconductor Manufacturing International Corp. (SMIC)."
Q["design"]="To support these activities, we collaborate with leading design automation providers - including Cadence Design Systems, Synopsys, Siemens EDA, and Keysight Technologies - and license standard cells, I/O, and memory IP from Synopsys, eMemory, and other top suppliers of physical IP."
Q["fab1"]="We acquired our Fab 1 facility in Migdal Haemek, Israel, from National Semiconductor in 1993, which had operated the facility since 1986."
Q["maxim"]="In February 2016, we acquired a factory in San Antonio, Texas, from Maxim Integrated Products Inc. (“Maxim”)."
Q["loan2024"]="The lenders of the 2024 JPY Loan are a consortium of financial institutions consisting of (i) JA Mitsui Leasing, Ltd., (ii) Mitsubishi HC Capital Inc. and (iii) BOT lease Co. Ltd.."
Q["loan2021"]="In December 2021, TPSCo refinanced its then-existing loan with an 11 billion JPY (approximately $70 million as of December 31, 2025) asset-based loan with a consortium of financial institutions consisting of (i) JA Mitsui Leasing, Ltd., (ii) Mitsubishi HC Capital Inc., (iii) Taishin International Bank Co., Ltd. Tokyo Branch, and (iv) BOT Lease Co. Ltd. (“2021 JPY Loan”)."
Q["elstein"]="Mr. Elstein serves as a director of Teva Pharmaceutical Industries Ltd. and as Chairman of the Israel Democracy Institute."
Q["kaufman"]="Mr. Kaufman currently serves as Chairman of the board of directors of Invisia, Inc. and AgreeTech Inc., as well as a director at Blue Circle, an AI company."
Q["gross"]="Mrs. Gross has also served on the board of directors and audit committee of SolarEdge Technologies, Inc. since July 2023, and as the chair of its compensation committee since November 2024."
Q["gross_pl"]="In addition, Mrs. Gross has served on the board of directors and audit committee of Playtika Holding Corp. since January 2022."
Q["avner_nika"]="Ms. Avner serves as Chief Executive Officer of Nika Holdings, Ltd."
Q["avner_idb"]="Ms. Avner has served as a member of the board of directors of Israel Discount Bank since March 2018 and as the Chairperson of its Credit Committee since 2024."
Q["avner_amir"]="Ms. Avner has served as a board member and Chairperson of the Audit Committee of Amir Marketing and Investments in Agriculture since May 2017."
Q["seward"]="Seward has served as Vice President of Custom Silicon Sourcing and Operations at Google, in its Platforms and Devices Group, since April 2022."
rows=[
 ("Jazz Technologies, Inc.","subsidiary","filer_owns","jazz","stated"),
 ("TowerJazz Panasonic Semiconductor Co., Ltd.","subsidiary","filer_owns","tpsco6","stated"),
 ("Panasonic Corporation","joint_venture","other","tpsco6","stated"),
 ("Tower Partners Semiconductor Co., Ltd.","subsidiary","filer_owns","tpsco40","stated"),
 ("Nuvoton Technology Corporation Japan","joint_venture","other","tpsco40","stated"),
 ("NTCJ","other","other","ntcj_restr","conditional"),
 ("NTCJ","partner","peer","ntcj_supply","conditional"),
 ("Tower US Holdings Inc.","subsidiary","filer_owns","sub38","stated"),
 ("Tower Semiconductor NPB Holdings, Inc.","subsidiary","filer_owns","sub38","stated"),
 ("Tower Semiconductor Newport Beach, Inc.","subsidiary","filer_owns","sub38","stated"),
 ("Tower Semiconductor San Antonio, Inc.","subsidiary","filer_owns","sanantonio","stated"),
 ("Tower Semiconductor Italy S.r.l.","subsidiary","filer_owns","italy","stated"),
 ("ST Microelectronics","partner","peer","st","stated"),
 ("Intel","foundry","filer_buys_from","intel_agr","stated"),
 ("Intel","litigation_counterparty","other","intel_med","stated"),
 ("GlobalFoundries","litigation_counterparty","other","gf_suit","stated"),
 ("GlobalFoundries","competitor","other","comp1","stated"),
 ("Vanguard Semiconductor","competitor","other","comp1","stated"),
 ("DongBu","competitor","other","comp1","stated"),
 ("X-Fab","competitor","other","comp1","stated"),
 ("Hua Hong Semiconductor","competitor","other","comp1","stated"),
 ("Taiwan Semiconductor Manufacturing Corporation (TSMC)","competitor","other","comp2","stated"),
 ("United Microelectronics Corporation (UMC)","competitor","other","comp2","stated"),
 ("Semiconductor Manufacturing International Corp. (SMIC)","competitor","other","comp2","stated"),
 ("Cadence Design Systems","partner","peer","design","stated"),
 ("Synopsys","partner","peer","design","stated"),
 ("Synopsys","licensor","filer_buys_from","design","stated"),
 ("Siemens EDA","partner","peer","design","stated"),
 ("Keysight Technologies","partner","peer","design","stated"),
 ("eMemory","licensor","filer_buys_from","design","stated"),
 ("National Semiconductor, Inc.","acquirer_of","other","fab1","stated"),
 ("Maxim Integrated Products Inc.","acquirer_of","other","maxim","stated"),
 ("JA Mitsui Leasing, Ltd.","lender_or_financing","other","loan2024","stated"),
 ("Mitsubishi HC Capital Inc.","lender_or_financing","other","loan2024","stated"),
 ("BOT lease Co. Ltd.","lender_or_financing","other","loan2024","stated"),
 ("Taishin International Bank Co., Ltd. Tokyo Branch","lender_or_financing","other","loan2021","stated"),
 ("Teva Pharmaceutical Industries Ltd.","other","other","elstein","stated"),
 ("Invisia, Inc.","other","other","kaufman","stated"),
 ("AgreeTech Inc.","other","other","kaufman","stated"),
 ("Blue Circle","other","other","kaufman","stated"),
 ("Playtika Holding Corp.","other","other","gross_pl","stated"),
 ("SolarEdge Technologies, Inc.","other","other","gross","stated"),
 ("Nika Holdings, Ltd.","other","other","avner_nika","stated"),
 ("Israel Discount Bank","other","other","avner_idb","stated"),
 ("Amir Marketing and Investments in Agriculture","other","other","avner_amir","stated"),
 ("Google","other","other","seward","stated"),
]
src=open(SRC,encoding="utf-8").read()
out=[]
for t,r,d,k,c in rows:
    q=Q[k]
    assert q in src, ("NOT FOUND", t, k)
    assert len(q)<=400, (t,len(q))
    out.append({"source":F,"target":t,"relation":r,"direction":d,"quote":q,"form":FORM,"period":PER,"certainty":c})
with open("/tmp/claude-0/s/701532693709/scratchpad/out3/TSEM.jsonl","w",encoding="utf-8") as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+"\n")
print(len(out),"rows ok")
