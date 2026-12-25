import json,re,csv
import pandas as pd
from collections import Counter,defaultdict
rows=json.load(open("merged_raw.json"))
old=list(csv.DictReader(open("美股_公司關聯表_試點.csv",encoding="utf-8-sig")))
for r in old:
    if "補回" in r["備註"] or "清單標題" in r["備註"]:
        rows.append({k:r.get(k,"") for k in ["來源公司","對象","關係類型","方向","文件","期間","申報日","原句","來源網址"]}|{"確定性":"stated","備註":r["備註"]})
b=pd.read_csv("finlab/company_basic_info.csv",dtype=str); nm=dict(zip(b.stock_id,b.公司簡稱))
CUR={r"Wistron Ne[Ww]eb|\bWNC\b":"6285",r"Senao":"3558",r"Lite-On Semiconductor":"敦南(已下市)",r"Formosa Sumco":"3532",r"Taiwan Semiconductor Manufactur|\bTSMC\b":"2330",r"United Microelectronics|\bUMC\b":"2303",r"Advanced Semiconductor Engineering|\bASE\b|ASE Technology|\bASEH\b":"3711",r"Siliconware|\bSPIL\b":"3711",r"Hon Hai|Foxconn|Cloud Network Technology":"2317",r"Wistron":"3231",r"Wiwynn":"6669",r"Quanta":"2382",r"Pegatron":"4938",r"Compal":"2324",r"Inventec":"2356",r"MediaTek":"2454",r"Realtek":"2379",r"Novatek":"3034",r"King Yuan|\bKYEC\b":"2449",r"Powertech Technology|\bPTI\b":"6239",r"ChipMOS":"8150",r"Sigurd":"6257",r"BizLink":"3665",r"Delta Electronics":"2308",r"Lite-On|LITEON":"2301",r"ASUSTeK|\bASUS\b":"2357",r"\bAcer\b":"2353",r"Micro-Star|\bMSI\b":"2377",r"Giga-?byte":"2376",r"Accton":"2345",r"Wistron NeWeb|\bWNC\b":"6285",r"Unimicron":"3037",r"Kinsus":"3189",r"Nan Ya P(rinted|CB)":"8046",r"Nanya Tech":"2408",r"Winbond":"2344",r"Macronix":"2337",r"Powerchip|\bPSMC\b":"6770",r"Vanguard International|\bVIS\b":"5347",r"Global Unichip|\bGUC\b":"3443",r"Alchip":"3661",r"VisEra":"6789",r"Phison":"8299",r"Silicon Motion":"SIMO(美)",r"Himax":"HIMX(美)",r"Parade Tech":"4966",r"Nuvoton":"4919",r"WPG":"3702",r"Edom":"3048",r"Promate":"6189",r"Synnex Technology":"2347",r"Largan":"3008",r"Catcher":"2474",r"Chicony":"2385",r"Qisda":"2352",r"AU Optronics|\bAUO\b":"2409",r"Innolux":"3481",r"Yageo":"2327",r"Walsin":"1605",r"Chunghwa Telecom":"2412",r"Hitron":"2419",r"Ablecom":"未上市(台)",r"Compuware Technology":"未上市(台)",r"Leadtek":"2465",r"Frontek":"未上市(台)",r"Elan Micro":"2458",r"Sunplus":"2401",r"Egis":"6462",r"Episil":"3707",r"WIN Semi":"3105",r"Advanced Wireless Semi|\bAWSC\b":"8086",r"Visual Photonics|\bVPEC\b":"2455",r"GlobalWafers":"6488",r"Sino-American Silicon":"5483",r"Foxsemicon":"3413",r"Gudeng":"3680",r"Chroma ATE":"2360",r"Tong Hsing":"6271",r"Greatek":"2441",r"Ardentec":"3264",r"Lingsen":"2369",r"Orient Semi":"2329",r"Chipbond":"6147",r"Formosa":"台塑集團",r"Hung Ching":"2527",r"Universal Scientific|\bUSI\b":"3711(環旭)",r"Mega International":"2886",r"Bank of Taiwan":"臺銀(未上市)",r"Sercomm":"5388",r"Arcadyan":"3596",r"Alpha Networks":"3380",r"Zyxel|Unizyx":"3704",r"D-Link":"2332",r"TP-Link":"",r"Moxa":"未上市(台)",r"Advantech":"2395",r"QNAP":"未上市(台)",r"Synology":"未上市(台)",r"Realtek":"2379",r"Etron":"5351",r"Faraday Tech":"3035",r"Andes Tech":"6533",r"eMemory":"3529",r"Richtek":"2454(立錡)",r"Airoha":"6526",r"Sitronix":"8016",r"Raydium":"3592",r"FocalTech":"3545",r"Holtek":"6202",r"Pixart":"3227",r"Taiwan Mask":"2338",r"TPK":"3673",r"General Interface":"6456",r"Merry Elec":"2439",r"Primax":"4915",r"Flexium":"6269",r"Zhen Ding":"4958",r"Compeq":"2313",r"Tripod":"3044",r"Gold Circuit":"2368",r"Elite Material":"2383",r"Taiwan Union":"6274",r"Auras|Asia Vital|\bAVC\b":"3017",r"Sunonwealth":"2421",r"Chenbro":"8210",r"King Slide":"2059",r"Lotes":"3533",r"Bizlink":"3665",r"Luxshare":"",r"Taiwan Cement":"1101",r"E Ink":"8069",r"Giant Manufact":"9921"}
JP=re.compile(r"Sony|Panasonic|Renesas|Kioxia|Toshiba|Hitachi|Lasertec|Tokyo Electron|Murata|\bTDK\b|Ibiden|Shinko|SoftBank|Canon|Nikon|Fujitsu|\bNEC\b|Kyocera|Sharp Corp|Ricoh|Seiko|Epson|Brother Ind|Rapidus|Denso|Toyota|Honda|Nissan|Mitsubishi|Mitsui|Sumitomo|Resonac|SUMCO|Shin-Etsu|Rohm|ROHM|Fuji ?[Ff]ilm|Nidec|Keyence|Advantest|SCREEN|Disco Corp|Ebara|Ulvac|JSR|Tokyo Ohka|Nomura|Mizuho|MUFG|Yamaha|Pioneer|Alps|Minebea|Nitto|Hoya|HOYA|Olympus|Nintendo|Subaru|Mazda|Suzuki|Aisin|JTEKT|Daikin|Komatsu|Japan Display|JASM|NHK Spring|Socionext|Hamamatsu|Sanken|Nichia|Taiyo Yuden|Omron|Yaskawa|Fanuc|FANUC|Kawasaki|Marubeni|Itochu|Orix|Dai Nippon|Toppan|Asahi|Ajinomoto|Lapis|Mitutoyo|Anritsu|Yokogawa|Horiba")
PRE={r"Senao International|^SENAO$|^SES$":"2450",r"Senao Networks":"3558",r"Acer Cyber Security":"6690",r"Land Bank of Taiwan":"土地銀行(未上市)",r"Chunghwa Telecom (Japan|Malaysia|Singapore|Global|Vietnam|\(Thailand)":"2412子公司"}
def tw(name):
    for p,s in PRE.items():
        if re.search(p,name,re.I): return s
    for p,s in CUR.items():
        if s and re.search(r"(?<![A-Za-z])(?:"+p+")",name,re.I): return s
    return ""
