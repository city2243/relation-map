# Task: extract company-to-company relationships from SEC filing excerpts

Input: text files in /tmp/claude-0/s/701532693709/scratchpad/cand4/ named {TICKER}_{FORM}_{PERIOD}.txt.
Each file: 2 header lines (ticker/form/period/filed, source URL), then pre-filtered paragraphs from that filing separated by blank lines.

For each ticker assigned to you, read ALL of its files (one annual report: 10-K, 20-F or 40-F; use Read with offset/limit if a file is long — read every line) and write one output file
/tmp/claude-0/s/701532693709/scratchpad/out4/{TICKER}.jsonl — one JSON object per line:

{"source":"<TICKER of filer>","target":"<named counterparty exactly as written>","relation":"<type>","direction":"<filer_buys_from|filer_sells_to|filer_owns|owned_by|peer|other>","quote":"<verbatim sentence(s) copied from the file, max 400 chars>","form":"10-K, 20-F or 40-F as in the header","period":"<period from header>","certainty":"<stated|conditional>"}

relation must be one of: supplier, foundry, assembly_test_packaging, contract_manufacturer, component_supplier, customer, distributor, licensor, licensee, partner, joint_venture, investee, subsidiary, acquirer_of, acquired_by, lender_or_financing, litigation_counterparty, competitor, other.

Rules:
- Only record relationships where a SPECIFIC NAMED company (not "a customer", not "Customer A", not a country or government) is tied to the filer by the text. Skip generic risk boilerplate with no named counterparty.
- quote must be copied character-for-character from the input file (it will be machine-checked as an exact substring). Do not paraphrase, do not join distant sentences, do not fix typos.
- One row per (target, relation). If the same fact repeats across the 10-K and 10-Qs, keep only the 10-K row (or the earliest file where it appears). A 10-Q row is only worth adding if it states something new.
- certainty = "conditional" for planned/pending/expected/proposed items (e.g. a pending acquisition, an announced future agreement); "stated" for existing facts.
- competitor rows: include only if the text names the company as a competitor; no cap.
- Use nothing from your own knowledge. If the text does not say it, it is not a row.
- Write the file with the Write tool (or a python heredoc). Valid JSON per line, UTF-8.

When done, reply with only: per ticker, the number of rows written and one line on anything odd (e.g. file had no named counterparties).

- Board seats: if the text says a director/officer of the filer also serves as director/officer of another NAMED company, record it with relation "other" and start the quote at that sentence.
- Do not record auditors, transfer agents, trustees or depositaries.
- Write your own helper scripts under a unique name; do not edit scripts written by others.
