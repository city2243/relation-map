# Task: classify entity names (Taiwan equity-research wikilinks)

You are given K. Input `/tmp/claude-0/s/701532693709/scratchpad/tv_in/eK.txt`: one name per line (about 455). Each name appeared as a customer/supplier wikilink in Taiwan stock research notes.

For EVERY line output one JSON line to `/tmp/claude-0/s/701532693709/scratchpad/tv_out/eK.jsonl`:
`{"ent":"<exact input string>","kind":"<kind>","canon":"<canonical name>","tw":"<Taiwan stock code or empty>","mkt":"<market>"}`

- kind: `company` (a specific company, corporate group, brand owned by one company, bank, insurer, retailer), `gov` (government body, state utility, public agency, exchange, school, military, non-profit), or `other` (technology, material, product category, industry, standard, generic term, acronym like ODM/PCB/ADAS/EPC, product model such as CFM56 or Jetson, place, or anything malformed).
- canon: for company/gov, the commonly used company name (e.g. "AWS"→"Amazon", "Microsoft Azure"→"Microsoft", "Nvidia"→"NVIDIA", "WD"→"Western Digital", "台灣水泥"→"台泥", "adidas"→"Adidas", brand → owning company only when you are sure; otherwise keep the name as is). For `other` use "".
- tw: ONLY if the entity itself is a company currently listed on TWSE/TPEx/Emerging in Taiwan and you are confident of its 4-digit code (e.g. 台灣水泥→1101, 南亞塑膠→1303, 世界先進→5347, 中華汽車→2204). If unsure, leave "". Never guess. Unlisted/delisted (中油, 矽品, 家樂福) → "".
- mkt: `台` listed in Taiwan, `美` US-listed, `日` Japan-listed, `中` China/HK, `韓`, `歐`, `其他`, or "" if unknown/unlisted/other.

Rules: do not skip lines; keep `ent` byte-identical to the input (use a Python script that reads the file and writes your decisions keyed by line index to avoid typos). Work in batches of ~100. Write only that output file (plus temporary helper scripts in the same tv_out folder). Final report: counts by kind, 2 lines.
