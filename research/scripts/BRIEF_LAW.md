# Task: extract litigation counterparties from Taiwan announcement titles

You are given K. Input `/tmp/claude-0/s/701532693709/scratchpad/law_in/lK.txt`: tab-separated `idx, stock_id, company short name, date, title` (titles are official material-information announcement headlines about lawsuits; whitespace removed).

For each line where the title names a specific ORGANISATION as the opposing party (or co-party) of the announcing company or its named subsidiary in a lawsuit, arbitration, injunction, patent dispute or settlement, append one JSON line per counterparty to `/tmp/claude-0/s/701532693709/scratchpad/law_out/lK.jsonl`:
`{"idx":<idx>,"cp":"<counterparty name exactly as written in the title>","type":"<訴訟|仲裁|專利|和解|假處分|其他>","role":"<原告|被告|不明>","via":"<named subsidiary that is the actual party, or empty>"}`

- role = role of the announcing company (or its subsidiary): 原告 if it sues/files against cp, 被告 if cp sues it, 不明 otherwise.
- cp must be a substring of the title (copy it exactly). Organisations only: companies, banks, funds, foundations, 投資人保護中心 (write it as it appears). 
- SKIP natural persons entirely (never output a person's name), courts, prosecutors' offices, regulators acting as regulator (金管會、公平會 fines), and titles with no named opposing organisation. The announcing company's own subsidiaries are not counterparties (put a subsidiary in `via` if it is the actual litigant).
- No output line for titles without a counterparty.

Work through the whole file in order. Write only that output file (helper scripts may go in law_out). Final report, 2 lines: titles read, counterparties recorded.
