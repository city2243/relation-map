import json, os, re, sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
IN = os.path.join(BASE, "cand4")
OUT = os.path.join(BASE, "out4")

def win(text, name, anchor=None):
    base = 0
    if anchor:
        base = text.find(anchor)
        if base < 0:
            raise SystemExit("anchor missing: " + anchor)
    idx = text.find(name, base)
    if idx < 0:
        raise SystemExit("name missing: " + name)
    ls = text.rfind("\n", 0, idx) + 1
    le = text.find("\n", idx)
    le = len(text) if le < 0 else le
    start = max(ls, idx - 150)
    if start > ls:
        sp = text.find(" ", start)
        start = sp + 1 if sp != -1 else start
    end = min(le, start + 400)
    if end < le:
        sp = text.rfind(" ", start, end)
        end = sp if sp > start else end
    w = text[start:end]
    if name not in w or len(w) > 400:
        raise SystemExit("bad window for " + name)
    return w

# ---------------- CRSR ----------------
Q_AMZ = "In 2025, 2024 and 2023, e-retailer Amazon accounted for more than 10% of our net revenue, at 27.4%, 30.9%, and 30.7%, respectively."
Q_BBY = "In our retail channel, we distribute our products either directly to the retailer, such as Amazon and Best Buy, or through distributors."
Q_WMT = "We currently ship to 74 countries across six continents, with our products being sold at leading retailers including Amazon, Best Buy and Walmart."
Q_DRAM = "We use DRAM ICs produced by Samsung, Micron and Hynix in our DRAM modules."
Q_IND = "In addition, our marketing personnel regularly meets with other key industry suppliers such as NVIDIA, Intel, AMD and game publishers in order to ensure that our product development efforts appropriately address the needs of their new products and to discuss trends and changes in the computer technology market."
Q_APA = "On September 13, 2024, one of our subsidiaries, Corsair GmbH (“GmbH”) executed an Asset Purchase Agreement (“APA”) to purchase the business (the “Fanatec Business”) of Endor AG (“Endor”), which includes certain assets and all the personnel of Endor, as well as the equity interests of certain of Endor’s subsidiaries."
Q_BRIDGE = "Prior to the Fanatec acquisition, another of our subsidiaries, Corsair Components Ltd (“CCL”), entered into a Bridge Loan Agreement (“Bridge Loan”) in May 2024 and a Debtor-In-Possession Loan Agreement (“DIP Loan”) in September 2024 with Endor to provide short-term financing for Endor's operations in connection with our intent to acquire the Fanatec Business through a German restructuring process."

CRSR = [
    ("Amazon", "customer", "filer_sells_to", "stated", Q_AMZ),
    ("Best Buy", "customer", "filer_sells_to", "stated", Q_BBY),
    ("Walmart", "customer", "filer_sells_to", "stated", Q_WMT),
    ("Samsung", "component_supplier", "filer_buys_from", "stated", Q_DRAM),
    ("Micron", "component_supplier", "filer_buys_from", "stated", Q_DRAM),
    ("Hynix", "component_supplier", "filer_buys_from", "stated", Q_DRAM),
    ("NVIDIA", "supplier", "filer_buys_from", "stated", Q_IND),
    ("Intel", "supplier", "filer_buys_from", "stated", Q_IND),
    ("AMD", "supplier", "filer_buys_from", "stated", Q_IND),
    ("Corsair GmbH", "subsidiary", "filer_owns", "stated", Q_APA),
    ("Corsair Components Ltd", "subsidiary", "filer_owns", "stated", Q_BRIDGE),
    ("Endor AG", "acquirer_of", "other", "stated", Q_APA),
    ("Endor AG", "lender_or_financing", "other", "stated", Q_BRIDGE),
]

