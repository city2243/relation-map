import json
import os

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
CAND = os.path.join(BASE, "cand3")
OUT = os.path.join(BASE, "out3")

# (target, relation, direction, start_anchor, end_anchor); quote = file text from start_anchor through end_anchor
TSM_ROWS = [
    ("Vanguard International Semiconductor Corporation", "foundry", "filer_buys_from",
     "Pursuant to the terms of a manufacturing agreement", "to maintain utilization of such reserved capacity."),
    ("Vanguard International Semiconductor Corporation", "joint_venture", "peer",
     "In 1994, we, the R.O.C. Ministry", "manufacturer."),
    ("Systems on Silicon Manufacturing Company Pte. Ltd.", "joint_venture", "filer_owns",
     "In March 1999, we entered into an agreement", "build 25 a fab in Singapore."),
    ("Koninklijke Philips NV", "partner", "peer",
     "In March 1999, we entered into an agreement", "build 25 a fab in Singapore."),
    ("EDB Investment Pte. Ltd.", "partner", "peer",
     "In March 1999, we entered into an agreement", "build 25 a fab in Singapore."),
    ("NXP B.V.", "partner", "peer",
     "After the purchase, TSMC and NXP B.V.", "of the SSMC shares, respectively."),
    ("Global Unichip Corporation", "investee", "filer_owns",
     "As of February 28, 2026 , we owned approximatel y 34.8", "the equity interest in GUC."),
    ("TSMC China Company Limited", "subsidiary", "filer_owns",
     "In August 2003, we established TSMC China", "primarily engaged in the manufacture and sale of integrated circuits."),
    ("VisEra Technologies Company, Ltd.", "joint_venture", "filer_owns",
     "In October 2003, we and OmniVision", "manufacturing business."),
    ("OmniVision Technologies Inc.", "joint_venture", "peer",
     "In October 2003, we and OmniVision", "manufacturing business."),
    ("TSMC Nanjing Company Limited", "subsidiary", "filer_owns",
     "In May 2016, we established TSMC Nanjing", "commenced commercial production in April 2018."),
    ("TSMC Arizona Corporation", "subsidiary", "filer_owns",
     "In November 2020, we established TSMC Arizona", "primarily engaged in the manufacture and sale of integrated circuits."),
    ("JASM", "subsidiary", "filer_owns",
     "As of February 28, 2026 , we owned approximat ely 72.6%", "equity interest in JASM."),
    ("ESMC", "subsidiary", "filer_owns",
     "As of February 28, 2026 , we owned 70. 0 %", "equity interest in ESMC."),
    ("Robert Bosch GmbH", "partner", "peer",
     "In January 2024, Robert Bosch GmbH", "equity interest in ESMC."),
    ("Infineon Technologies AG", "partner", "peer",
     "In January 2024, Robert Bosch GmbH", "equity interest in ESMC."),
    ("NXP Semiconductors Germany GmbH", "partner", "peer",
     "In January 2024, Robert Bosch GmbH", "equity interest in ESMC."),
    ("Sony Semiconductor Solution Corporation", "partner", "peer",
     "In January 2022, Sony Semiconductor", "equity interest in JASM."),
    ("DENSO Corporation", "partner", "peer",
     "In April 2022, DENSO Corporation", "minority equity interest in JASM."),
    ("Toyota Motor Corporation", "partner", "peer",
     "In February 2024, we, Sony, DENSO and Toyota", "second semiconductor manufacturing facility."),
    ("Industrial Technology Research Institute", "partner", "peer",
     "Under a technical cooperation agreement", "Institute, the R.O.C."),
    ("TSMC Global Ltd.", "subsidiary", "filer_owns",
     "TSMC Global is a wholly-owned subsidiary", "corporate treasury investment activities."),
    ("TSMC Washington, LLC", "subsidiary", "filer_owns",
     "As of February 28, 2026 , we owned 100%", "TSMC Washington."),
    ("Taiwan Business Bank", "other", "other",
     "He also serves as the representative of the NDF", "as a director of Taiwan Business Bank."),
    ("Pegatron Corp.", "other", "other",
     "He also serves as an independent director, Chairman of Audit Committee", "President of the Republic of China (Taiwan)."),
    ("TTY Biopharm Company Ltd.", "other", "other",
     "Currently, Dr. Lin is the Chairman of TTY Biopharm", "TSH Biopharm Corporation Ltd."),
    ("TSH Biopharm Corporation Ltd.", "other", "other",
     "Currently, Dr. Lin is the Chairman of TTY Biopharm", "TSH Biopharm Corporation Ltd."),
    ("Imagination Technologies Group Ltd.", "other", "other",
     "He is currently the non-executive director of Imagination", "in the United Kingdom."),
    ("NASDAQ, Inc.", "other", "other",
     "Mr. Splinter currently serves as the lead independent director of NASDAQ", "all in the United States."),
    ("Tigo Energy, Inc.", "other", "other",
     "Mr. Splinter currently serves as the lead independent director of NASDAQ", "all in the United States."),
    ("WISC Partners LP", "other", "other",
     "Mr. Splinter currently serves as the lead independent director of NASDAQ", "all in the United States."),
    ("MRS Business and Technology Advisors", "other", "other",
     "Mr. Splinter currently serves as the lead independent director of NASDAQ", "all in the United States."),
    ("Kioxia Holdings Corp.", "other", "other",
     "Mr. Splinter also serves as an independent director of Kioxia", "Kioxia Holdings Corp. in Japan."),
    ("Teneo Holdings LLC", "other", "other",
     "Currently, Ms. Burns is the Non-Executive Chairwoman of Teneo", "Founding Partner of Integrum Holdings LP (a non-public company) in the United States."),
    ("IHS Holding Ltd.", "other", "other",
     "Currently, Ms. Burns is the Non-Executive Chairwoman of Teneo", "Founding Partner of Integrum Holdings LP (a non-public company) in the United States."),
    ("Integrum Holdings LP", "other", "other",
     "Currently, Ms. Burns is the Non-Executive Chairwoman of Teneo", "Founding Partner of Integrum Holdings LP (a non-public company) in the United States."),
    ("Uber Technologies Inc.", "other", "other",
     "She is a director of Uber Technologies Inc.", "CleanCo Ventures Ltd. in the United Kingdom."),
    ("Evertree Insurance Services", "other", "other",
     "She is a director of Uber Technologies Inc.", "CleanCo Ventures Ltd. in the United Kingdom."),
    ("CardioSignal Inc.", "other", "other",
     "She is a director of Uber Technologies Inc.", "CleanCo Ventures Ltd. in the United Kingdom."),
    ("True Capital Partners", "other", "other",
     "She is a director of Uber Technologies Inc.", "CleanCo Ventures Ltd. in the United Kingdom."),
    ("CleanCo Ventures Ltd.", "other", "other",
     "She is a director of Uber Technologies Inc.", "CleanCo Ventures Ltd. in the United Kingdom."),
    ("Peter Kiewit and Sons, Inc.", "other", "other",
     "She also serves as an independent director of Peter Kiewit", "(a non-public company)."),
    ("Saudi Arabian Oil Co.", "other", "other",
     "She is currently an independent non-executive director and a member of Audit Committee", "in the Kingdom of Saudi Arabia."),
]

