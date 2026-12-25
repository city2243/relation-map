import sys; sys.path.insert(0, '/tmp/claude-0/s/701532693709/scratchpad')
from b4lib_relmap import emit
VIAV_COMP = "OSP competitors include providers of anti-counterfeiting technologies such as Giesecke & Devrient and Crane NXT; special-effect pigments such as GNMI Group and FYOTEC; optical coatings companies such as Materion, Zhejiang Crystal-Optech Co Ltd. and Platinum Optics Technology, Inc.; and manufacturers of passive and other optical components such as Coherent."
SPIRENT_Q = "On October 16, 2025, the Company acquired Spirent Communications plc’s (Spirent) high-speed ethernet, network security and channel emulation testing business (collectively, the HSE and CE business) from Keysight Technologies, Inc. (Keysight)."
viav = [
 ("Giesecke & Devrient", "competitor", "peer", VIAV_COMP, "stated"),
 ("Crane NXT", "competitor", "peer", VIAV_COMP, "stated"),
 ("GNMI Group", "competitor", "peer", VIAV_COMP, "stated"),
 ("FYOTEC", "competitor", "peer", VIAV_COMP, "stated"),
 ("Materion", "competitor", "peer", VIAV_COMP, "stated"),
 ("Zhejiang Crystal-Optech Co Ltd.", "competitor", "peer", VIAV_COMP, "stated"),
 ("Platinum Optics Technology, Inc.", "competitor", "peer", VIAV_COMP, "stated"),
 ("Coherent", "competitor", "peer", VIAV_COMP, "stated"),
 ("Spirent Communications plc", "acquirer_of", "filer_owns", SPIRENT_Q, "stated"),
 ("Keysight Technologies, Inc.", "other", "filer_buys_from", SPIRENT_Q, "stated"),
 ("Jackson Labs Technologies, LLC", "acquirer_of", "filer_owns", "On October 5, 2022, the Company acquired all of the equity of Jackson Labs Technologies, LLC (Jackson Labs), a privately held company which specializes in PNT solutions for critical infrastructure serving both military and civilian applications.", "stated"),
 ("Inertial Labs", "acquirer_of", "filer_owns", "In fiscal 2026, the indemnity holdback was reduced by $ 1.1 million from noncash financing activities and the Company paid the remaining $ 13.9 million to the Inertial Labs shareholders.", "stated"),
 ("Direct Optical Research Company", "acquirer_of", "filer_owns", "On July 9, 2026, the Company completed the acquisition of substantially all of the assets of Direct Optical Research Company, a provider of optical fiber connector end-face quality measurement systems and interferometer technology.", "stated"),
 ("Sensorsan Sensor Teknolojileri Anonim Sirketi", "investee", "filer_owns", "The Company acquired an equity interest in Sensorsan Sensor Teknolojileri Anonim Sirketi (Sensorsan), a privately held entity and owns 40 % percent of Sensorsan, through its acquisition of Inertial Labs.", "stated"),
 ("Sensorsan Sensor Teknolojileri Anonim Sirketi", "customer", "filer_sells_to", "The Company sells certain products to Sensorsan. During the fiscal years ended June 27, 2026 and June 28, 2025, revenue from sales to Sensorsan was $ 6.5 million and $ 1.8 million, respectively.", "stated"),
 ("Tel-Instrument Electronics Corp.", "litigation_counterparty", "other", "In July 2023, the Court of Appeals in the State of Kansas affirmed a lower court decision in a case filed by Aeroflex Wichita (Aeroflex), a VIAVI subsidiary, against Tel-Instrument Electronics Corp. (TIC) and two of its employees with total damages of $ 7.3 million owed to VIAVI.", "stated"),
 ("Wells Fargo Bank, National Association", "lender_or_financing", "other", "Credit Agreement, dated as of December 30, 2021, among Viavi Solutions Inc. and certain of its subsidiaries, the lenders party thereto and Wells Fargo Bank, National Association, as agent", "stated"),
]
emit('VIAV', viav)