# ---------------- MEI ----------------
Q_ALIX_FEE = "In fiscal 2026, fiscal 2025 and fiscal 2024 , the Company recognized zero , $ 9.8 million, and $ 1.4 million, respectively, of expense in selling and administrative expenses for consulting services provided by AlixPartners."
Q_ALIX_BOARD = "The Company’s former Interim Chief Financial Officer, David Rawden, is a director of AlixPartners."

MEI = [
    ("AlixPartners", "supplier", "filer_buys_from", "stated", Q_ALIX_FEE),
    ("AlixPartners", "other", "other", "stated", Q_ALIX_BOARD),
]

# ---------------- BHE ----------------
Q_COMP = "Our primary competitors include Celestica Inc., Flex Ltd., Jabil Inc., Kimball Electronics Inc., Plexus Corporation, and Sanmina Corporation."
Q_CS = "On December 31, 2025, the Company’s subsidiaries Benchmark Electronics Phoenix, Inc. and Benchmark electronics Tijuana S. de R.L. C.V. (“Claimants”) commenced an arbitration action against CommScope Holding Company, Inc., CommScope, Inc., CommScope, LLC, ARRIS Technology, Inc. and their affiliated entities (“Respondents”)."
Q_BOA = "Second Amended and Restated Credit Agreement, dated June 27, 2025, by and among Benchmark Electronics, Inc., certain of its subsidiaries, the lenders party thereto and Bank of America, N.A., as Administrative Agent, Swingline Lender and an L/C Issuer"

BHE = [
    ("Celestica Inc.", "competitor", "peer", "stated", Q_COMP),
    ("Flex Ltd.", "competitor", "peer", "stated", Q_COMP),
    ("Jabil Inc.", "competitor", "peer", "stated", Q_COMP),
    ("Kimball Electronics Inc.", "competitor", "peer", "stated", Q_COMP),
    ("Plexus Corporation", "competitor", "peer", "stated", Q_COMP),
    ("Sanmina Corporation", "competitor", "peer", "stated", Q_COMP),
    ("Benchmark Electronics de Mexico S. de R.L. de C.V.", "subsidiary", "filer_owns", "stated",
     "our Guadalajara subsidiary Benchmark Electronics de Mexico S. de R.L. de C.V. (Benchmark Guadalajara)"),
    ("Benchmark Electronics Phoenix, Inc.", "subsidiary", "filer_owns", "stated", Q_CS),
    ("Benchmark electronics Tijuana S. de R.L. C.V.", "subsidiary", "filer_owns", "stated", Q_CS),
    ("CommScope Holding Company, Inc.", "litigation_counterparty", "other", "stated", Q_CS),
    ("CommScope, Inc.", "litigation_counterparty", "other", "stated", Q_CS),
    ("CommScope, LLC", "litigation_counterparty", "other", "stated", Q_CS),
    ("ARRIS Technology, Inc.", "litigation_counterparty", "other", "stated", Q_CS),
    ("Bank of America, N.A.", "lender_or_financing", "other", "stated", Q_BOA),
]

# ---------------- VECO ----------------
Q_VAX = "On September 30, 2025, we entered into an Agreement and Plan of Merger (the “Merger Agreement”) with Axcelis Technologies, Inc., a Delaware corporation (“Axcelis”), and Victory Merger Sub, Inc., a Delaware corporation and a wholly-owned subsidiary of Axcelis (“Merger Sub”)."
Q_VBOARD = "The Merger Agreement was approved by Veeco’s board of directors (except for one (1) independent director who serves on the Axcelis board of directors as well and thus recused himself) and, on February 6, 2026, by the stockholders of each company, but is still pending certain regulatory approvals and other customary mutual closing conditions."
Q_EPI = "On January 31, 2023, the Company acquired Epiluvac AB, a privately held manufacturer of chemical vapor deposition (CVD) epitaxy systems that enable silicon carbide (SiC) applications in the electric vehicle market."

