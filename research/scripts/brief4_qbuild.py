import json, os, re, sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
SRC = os.path.join(BASE, "cand4")
OUT = os.path.join(BASE, "out4")
os.makedirs(OUT, exist_ok=True)

VALID_REL = {"supplier", "foundry", "assembly_test_packaging", "contract_manufacturer",
             "component_supplier", "customer", "distributor", "licensor", "licensee",
             "partner", "joint_venture", "investee", "subsidiary", "acquirer_of",
             "acquired_by", "lender_or_financing", "litigation_counterparty",
             "competitor", "other"}
VALID_DIR = {"filer_buys_from", "filer_sells_to", "filer_owns", "owned_by", "peer", "other"}

# (ticker, source file, target, relation, direction, quote, certainty)
ROWS = []

def add(t, f, target, rel, d, q, c="stated"):
    ROWS.append((t, f, target, rel, d, q, c))

# ---------------- HLIT ----------------
F = "HLIT_10-K_2025-12-31.txt"
add("HLIT", F, "Plexus Services Corp.", "contract_manufacturer", "filer_buys_from",
    "In 2003, we entered into an agreement with Plexus Services Corp. (“Plexus”) to act as our primary contract manufacturer.")
CUST_HLIT = ("Comcast Millicom International ePlus Normann Engineering GCI Communication Tele2 Sverige AB "
             "MediaCom Telecentro SA Mega Hertz Telia Norge MidContinent Communications Vodafone Sales to our 10 largest "
             "customers in 2025, 2024 and 2023 accounted for approximately 84%, 91% and 90% of our net revenue, respectively.")
for n in ["Comcast", "Millicom International", "ePlus", "Normann Engineering", "GCI Communication",
          "Tele2 Sverige AB", "MediaCom", "Telecentro SA", "Mega Hertz", "Telia Norge",
          "MidContinent Communications", "Vodafone"]:
    add("HLIT", F, n, "customer", "filer_sells_to", CUST_HLIT)
add("HLIT", F, "Thomson Video Network", "acquirer_of", "filer_owns",
    "In March 2020, we received an administrative subpoena from the U.S. Treasury Department’s office of Foreign Assets Control (“OFAC”) requesting information about certain transactions conducted by the French company Thomson Video Network, which we acquired in early 2016 to augment our Video business, involving Iran.")
add("HLIT", F, "Citibank, N.A.", "lender_or_financing", "other",
    "Third Amendment to Credit Agreement, dated as of December 23, 2024, by and among Harmonic Inc., the subsidiary guarantor party thereto, the lenders party thereto and Citibank, N.A.")

# ---------------- TBCH ----------------
F = "TBCH_10-K_2025-12-31.txt"
add("TBCH", F, "Microsoft", "supplier", "filer_buys_from",
    "As a result, with respect to our products designed for the Xbox platforms, we are currently reliant on Microsoft or their designated supplier to provide us with sufficient quantities of such chips and/or modules.")
add("TBCH", F, "Microsoft", "licensee", "other",
    "We are licensed and approved by Microsoft to develop and sell Xbox platform compatible audio products pursuant to a license agreement under which we have the right to manufacture (including through third-party manufacturers), market and sell audio products for the Xbox platform video game console.")
Q_PLAT = ("Microsoft, Nintendo, Sony and other third-party gaming platform manufacturers may control or limit our ability "
          "to manufacture headsets and controllers compatible with their platforms")
add("TBCH", F, "Nintendo", "other", "other", Q_PLAT, "conditional")
add("TBCH", F, "Sony", "other", "other", Q_PLAT, "conditional")
Q_RETAIL = "Our products are sold in over 40 countries by retailers such as Amazon, Argos, Best Buy, GameStop, Target, and Walmart."
for n in ["Amazon", "Argos", "Best Buy", "GameStop", "Target", "Walmart"]:
    add("TBCH", F, n, "customer", "filer_sells_to", Q_RETAIL)
add("TBCH", F, "Performance Designed Products", "acquirer_of", "filer_owns",
    "In 2024, we acquired Performance Designed Products (“PDP”), another leading gaming accessory brand with a robust slate of products, including gaming controllers for all major platforms and licensing deals with popular gaming and entertainment properties.")
