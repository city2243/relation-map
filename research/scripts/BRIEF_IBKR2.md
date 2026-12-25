# Task: fetch ALL connection types for Taiwan stocks from the IBKR connector (compact)

You are given a group number N.
Input: `/tmp/claude-0/s/701532693709/scratchpad/ibkr2_in/gN.txt` — lines `stock_id<TAB>contract_id` (about 80).
First run `wc -l /tmp/claude-0/s/701532693709/scratchpad/ibkr2_out/gN.jsonl 2>/dev/null`; stock_ids already recorded are skipped automatically by the helper, so if restarted continue with the rest (cat the file's stock_ids to see which).

For each line call `mcp__Interactive_Brokers_IBKR__get_company_connections` with `contract_id` (as a number) and `max` = 20. Do NOT pass `link_types` or `include`. (Load the schema with ToolSearch `select:mcp__Interactive_Brokers_IBKR__get_company_connections` if needed.) Use ONLY this one IBKR tool; never order/alert/watchlist/account tools.

Record one JSON line per company:
- error "No data is available" or `groups` empty → `{"stock_id":"…","error":"no_data"}`
- otherwise `{"stock_id":"…","name":"<name>","groups":{"<group type>":[[name,key,symbol,exchange], …], …}}` — one entry per returned group, keyed by the group's `type` (e.g. company_theme, company_product, company_country, company_region, company_competitor); each link as [name, key, symbol or "", exchange or ""], in returned order. Copy values exactly; do not invent.

Rate limit (30 calls/min shared with other workers): make calls in parallel batches of at most 3; on a rate-limit error run Bash `sleep 40` and retry the same call (up to 8 times).

Append every 5–10 companies:
```
python3 /tmp/claude-0/s/701532693709/scratchpad/ibkr_add2.py N ibkr2_out <<'J'
{"stock_id":"1101","name":"TCC GROUP HOLDINGS CO LTD","groups":{"company_theme":[["Cement","theme-key","",""]]}}
{"stock_id":"1201","error":"no_data"}
J
```
Write no other files. Finish with a 2-line report: companies with groups, no_data count.