VECO = [
    ("Axcelis Technologies, Inc.", "acquired_by", "owned_by", "conditional", Q_VAX),
    ("Axcelis Technologies, Inc.", "other", "other", "stated", Q_VBOARD),
    ("Epiluvac AB", "acquirer_of", "filer_owns", "stated", Q_EPI),
]

# ---------------- CAMT ----------------
Q_SH = "as of March 5,2026, Chroma holds 16.79% of our ordinary shares, while Priortech holds 20.66% of our ordinary shares."
Q_LIC = "In addition, we entered into a Technological Cooperation Agreement with Chroma under which we granted Chroma a license for an application under our triangulation technology platform."
Q_HUANG = "Leo Huang has served on our Board of Directors as a representative of Chroma since June 3, 2019. Mr. Huang co-founded Chroma in 1984 and has been serving as chairman of the board of directors of Chroma since October 23, 1984."
Q_HAREL = "Based on the Schedule 13G filed by Harel Insurance Investments & Financial Services Ltd. (“Harel”) on December 23, 2025, which presented ownership as of December 19, 2025."
Q_STAV = "Currently, Ms. Stav serves as a board member in Menora Mivtachim Holdings Ltd., Doral Group Renewable Energy Resources Ltd., Innoviz Technologies Ltd., IBI – Underwriting & Issuing Ltd., EFI Capital Real Estate Ltd."
Q_ANDORN = "Ms. Andorn is the founder and CEO of CapitalA, and serves on the Boards of Directors of Israeli public companies such as El-Al Airlines and Castro."
Q_CSUB = "The following table shows the Company’s subsidiaries, all of which are wholly owned by us or by our subsidiaries (except for Camtek HK Ltd., in which Priortech holds no more than one percent of the voting rights), together with each subsidiary’s jurisdiction of incorporation, as of the date of this Annual Report:"
Q_CSUB2 = "Japan Camtek Inspection Technology Limited Taiwan Camtek South East Asia Pte Ltd."

CAMT = [
    ("Priortech", "investee", "owned_by", "stated", Q_SH),
    ("Chroma ATE Inc.", "investee", "owned_by", "stated", Q_SH),
    ("Chroma ATE Inc.", "licensor", "other", "stated", Q_LIC),
    ("Chroma ATE Inc.", "other", "other", "stated", Q_HUANG),
    ("Harel Insurance Investments & Financial Services Ltd.", "investee", "owned_by", "stated", Q_HAREL),
    ("Menora Mivtachim Holdings Ltd.", "other", "other", "stated", Q_STAV),
    ("Doral Group Renewable Energy Resources Ltd.", "other", "other", "stated", Q_STAV),
    ("Innoviz Technologies Ltd.", "other", "other", "stated", Q_STAV),
    ("IBI – Underwriting & Issuing Ltd.", "other", "other", "stated", Q_STAV),
    ("EFI Capital Real Estate Ltd.", "other", "other", "stated", Q_STAV),
    ("El-Al Airlines", "other", "other", "stated", Q_ANDORN),
    ("Castro", "other", "other", "stated", Q_ANDORN),
    ("CapitalA", "other", "other", "stated", Q_ANDORN),
    ("Camtek HK Ltd.", "subsidiary", "filer_owns", "stated", Q_CSUB),
    ("Japan Camtek Inspection Technology Limited", "subsidiary", "filer_owns", "stated", Q_CSUB2),
    ("Taiwan Camtek South East Asia Pte Ltd.", "subsidiary", "filer_owns", "stated", Q_CSUB2),
]

