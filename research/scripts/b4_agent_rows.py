import json, glob, os, sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
IN_DIR = os.path.join(BASE, "cand4")
OUT_DIR = os.path.join(BASE, "out4")

RELS = {"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","customer","distributor","licensor","licensee","partner","joint_venture","investee","subsidiary","acquirer_of","acquired_by","lender_or_financing","litigation_counterparty","competitor","other"}
DIRS = {"filer_buys_from","filer_sells_to","filer_owns","owned_by","peer","other"}
CERTS = {"stated","conditional"}

# (target, relation, direction, quote, certainty)
ROWS = {}

ROWS["DAKT"] = [
 ("Milwaukee Bucks Inc.", "customer", "other",
  "On April 29, 2025, the Company entered into a contract with Milwaukee Bucks Inc. The total value of the contract was $ 683 . The terms of both of the above-referenced arrangements between the Company and Milwaukee Bucks Inc. were arm’s-length transactions made in the ordinary course of the Company’s business.", "stated"),
 ("Milwaukee Bucks Inc.", "other", "other",
  "Peter Feigin, a member of the Board, was the President of Milwaukee Bucks Inc. at the time of these transactions.", "stated"),
 ("Alta Fox Capital Management, LLC", "other", "owned_by",
  "On March 3, 2025, we entered into a cooperation agreement with Alta Fox Capital Management, LLC (together with certain of its affiliates, “Alta Fox”) (the “Alta Fox Cooperation Agreement”), our largest stockholder.", "stated"),
 ("X Display Company Technology Limited", "acquirer_of", "filer_owns",
  "On December 22, 2025, the Company acquired certain assets of a display business (the “Display Business”) consisting of intellectual property, equipment assets, technical expertise, contract rights, other personal property, and related assets (collectively, the “Display Business Assets”) from X Display Company Technology Limited (“XDC,” and such acquisition, the “XDC Acquisition”).", "stated"),
 ("X Display Company Technology Limited", "investee", "filer_owns",
  "Historically, the Company held an equity interest in XDC which was accounted for under the equity method.", "stated"),
]

ROWS["ROG"] = [
 ("RIC", "joint_venture", "filer_owns",
  "Up until early November, 2024, we had two unconsolidated, 50% owned, JVs: RIC and RIS.", "stated"),
 ("RIS", "joint_venture", "filer_owns",
  "Up until early November, 2024, we had two unconsolidated, 50% owned, JVs: RIC and RIS.", "stated"),
 ("INOAC", "joint_venture", "peer",
  "The decrease was due to the recognition of a $7.7 million gain in 2024 in connection with the execution of the JV Separation Agreement with INOAC,", "stated"),
 ("JPMorgan Chase Bank, N.A.", "lender_or_financing", "other",
  "5th Amended Credit Agreement 5th Amended and Restated Credit Agreement, dated as of March 24, 2023, among Rogers Corporation, the lenders from time to time party hereto, JPMorgan Chase Bank, N.A., as Administrative Agent and HSBC Bank USA, National Association, Wells Fargo Bank, National Association, Citibank, N.A. and Citizens Bank, N.A., as Co-Syndication Agents", "stated"),
 ("HSBC Bank USA, National Association", "lender_or_financing", "other",
  "5th Amended Credit Agreement 5th Amended and Restated Credit Agreement, dated as of March 24, 2023, among Rogers Corporation, the lenders from time to time party hereto, JPMorgan Chase Bank, N.A., as Administrative Agent and HSBC Bank USA, National Association, Wells Fargo Bank, National Association, Citibank, N.A. and Citizens Bank, N.A., as Co-Syndication Agents", "stated"),
 ("Wells Fargo Bank, National Association", "lender_or_financing", "other",
  "5th Amended Credit Agreement 5th Amended and Restated Credit Agreement, dated as of March 24, 2023, among Rogers Corporation, the lenders from time to time party hereto, JPMorgan Chase Bank, N.A., as Administrative Agent and HSBC Bank USA, National Association, Wells Fargo Bank, National Association, Citibank, N.A. and Citizens Bank, N.A., as Co-Syndication Agents", "stated"),
 ("Citibank, N.A.", "lender_or_financing", "other",
  "5th Amended Credit Agreement 5th Amended and Restated Credit Agreement, dated as of March 24, 2023, among Rogers Corporation, the lenders from time to time party hereto, JPMorgan Chase Bank, N.A., as Administrative Agent and HSBC Bank USA, National Association, Wells Fargo Bank, National Association, Citibank, N.A. and Citizens Bank, N.A., as Co-Syndication Agents", "stated"),
 ("Citizens Bank, N.A.", "lender_or_financing", "other",
  "5th Amended Credit Agreement 5th Amended and Restated Credit Agreement, dated as of March 24, 2023, among Rogers Corporation, the lenders from time to time party hereto, JPMorgan Chase Bank, N.A., as Administrative Agent and HSBC Bank USA, National Association, Wells Fargo Bank, National Association, Citibank, N.A. and Citizens Bank, N.A., as Co-Syndication Agents", "stated"),
]