ALIAS=[(r"Taiwan Semiconductor Manufactur|^TSMC","TSMC 台積電"),(r"^Samsung( Electronics.*)?$|^Samsung Electronics","Samsung Electronics"),(r"^Intel( Corporation)?$","Intel"),(r"^NVIDIA","NVIDIA"),(r"^Apple","Apple"),(r"^Qualcomm","Qualcomm"),(r"^Infineon","Infineon"),(r"^Broadcom|^Avago","Broadcom"),(r"^Texas Instruments","Texas Instruments"),(r"^Microsoft","Microsoft"),(r"^Amazon(\.com| Web Services|$)|^AWS","Amazon"),(r"^(Advanced Micro Devices|AMD)","AMD"),(r"^Global ?[Ff]oundries|^GLOBALFOUNDRIES","GlobalFoundries"),(r"^Cisco","Cisco"),(r"^Renesas","Renesas"),(r"^Flex( Ltd\.?)?$|^Flextronics","Flex"),(r"^Advanced Semiconductor Engineering|^ASE","ASE 日月光"),(r"^Siliconware|^SPIL","SPIL 矽品"),(r"^United Microelectronics|^UMC","UMC 聯電"),(r"^Semiconductor Manufacturing International|^SMIC","SMIC 中芯"),(r"^NXP","NXP"),(r"^Google|^Alphabet","Google"),(r"^STMicro|^ST Micro","STMicroelectronics"),(r"^Kioxia","Kioxia"),(r"^Analog Devices","Analog Devices"),(r"^Dell","Dell"),(r"^Huawei","Huawei"),(r"^ON Semi|^onsemi","onsemi"),(r"^Micron","Micron"),(r"^SK ?[Hh]ynix","SK hynix"),(r"^Hon Hai|^Foxconn|^Cloud Network Tech","Hon Hai 鴻海"),(r"^King Yuan|^KYEC","KYEC 京元電"),(r"^Amkor","Amkor"),(r"^Toshiba","Toshiba"),(r"^Jabil","Jabil"),(r"^Sanmina","Sanmina"),(r"^Lenovo","Lenovo"),(r"^Meta( Platforms)?","Meta"),(r"^Marvell","Marvell"),(r"^MediaTek","MediaTek 聯發科"),(r"^Sony","Sony"),(r"^Arm( |$)","Arm"),(r"^Bosch|^Robert Bosch","Bosch"),(r"^Tesla","Tesla")]
def alias(n):
    for p,a in ALIAS:
        if re.search(p,n): return a
    return re.sub(r",? (Inc\.?|Incorporated|Corporation|Corp\.?|Co\.,? Ltd\.?|Ltd\.?|Limited|LLC|N\.V\.|AG|S\.A\.|plc|PLC|Company)$","",n).strip(" ,.")
