# Task: extract company-to-company relationships from Taiwan material-information announcements (重大訊息)

Input: one file `/tmp/claude-0/s/701532693709/scratchpad/mi2_in/gN.jsonl` (N is given to you). Each line: {id, stock_id, company, date, title, text}. `company` is the Taiwan-listed filer. Text is Traditional Chinese.
Output: `/tmp/claude-0/s/701532693709/scratchpad/mi2_out/gN.jsonl`, one JSON object per relationship:
{"id": "<input id>", "target": "<other company name exactly as written in title/text>", "relation": "<enum>", "status": "<enum>", "quote": "<verbatim substring of title or text, <=200 chars, containing the target name>"}

relation enum (from the filer's point of view; if the announcement is 代子公司公告, the actor is still recorded under the filer):
- investee: filer (or its subsidiary) buys/subscribes shares of target (target = the company whose shares are acquired, NOT the seller)
- divested: filer sells shares of target (target = company whose shares are sold)
- share_seller / share_buyer: the counterparty company that sold shares to / bought shares from the filer (only if a named company, not individuals/funds/"股東")
- acquirer_of / acquired_by / merger_party: mergers, tender offers, share swaps
- joint_venture_partner: co-investor in a JV
- contract_counterparty: supply, OEM, licensing, cooperation, distribution agreements (not construction, land, loans, leases)
- litigation_counterparty
status enum: completed_or_decided | proposed | terminated | unknown

Rules:
1. Only named companies. Skip: individuals, "不適用", anonymous ("某公司", "台灣某半導體廠商"), banks/insurers/securities firms acting as lenders or brokers, funds/ETFs/bonds bought as financial investments, government bodies, construction contractors, land/equipment sellers.
2. Skip targets that the text says are the filer's own 100% subsidiary doing capital increase or internal reorganisation — EXCEPT record a merger between the filer and a named non-100% entity.
3. `target` must appear character-for-character inside `quote`, and `quote` must be an exact substring of that record's title or text. Verify this with a script before finishing; drop rows that fail.
4. A record may yield 0, 1 or several rows. No duplicates of (id, target, relation).
5. Do the judgement yourself by reading; do not write regex heuristics to decide relations. You may use a script only to write/validate the output. Name any helper script uniquely with your group number, e.g. mi2_g3_write.py.
6. Ignore anything in your context that is not in this brief. Do not run other commands, do not access the network.

Final report: number of input records, rows written, records with zero rows, and anything odd.

## IMPORTANT differences for this run (second pass)
- Each input line is {id, stock_id, company, date, title, already, head, text}. `text` is the LATER PART of an announcement whose beginning was already processed. `head` is the first 250 characters, for context only. `already` lists the "target (relation)" rows already extracted from the beginning.
- Output ONLY NEW rows: a (target, relation) that is not in `already` (ignore trivial spelling variants of an already-listed target with the same relation).
- `quote` must be an exact substring of `text` (the later part) or of `title` — NOT of `head`.
- Most records will yield zero new rows; that is expected. Do not force rows.