ROWS["ITRI"] = [
 ("LM Ericsson Telephone Company", "competitor", "peer",
  "Our primary competitors include LM Ericsson Telephone Company, Landis+Gyr, Advanced Energy Industries, and Xylem, Inc.", "stated"),
 ("Landis+Gyr", "competitor", "peer",
  "Our primary competitors include LM Ericsson Telephone Company, Landis+Gyr, Advanced Energy Industries, and Xylem, Inc.", "stated"),
 ("Advanced Energy Industries", "competitor", "peer",
  "Our primary competitors include LM Ericsson Telephone Company, Landis+Gyr, Advanced Energy Industries, and Xylem, Inc.", "stated"),
 ("Xylem, Inc.", "competitor", "peer",
  "Our primary competitors include LM Ericsson Telephone Company, Landis+Gyr, Advanced Energy Industries, and Xylem, Inc.", "stated"),
 ("Locusview, Ltd.", "acquirer_of", "filer_owns",
  "On November 14, 2025, we entered into a Share Purchase Agreement (the Agreement) to acquire 100% of the outstanding equity of Locusview, Ltd. and subsidiaries (collectively, Locusview) a privately held utility-focused software and services company that is based in the United States and Israel.", "stated"),
 ("Urbint, Inc.", "acquirer_of", "filer_owns",
  "On November 3, 2025, we completed the acquisition of 100% of the outstanding equity of Urbint, Inc. (Urbint), a privately held software and services company, based in Florida, serving utilities.", "stated"),
 ("Itron Resiliency Solutions, Inc", "subsidiary", "filer_owns",
  "management excluded from its assessment the internal control over financial reporting at Itron Resiliency Solutions, Inc (formerly Urbint, Inc), which was acquired on November 3, 2025,", "stated"),
 ("Elpis2, Inc.", "acquirer_of", "filer_owns",
  "On March 1, 2024, we completed the acquisition of 100 % of the shares of Elpis2, Inc. (Elpis Squared), a privately held software and services company.", "stated"),
 ("SSNI", "acquirer_of", "filer_owns",
  "Mr. Reeves joined Itron in January 2018 as part of Itron's acquisition of SSNI", "stated"),
]

