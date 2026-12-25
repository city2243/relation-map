import json
F="HMC"; FORM="20-F"; PER="2026-03-31"
SONY="In addition, for certain EV models jointly developed with Sony Honda Mobility Inc., our joint venture with Sony Group Corporation, and scheduled to be manufactured by the Company’s subsidiary in North America, Sony Honda Mobility Inc. decided to cancel their development and market launch."
JV="Honda’s consolidated unit sales do not include unit sales of Dongfeng Honda Automobile Co., Ltd. and GAC Honda Automobile Co., Ltd., both of which are joint ventures accounted for using the equity method in China."
SUB1="Coordination of Subsidiaries Operation, Research & Development, Manufacturing and Sales 100.0 American Honda Finance Corporation U.S.A."
SUB2="China Coordination of Subsidiaries Operation 100.0 Honda Auto Parts Manufacturing Co., Ltd."
SUB3="India Manufacturing and Sales 100.0 Honda Cars India Limited India Manufacturing and Sales 100.0 P.T. Honda Prospect Motor Indonesia Manufacturing and Sales 51.0 Honda Malaysia Sdn Bhd Malaysia Manufacturing and Sales 51.0"
SUB4="Thailand Coordination of Subsidiaries Operation and Sales 100.0 Honda Automobile (Thailand) Co., Ltd."
SUB5="Brazil Manufacturing and Sales 100.0 Honda Automoveis do Brazil Ltda Brazil Manufacturing and Sales 100.0 Banco Honda S.A Brazil Finance 100.0"
BOARD="Director of Honda R&D Co., Ltd., appointed in April 2023 Chief Development Officer of the Company, appointed in April 2024 Executive in Charge of Government and Industry Relations, Japan Automobile Manufacturers Association, Inc. (JAMA) for Corporate Strategy Operations, appointed in April 2025 Executive Vice President of Honda Motor (China) Investment Co., Ltd."
rows=[
 ("Sony Honda Mobility Inc.","joint_venture","other",SONY,"stated"),
 ("Sony Group Corporation","joint_venture","other",SONY,"stated"),
 ("Dongfeng Honda Automobile Co., Ltd.","joint_venture","other",JV,"stated"),
 ("GAC Honda Automobile Co., Ltd.","joint_venture","other",JV,"stated"),
 ("American Honda Finance Corporation","subsidiary","filer_owns",SUB1,"stated"),
 ("Honda Auto Parts Manufacturing Co., Ltd.","subsidiary","filer_owns",SUB2,"stated"),
 ("Honda Cars India Limited","subsidiary","filer_owns",SUB3,"stated"),
 ("P.T. Honda Prospect Motor Indonesia","subsidiary","filer_owns",SUB3,"stated"),
 ("Honda Malaysia Sdn Bhd","subsidiary","filer_owns",SUB3,"stated"),
 ("Honda Automobile (Thailand) Co., Ltd.","subsidiary","filer_owns",SUB4,"stated"),
 ("Honda Automoveis do Brazil Ltda","subsidiary","filer_owns",SUB5,"stated"),
 ("Banco Honda S.A","subsidiary","filer_owns",SUB5,"stated"),
 ("Honda R&D Co., Ltd.","other","other",BOARD,"stated"),
 ("Honda Motor (China) Investment Co., Ltd.","other","other",BOARD,"stated"),
]
src=open("/tmp/claude-0/s/701532693709/scratchpad/cand3/HMC_20-F_2026-03-31.txt",encoding="utf-8").read()
out=[]
for t,r,d,q,c in rows:
    assert q in src, ("NOT FOUND", t)
    assert len(q)<=400, t
    out.append({"source":F,"target":t,"relation":r,"direction":d,"quote":q,"form":FORM,"period":PER,"certainty":c})
with open("/tmp/claude-0/s/701532693709/scratchpad/out3/HMC.jsonl","w",encoding="utf-8") as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+"\n")
print(len(out),"rows ok")
