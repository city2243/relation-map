import json, sys
base = "/tmp/claude-0/s/701532693709/scratchpad"
src = f"{base}/mi2_in/g18.jsonl"
dst = f"{base}/mi2_out/g18.jsonl"

recs = {}
with open(src, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line:
            r = json.loads(line)
            recs[r["id"]] = r

rows = [
    {"id": "M1080", "target": "兆豐投信", "relation": "merger_party", "status": "completed_or_decided",
     "quote": "公告本公司子公司合庫投信擬與第一金投信、兆豐投信及華南永昌投信合併，並以第一金投信為存續公司。"},
    {"id": "M1080", "target": "華南永昌投信", "relation": "merger_party", "status": "completed_or_decided",
     "quote": "公告本公司子公司合庫投信擬與第一金投信、兆豐投信及華南永昌投信合併，並以第一金投信為存續公司。"},
    {"id": "M0236", "target": "Famous Rise International Limited", "relation": "investee", "status": "completed_or_decided",
     "quote": "代子公司 Foxconn Singapore Pte Ltd公告取得Famous Rise International Limited股份"},
    {"id": "M0239", "target": "Full Bonus International Limited", "relation": "investee", "status": "completed_or_decided",
     "quote": "代子公司eCMMS Precision Singapore Pte. Ltd.公告取得Full Bonus International Limited股份"},
]

ok, bad = [], []
seen = set()
for row in rows:
    r = recs[row["id"]]
    hay_ok = [row["quote"] in r["title"], row["quote"] in r["text"]]
    key = (row["id"], row["target"], row["relation"])
    if key in seen:
        bad.append((row, "dup")); continue
    seen.add(key)
    if len(row["quote"]) > 200:
        bad.append((row, "long")); continue
    if not row["target"] in row["quote"]:
        bad.append((row, "target not in quote")); continue
    if not any(hay_ok):
        bad.append((row, "quote not in title/text")); continue
    if any(row["target"] == a.split(" (")[0] for a in r["already"]):
        bad.append((row, "already listed")); continue
    ok.append(row)

with open(dst, "w", encoding="utf-8") as f:
    for row in ok:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

print("written", len(ok), "rows")
for b in bad:
    print("DROPPED", b[1], b[0]["id"], b[0]["target"])