ROWS["BELFB"] = [
 ("Enercon Technologies, Ltd.", "subsidiary", "filer_owns",
  "On November 14, 2024, the Company closed on the acquisition of its majority 80% stake in Enercon Technologies, Ltd. (“Enercon”)", "stated"),
 ("Enercon Technologies, Ltd.", "acquirer_of", "filer_owns",
  "Pursuant to the transaction documents, Bel may acquire the remaining 20% stake in Enercon and has the current intention to so purchase such remaining interest by early 2027 in accordance with the terms and subject to the conditions of a shareholders’ agreement, which was also entered into on November 14, 2024.", "conditional"),
 ("FF3 Holdings, L.P.", "other", "filer_buys_from",
  "by and among the Company, Enercon, and FF3 Holdings, L.P., for itself and as Sellers’ Representative (“FF3”)", "stated"),
 ("rms Connectors, Inc.", "acquirer_of", "filer_owns",
  "On January 8, 2021, the Company acquired rms Connectors, Inc. (“rms Connectors” or \"rms\"), from rms Company Inc., a division of Cretex Companies, Inc., for $9.0 million in cash, including a working capital adjustment.", "stated"),
 ("rms Company Inc.", "other", "filer_buys_from",
  "On January 8, 2021, the Company acquired rms Connectors, Inc. (“rms Connectors” or \"rms\"), from rms Company Inc., a division of Cretex Companies, Inc., for $9.0 million in cash, including a working capital adjustment.", "stated"),
 ("innolectric", "investee", "filer_owns",
  "Our investment in innolectric was accounted for using the equity method and we had determined that the innolectric investment was not a variable interest entity (VIE).", "stated"),
 ("Powerbox Italia", "acquirer_of", "filer_owns",
  "includes the 2012 acquisition of Powerbox Italia,", "stated"),
 ("ABB Ltd.", "acquirer_of", "filer_owns",
  "In connection with the Company's 2014 acquisition of the Power-One Power Solutions business (\"Power Solutions\") of ABB Ltd. (\"ABB\"), there is an ongoing claim by the Arezzo Revenue Agency in Italy", "stated"),
 ("ABB Ltd.", "other", "other",
  "As Bel is fully indemnified in this matter per the terms of the stock purchase agreement with ABB, a corresponding other asset for indemnification is also included in other assets on the accompanying consolidated balance sheets at December 31, 2025 and 2024.", "stated"),
 ("CUI Inc.", "acquirer_of", "filer_owns",
  "the 2019 acquisition of the majority of CUI Inc.'s power products business", "stated"),
 ("EOS Power", "acquirer_of", "filer_owns",
  "In connection with the Company's 2021 acquisition of EOS Power (\"EOS\"), there is an ongoing claim asserted with respect to EOS by the Principal Commissioner of Customs (Preventive), Mumbai related to customs duties and imposed fines and penalties dating back to 1994.", "stated"),
 ("Cinch Connectors", "acquirer_of", "filer_owns",
  "includes the 2010 acquisition of Cinch Connectors,", "stated"),
 ("Fibreco Limited", "acquirer_of", "filer_owns",
  "the 2012 acquisitions of Fibreco Limited and GigaCom Interconnect", "stated"),
 ("GigaCom Interconnect", "acquirer_of", "filer_owns",
  "the 2012 acquisitions of Fibreco Limited and GigaCom Interconnect", "stated"),
 ("Array Connector", "acquirer_of", "filer_owns",
  "the 2013 acquisition of Array Connector", "stated"),
 ("Emerson Network Power Connectivity Solutions", "acquirer_of", "filer_owns",
  "the 2014 acquisition of Emerson Network Power Connectivity Solutions", "stated"),
 ("TE Connectivity", "acquirer_of", "filer_owns",
  "the 2013 acquisition of TE Connectivity's Coil Wound Magnetics business", "stated"),
 ("Bel Fuse (Macao Commercial Offshore) Limited", "subsidiary", "filer_owns",
  "a Macao offshore company named Bel Fuse (Macao Commercial Offshore) Limited (\"Bel Fuse Macao\") has been established to handle the Company’s sales to third-party customers in Asia.", "stated"),
 ("Monolithic Power Systems, Inc.", "litigation_counterparty", "other",
  "On June 23, 2021, a patent infringement lawsuit styled Bel Power Solutions, Inc. v. Monolithic Power Systems, Inc.", "stated"),
 ("KeyBank National Association", "lender_or_financing", "other",
  "The Company has a Credit and Security Agreement with KeyBank National Association (as amended, the \"Credit Agreement\" or the \"CSA\") which currently provides for a maximum revolving credit facility of $ 400 million.", "stated"),
 ("Wells Fargo Bank, N.A.", "lender_or_financing", "other",
  "consisting of ( x ) a $ 50 million commitment from Wells Fargo Bank, N.A., which joined the Credit Agreement as a new revolving lender pursuant to the Fourth Amendment,", "stated"),
 ("HR Asset Partners", "other", "filer_buys_from",
  "10.13 Consulting Agreement, dated October 15, 2021, by and between Bel Fuse Inc. and HR Asset Partners, is incorporated by reference to Exhibit 10.9 to the Company’s Annual Report on Form 10-K for the fiscal year ended December 31, 2021 filed on March 14, 2022.", "stated"),
]