add("TBCH", F, "Blue Torch Finance, LLC", "lender_or_financing", "other",
    "Financing Agreement, dated as of March 13, 2024, by and among Turtle Beach Corporation, Voyetra Turtle Beach, Inc., VTB Holdings, Inc., each subsidiary of Turtle Beach Corporation listed as a “Guarantor” on the signature pages thereto, the lenders from time to time party thereto, Blue Torch Finance, LLC, as collateral agent for the Secured Parties")

# ---------------- NOVT ----------------
F = "NOVT_10-K_2025-12-31.txt"
add("NOVT", F, "Keonn Technologies, S.L.", "acquirer_of", "filer_owns",
    "On April 8, 2025, we acquired 100% of the outstanding stock of Keonn Technologies, S.L. (“Keonn”), a Barcelona, Spain-based leader in Radio-Frequency Identification (“RFID”) solutions for a purchase price of €64.8 million ($71.0 million), net of cash acquired,")
Q_NOVT_ACQ = ("In recent years, we have made a number of acquisitions, including the acquisitions of Keonn Technologies, S.L., "
              "Motion Solutions Parent Corp., MPH Medical Devices S.R.O., ATI Industrial Automation, Inc., and Schneider Electric "
              "Motion USA, Inc., and we expect to continue to make acquisitions in the future.")
for n in ["Motion Solutions Parent Corp.", "MPH Medical Devices S.R.O.", "ATI Industrial Automation, Inc.",
          "Schneider Electric Motion USA, Inc."]:
    add("NOVT", F, n, "acquirer_of", "filer_owns", Q_NOVT_ACQ)
add("NOVT", F, "Laser Quantum Limited", "subsidiary", "filer_owns",
    "After the acquisition of the remaining (approximately 24%) noncontrolling interests of Laser Quantum Limited (“Laser Quantum”) in September 2018, we owned 100% of the outstanding equity of Laser Quantum.")
add("NOVT", F, "Novanta Technologies U.K. Limited", "subsidiary", "filer_owns",
    "We maintain a defined benefit pension plan (the “U.K. Plan”) in Novanta Technologies U.K. Limited, a wholly owned subsidiary of the Company.")

# ---------------- AVT ----------------
F = "AVT_10-K_2026-06-27.txt"
Q_AVT = ("The graph below matches the cumulative 5-year total return of holders of Avnet’s common stock with (i) the cumulative "
         "total returns of the Nasdaq Composite Index and (ii) a customized peer group of five companies (Agilysys Inc., "
         "Arrow Electronics Inc., Insight Enterprises Inc., Scansource Inc., and TD Synnex Corporation).")
for n in ["Agilysys Inc.", "Arrow Electronics Inc.", "Insight Enterprises Inc.", "Scansource Inc.", "TD Synnex Corporation"]:
    add("AVT", F, n, "other", "peer", Q_AVT)

# ---------------- POET (20-F) ----------------
F = "POET_20-F_2025-12-31.txt"
add("POET", F, "DenseLight Semiconductor Pte. Ltd.", "acquirer_of", "filer_owns",
    "DenseLight was acquired for $10,500,000 of the Company’s stock.")
add("POET", F, "BB Photonics Inc.", "acquirer_of", "filer_owns",
    "On June 22, 2016, in an all-stock transaction, the Company acquired all the issued and outstanding shares of BB Photonics Inc., a privately held US Company with a wholly owned subsidiary, BB Photonics UK Ltd.")
add("POET", F, "POET Technologies Pte. Ltd.", "subsidiary", "filer_owns",
    "On May 17, 2019, the Company established POET Technologies Pte. Ltd. (“PTS”), a wholly owned subsidiary in Singapore.")
add("POET", F, "POET Optoelectronics Shenzhen Co., Ltd", "subsidiary", "filer_owns",
    "On August 4, 2020, PTS established POET Optoelectronics Shenzhen Co., Ltd (“POET SZ”), a wholly owned subsidiary in Shenzhen, China.")
