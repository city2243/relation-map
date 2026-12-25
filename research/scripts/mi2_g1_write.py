import json, sys
base = "/tmp/claude-0/s/701532693709/scratchpad"
recs = {}
with open(f"{base}/mi2_in/g1.jsonl", encoding="utf-8") as f:
    for line in f:
        r = json.loads(line)
        recs[r["id"]] = r

rows = [
    ("M0001", "Oyak Denizli", "investee", "completed_or_decided",
     "擬直接或間接增加對Oyak Denizli及Cimpor之持股"),
    ("M0001", "Cimpor Global Holdings B.V.", "share_seller", "completed_or_decided",
     "交易相對人：Cimpor Global Holdings B.V.（以下稱CGH）與公司之關係：關係人(向CGH取得Cimpor之股份)"),
    ("M0316", "雲川興業", "investee", "completed_or_decided",
     "本次交易宏碁將間接取得雲川興業100%股份"),
    ("M0316", "振樺電子股份有限公司", "investee", "completed_or_decided",
     "雲川興業持有振樺電子股份有限公司（8114）之100%特別股"),
    ("M1214", "保瑞生技", "divested", "completed_or_decided",
     "處分持有保瑞生技98.14%之全數股權"),
]

out, seen, errors = [], set(), []
for rid, target, rel, status, quote in rows:
    r = recs[rid]
    src = r["text"] + "\n" + r["title"]
    if target not in quote:
        errors.append(("target not in quote", rid, target)); continue
    if quote not in src:
        errors.append(("quote not substring", rid, target)); continue
    if len(quote) > 200:
        errors.append(("quote too long", rid, target)); continue
    key = (rid, target, rel)
    if key in seen:
        errors.append(("dup", rid, target)); continue
    seen.add(key)
    out.append({"id": rid, "target": target, "relation": rel, "status": status, "quote": quote})

with open(f"{base}/mi2_out/g1.jsonl", "w", encoding="utf-8") as f:
    for o in out:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")

print("written", len(out), "of", len(rows))
for e in errors:
    print("DROPPED", e)