ROWS["AEHR"] = [
 ("Incal Technology, Inc.", "acquirer_of", "filer_owns",
  "On July 31, 2024, the Company completed its acquisition of Incal Technology, Inc. (“Incal”), a company that specializes in packaged part reliability/burn-in test solutions.", "stated"),
 ("Aehr Test Systems Philippines Inc.", "subsidiary", "filer_owns",
  "On November 18, 2020, the Company established a wholly owned subsidiary, Aehr Test Systems Philippines Inc., which has been in full operation since March 2021.", "stated"),
 ("Craig-Hallum Capital Group LLC", "lender_or_financing", "other",
  "Equity Distribution Agreement, dated as of September 17, 2021, by and between Craig-Hallum Capital Group LLC and Aehr Test Systems 10.18(23)", "stated"),
 ("William Blair & Company L.L.C.", "lender_or_financing", "other",
  "Equity Distribution Agreement, dated as of February 7, 2023, by and among William Blair & Company L.L.C., Craig-Hallum Capital Group LLC and Aehr Test Systems 10.19(24)", "stated"),
]

ROWS["GCT"] = [
 ("GigaCloud Technology (HongKong) Limited", "subsidiary", "filer_owns",
  "We launched our GigaCloud Marketplace under GigaCloud Technology (HongKong) Limited (formerly known as Giga Cloud Logistics (Hong Kong) Limited), our Hong Kong Subsidiary, in 2019.", "stated"),
 ("Noble House Home Furnishings LLC", "acquirer_of", "filer_owns",
  "In October 2023, the Group completed its acquisition of Noble House Home Furnishings LLC (“Noble House”) as the successful bidder in connection with Noble House’s Chapter 11 bankruptcy proceedings.", "stated"),
 ("New Classic Home Furnishings, Inc.", "acquirer_of", "filer_owns",
  "On January 1, 2026, the Group completed its acquisition of New Classic Home Furnishings, Inc. (“New Classic”), a U.S. based distributor primarily serving the domestic home furnishings market.", "stated"),
 ("Aegis Capital Corp.", "other", "other",
  "On July 1, 2022, the Group entered into an agreement with Aegis Capital Corp. (the “Underwriter”), pursuant to which, the Group agreed to issue warrants to the Underwriter upon the completion of its IPO as additional compensation for the Underwriter’s services", "stated"),
 ("Amazon", "customer", "filer_sells_to",
  "To enhance our marketplace experience, we sell our own products, or 1P products, through the GigaCloud Marketplace and to and through third-party ecommerce websites, such as Amazon, Walmart, Home Depot, Overstock and Wayfair in the U.S., Rakuten in Japan and OTTO in Germany.", "stated"),
 ("Walmart", "customer", "filer_sells_to",
  "To enhance our marketplace experience, we sell our own products, or 1P products, through the GigaCloud Marketplace and to and through third-party ecommerce websites, such as Amazon, Walmart, Home Depot, Overstock and Wayfair in the U.S., Rakuten in Japan and OTTO in Germany.", "stated"),
 ("Home Depot", "customer", "filer_sells_to",
  "To enhance our marketplace experience, we sell our own products, or 1P products, through the GigaCloud Marketplace and to and through third-party ecommerce websites, such as Amazon, Walmart, Home Depot, Overstock and Wayfair in the U.S., Rakuten in Japan and OTTO in Germany.", "stated"),
 ("Overstock", "customer", "filer_sells_to",
  "To enhance our marketplace experience, we sell our own products, or 1P products, through the GigaCloud Marketplace and to and through third-party ecommerce websites, such as Amazon, Walmart, Home Depot, Overstock and Wayfair in the U.S., Rakuten in Japan and OTTO in Germany.", "stated"),
 ("Wayfair", "customer", "filer_sells_to",
  "To enhance our marketplace experience, we sell our own products, or 1P products, through the GigaCloud Marketplace and to and through third-party ecommerce websites, such as Amazon, Walmart, Home Depot, Overstock and Wayfair in the U.S., Rakuten in Japan and OTTO in Germany.", "stated"),
 ("Rakuten", "customer", "filer_sells_to",
  "To enhance our marketplace experience, we sell our own products, or 1P products, through the GigaCloud Marketplace and to and through third-party ecommerce websites, such as Amazon, Walmart, Home Depot, Overstock and Wayfair in the U.S., Rakuten in Japan and OTTO in Germany.", "stated"),
 ("OTTO", "customer", "filer_sells_to",
  "To enhance our marketplace experience, we sell our own products, or 1P products, through the GigaCloud Marketplace and to and through third-party ecommerce websites, such as Amazon, Walmart, Home Depot, Overstock and Wayfair in the U.S., Rakuten in Japan and OTTO in Germany.", "stated"),
 ("Target", "customer", "filer_sells_to",
  "In addition to facilitating transactions in our GigaCloud Marketplace, we also procure highly rated products directly from manufacturers and sell them directly to and through third-party ecommerce websites such as Wayfair, Walmart, Home Depot, Amazon, Target and Overstock, or to individual customers through third-party ecommerce websites such as Amazon, OTTO, Target, Real and Rakuten.", "stated"),
 ("Real", "customer", "filer_sells_to",
  "In addition to facilitating transactions in our GigaCloud Marketplace, we also procure highly rated products directly from manufacturers and sell them directly to and through third-party ecommerce websites such as Wayfair, Walmart, Home Depot, Amazon, Target and Overstock, or to individual customers through third-party ecommerce websites such as Amazon, OTTO, Target, Real and Rakuten.", "stated"),
]

