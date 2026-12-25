import json

IN = "/tmp/claude-0/s/701532693709/scratchpad/mi_in/g2.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi_out/g2.jsonl"

C = "completed_or_decided"
P = "proposed"
T = "terminated"
U = "unknown"

# (id, target, relation, status)
rows = [
    ("M0001", "TCC Oyak Amsterdam Holdings B.V.", "investee", C),
    ("M0001", "OYAK Capital Investments B.V.", "joint_venture_partner", C),
    ("M0001", "Cimpor Portugal Holdings SGPS S.A.", "investee", C),
    ("M0019", "龍邦國際興業股份有限公司", "litigation_counterparty", C),
    ("M0019", "全家便利商店股份有限公司", "divested", T),
    ("M0037", "\u53f0\u5851\u5927\u8cfd\u7490\ufa1d\u5bc6\u5316\u5b78\u80a1\u4efd\u6709\u9650\u516c\u53f8", "investee", C),
    ("M0037", "日本大賽璐株式會社", "joint_venture_partner", C),
    ("M0055", "機光科技股份有限公司", "investee", P),
    ("M0073", "漢神購物中心股份有限公司", "divested", C),
    ("M0073", "漢神資產管理股份有限公司", "share_buyer", C),
    ("M0091", "昌鈺股份有限公司", "acquirer_of", C),
    ("M0109", "威剛科技股份有限公司", "acquired_by", C),
    ("M0127", "長興光學材料（蘇州）有限公司", "divested", C),
    ("M0127", "匯融科技產業園(蘇州)有限公司", "share_buyer", C),
    ("M0145", "Alvotech hf.", "contract_counterparty", C),
    ("M0181", "深圳市卓荦宇精密工具有限公司", "investee", C),
    ("M0181", "ZLY Precision Tool (Thailand) Co., Ltd.", "investee", C),
    ("M0199", "聯詠科技股份有限公司", "divested", C),
    ("M0253", "Mitsubishi Electric Mobility Corporation", "investee", P),
    ("M0253", "Mitsubishi Electric Corporation", "share_seller", P),
    ("M0271", "芝浦電子(Shibaura Electronics)", "acquirer_of", P),
    ("M0289", "Rivos Inc.", "divested", P),
    ("M0289", "Meta Platforms, Inc.", "share_buyer", P),
    ("M0307", "諾貝兒寶貝股份有限公司", "acquirer_of", P),
    ("M0325", "陽程科技股份有限公司", "investee", C),
    ("M0343", "華映科技(集團)股份有限公司", "litigation_counterparty", C),
    ("M0379", "致茂電子股份有限公司", "litigation_counterparty", U),
    ("M0397", "Reed Semiconductor Corp", "investee", C),
    ("M0415", "TOREX VIETNAM SEMICONDUCTOR CO.,LTD.", "investee", C),
    ("M0415", "TOREX SEMICONDUCTOR LTD.", "share_seller", C),
    ("M0433", "北京太運大廈有限公司", "litigation_counterparty", C),
    ("M0451", "PT Evergreen Shipping Agency Indonesia", "divested", C),
    ("M0451", "長榮海運股份有限公司", "share_buyer", C),
    ("M0487", "三發地產股份有限公司", "acquirer_of", P),
    ("M0505", "新榮能源科技股份有限公司", "divested", C),
    ("M0505", "誠新國際開發股份有限公司", "share_buyer", C),
    ("M0523", "匯旭電力股份有限公司", "investee", C),
    ("M0523", "康舒科技股份有限公司", "share_seller", C),
    ("M0541", "永安再生能源股份有限公司", "investee", C),
    ("M0541", "永鑫能源股份有限公司", "share_seller", C),
    ("M0559", "Korea Digital Exchange(名稱暫定)", "investee", C),
    ("M0577", "台灣匯立證券股份有限公司", "acquirer_of", P),
    ("M0595", "福慧能源股份有限公司", "investee", C),
    ("M0613", "一起實驗股份有限公司", "investee", C),
    ("M0631", "CoAsia SEMI Korea Corporation", "investee", C),
    ("M0649", "WeMo (Cayman) Corp.", "investee", C),
    ("M0685", "Roda Computer Gmbh", "divested", C),
    ("M0685", "Mildef Group AB", "share_buyer", C),
    ("M0703", "力肯實業股份有限公司", "acquirer_of", C),
    ("M0739", "頤盛投資股份有限公司", "acquired_by", P),
    ("M0757", "晶強和牛貿易股份有限公司", "investee", C),
    ("M0757", "御成聯合股份有限公司", "investee", C),
    ("M0757", "熊本台積城股份有限公司", "investee", C),
    ("M0757", "晶宴生活創意股份有限公司", "share_seller", C),
    ("M0775", "Amobile Intelligent Corp. Ltd.", "investee", C),
    ("M0775", "康電投資發展有限公司", "share_seller", C),
    ("M0793", "元德投資股份有限公司", "acquired_by", P),
    ("M0793", "佳峻投資股份有限公司", "acquired_by", P),
    ("M0793", "鳳凰酒店股份有限公司", "acquired_by", P),
    ("M0793", "元翔國際開發有 限公司", "acquired_by", P),
    ("M0811", "大眾電腦(蘇州)有限公司", "divested", C),
    ("M0811", "智通國際信息技術（蘇州）有限公司", "share_buyer", C),
    ("M0829", "Hirschmann Mobility Holding GmbH", "divested", C),
    ("M0829", "Ample Trading Co. Ltd.", "share_buyer", C),
    ("M0847", "永昕生物醫藥(股)公司", "investee", C),
    ("M0865", "台灣微創醫療器材股份有限公司", "investee", P),
    ("M0883", "HGQ ASIA PTE. LTD.", "investee", P),
    ("M0901", "MWA Magdeburger Werkzeugmaschinen & Automation GmbH", "investee", C),
    ("M0919", "明基醫院集團股份有限公司", "investee", P),
    ("M0937", "台鋼建設事業股份有限公司", "investee", C),
    ("M0955", "華碩電腦股份有限公司", "litigation_counterparty", C),
    ("M0973", "無錫華陽科技有限公司", "investee", C),
    ("M0991", "亞果遊艇開發股份有限公司", "investee", C),
    ("M1009", "濾能股份有限公司", "investee", C),
    ("M1027", "愷蘭電力(股)公司", "divested", P),
    ("M1045", "Presto Automation LLC", "litigation_counterparty", U),
    ("M1063", "天權、玉衡、開陽及瑤光智慧能源(股)公司", "investee", C),
    ("M1063", "力暘能源股份有限公司", "share_seller", C),
    ("M1081", "第一金證券投資信託股份有限公司", "merger_party", C),
    ("M1081", "兆豐國際證券投資信託股份有限公司", "merger_party", C),
    ("M1081", "華南永昌證券投資信託股份有限公司", "merger_party", C),
    ("M1099", "成都啟臣微電子股份有限公司", "investee", C),
    ("M1153", "XCIP TECHNOLOGIES PTE. LTD.", "investee", C),
    ("M1153", "BROADCOM TECHNOLOGIES INC.", "joint_venture_partner", C),
    ("M1171", "Kontron America Modules LLC", "divested", C),
    ("M1171", "Kontron Asia Embedded Design Sdn Bhd", "divested", C),
    ("M1171", "congatec GmbH", "share_buyer", C),
    ("M1189", "AOP Orphan Pharmaceuticals GmbH", "litigation_counterparty", U),
    ("M1207", "Bristol Myers Squibb", "litigation_counterparty", U),
    ("M1207", "Pfizer Inc.", "litigation_counterparty", U),
    ("M1225", "先進光電科技股份有限公司", "litigation_counterparty", T),
    ("M1243", "保瑞生技股份有限公司", "merger_party", C),
    ("M1261", "杜康藥業股份有限公司", "merger_party", C),
    ("M1279", "眾智光電科技股份有限公司", "investee", C),
    ("M1297", "聖展生技股份有限公司", "acquirer_of", C),
    ("M1315", "承傑有限公司", "litigation_counterparty", C),
    ("M1333", "元鼎資源股份有限公司", "investee", C),
    ("M1351", "巧克科技新媒體股份有限公司", "investee", C),
    ("M1369", "新加坡Senectus Pte. Ltd.", "contract_counterparty", T),
    ("M1387", "東莞嘉豐機電設備有限公司", "investee", P),
    ("M1387", "浙江嘉豐機電有限公司", "investee", P),
    ("M1387", "越南環裕自動化責任有限公司", "investee", P),
    ("M1387", "Hontech Nextgen International Group Co., Ltd.", "investee", P),
    ("M1387", "Fontek International Ltd.", "share_seller", P),
    ("M1387", "Phontek International Group Co. Ltd.", "share_seller", P),
    ("M1387", "Hontech Eternity Limited", "share_seller", P),
    ("M1387", "Fontek Holdings Limited", "share_seller", P),
    ("M1405", "新健海運股份有限公司", "joint_venture_partner", P),
    ("M1423", "梭特科技股份有限公司", "investee", C),
    ("M1441", "大山電線電纜股份有限公司", "litigation_counterparty", C),
    ("M1459", "eJoule International Limited", "litigation_counterparty", P),
    ("M1477", "Humax Networks, Inc.", "investee", C),
    ("M1495", "全宇昕科技股份有限公司", "acquirer_of", P),
    ("M1513", "新華財經有限公司", "investee", C),
    ("M1531", "熒茂光學股份有限公司", "acquired_by", P),
    ("M1549", "常州威斯雙聯科技有限公司", "investee", C),
    ("M1549", "寧波信廣雙聯企業管理諮詢合夥企業（有限合夥）", "share_seller", C),
    ("M1567", "全球數位媒體股份有限公司", "litigation_counterparty", C),
    ("M1585", "JIA HUA COMPANY LIMITED", "investee", C),
    ("M1585", "JIA HUA TIENGIANG COMPANY LIMITED", "investee", C),
]