NOISE=re.compile(r"PricewaterhouseCoopers|\bPwC\b|Deloitte|Ernst & Young|\bKPMG\b|Computershare|transfer agent|Trust Company|Trustee",re.I)
SUP={"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","customer","distributor","licensor","licensee"}
EQ={"investee","subsidiary","acquirer_of","acquired_by","joint_venture"}
out=[];drop=0
for r in rows:
    if NOISE.search(r["對象"]) and r["關係類型"] in("other","lender_or_financing","partner"): drop+=1; continue
    r.setdefault("備註",""); k=r["關係類型"]; q=r["原句"]
    r["類別"]="供應鏈" if k in SUP else "股權併購" if k in EQ else "競爭" if k=="competitor" else "合作" if k=="partner" else "融資" if k=="lender_or_financing" else "訴訟" if k=="litigation_counterparty" else "其他"
    r["狀態"]="有條件/待完成" if r["確定性"]=="conditional" else "現行"
    if re.search(r"Entity List|revoked the export license|terminat|previously sold|former(ly)? ",q,re.I) and k in SUP|{"other","acquirer_of","acquired_by"}: r["狀態"]="已終止/受限(待覆核)"
    if r["來源公司"]=="MXL" and "Silicon Motion" in r["對象"]: r["狀態"]="已終止"; r["備註"]="合併案已終止"
    if r["來源公司"]=="JBL" and "BYD" in r["對象"]: r["狀態"]="有條件/待完成"; r["備註"]="原文未說明交易是否完成"
    if r["來源公司"]=="GFS" and r["對象"].startswith("Synopsys"): r["備註"]="待覆核：對象應為 Synopsys 的某項業務而非整家公司"
    if r["來源公司"]=="CRUS" and re.search("Foxconn|Luxshare",r["對象"]): r["備註"]="由應收帳款敘述推定為客戶"
    if re.match(r"^(Exhibit|Form of|\d+\.\d+|Amendment|Credit Agreement|Agreement)",q) or re.search(r"incorporated (herein )?by reference|\(filed as Exhibit",q,re.I): r["備註"]=(r["備註"]+"；" if r["備註"] else "")+"僅見於附件標題"
    if k=="other" and re.search(r"board of directors|serves? as (a |an )?(independent |non-executive )?director|director of|chairman of|member of the board|serves on the board",q,re.I): r["類別"]="董事兼任"
    if r["來源公司"]=="ASML" and re.search("Taiwan Semiconductor|TSMC",r["對象"]) and k=="customer": r["備註"]="推論：依據為獲頒台積電供應商獎項的敘述，非明文客戶關係"
    S,Tg=r["來源公司"],r["對象"]
    if k=="joint_venture": r["方向"]="peer"
    if S=="POET" and "DenseLight" in Tg: r["狀態"]="已終止"; r["備註"]="原文稱 former subsidiary，2019 年已處分"
    if S=="SEDG" and "Stellantis" in Tg: r["狀態"]="已終止"; r["備註"]="e-Mobility 業務已停止，為前客戶"
    if S=="VSH" and "Ametherm" in Tg: r["狀態"]="待覆核"; r["備註"]="原句不完整，依據僅為例示清單"
    if S=="TBCH" and re.search("Nintendo|Sony",Tg): r["狀態"]="有條件/待完成"; r["備註"]="僅見於風險因素的假設性措辭，非實際往來"
    if S in("GCT","ITRI"): r["備註"]=(r["備註"]+" 註：選錯公司(GigaCloud/Itron)，與台股關聯低").strip()
    r["對象(歸併)"]=alias(r["對象"]); t=tw(r["對象"])
    r["對象市場"]="台灣" if t else "日本" if JP.search(r["對象"]) else ""; r["台股代號"]=t if re.fullmatch(r"\d{4}",t or "") else ""; r["台股簡稱"]=nm.get(t,"") if r["台股代號"] else (t if t else "")
    out.append(r)