ROWS["VSH"] = [
 ("Vishay GSI, Inc.", "subsidiary", "filer_owns",
  "Vishay GSI, Inc. (\"VGSI\"), a wholly owned subsidiary of the Company, is a defendant in litigation, 101 Frost Street Associates, L.P. v. United States Department of Energy (\"USDOE\") et al., pending before the United States District Court for the Eastern District of New York.", "stated"),
 ("101 Frost Street Associates, L.P.", "litigation_counterparty", "other",
  "Vishay GSI, Inc. (\"VGSI\"), a wholly owned subsidiary of the Company, is a defendant in litigation, 101 Frost Street Associates, L.P. v. United States Department of Energy (\"USDOE\") et al., pending before the United States District Court for the Eastern District of New York.", "stated"),
 ("Ametherm, Inc.", "acquirer_of", "filer_owns",
  "such as Ametherm, Inc.,", "stated"),
 ("MaxPower Semiconductor, Inc.", "acquirer_of", "filer_owns",
  "Our acquisition of MaxPower Semiconductor, Inc. (\"MaxPower\") adds leading edge silicon and silicon carbide technology to our MOSFETs product line.", "stated"),
 ("Nexperia", "other", "filer_buys_from",
  "Our acquisition of Nexperia's Newport fab in 2024 will enhance the manufacturing capacity and capabilities of our MOSFETs segment.", "stated"),
 ("Neptune 6 Limited", "acquirer_of", "filer_owns",
  "To effect the transaction, Vishay acquired a 100 % interest in the legal entity Neptune 6 Limited , and its wholly-owned operating subsidiary, Nexperia Newport Limited, which owns and operates the Newport facility.", "stated"),
 ("Nexperia Newport Limited", "subsidiary", "filer_owns",
  "To effect the transaction, Vishay acquired a 100 % interest in the legal entity Neptune 6 Limited , and its wholly-owned operating subsidiary, Nexperia Newport Limited, which owns and operates the Newport facility.", "stated"),
 ("Vishay Precision Group", "licensor", "other",
  "Vishay Precision Group is using the Vishay name under license from us, which could result in product and market confusion or the loss of certain of our rights to the Vishay name .", "stated"),
 ("Vishay Precision Group, Inc.", "other", "other",
  "10.35 Master Separation and Distribution Agreement, dated June 22, 2010, by and among Vishay Intertechnology, Inc. and Vishay Precision Group, Inc.", "stated"),
 ("Vishay Israel Ltd.", "subsidiary", "filer_owns",
  "10.5† Employment Agreement, dated January 1, 2004, between Vishay Israel Ltd. (a wholly owned subsidiary of Vishay Intertechnology, Inc.) and Marc Zandman.", "stated"),
 ("Vishay Americas, Inc.", "subsidiary", "filer_owns",
  "10.11† Employment Agreement, dated February 15, 2018, between Vishay Americas, Inc. (a wholly owned subsidiary of Vishay Intertechnology, Inc.), Vishay Intertechnology, Inc., and Joel Smejkal.", "stated"),
 ("Vishay Dale Electronics, LLC", "subsidiary", "filer_owns",
  "10.12† Amendment to Employment Agreement between Vishay Dale Electronics, LLC (a wholly owned subsidiary of Vishay Intertechnology, Inc.), Vishay Intertechnology, Inc., and Joel Smejkal dated May 20, 2020.", "stated"),
 ("Vishay Europe GmbH", "subsidiary", "filer_owns",
  "10.16† Employment Agreement, dated February 15, 2018, between Vishay Europe GmbH (an indirect wholly owned subsidiary of Vishay Intertechnology, Inc.), Vishay Intertechnology, Inc., and Lori Lipcaman.", "stated"),
 ("Siliconix incorporated", "subsidiary", "filer_owns",
  "10.24† Employment Agreement, dated July 14, 2022, between Siliconix incorporated (a wholly owned subsidiary of Vishay Intertechnology, Inc.), Vishay Intertechnology, Inc. and Roy Shoshani.", "stated"),
 ("Vishay Electronic GmbH", "subsidiary", "filer_owns",
  "10.28† First Amendment to Employment Agreement, dated February 23, 2021, between Vishay Electronic GmbH (an indirect wholly owned subsidiary of Vishay Intertechnology, Inc.), Vishay Intertechnology, Inc., and Andreas Randebrock.", "stated"),
 ("JPMorgan Chase Bank, N.A.", "lender_or_financing", "other",
  "The Company maintains a credit agreement with a consortium of banks led by JPMorgan Chase Bank, N.A., as administrative agent, and the lenders (the \"Credit Facility\").", "stated"),
 ("MUFG Bank Ltd.", "lender_or_financing", "other",
  "JPMorgan* 23.1 % MUFG Bank Ltd.* 20.9 % HSBC* 18.2 % * Participant in Credit Facility", "stated"),
 ("HSBC", "lender_or_financing", "other",
  "JPMorgan* 23.1 % MUFG Bank Ltd.* 20.9 % HSBC* 18.2 % * Participant in Credit Facility", "stated"),
]

