import re,html,json,os,glob
kw=re.compile(r"supplier|supply agreement|foundr|manufactur|wafer|assembl|packag|substrate|sole.source|single.source|limited.source|customers? (?:accounted|represented)|accounted for|10% or more|major customer|largest customer|distribut|OEM|ODM|joint venture|acquisition of|acquired|agreement with|license|partner|investment in|equity method|subsidiar|Taiwan|Japan|Korea",re.I)
name=re.compile(r"\b[A-Z][A-Za-z0-9&\.\-]+(?: [A-Z][A-Za-z0-9&\.\-]+){0,4}(?: (?:Inc|Corp|Corporation|Co|Ltd|Limited|LLC|Company|Group|Holdings|Technologies|Technology|Semiconductor|Electronics|Precision|Industry|Manufacturing)\.?,?)|TSMC|UMC|ASE|SPIL|Foxconn|Hon Hai|Samsung|SK hynix|Micron|Kioxia|Amkor|GlobalFoundries|Wistron|Quanta|Pegatron|Compal|Inventec|Wiwynn|Ibiden|Unimicron|Fabrinet|Flex|Jabil|Luxshare|Sony|Murata|TDK|Tokyo Electron|ASML|Arm|SoftBank|OpenAI|Anthropic|Oracle|CoreWeave|Broadcom|Intel|NVIDIA|Qualcomm|MediaTek|Apple|Microsoft|Google|Amazon|Meta|Dell|HP|Lenovo|Cisco|Huawei|Xiaomi|SMIC")
man=json.load(open("us/manifest.json"))
for m in man:
    if m["kind"] not in("10-K","10-Q"): continue
    raw=open("us/"+m["file"],"rb").read().decode("utf-8","ignore")
    raw=re.sub(r"(?is)<(script|style|ix:header).*?</\1>"," ",raw)
    raw=re.sub(r"(?i)</(p|div|tr|li|h\d)>|<br\s*/?>","\n",raw)
    t=html.unescape(re.sub(r"<[^>]+>"," ",raw)); 
    paras=[re.sub(r"\s+"," ",p).strip() for p in t.split("\n")]
    seen=set(); out=[]
    for p in paras:
        if 80<len(p)<2500 and kw.search(p) and name.search(p):
            k=p[:120]
            if k in seen: continue
            seen.add(k); out.append(p)
    fn=f"cand/{m['ticker']}_{m['kind']}_{m['period']}.txt"
    open(fn,"w").write(f"# {m['ticker']} {m['kind']} period {m['period']} filed {m['filed']}\n# {m['url']}\n\n"+"\n\n".join(out))
    print(fn,len(out),sum(map(len,out)))
