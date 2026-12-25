import json
SRC="/tmp/claude-0/s/701532693709/scratchpad/cand3/HPE_10-K_2026-10-31.txt"
F="HPE"; FORM="10-K"; PER="2026-10-31"
Q={}
Q["juniper"]="HPE agreed to pay $40.00 per share of Juniper Networks common stock, issued and outstanding as of July 2, 2025, representing cash consideration of approximately $13.4 billion."
Q["supp"]="In some instances, our single-source suppliers (e.g., Intel and AMD as suppliers of certain x86 processors, Broadcom and others for industry standard Application-Specific Standard Product, or NVIDIA for Graphics Processing Units) are also the single-source suppliers for the entire market;"
Q["nvidia"]="In the AI space, we have invested in building turn-key integrated systems co-engineered with NVIDIA that integrate HPE AI hardware and software technologies with NVIDIA technologies to radically increase time to value of generative AI (“GenAI”) capabilities optimized for inferencing, retrieval augmented generation, and model fine-tuning."
Q["opsramp"]="We have expanded our cloud observability and orchestration capabilities and virtualization options through the acquisitions of OpsRamp (observability) and Morpheus (orchestration), extending our ability to simplify IT complexity in multi-cloud and multi-vendor environments."
Q["morpheus"]="On August 30, 2024, the Company completed the acquisition of Morpheus Data, a pioneer in software for hybrid cloud management and platform operations."
Q["comp26"]="Our primary competitors are technology vendors, such as Cisco Systems, Inc., Arista Networks Inc, Nokia Corporation, Huawei Technologies Co. Ltd., Ciena Corporation, NVIDIA Corporation, Extreme Networks, Inc., Palo Alto Networks, Inc., Fortinet, Inc., Zscaler, Inc., Netskope, Inc., RUCKUS Networks, and Ubiquiti, Inc. and networking-as-a-service vendors such as Nile, Inc. and Meter, Inc."
Q["comp28a"]="Our primary competitors in data center infrastructure are technology vendors, such as Dell Technologies Inc., Super Micro Computer, Inc., Cisco Systems, Inc., and Lenovo Group Ltd."
Q["comp28b"]="Our primary competitors in high-performance infrastructure include technology vendors that can design and build solutions that deliver performance scalability and the connectivity necessary to handle super-compute and exascale workloads, such as Dell Technologies Inc., Super Micro Computer, Inc., Lenovo Group Ltd., Fujitsu Network Communications, Inc., and Atos Information Technology Incorporated."
Q["hpinc_lic"]="In addition, the terms of the Separation also include licenses and other arrangements to provide for certain ongoing use of intellectual property in the operations of both businesses."
Q["tma"]="During fiscal 2019, we executed a Termination and Mutual Release Agreement which terminated our Tax Matters Agreement with HP Inc."
Q["h3c"]="On November 17, 2025, our then subsidiary, H3C Holdings Limited (“H3C Holdings”), entered into (i) share purchase agreements with five counterparties, including Unisplendour International Technology Limited (“UNIS”), whereby such counterparties, in the aggregate, agreed to purchase 10% of the total issued share capital of H3C Technologies Co., Limited (“H3C”)"
Q["izar"]="Amended and Restated Put Share Purchase Agreement, dated May 24, 2024, among H3C Holdings Limited, Izar Holding Co., and Unisplendour International Technology Limited"
Q["zhaohua"]="Share Purchase Agreement, dated November 17, 2025, between H3C Holdings Limited and Shenzhen Zhaohua Information and Communication Technology Phase I Private Equity Investment Fund Partnership (Limited Partnership)"
Q["hefei"]="Share Purchase Agreement, dated November 28, 2025, between H3C Holdings Limited and Hefei Huaxin Mingzhu Equity Investment Partnership L.P."
Q["ningbo"]="Share Purchase Agreement, dated November 28, 2025, between H3C Holdings Limited and Ningbo Yongning Yinshu Venture Capital Partnership (Limited Partnership)"
Q["credit"]="Five-Year Credit Agreement, dated as of September 12, 2024, among Hewlett Packard Enterprise Company, the Borrowing Subsidiaries from time to time party thereto, the Lenders party thereto, JPMorgan Chase Bank, N.A., as Administrative Processing Agent and Co-Administrative Agent, and Citibank, N.A., as Co-Administrative Agent."
Q["dxc"]="As part of the Separation and Distribution Agreements between HPE and HP Inc., HPE and DXC, and HPE and Seattle SpinCo, the parties to each agreement agreed to cooperate with each other in managing certain existing litigation related to both parties’ businesses."
Q["hpindia"]="Pursuant to the terms of the 2015 Separation and Distribution Agreement, HPE is financially responsible for 43% of HP India’s liability in this matter."
Q["csc"]="2.7 Agreement and Plan of Merger, dated as of May 24, 2016, by and among Hewlett Packard Enterprise Company, Everett SpinCo, Inc., Computer Sciences Corporation, and Everett Merger Sub, Inc."
rows=[
 ("Juniper Networks, Inc.","acquirer_of","other","juniper","stated"),
 ("Intel","supplier","filer_buys_from","supp","stated"),
 ("AMD","supplier","filer_buys_from","supp","stated"),
 ("Broadcom","supplier","filer_buys_from","supp","stated"),
 ("NVIDIA","supplier","filer_buys_from","supp","stated"),
 ("NVIDIA","partner","peer","nvidia","stated"),
 ("OpsRamp","acquirer_of","other","opsramp","stated"),
 ("Morpheus Data","acquirer_of","other","morpheus","stated"),
 ("Cisco Systems, Inc.","competitor","other","comp26","stated"),
 ("Arista Networks Inc","competitor","other","comp26","stated"),
 ("Nokia Corporation","competitor","other","comp26","stated"),
 ("Huawei Technologies Co. Ltd.","competitor","other","comp26","stated"),
 ("Ciena Corporation","competitor","other","comp26","stated"),
 ("NVIDIA Corporation","competitor","other","comp26","stated"),
 ("Extreme Networks, Inc.","competitor","other","comp26","stated"),
 ("Palo Alto Networks, Inc.","competitor","other","comp26","stated"),
 ("Fortinet, Inc.","competitor","other","comp26","stated"),
 ("Zscaler, Inc.","competitor","other","comp26","stated"),
 ("Netskope, Inc.","competitor","other","comp26","stated"),
 ("RUCKUS Networks","competitor","other","comp26","stated"),
 ("Ubiquiti, Inc.","competitor","other","comp26","stated"),
 ("Nile, Inc.","competitor","other","comp26","stated"),
 ("Meter, Inc.","competitor","other","comp26","stated"),
 ("Dell Technologies Inc.","competitor","other","comp28a","stated"),
 ("Super Micro Computer, Inc.","competitor","other","comp28a","stated"),
 ("Lenovo Group Ltd.","competitor","other","comp28a","stated"),
 ("Fujitsu Network Communications, Inc.","competitor","other","comp28b","stated"),
 ("Atos Information Technology Incorporated","competitor","other","comp28b","stated"),
 ("HP Inc.","partner","peer","hpinc_lic","stated"),
 ("HP Inc.","other","other","tma","stated"),
 ("H3C Holdings Limited","subsidiary","filer_owns","h3c","stated"),
 ("H3C Technologies Co., Limited","subsidiary","filer_owns","h3c","stated"),
 ("Unisplendour International Technology Limited","other","other","h3c","stated"),
 ("Izar Holding Co.","other","other","izar","stated"),
 ("Shenzhen Zhaohua Information and Communication Technology Phase I Private Equity Investment Fund Partnership (Limited Partnership)","other","other","zhaohua","stated"),
 ("Hefei Huaxin Mingzhu Equity Investment Partnership L.P.","other","other","hefei","stated"),
 ("Ningbo Yongning Yinshu Venture Capital Partnership (Limited Partnership)","other","other","ningbo","stated"),
 ("JPMorgan Chase Bank, N.A.","lender_or_financing","other","credit","stated"),
 ("Citibank, N.A.","lender_or_financing","other","credit","stated"),
 ("DXC Technology Company","other","other","dxc","stated"),
 ("Micro Focus International plc","other","other","dxc","stated"),
 ("Hewlett-Packard India Sales Private Ltd","other","other","hpindia","stated"),
 ("Computer Sciences Corporation","other","other","csc","stated"),
]
src=open(SRC,encoding="utf-8").read()
out=[]
for t,r,d,k,c in rows:
    q=Q[k]
    assert q in src, ("NOT FOUND", t, k)
    assert len(q)<=400, (t,len(q))
    out.append({"source":F,"target":t,"relation":r,"direction":d,"quote":q,"form":FORM,"period":PER,"certainty":c})
with open("/tmp/claude-0/s/701532693709/scratchpad/out3/HPE.jsonl","w",encoding="utf-8") as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+"\n")
print(len(out),"rows ok")
