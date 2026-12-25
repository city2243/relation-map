import json, os, sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
CAND = os.path.join(BASE, "cand")
OUT = os.path.join(BASE, "out")

# (ticker, form, period, target, relation, direction, certainty, quote)
ROWS = [
    # ---------------- QCOM ----------------
    ("QCOM", "10-K", "2026-09-27", "Taiwan Semiconductor Manufacturing Company (TSMC)", "foundry", "filer_buys_from", "stated",
     "The primary foundry suppliers for our various digital, analog/mixed-signal, RF and PM integrated circuits include Taiwan Semiconductor Manufacturing Company (TSMC), Samsung Electronics and GlobalFoundries."),
    ("QCOM", "10-K", "2026-09-27", "Samsung Electronics", "foundry", "filer_buys_from", "stated",
     "The primary foundry suppliers for our various digital, analog/mixed-signal, RF and PM integrated circuits include Taiwan Semiconductor Manufacturing Company (TSMC), Samsung Electronics and GlobalFoundries."),
    ("QCOM", "10-K", "2026-09-27", "GlobalFoundries", "foundry", "filer_buys_from", "stated",
     "The primary foundry suppliers for our various digital, analog/mixed-signal, RF and PM integrated circuits include Taiwan Semiconductor Manufacturing Company (TSMC), Samsung Electronics and GlobalFoundries."),
    ("QCOM", "10-K", "2026-09-27", "Micron Technology", "component_supplier", "filer_buys_from", "stated",
     "We primarily purchase memory components for certain of our products (including automotive) from Micron Technology and Samsung Electronics."),
    ("QCOM", "10-K", "2026-09-27", "Samsung Electronics", "component_supplier", "filer_buys_from", "stated",
     "We primarily purchase memory components for certain of our products (including automotive) from Micron Technology and Samsung Electronics."),
    ("QCOM", "10-K", "2026-09-27", "Amkor Technology", "assembly_test_packaging", "filer_buys_from", "stated",
     "Our primary semiconductor assembly and test suppliers are Amkor Technology, Advanced Semiconductor Engineering, Siliconware Precision Industries and STATS ChipPAC."),
    ("QCOM", "10-K", "2026-09-27", "Advanced Semiconductor Engineering", "assembly_test_packaging", "filer_buys_from", "stated",
     "Our primary semiconductor assembly and test suppliers are Amkor Technology, Advanced Semiconductor Engineering, Siliconware Precision Industries and STATS ChipPAC."),
    ("QCOM", "10-K", "2026-09-27", "Siliconware Precision Industries", "assembly_test_packaging", "filer_buys_from", "stated",
     "Our primary semiconductor assembly and test suppliers are Amkor Technology, Advanced Semiconductor Engineering, Siliconware Precision Industries and STATS ChipPAC."),
    ("QCOM", "10-K", "2026-09-27", "STATS ChipPAC", "assembly_test_packaging", "filer_buys_from", "stated",
     "Our primary semiconductor assembly and test suppliers are Amkor Technology, Advanced Semiconductor Engineering, Siliconware Precision Industries and STATS ChipPAC."),
    ("QCOM", "10-K", "2026-09-27", "Apple", "customer", "filer_sells_to", "stated",
     "In fiscal 2026, revenues from Apple and Samsung each comprised 10% or more of our consolidated revenues."),
    ("QCOM", "10-K", "2026-09-27", "Samsung", "customer", "filer_sells_to", "stated",
     "In fiscal 2026, revenues from Apple and Samsung each comprised 10% or more of our consolidated revenues."),
    ("QCOM", "10-K", "2026-09-27", "Xiaomi", "customer", "filer_sells_to", "stated",
     "Certain of our largest mobile handset customers (for example, Samsung and Xiaomi) have developed their own integrated circuit products, which they have in the past used, and/or currently use, in certain of their devices."),
    ("QCOM", "10-K", "2026-09-27", "Apple", "licensee", "filer_sells_to", "stated",
     "Our patent license agreements with key OEMs are generally long-term, with terms now expiring at varying dates between fiscal 2030 and 2033 , reflecting several recent long-term renewals including with Apple."),
    ("QCOM", "10-Q", "2025-12-28", "Huawei", "customer", "filer_sells_to", "stated",
     "For example, in May 2024, the U.S. Department of Commerce revoked the export license under which we previously sold 4G and certain other integrated circuit products to Huawei, which is one of the largest smartphone OEMs in China."),
    ("QCOM", "10-K", "2026-09-27", "Arm", "licensor", "filer_buys_from", "stated",
     "In addition, we license for use in our products certain technologies and intellectual property from Arm, such as the Arm instruction set architecture."),
    ("QCOM", "10-K", "2026-09-27", "Arm", "competitor", "peer", "stated",
     "Arm has recently become a supplier of integrated circuit products, putting itself in direct competition with its licensees."),
    ("QCOM", "10-K", "2026-09-27", "Arm Ltd.", "litigation_counterparty", "other", "stated",
     "Arm Ltd. filed a complaint against us and our subsidiaries, Qualcomm Technologies, Inc. and NuVia, Inc. (Nuvia)"),
    ("QCOM", "10-Q", "2025-12-28", "Broadcom", "competitor", "peer", "stated",
     "Examples (some of which are strategic partners of ours in other areas) include Broadcom, HiSilicon, MediaTek, Mobileye, Nvidia, NXP Semiconductors, Qorvo, Samsung, Skyworks, Texas Instruments and UNISOC."),
    ("QCOM", "10-Q", "2025-12-28", "HiSilicon", "competitor", "peer", "stated",
     "Examples (some of which are strategic partners of ours in other areas) include Broadcom, HiSilicon, MediaTek, Mobileye, Nvidia, NXP Semiconductors, Qorvo, Samsung, Skyworks, Texas Instruments and UNISOC."),
    ("QCOM", "10-Q", "2025-12-28", "MediaTek", "competitor", "peer", "stated",
     "Examples (some of which are strategic partners of ours in other areas) include Broadcom, HiSilicon, MediaTek, Mobileye, Nvidia, NXP Semiconductors, Qorvo, Samsung, Skyworks, Texas Instruments and UNISOC."),
    ("QCOM", "10-Q", "2025-12-28", "Mobileye", "competitor", "peer", "stated",
     "Examples (some of which are strategic partners of ours in other areas) include Broadcom, HiSilicon, MediaTek, Mobileye, Nvidia, NXP Semiconductors, Qorvo, Samsung, Skyworks, Texas Instruments and UNISOC."),
    ("QCOM", "10-Q", "2025-12-28", "Nvidia", "competitor", "peer", "stated",
     "Examples (some of which are strategic partners of ours in other areas) include Broadcom, HiSilicon, MediaTek, Mobileye, Nvidia, NXP Semiconductors, Qorvo, Samsung, Skyworks, Texas Instruments and UNISOC."),
    ("QCOM", "10-Q", "2025-12-28", "NXP Semiconductors", "competitor", "peer", "stated",
     "Examples (some of which are strategic partners of ours in other areas) include Broadcom, HiSilicon, MediaTek, Mobileye, Nvidia, NXP Semiconductors, Qorvo, Samsung, Skyworks, Texas Instruments and UNISOC."),
    ("QCOM", "10-Q", "2025-12-28", "Qorvo", "competitor", "peer", "stated",
     "Examples (some of which are strategic partners of ours in other areas) include Broadcom, HiSilicon, MediaTek, Mobileye, Nvidia, NXP Semiconductors, Qorvo, Samsung, Skyworks, Texas Instruments and UNISOC."),
    ("QCOM", "10-Q", "2025-12-28", "Samsung", "competitor", "peer", "stated",
     "Examples (some of which are strategic partners of ours in other areas) include Broadcom, HiSilicon, MediaTek, Mobileye, Nvidia, NXP Semiconductors, Qorvo, Samsung, Skyworks, Texas Instruments and UNISOC."),
    ("QCOM", "10-Q", "2025-12-28", "Skyworks", "competitor", "peer", "stated",
     "Examples (some of which are strategic partners of ours in other areas) include Broadcom, HiSilicon, MediaTek, Mobileye, Nvidia, NXP Semiconductors, Qorvo, Samsung, Skyworks, Texas Instruments and UNISOC."),
    ("QCOM", "10-Q", "2025-12-28", "Texas Instruments", "competitor", "peer", "stated",
     "Examples (some of which are strategic partners of ours in other areas) include Broadcom, HiSilicon, MediaTek, Mobileye, Nvidia, NXP Semiconductors, Qorvo, Samsung, Skyworks, Texas Instruments and UNISOC."),
    ("QCOM", "10-Q", "2025-12-28", "UNISOC", "competitor", "peer", "stated",
     "Examples (some of which are strategic partners of ours in other areas) include Broadcom, HiSilicon, MediaTek, Mobileye, Nvidia, NXP Semiconductors, Qorvo, Samsung, Skyworks, Texas Instruments and UNISOC."),
    ("QCOM", "10-K", "2026-09-27", "Qualcomm Technologies, Inc.", "subsidiary", "filer_owns", "stated",
     "Substantially all of our products and services businesses, including QCT, and substantially all of our engineering and research and development functions, are operated by Qualcomm Technologies, Inc. (QTI), a subsidiary of QUALCOMM Incorporated, and QTI’s subsidiaries."),
    ("QCOM", "10-K", "2026-09-27", "NuVia, Inc.", "subsidiary", "filer_owns", "stated",
     "Arm Ltd. filed a complaint against us and our subsidiaries, Qualcomm Technologies, Inc. and NuVia, Inc. (Nuvia)"),
    ("QCOM", "10-K", "2026-09-27", "Aqua ExchangeCo ULC", "subsidiary", "filer_owns", "stated",
     "In connection with the acquisition, we issued Exchangeable Shares of Aqua ExchangeCo ULC, an indirect, wholly-owned subsidiary of QUALCOMM Incorporated"),
    ("QCOM", "10-K", "2026-09-27", "Alphawave IP Group plc", "acquirer_of", "filer_owns", "stated",
     "On December 18, 2025 (the Alphawave Closing Date), we completed the acquisition of Alphawave IP Group plc (Alphawave) for an accounting purchase price of $ 2.3 billion"),
    ("QCOM", "10-K", "2026-09-27", "Modular Inc", "acquirer_of", "filer_owns", "stated",
     "On July 28, 2026 (the Modular Closing Date), we completed the acquisition of Modular Inc (Modular)"),

    # ---------------- MSFT ----------------
    ("MSFT", "10-K", "2026-06-30", "OpenAI", "partner", "peer", "stated",
     "We have a long-term strategic partnership with OpenAI which was originally established in 2019."),
    ("MSFT", "10-K", "2026-06-30", "OpenAI", "investee", "filer_owns", "stated",
     "We have an investment accounted for under the equity method that represents an approximate 25 % interest on an as-converted basis."),
    ("MSFT", "10-K", "2026-06-30", "OpenAI", "customer", "filer_sells_to", "stated",
     "For fiscal year 2026, we recorded revenue from commercial arrangements with OpenAI, inclusive of revenue-sharing payments, of $ 24.1 billion"),
    ("MSFT", "10-K", "2026-06-30", "OpenAI", "licensee", "filer_buys_from", "stated",
     "We hold rights to OpenAI’s intellectual property, including models and infrastructure, for integration into our products."),
    ("MSFT", "10-K", "2026-06-30", "Activision Blizzard, Inc.", "acquirer_of", "filer_owns", "stated",
     "On October 13, 2023 , we completed our acquisition of Activision Blizzard, Inc. (“Activision Blizzard”) for a total purchase price of $ 75.4 billion"),

    # ---------------- GOOGL ----------------
    ("GOOGL", "10-Q", "2026-03-31", "Wiz", "acquirer_of", "filer_owns", "stated",
     "On March 11, 2026, we completed our acquisition of Wiz for $ 29.5 billion"),
    ("GOOGL", "10-Q", "2026-06-30", "PriceRunner", "litigation_counterparty", "other", "stated",
     "the Stockholm Patent and Market Court issued a decision against Google in a private action brought by PriceRunner (a subsidiary of Klarna)"),
    ("GOOGL", "10-Q", "2026-09-30", "Crux AI", "joint_venture", "peer", "stated",
     "In the third quarter of 2026, the venture was formally announced as Crux AI, and we entered into a multi-year commercial agreement with the venture which constitutes a related party transaction."),
    ("GOOGL", "10-Q", "2026-09-30", "Crux AI", "customer", "filer_sells_to", "stated",
     "Our revenue backlog as of September 30, 2026 included $ 16.8 billion associated with a multi-year commercial agreement with Crux AI, an unconsolidated equity method joint venture and a related party."),
    ("GOOGL", "10-Q", "2026-09-30", "Blackstone Inc.", "joint_venture", "peer", "stated",
     "In May 2026, we entered into an agreement with Blackstone Inc."),
    ("GOOGL", "10-K", "2025-12-31", "Google LLC", "subsidiary", "filer_owns", "stated",
     "Google LLC, a subsidiary of Alphabet, filed notifications with the Russian Federal Security Service (FSB) pursuant to Russian encryption control requirements, which must be complied with prior to the import of covered items."),

    # ---------------- AMZN ----------------
    ("AMZN", "10-K", "2025-12-31", "Anthropic, PBC", "investee", "filer_owns", "stated",
     "investments in convertible notes from Anthropic, PBC (“Anthropic”), including $2.7 billion we invested in 2025"),
    ("AMZN", "10-K", "2025-12-31", "Rivian", "investee", "filer_owns", "stated",
     "which include our equity investment in Rivian, represent $5.0 billion of our investments as of December 31, 2025"),
    ("AMZN", "10-Q", "2026-03-31", "OpenAI", "investee", "filer_owns", "stated",
     "In Q1 2026, we invested $ 15.0 billion in Series C Preferred Stock of OpenAI"),
    ("AMZN", "10-Q", "2026-03-31", "OpenAI", "customer", "filer_sells_to", "stated",
     "Additionally, in Q1 2026, we and an affiliate of OpenAI entered into (i) a commercial arrangement primarily for the provision of AWS cloud services"),
    ("AMZN", "10-Q", "2026-03-31", "OpenAI", "partner", "peer", "stated",
     "(ii) a joint collaboration agreement pursuant to which certain services using OpenAI models will be made available to the Company and on AWS"),
    ("AMZN", "10-Q", "2026-03-31", "Globalstar, Inc.", "acquirer_of", "filer_owns", "conditional",
     "On April 13, 2026, Amazon entered into a definitive merger agreement to acquire Globalstar, Inc."),
    ("AMZN", "10-Q", "2026-03-31", "Apple Inc.", "customer", "filer_sells_to", "conditional",
     "On the date of the merger agreement, we also entered into agreements with Apple Inc. (“Apple”), Globalstar’s largest customer, to provide certain services after the acquisition"),
]