cols=["來源公司","對象","對象(歸併)","對象市場","台股代號","台股簡稱","類別","關係類型","方向","狀態","文件","期間","申報日","原句","備註","來源網址"]
order=["供應鏈","股權併購","合作","董事兼任","其他","融資","訴訟","競爭"]
out.sort(key=lambda r:(r["來源公司"],order.index(r["類別"]),r["對象"]))
w=csv.DictWriter(open("美股_公司關聯表_106家.csv","w",newline="",encoding="utf-8-sig"),fieldnames=cols,extrasaction="ignore"); w.writeheader(); w.writerows(out)
print("rows",len(out),"noise dropped",drop); print(Counter(r["類別"] for r in out)); print(Counter(r["對象市場"] for r in out)); print(Counter(r["狀態"] for r in out))
twr=[r for r in out if r["對象市場"]=="台灣"]; print("TW by class",Counter(r["類別"] for r in twr))
# 反向索引
idx=defaultdict(list)
for r in twr:
    if r["類別"] in("供應鏈","股權併購","合作","董事兼任"): idx[(r["台股代號"],r["台股簡稱"] or r["對象(歸併)"])].append(r)
ri=[]
for (sid,n),L in idx.items():
    for r in L: ri.append(dict(台股代號=sid,台灣公司=n,被誰點名=r["來源公司"],對方稱其為=r["關係類型"],類別=r["類別"],狀態=r["狀態"],原文寫法=r["對象"],文件=r["文件"],期間=r["期間"],原句=r["原句"],備註=r["備註"],來源網址=r["來源網址"]))
ri.sort(key=lambda r:(r["台股代號"] or "zzzz",r["台灣公司"],r["被誰點名"]))
w=csv.DictWriter(open("台灣公司_被外國公司點名_反向索引.csv","w",newline="",encoding="utf-8-sig"),fieldnames=list(ri[0].keys())); w.writeheader(); w.writerows(ri)
print("反向索引",len(ri),"筆",len(idx),"家")
for (sid,n),L in sorted(idx.items(),key=lambda x:-len(x[1]))[:12]: print(sid,n,len(L),"|",", ".join(sorted({r["來源公司"]+":"+r["關係類型"] for r in L}))[:230])
