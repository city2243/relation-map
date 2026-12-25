import json, os

BASE = "/tmp/claude-0/s/701532693709/scratchpad"


def build(ticker, rows):
    cache = {}
    out, errs, seen = [], [], set()
    for r in rows:
        fn = r["file"]
        path = os.path.join(BASE, "cand", fn)
        if path not in cache:
            with open(path, encoding="utf-8") as f:
                cache[path] = f.read()
        txt = cache[path]
        q = r["quote"]
        if q not in txt:
            errs.append(("QUOTE NOT FOUND", fn, r["target"]))
            continue
        if len(q) > 400:
            errs.append(("LONG", fn, r["target"], len(q)))
            continue
        key = (r["target"], r["relation"])
        if key in seen:
            errs.append(("DUP", fn, r["target"], r["relation"]))
            continue
        seen.add(key)
        base = fn[:-4]
        t, form, period = base.split("_")
        assert t == ticker
        out.append({
            "source": ticker,
            "target": r["target"],
            "relation": r["relation"],
            "direction": r["direction"],
            "quote": q,
            "form": form,
            "period": period,
            "certainty": r["certainty"],
        })
    if errs:
        for e in errs:
            print("ERR", e)
        print("NOT WRITTEN, fix errors")
        return
    dest = os.path.join(BASE, "out", ticker + ".jsonl")
    with open(dest, "w", encoding="utf-8") as f:
        for o in out:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
    print("WROTE", len(out), dest)