add("POET", F, "POET Technologies SDN BHD.", "subsidiary", "filer_owns",
    "On April 23, 2025, PTS established POET Technologies SDN BHD. (“PTM”), a wholly owned subsidiary in Malaysia.")
Q_CONSOL = ("These consolidated financial statements include the accounts of POET Technologies Inc. and its subsidiaries; "
            "ODIS Inc. (“ODIS”), Opel Solar Inc. (“OPEL”),")
add("POET", F, "ODIS Inc.", "subsidiary", "filer_owns", Q_CONSOL)
add("POET", F, "Opel Solar Inc.", "subsidiary", "filer_owns", Q_CONSOL)
Q_SPX_JV = ("On October 22, 2020, the Company signed a Joint Venture Agreement establishing a joint venture company, "
            "Super Photonics Xiamen Co., Ltd with Xiamen Sanan Integrated Circuit Co. Ltd.")
add("POET", F, "Super Photonics Xiamen Co., Ltd", "joint_venture", "other", Q_SPX_JV)
add("POET", F, "Xiamen Sanan Integrated Circuit Co. Ltd.", "joint_venture", "peer", Q_SPX_JV)
add("POET", F, "Super Photonics Xiamen Co., Ltd", "subsidiary", "filer_owns",
    "Super Photonics Xiamen Co., Ltd is a wholly owned subsidiary of POET Technologies Pte. Ltd with a registered capital of RMB190,729,429.")
add("POET", F, "Sanan", "acquirer_of", "other",
    "On December 31, 2025, the Company acquired the shares of Super Photonics Xiamen Co., Ltd from Sanan for $6,500,000.")
add("POET", F, "SAIC", "acquirer_of", "other",
    "During 2024, the Company acquired the remaining 24.8% interest of SPX from SAIC.")
add("POET", F, "Globetronics Manufacturing, Sdn. Bhd.", "contract_manufacturer", "filer_buys_from",
    "To address the challenge of producing devices in the large quantities needed by customers in the high-volume data communications industry, and in keeping with our “fab-light” strategy, POET has entered into agreements with Globetronics Manufacturing, Sdn. Bhd.")
add("POET", F, "CAILabs", "other", "other",
    "Additionally, he is a board member of CAILabs.")

# ---------------- LWLG (10-K) ----------------
F = "LWLG_10-K_2025-12-31.txt"
add("LWLG", F, "Chromosol Ltd", "acquirer_of", "other",
    "In 2022, we acquired the polymer technology and intellectual property assets of Chromosol Ltd (UK)")
add("LWLG", F, "Titan Partners Group LLC", "lender_or_financing", "other",
    "On December 15, 2025, we entered into an underwriting agreement (the “Underwriting Agreement”) with Titan Partners Group LLC, a division of American Capital Partners, LLC, as the underwriter (the “Underwriter”), relating to an underwritten public offering of 11,666,667 shares of the Company’s common stock, par value $0.001 per share, at a price to the public of $3.00 per share (the “Offering”).")
add("LWLG", F, "Lincoln Park Capital Fund, LLC", "lender_or_financing", "other",
    "proceeds from the sale of common stock to Lincoln Park Capital Fund, LLC (institutional investor) (“Lincoln Park”) pursuant to purchase agreements with Lincoln Park")
add("LWLG", F, "Roth Capital Partners, LLC", "lender_or_financing", "other",
    "proceeds from sale of common stock by Roth Capital Partners, LLC (investment banking company) (“Roth Capital”) pursuant to the at-the-market sales agreement with Roth Capital")

# ---------------- QUIK (10-K) ----------------
F = "QUIK_10-K_2025-12-28.txt"
Q_COMP = ("In the market for discrete FPGA devices, we compete with suppliers of programmable logic devices including "
          "Lattice Semiconductor Corporation, Microchip Technology Inc. (which acquired Microsemi Corporation), "
          "Advanced Micro Devices, Inc. (which acquired Xilinx, Inc.), and Intel Corporation (whose programmable logic "
          "business operates under the Altera brand).")