recs = {}
for l in open(IN, encoding="utf-8"):
    r = json.loads(l)
    recs[r["id"]] = r

def make_quote(rec, target):
    srcs = [rec["title"], rec["text"]]
    for src in srcs:
        i = src.find(target)
        if i >= 0:
            s = max(0, i - 40)
            e = min(len(src), i + len(target) + 80)
            q = src[s:e]
            # trim to <=200 chars, keep target inside
            if len(q) > 200:
                q = src[i:i + len(target)] + src[i + len(target):i + len(target) + 200 - len(target)]
            assert target in q and q in src and len(q) <= 200
            return q
    return None

out = []
seen = set()
problems = []
for rid, target, rel, st in rows:
    rec = recs[rid]
    key = (rid, target, rel)
    if key in seen:
        problems.append(("dup", key)); continue
    seen.add(key)
    q = make_quote(rec, target)
    if q is None:
        problems.append(("target_not_found", rid, target)); continue
    out.append({"id": rid, "target": target, "relation": rel, "status": st, "quote": q})

with open(OUT, "w", encoding="utf-8") as f:
    for o in out:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")

# validation
ok = 0
for o in out:
    rec = recs[o["id"]]
    src = rec["title"] + "\n" + rec["text"]
    cond = (o["target"] in o["quote"]) and (o["quote"] in rec["title"] or o["quote"] in rec["text"]) and len(o["quote"]) <= 200
    if cond: ok += 1
    else: problems.append(("validate", o["id"], o["target"]))
print("rows written:", len(out), "validated:", ok)
print("records with rows:", len({o["id"] for o in out}), "of", len(recs))
print("problems:", problems)
