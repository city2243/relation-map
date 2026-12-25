# Task: fetch competitor links WITH descriptions from the IBKR connector, copied verbatim

You are given a part name P (e.g. p00).
Input: `/tmp/claude-0/s/701532693709/scratchpad/ibkr3_in/P` — lines `stock_id<TAB>contract_id<TAB>name`.
First check `/tmp/claude-0/s/701532693709/scratchpad/ibkr3_out/gP.jsonl` for stock_ids already recorded and skip them.

For each line call `mcp__Interactive_Brokers_IBKR__get_company_connections` with `contract_id` (number), `link_types` = ["company_competitor"], `include` = ["link_info"], `max` = 20. Use ONLY this IBKR tool.

Record one JSON line per company: `{"stock_id":"…","name":"…","links":[{"competitor":"<name>","key":"<key>","symbol":"…","exchange":"…","rank":<1-based order>,"description":"<description text copied VERBATIM, complete, no paraphrase, no truncation>","evidence":"<any evidence/source text returned for the link, verbatim, or \"\">"}, …]}`; on error or empty groups `{"stock_id":"…","error":"no_data"}`.
Accuracy matters more than speed: copy every character of each description exactly. Process ONE company per tool call and record it immediately before moving on.

Rate limit (30 calls/min shared): on a rate-limit error run Bash `sleep 40` and retry (up to 8 times).

Append after each company:
```
python3 /tmp/claude-0/s/701532693709/scratchpad/ibkr_add2.py P ibkr3_out <<'J'
{"stock_id":"2330","name":"…","links":[{"competitor":"…","key":"…","symbol":"…","exchange":"…","rank":1,"description":"…","evidence":""}]}
J
```
Write no other files. Finish with a 2-line report: companies recorded, total links.