TICKERS = {"QCOM", "MSFT", "GOOGL", "AMZN"}
VALID_REL = {"supplier", "foundry", "assembly_test_packaging", "contract_manufacturer", "component_supplier",
             "customer", "distributor", "licensor", "licensee", "partner", "joint_venture", "investee",
             "subsidiary", "acquirer_of", "acquired_by", "lender_or_financing", "litigation_counterparty",
             "competitor", "other"}
VALID_DIR = {"filer_buys_from", "filer_sells_to", "filer_owns", "owned_by", "peer", "other"}

file_cache = {}
errors = []
by_ticker = {t: [] for t in TICKERS}
seen = set()

for (tic, form, period, target, rel, direc, cert, quote) in ROWS:
    fn = f"{tic}_{form}_{period}.txt"
    path = os.path.join(CAND, fn)
    if path not in file_cache:
        with open(path, encoding="utf-8") as f:
            file_cache[path] = f.read()
    if quote not in file_cache[path]:
        errors.append(f"NOT SUBSTRING: {fn} :: {target} :: {quote[:80]}")
    if len(quote) > 400:
        errors.append(f"TOO LONG: {target} {len(quote)}")
    assert rel in VALID_REL, rel
    assert direc in VALID_DIR, direc
    key = (tic, target, rel)
    if key in seen:
        errors.append(f"DUPLICATE (target,relation): {key}")
    seen.add(key)
    by_ticker[tic].append({
        "source": tic,
        "target": target,
        "relation": rel,
        "direction": direc,
        "quote": quote,
        "form": form,
        "period": period,
        "certainty": cert,
    })

if errors:
    print("\n".join(errors))
    sys.exit(1)

os.makedirs(OUT, exist_ok=True)
for tic in sorted(TICKERS):
    rows = by_ticker[tic]
    comp = sum(1 for r in rows if r["relation"] == "competitor")
    assert comp <= 15, (tic, comp)
    path = os.path.join(OUT, f"{tic}.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(tic, len(rows), "rows ->", path)
print("ALL QUOTES VERIFIED AS EXACT SUBSTRINGS")