HIMX_ROWS = [
    ("TSMC", "foundry", "filer_buys_from",
     "We have obtained our foundry services from TSMC", "in the past few years."),
    ("UMC", "foundry", "filer_buys_from",
     "We have obtained our foundry services from TSMC", "in the past few years."),
    ("Vanguard", "foundry", "filer_buys_from",
     "We have obtained our foundry services from TSMC", "in the past few years."),
    ("Macronix", "foundry", "filer_buys_from",
     "We have obtained our foundry services from TSMC", "in the past few years."),
    ("Globalfoundries Singapore", "foundry", "filer_buys_from",
     "We have obtained our foundry services from TSMC", "in the past few years."),
    ("PSMC", "foundry", "filer_buys_from",
     "We have obtained our foundry services from TSMC", "in the past few years."),
    ("Nexchip", "foundry", "filer_buys_from",
     "We have obtained our foundry services from TSMC", "in the past few years."),
    ("SKHYSI", "foundry", "filer_buys_from",
     "We have obtained our foundry services from TSMC", "in the past few years."),
    ("Chipbond", "assembly_test_packaging", "filer_buys_from",
     "We engage assembly and testing houses", "King Yuan Electronics Co., Ltd, etc."),
    ("Chipmore International trading company Ltd.", "assembly_test_packaging", "filer_buys_from",
     "We engage assembly and testing houses", "King Yuan Electronics Co., Ltd, etc."),
    ("ChipMOS Technologies Inc.", "assembly_test_packaging", "filer_buys_from",
     "We engage assembly and testing houses", "King Yuan Electronics Co., Ltd, etc."),
    ("King Yuan Electronics Co., Ltd", "assembly_test_packaging", "filer_buys_from",
     "We engage assembly and testing houses", "King Yuan Electronics Co., Ltd, etc."),
]
for t in ["Fitipower Integrated Technology, Inc.", "FocalTech Systems Co., Ltd.", "Novatek Microelectronics Corp.",
          "Raydium Semiconductor Corporation", "Sitronix Technology Co., Ltd.", "Ilitek Corp.", "LX Semicon.",
          "ESWIN", "Chipone", "Newvision", "Ribbon Display Japan", "Hisilicon", "Synaptics Incorporated"]:
    HIMX_ROWS.append((t, "competitor", "peer",
                      "We continually face intense competition from fabless display driver companies",
                      "Synaptics Incorporated."))
