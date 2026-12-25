import json, os
BASE = "/tmp/claude-0/s/701532693709/scratchpad"
CAND = os.path.join(BASE, "cand")
OUT = os.path.join(BASE, "out")

def src(fname):
    with open(os.path.join(CAND, fname), encoding="utf-8") as f:
        return f.read()

def row(source, target, relation, direction, quote, fname, form, period, certainty):
    text = src(fname)
    assert quote in text, (fname, target, quote[:60])
    assert len(quote) <= 400, (target, len(quote))
    return {"source": source, "target": target, "relation": relation, "direction": direction,
            "quote": quote, "form": form, "period": period, "certainty": certainty}

K_META = "META_10-K_2025-12-31.txt"
Q_META_0630 = "META_10-Q_2026-06-30.txt"
Q_META_0930 = "META_10-Q_2026-09-30.txt"
K_TSLA = "TSLA_10-K_2025-12-31.txt"

meta = [
 row("META","Scale AI","investee","filer_owns",
     "Our non-marketable equity investments accounted for under the measurement alternative mostly consist of our minority investments in Scale AI for $ 13.80 billion, which was closed during 2025, and our investment in Jio Platforms Limited of $ 5.82 billion as of December 31, 2025. We do not have significant influence over these investees' operations.",
     K_META,"10-K","2025-12-31","stated"),
 row("META","Jio Platforms Limited","investee","filer_owns",
     "Our non-marketable equity investments accounted for under the measurement alternative mostly consist of our minority investments in Scale AI for $ 13.80 billion, which was closed during 2025, and our investment in Jio Platforms Limited of $ 5.82 billion as of December 31, 2025. We do not have significant influence over these investees' operations.",
     K_META,"10-K","2025-12-31","stated"),
 row("META","Within Unlimited","acquirer_of","filer_owns",
     "In addition, although we were able to successfully complete the acquisition after prevailing in federal court, the FTC sought to enjoin our proposed acquisition of Within Unlimited.",
     K_META,"10-K","2025-12-31","stated"),
 row("META","Giphy","acquirer_of","other",
     "For example, we completed our divestiture of Giphy in 2023 following the United Kingdom Competition and Markets Authority's order directing us to divest Giphy post-acquisition.",
     K_META,"10-K","2025-12-31","stated"),
 row("META","Manus","acquirer_of","other",
     "For example, we completed our divestiture of Manus in August 2026 following an order from China's National Development and Reform Commission ordering us to unwind the transaction, and we completed our divestiture of Giphy in 2023 following the United Kingdom Competition and Markets Authority's order directing us to divest Giphy post-acquisition.",
     Q_META_0930,"10-Q","2026-09-30","stated"),
 row("META","Entrepreneur Media","litigation_counterparty","other",
     "Beginning in November 2025, additional cases with similar claims were filed against us in the U.S. District Court for the Northern District of California ( Entrepreneur Media v. Meta Platforms, Inc., Carreyrou et al. v. Anthropic PBC, et al. and TED Entertainment, Inc. v. Meta Platforms, Inc .).",
     K_META,"10-K","2025-12-31","stated"),
 row("META","TED Entertainment, Inc.","litigation_counterparty","other",
     "Beginning in November 2025, additional cases with similar claims were filed against us in the U.S. District Court for the Northern District of California ( Entrepreneur Media v. Meta Platforms, Inc., Carreyrou et al. v. Anthropic PBC, et al. and TED Entertainment, Inc. v. Meta Platforms, Inc .).",
     K_META,"10-K","2025-12-31","stated"),
 row("META","Chicken Soup for the Soul LLC","litigation_counterparty","other",
     "Chicken Soup for the Soul LLC v. Meta Platforms, Inc., Beaulier v. Meta Platforms, Inc., Cognella, Inc. v. Meta Platforms, Inc., Elsevier Inc. et al. v. Meta Platforms, Inc. et al.",
     Q_META_0630,"10-Q","2026-06-30","stated"),
 row("META","Cognella, Inc.","litigation_counterparty","other",
     "Chicken Soup for the Soul LLC v. Meta Platforms, Inc., Beaulier v. Meta Platforms, Inc., Cognella, Inc. v. Meta Platforms, Inc., Elsevier Inc. et al. v. Meta Platforms, Inc. et al.",
     Q_META_0630,"10-Q","2026-06-30","stated"),
 row("META","Elsevier Inc.","litigation_counterparty","other",
     "Chicken Soup for the Soul LLC v. Meta Platforms, Inc., Beaulier v. Meta Platforms, Inc., Cognella, Inc. v. Meta Platforms, Inc., Elsevier Inc. et al. v. Meta Platforms, Inc. et al.",
     Q_META_0630,"10-Q","2026-06-30","stated"),
]

tsla_q = "Currently, we rely on suppliers such as Panasonic and Contemporary Amperex Technology Co. Limited (CATL) for these cells."
tsla = [
 row("TSLA","Panasonic","supplier","filer_buys_from", tsla_q, K_TSLA,"10-K","2025-12-31","stated"),
 row("TSLA","Contemporary Amperex Technology Co. Limited (CATL)","supplier","filer_buys_from", tsla_q, K_TSLA,"10-K","2025-12-31","stated"),
 row("TSLA","Samsung","foundry","filer_buys_from",
     "In 2025, we further expanded Cortex, our training cluster at Gigafactory Texas, and announced a new collaboration with Samsung to manufacture advanced semiconductors for AI inference and training in the U.S.",
     K_TSLA,"10-K","2025-12-31","stated"),
]

for tk, rows in (("META", meta), ("TSLA", tsla)):
    with open(os.path.join(OUT, f"{tk}.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(tk, len(rows))
