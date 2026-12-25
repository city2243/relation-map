import re,html,json,os,sys
src=open("prefilter.py").read()
exec(re.search(r"kw=re\.compile\(.*\)\n",src).group(0)); exec(re.search(r"name=re\.compile\(.*\)\n",src).group(0))
def paras(raw):
    raw=re.sub(r"(?is)<(script|style|ix:header).*?</\1>"," ",raw)
    raw=re.sub(r"(?i)</(p|div|tr|li|h\d)>|<br\s*/?>","\n",raw)
    t=html.unescape(re.sub(r"<[^>]+>"," ",raw))
    L=[re.sub(r"\s+"," ",p).strip() for p in t.split("\n")]; L=[p for p in L if p]
    out=[];buf=""
    for p in L:
        if buf and not re.search(r"[.;:!?”\")]$",buf) and len(buf)<2200: buf+=" "+p
        else:
            if buf: out.append(buf)
            buf=p
    if buf: out.append(buf)
    return out
d,cd=sys.argv[1],sys.argv[2]; tot=0
for m in json.load(open(f"{d}/manifest.json")):
    raw=open(f"{d}/"+m["file"],"rb").read().decode("utf-8","ignore"); seen=set();o=[]
    for p in paras(raw):
        if 80<len(p)<2600 and kw.search(p) and name.search(p):
            k=p[:120]
            if k in seen: continue
            seen.add(k);o.append(p)
    open(f"{cd}/{m['ticker']}_{m['kind']}_{m['period']}.txt","w").write(f"# {m['ticker']} {m['kind']} period {m['period']} filed {m['filed']}\n# {m['url']}\n\n"+"\n\n".join(o)); tot+=sum(map(len,o))
print("total chars",tot)