# ---------------- INDI ----------------
Q_FOUNDRY = "Our primary foundry partners are TSMC, Global Foundries, X-FAB and HHGrace and we may add foundries as our product portfolio evolves."
Q_PKG = "We multi-source packaging at ASE, SCK, and other suppliers."
Q_TEST = "We use test services from ASE, SCK, Sigurd and Terapower."
Q_UF = "On October 27, 2025, we entered into an Asset Purchase Agreement (the \"Wuxi Agreement\") through Ay Dee Kay, LLC (\"ADK\"), pursuant to which we have agreed to sell ADK's entire equity interest in Wuxi to United Faith."
Q_RILEY = "On August 26, 2022, we entered into an At Market Issuance Agreement (“ATM Agreement”) with B. Riley Securities, Inc., Craig-Hallum Capital Group LLC and Roth Capital Partners, LLC (collectively as “Sales Agents”) relating to shares of our Class A common stock"
Q_NINGBO = "On September 27, 2024, Wuxi entered into a short-term loan agreement with the Bank of Ningbo Co., Ltd. with an aggregate principal balance of CNY 40,000 (or approximately $ 5,705 ) bearing interest of 3.50 % per annum and maturing on December 27, 2024."
Q_TB2 = "On June 10, 2021, we completed a series of transactions (the “Transaction”) with Thunder Bridge Acquisition II, Ltd (“TB2”) pursuant to the Master Transactions Agreement dated December 14, 2020, as amended on May 3, 2021 (the “MTA”)."
Q_EMO = "On September 26, 2025 (the “emotion3D Closing Date”), Ay Dee Kay Ltd. completed its acquisition of emotion3D GmbH (“emotion3D”)."
Q_KIN = "On January 25, 2024 (the “Kinetic Closing Date”), indie and ADK LLC completed its acquisition of Kinetic."
Q_SWISS = "On September 18, 2023, Ay Dee Kay Ltd. completed its acquisition of indie Switzerland, pursuant to that Share Sale and Purchase Agreement by and among Ay Dee Kay Ltd., the Company and all of the stockholders of indie Switzerland, whereby Ay Dee Kay Ltd. acquired all of the outstanding common shares of indie Switzerland."
Q_GEO = "a net gain of $31.9 million for the contingent considerations and acquisition-related holdback related to our acquisition of GEO Semiconductor Inc. which closed in March 2023"
Q_CITY = "On May 13, 2020, in connection with the acquisition of City Semiconductor, Inc. (“City Semi”), the Company recorded contingent consideration as a long-term liability"
Q_TERAX = "In connection with our acquisition of indie Photonics Canada Inc., which was previously known as TeraXion Inc., in October 2021"
Q_EXP = "Shares issued for Investment in Expedera 525,000"

SUB_NAMES_INDI = [
    "indie Services Corporation", "indie LLC", "indie City LLC", "Ay Dee Kay Limited",
    "indie semiconductor Germany GmbH", "Symeo GmbH", "indie Semiconductor FFO GmbH",
    "indie Technologies Switzerland AG", "indie Kft", "indie Photonics Canada Inc.",
    "Geo Semiconductor Canada Inc.", "indie Semiconductor Israel Ltd.", "Ay Dee Kay S.A.",
    "indie Semiconductor Morocco", "indie Semiconductor Japan KK",
    "indie China Technology Co., Ltd (Shanghai)", "Wuxi indie Microelectronics",
    "indie Semiconductor Suzhou", "indie Semiconductor HK, Ltd",
    "Shanghai Ziying Microelectronics Co., Ltd.",
]

