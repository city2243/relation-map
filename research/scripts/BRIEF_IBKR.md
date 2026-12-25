# Task: fetch competitor lists for Taiwan stocks from the IBKR connector

You are given a group number N and a start delay D (minutes).

## Step 0 — start delay
If D > 0, first wait D minutes using Bash `sleep 590` (timeout 600000) repeated D/10 times. Do nothing else while waiting. This spreads load on a shared rate limit (30 calls/minute across all workers).

## Input
`/tmp/claude-0/s/701532693709/scratchpad/ibkr_in/gN.txt` — one company per line: `stock_id<TAB>Chinese short name<TAB>English short name`. About 60 lines.
First run `cat /tmp/claude-0/s/701532693709/scratchpad/ibkr_out/gN.jsonl 2>/dev/null | wc -l` — if you were restarted, companies already recorded there are skipped automatically by the helper; continue with the rest.

## For each company
1. Call `mcp__Interactive_Brokers_IBKR__search_contracts` with `query` = the stock_id (e.g. "3037"). (Load the tool schemas with ToolSearch `select:mcp__Interactive_Brokers_IBKR__search_contracts,mcp__Interactive_Brokers_IBKR__get_company_connections` if needed.)
2. Pick the result row where `symbol` equals the stock_id exactly AND `country_code` is "TW" AND `exchange` is not "CORPACT". If no such row: record `{"stock_id":"…","error":"no_contract"}` and move on. Do NOT search again by name.
3. Call `mcp__Interactive_Brokers_IBKR__get_company_connections` with `contract_id` = that row's `underlying_contract_id`, `link_types` = ["company_competitor"], `max` = 15. Do NOT pass `include`.
4. If it returns an error like "No data is available" or empty groups: record `{"stock_id":"…","contract_id":…,"error":"no_data"}`.
5. Otherwise record `{"stock_id":"…","contract_id":…,"name":"<name field>","links":[[name,symbol,exchange,key], …]}` in the order returned. Copy values exactly; use "" for a missing field.

Use ONLY those two IBKR tools. Never call any tool that creates orders, alerts, watchlists or screeners, and never account tools.

## Rate limits
If a call fails with a rate-limit message, run Bash `sleep 40`, then retry the same call (up to 6 times). Make calls in parallel batches of at most 4.

## Recording
Every 5–10 companies, append with the helper (one JSON object per line on stdin):
```
python3 /tmp/claude-0/s/701532693709/scratchpad/ibkr_add.py N <<'J'
{"stock_id":"3037","contract_id":39131336,"name":"UNIMICRON TECHNOLOGY CORP","links":[["IBIDEN CO LTD","4062","SMART","JP3148800000"]]}
{"stock_id":"9999","error":"no_contract"}
J
```
Do not write any other files. Do not invent data: only what the tools returned.

## Finish
Report in 3 lines: companies with links, no_contract count, no_data count. Nothing else.