PC_SUP1 = "Our semiconductor suppliers include many of the world’s largest memory manufacturers, including Samsung Semiconductor, Inc., Micron Technology, Inc., SK hynix, Inc., International Business Machines Corporation, and Kioxia Holdings Corporation."
PC_SUP2 = "They also include some of the world’s largest providers of computing, communications and graphics processors, including Intel Corporation (“Intel”), Advanced Micro Devices, Inc. and TD SYNNEX Corporation;"
PC_SUP3 = "as well as providers of subsystems including Intel; networking products including Super Micro Computer, Inc. and Juniper Networks, Inc.; and suppliers of software products."
PC_CM = "Our contract manufacturers include NEC Corporation, Advantech Co., Ltd. and Celestica Inc."
CREE = "We have a 51 % ownership interest in Cree Venture LED Company Limited (“Cree Joint Venture”), with the remaining 49 % ownership interest held by San’an Optoelectronics Co., Ltd (“San’an”)."
peng = [
 ("Samsung Semiconductor, Inc.", "supplier", "filer_buys_from", PC_SUP1, "stated"),
 ("Micron Technology, Inc.", "supplier", "filer_buys_from", PC_SUP1, "stated"),
 ("SK hynix, Inc.", "supplier", "filer_buys_from", PC_SUP1, "stated"),
 ("International Business Machines Corporation", "supplier", "filer_buys_from", PC_SUP1, "stated"),
 ("Kioxia Holdings Corporation", "supplier", "filer_buys_from", PC_SUP1, "stated"),
 ("Intel Corporation", "supplier", "filer_buys_from", PC_SUP2, "stated"),
 ("Advanced Micro Devices, Inc.", "supplier", "filer_buys_from", PC_SUP2, "stated"),
 ("TD SYNNEX Corporation", "supplier", "filer_buys_from", PC_SUP2, "stated"),
 ("Super Micro Computer, Inc.", "supplier", "filer_buys_from", PC_SUP3, "stated"),
 ("Juniper Networks, Inc.", "supplier", "filer_buys_from", PC_SUP3, "stated"),
 ("NEC Corporation", "contract_manufacturer", "filer_buys_from", PC_CM, "stated"),
 ("Advantech Co., Ltd.", "contract_manufacturer", "filer_buys_from", PC_CM, "stated"),
 ("Celestica Inc.", "contract_manufacturer", "filer_buys_from", PC_CM, "stated"),
 ("Cree Venture LED Company Limited", "joint_venture", "filer_owns", CREE, "stated"),
 ("San’an Optoelectronics Co., Ltd", "joint_venture", "peer", CREE, "stated"),
 ("SMART Modular Technologies (LX) S.à r.l.", "subsidiary", "filer_owns", "SMART Modular Technologies (LX) S.à r.l. (our wholly owned subsidiary, the “Brazil Seller”)", "stated"),
 ("Lexar Europe B.V.", "other", "other", "Lexar Europe B.V. (the “Brazil Purchaser”)", "stated"),
 ("Shenzhen Longsys Electronics Co., Ltd.", "other", "other", "Shenzhen Longsys Electronics Co., Ltd. (“Longsys”), solely with respect to certain provisions therein", "stated"),
 ("Shanghai Intelligent Memory Semiconductor Co., Ltd.", "other", "other", "Shanghai Intelligent Memory Semiconductor Co., Ltd., and, solely with respect to certain provisions therein, Penguin Solutions.", "stated"),
 ("Zilia Technologies Indústria e Comércio de Componentes Eletrônicos Ltda.", "other", "other", "the Company sold its equity interest in Zilia Technologies including rights to a deferred cash adjustment to the Buyer", "stated"),
 ("Stratus Technologies", "acquirer_of", "filer_owns", "which related to our 2023 acquisition of Stratus Technologies.", "stated"),
 ("Celestial AI", "investee", "filer_owns", "As of August 29, 2025, our non-marketable equity investments included preferred shares of Celestial AI, a privately held artificial intelligence company, with a carrying value of $ 5.2 million.", "stated"),
 ("Marvell Technology, Inc.", "other", "other", "On February 2, 2026, Marvell Technology, Inc. (“Marvell”) completed its acquisition of Celestial AI.", "stated"),
 ("SK Telecom Co., Ltd.", "other", "other", "the Securities Purchase Agreement that we entered into with SK Telecom Co., Ltd. (“SKT”) on July 14, 2024 (the “SKT Purchase Agreement”)", "stated"),
 ("OCP Foundation", "other", "other", "For example, we have contributed certain technology related to our products to the OCP Foundation, a non-profit entity that shares and develops such information with the technology community, under the Open Web Foundation License.", "stated"),
]
emit('PENG', peng)