def indi_rows(text):
    rows = [
        ("TSMC", "foundry", "filer_buys_from", "stated", Q_FOUNDRY),
        ("Global Foundries", "foundry", "filer_buys_from", "stated", Q_FOUNDRY),
        ("X-FAB", "foundry", "filer_buys_from", "stated", Q_FOUNDRY),
        ("HHGrace", "foundry", "filer_buys_from", "stated", Q_FOUNDRY),
        ("ASE", "assembly_test_packaging", "filer_buys_from", "stated", Q_PKG),
        ("SCK", "assembly_test_packaging", "filer_buys_from", "stated", Q_PKG),
        ("Sigurd", "assembly_test_packaging", "filer_buys_from", "stated", Q_TEST),
        ("Terapower", "assembly_test_packaging", "filer_buys_from", "stated", Q_TEST),
        ("United Faith Auto-Engineering Co., Ltd.", "other", "filer_sells_to", "conditional", Q_UF),
        ("B. Riley Securities, Inc.", "other", "other", "stated", Q_RILEY),
        ("Craig-Hallum Capital Group LLC", "other", "other", "stated", Q_RILEY),
        ("Roth Capital Partners, LLC", "other", "other", "stated", Q_RILEY),
        ("Bank of Ningbo Co., Ltd.", "lender_or_financing", "other", "stated", Q_NINGBO),
        ("Thunder Bridge Acquisition II, Ltd", "other", "other", "stated", Q_TB2),
        ("emotion3D GmbH", "acquirer_of", "filer_owns", "stated", Q_EMO),
        ("Kinetic", "acquirer_of", "other", "stated", Q_KIN),
        ("indie Switzerland", "acquirer_of", "filer_owns", "stated", Q_SWISS),
        ("GEO Semiconductor Inc.", "acquirer_of", "filer_owns", "stated", Q_GEO),
        ("City Semiconductor, Inc.", "acquirer_of", "filer_owns", "stated", Q_CITY),
        ("indie Photonics Canada Inc.", "acquirer_of", "filer_owns", "stated", Q_TERAX),
        ("Expedera", "investee", "filer_owns", "stated", Q_EXP),
        ("ADK LLC", "subsidiary", "filer_owns", "stated",
         win(text, "ADK LLC", anchor="majority-owned subsidiary, ADK LLC")),
    ]
    for n in SUB_NAMES_INDI:
        rows.append((n, "subsidiary", "filer_owns", "stated",
                     win(text, n, anchor="include its wholly-owned subsidiaries")))
    return rows

TICKERS = {
    "CRSR": ("CRSR_10-K_2025-12-31.txt", lambda t: CRSR),
    "MEI": ("MEI_10-K_2026-05-02.txt", lambda t: MEI),
    "BHE": ("BHE_10-K_2025-12-31.txt", lambda t: BHE),
    "VECO": ("VECO_10-K_2025-12-31.txt", lambda t: VECO),
    "CAMT": ("CAMT_20-F_2025-12-31.txt", lambda t: CAMT),
    "INDI": ("INDI_10-K_2025-12-31.txt", indi_rows),
}

def main(only=None):
    os.makedirs(OUT, exist_ok=True)
    summary = {}
    for tk, (fname, fn) in TICKERS.items():
        if only and tk not in only:
            continue
        path = os.path.join(IN, fname)
        text = open(path, encoding="utf-8").read()
        m = re.match(r"^# \S+ (\S+) period (\S+)", text)
        form, period = m.group(1), m.group(2)
        rows = fn(text)
        seen = set()
        out_lines = []
        for (target, relation, direction, certainty, quote) in rows:
            if quote not in text:
                raise SystemExit(f"[{tk}] quote not verbatim: {target} / {relation}: {quote[:80]}")
            if len(quote) > 400:
                raise SystemExit(f"[{tk}] quote too long ({len(quote)}): {target} / {relation}")
            key = (target, relation)
            if key in seen:
                raise SystemExit(f"[{tk}] duplicate (target, relation): {key}")
            seen.add(key)
            obj = {
                "source": tk,
                "target": target,
                "relation": relation,
                "direction": direction,
                "quote": quote,
                "form": form,
                "period": period,
                "certainty": certainty,
            }
            out_lines.append(json.dumps(obj, ensure_ascii=False))
        with open(os.path.join(OUT, f"{tk}.jsonl"), "w", encoding="utf-8") as f:
            f.write("\n".join(out_lines) + "\n")
        summary[tk] = len(out_lines)
    print(json.dumps(summary))

if __name__ == "__main__":
    main(sys.argv[1:] or None)