HIMX_ROWS += [
    ("Rohm Co., Ltd.", "competitor", "peer",
     "We also face competition from integrated device manufacturers", "such as Rohm Co., Ltd."),
    ("Richtek Technology Corp.", "competitor", "peer",
     "For power ICs, we face competition from Taiwan companies", "Fitipower Integrated Technology Inc."),
    ("Global Mixed-mode Technology Inc.", "competitor", "peer",
     "For power ICs, we face competition from Taiwan companies", "Fitipower Integrated Technology Inc."),
    ("Silergy Corp.", "competitor", "peer",
     "We also compete with worldwide suppliers such as Silergy", "and Rohm Co., Ltd."),
    ("Heptagon", "competitor", "peer",
     "For wafer level optics products, we face competition primarily from Heptagon",
     "Yuguang Science and Technology Development Co."),
    ("Angstrong Tech", "competitor", "peer",
     "For wafer level optics products, we face competition primarily from Heptagon",
     "Yuguang Science and Technology Development Co."),
    ("Yuguang Science and Technology Development Co.", "competitor", "peer",
     "For wafer level optics products, we face competition primarily from Heptagon",
     "Yuguang Science and Technology Development Co."),
    ("Himax Technologies Limited", "subsidiary", "filer_owns",
     "refers to Himax Technologies Limited, our wholly owned subsidiary", "our wholly owned subsidiary in Taiwan and our predecessor;"),
    ("Himax Semiconductor (Hong Kong) Limited", "subsidiary", "filer_owns",
     "Himax Semiconductor (Hong Kong) Limited", "Hong Kong 100.0 %"),
    ("Solvanta Energy Limited", "subsidiary", "filer_owns",
     "Solvanta Energy Limited Renewable-energy", "ROC 100.00 % 100.00 %"),
    ("Liqxtal Technology Inc.", "subsidiary", "filer_owns",
     "New Ken Technologies Co., Ltd. was wholly acquired by Liqxtal", "from November 4, 2025."),
    ("New Ken Technologies Co., Ltd.", "subsidiary", "filer_owns",
     "New Ken Technologies Co., Ltd. was wholly acquired by Liqxtal", "from November 4, 2025."),
    ("Viewsil", "subsidiary", "filer_owns",
     "In addition, on November 22, 2024, Himax Technologies (Shenzhen)", "100 % shareholdings in Viewsil."),
    ("Himax Technologies (Shenzhen) Co., Ltd.", "subsidiary", "filer_owns",
     "In addition, on November 22, 2024, Himax Technologies (Shenzhen)", "100 % shareholdings in Viewsil."),
    ("Himax Display", "subsidiary", "filer_owns",
     "Himax Display has own proficient engineering team", "AR-HUD markets."),
    ("Himax Display (USA) Inc.", "acquirer_of", "filer_owns",
     "goodwill from acquisition of Himax Display (USA) Inc. in 2012", "has been assigned to WLO CGU"),
    ("Wisepal", "acquirer_of", "filer_owns",
     "In February 2007, we completed the acquisition of Wisepal", "small and medium-sized applications."),
    ("Emza Visual Sense Ltd.", "acquirer_of", "filer_owns",
     "In June 2018, we completed the acquisition of Emza Visual Sense Ltd.", "achieving improvement in power consumption, price and form factor."),
    ("Iris Optronics Co., Ltd.", "investee", "filer_owns",
     "Eye tracking chip and module", "Iris Optronics Co., Ltd."),
    ("Guangzhou Pixtalks Information Technology Co., Ltd.", "investee", "filer_owns",
     "E-paper manufacturing and sales", "Guangzhou Pixtalks Information Technology Co., Ltd."),
    ("Calumino Pty Limited", "investee", "filer_owns",
     "Calumino Pty Limited", "13.07"),
    ("FOCI", "partner", "peer",
     "Another major application of WLO is in CPO", "strategic partner, FOCI."),
    ("CMMT", "supplier", "filer_buys_from",
     "In 2023, 2024 and 2025, the purchase of raw materials from CMMT", "nil and nil, respectively."),
    ("President Securities Corporation", "other", "other",
     "Mr. Horng currently serves as an independent director of President Securities", "since June 2018."),
]


def build(text, rows, source, form, period):
    out = []
    for target, relation, direction, start, end in rows:
        assert text.count(start) == 1, ("start anchor not unique or missing", source, start, text.count(start))
        s = text.index(start)
        e = text.find(end, s)
        assert e >= 0, ("end anchor missing", source, end)
        quote = text[s:e + len(end)]
        assert "\n" not in quote, ("newline in quote", source, target)
        assert len(quote) <= 400, ("quote too long", source, target, len(quote))
        assert quote in text
        out.append({
            "source": source,
            "target": target,
            "relation": relation,
            "direction": direction,
            "quote": quote,
            "form": form,
            "period": period,
            "certainty": "stated",
        })
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    for source, rows, fname in [("TSM", TSM_ROWS, "TSM_20-F_2025-12-31.txt"),
                                ("HIMX", HIMX_ROWS, "HIMX_20-F_2025-12-31.txt")]:
        with open(os.path.join(CAND, fname), encoding="utf-8") as f:
            text = f.read()
        recs = build(text, rows, source, "20-F", "2025-12-31")
        path = os.path.join(OUT, f"{source}.jsonl")
        with open(path, "w", encoding="utf-8") as f:
            for r in recs:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(source, len(recs), path)


if __name__ == "__main__":
    main()