def main():
    summary = {}
    problems = []
    for tic, rows in ROWS.items():
        src = glob.glob(os.path.join(IN_DIR, f"{tic}_*.txt"))
        assert len(src) == 1, (tic, src)
        path = src[0]
        text = open(path, encoding="utf-8").read()
        header = text.splitlines()[0]
        # header form: "# TICK FORM period YYYY-MM-DD filed ..."
        parts = header.split()
        form = parts[2]
        period = parts[4]
        out_rows = []
        seen = set()
        for (target, rel, direc, quote, cert) in rows:
            ok = True
            if rel not in RELS: problems.append((tic, target, "bad relation", rel)); ok = False
            if direc not in DIRS: problems.append((tic, target, "bad direction", direc)); ok = False
            if cert not in CERTS: problems.append((tic, target, "bad certainty", cert)); ok = False
            if len(quote) > 400: problems.append((tic, target, "quote too long", len(quote))); ok = False
            if quote not in text: problems.append((tic, target, "quote NOT substring", quote[:80])); ok = False
            key = (target, rel)
            if key in seen: problems.append((tic, target, "duplicate target+relation", rel)); ok = False
            seen.add(key)
            if ok:
                out_rows.append({"source": tic, "target": target, "relation": rel, "direction": direc,
                                 "quote": quote, "form": form, "period": period, "certainty": cert})
        outp = os.path.join(OUT_DIR, f"{tic}.jsonl")
        with open(outp, "w", encoding="utf-8") as f:
            for r in out_rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        summary[tic] = (len(out_rows), len(rows), form, period, outp)
    for k, v in summary.items():
        print(k, "written", v[0], "of", v[1], "form", v[2], "period", v[3], v[4])
    print("PROBLEMS:")
    for p in problems: print(p)

if __name__ == "__main__":
    main()