for n in ["Lattice Semiconductor Corporation", "Microchip Technology Inc.", "Advanced Micro Devices, Inc.", "Intel Corporation"]:
    add("QUIK", F, n, "competitor", "peer", Q_COMP)
Q_FDRY = "For our commercial products, we outsource wafer fabrication primarily to GlobalFoundries and Taiwan Semiconductor Manufacturing Company Limited"
add("QUIK", F, "GlobalFoundries", "foundry", "filer_buys_from", Q_FDRY)
add("QUIK", F, "Taiwan Semiconductor Manufacturing Company Limited", "foundry", "filer_buys_from", Q_FDRY)
Q_ATP = ("Packaging and assembly services for our commercial products are provided by third-party semiconductor assembly "
         "and test providers, including Amkor Technology, Inc. Integra Technologies, Inc., and Golden Altos Corporation.")
for n in ["Amkor Technology, Inc.", "Integra Technologies, Inc.", "Golden Altos Corporation"]:
    add("QUIK", F, n, "assembly_test_packaging", "filer_buys_from", Q_ATP)
Q_DEP = ("We depend upon GlobalFoundries, TSMC, SkyWater Technologies, Honeywell Aerospace, Amkor Technology, Inc., "
         "Integra Specialty Products, and Golden Altos Corp. to manufacture our new hardware products.")
add("QUIK", F, "SkyWater Technologies", "foundry", "filer_buys_from", Q_DEP)
add("QUIK", F, "Honeywell Aerospace", "contract_manufacturer", "filer_buys_from", Q_DEP)
add("QUIK", F, "Integra Specialty Products", "contract_manufacturer", "filer_buys_from", Q_DEP)
Q_BOARD = ("Mr. Nader serves on the Boards of Directors of Immersion Corporation (IMMR) and Barnes & Noble Education Group (BNED), "
           "where he provides strategic, financial, and operational oversight.")
add("QUIK", F, "Immersion Corporation", "other", "other", Q_BOARD)
add("QUIK", F, "Barnes & Noble Education Group", "other", "other", Q_BOARD)
add("QUIK", F, "Actel Corporation", "other", "peer",
    "10.2 Patent Cross License Agreement dated August 25, 1998, between QuickLogic Corporation and Actel Corporation")
add("QUIK", F, "Heritage Bank of Commerce", "lender_or_financing", "other",
    "Amended and Restated Loan and Security Agreement between Heritage Bank of Commerce and QuickLogic Corporation, dated as of December 21, 2018")
add("QUIK", F, "SensiML Corporation", "subsidiary", "filer_owns",
    "In the first quarter of 2025, the Company discontinued operations at its wholly-owned subsidiary, SensiML Corporation")

# ---------------- validate and write ----------------
def header(path):
    with open(path, encoding="utf-8") as fh:
        first = fh.readline()
    m = re.match(r"# (\S+) (\S+) period (\S+) filed", first)
    return m.group(2), m.group(3)

texts = {}
problems = 0
out_rows = {}
seen = set()
for (t, f, target, rel, d, q, c) in ROWS:
    path = os.path.join(SRC, f)
    if f not in texts:
        with open(path, encoding="utf-8") as fh:
            texts[f] = fh.read()
    form, period = header(path)
    if rel not in VALID_REL or d not in VALID_DIR:
        print("BAD ENUM", t, target, rel, d); problems += 1
    if len(q) > 400:
        print("QUOTE TOO LONG", t, target, len(q)); problems += 1
    if q not in texts[f]:
        print("QUOTE NOT FOUND", t, target, "::", q[:80]); problems += 1
    if target not in re.sub(r"\s+", " ", texts[f]):
        print("TARGET NOT IN FILE", t, target); problems += 1
    key = (t, target, rel)
    if key in seen:
        print("DUP", key); problems += 1
        continue
    seen.add(key)
    out_rows.setdefault(t, []).append({
        "source": t, "target": target, "relation": rel, "direction": d,
        "quote": q, "form": form, "period": period, "certainty": c})

if problems:
    print("PROBLEMS:", problems)
    sys.exit(1)

for t, rows in out_rows.items():
    with open(os.path.join(OUT, f"{t}.jsonl"), "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(t, len(rows))
