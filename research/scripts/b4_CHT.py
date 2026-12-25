import sys; sys.path.insert(0, '/tmp/claude-0/s/701532693709/scratchpad')
from b4lib_relmap import emit
Q_FUJ = "In January 2024, we entered into a two-year strategic memorandum of understanding, or MOU, with Fujitsu to jointly develop an IOWN-based All-Photonics Network (APN) in Taiwan."
Q_NTT = "In August 2024, pursuant to our October 2023 MOU with NTT Corporation, we launched the world’s first international IOWN APN between Taiwan and Japan, advancing the IOWN initiative."
Q_MTI = "In 2025, we also partnered with Microelectronics Technology Inc. (MTI) to secure its place as one of the seven global recipients of the U.S. National Telecommunications and Information Administration (NTIA) Notice of Funding Opportunity (NOFO2) program, aiming to advance Taiwan’s 5G Open RAN technologies onto the international stage."
Q_AST = "In 2025, we partnered with Astranis, a U.S. company, to launch Taiwan’s first dedicated communication satellite, which will enhance the resilience of our communication network."
Q_AST2 = "Furthermore, in April 2025, we entered into an agreement with Astranis Space Technologies Corp. for a dedicated micro-geostationary orbit, or micro-GEO, capacity for Taiwan to enhance network resilience."
Q_SES = "Furthermore, we signed an exclusive distribution agreement for OneWeb Low Earth Orbit, or LEO, and SES Medium Earth Orbit, or MEO, satellite services in 2023 and 2024, respectively."
Q_EUT = "In November 2023, we entered into an exclusive distribution agreement with Eutelsat Group for the distribution of OneWeb LEO satellite services."
Q_STL = "In March 2023, we entered into an agreement with Singapore Telecommunications Limited to jointly invest in a new satellite project to upgrade and replace our aging ST-2 satellite."
Q_APT = "In May 2022, we obtained 900MHz band 2x10MHz bandwidth spectrum and equipment from Asia Pacific Telecom Co. Ltd. (merged with Far EasTone Telecommunications Co., Ltd., or Far EasTone) in consideration of approximately NT$1.9 billion to enhance network performance."
Q_LL = "leased line services: major competitors in this field are three fixed line operators, namely Taiwan Fixed Network Co., Ltd, New Century Infocomm Tech. Co., Ltd. and Far EasTone Telecommunications Co., Ltd."
Q_CYB = "Our major competitors in cybersecurity include Acer Cyber Security Inc. and ISSDU Inc. in terms of cybersecurity professional services and TAIWAN-CA Inc. in terms of identification business."
Q_CH = "Furthermore, to expand our sales channels, we also implement an external sales agent system by collaborating with SENAO, Synnex Technology and International Corporation, enabling us to extend customer services nationwide."
Q_CLOUD = "will cooperate with international public cloud service providers, including Google Cloud Platform, or GCP, Amazon Web Service, or AWS, and Microsoft Azure, to deliver hybrid cloud solutions to enterprise customers"
Q_INV = "we established a wholly-owned subsidiary, CHT InventAI Co., Ltd. (“InventAI”) in October 2025, focusing on providing AI-driven DeepFlow (intelligent analytics) and DeepVoice (customer insights) solutions to clients across a wide range of sectors, including telecommunications, financial services, manufacturing, transportation, healthcare and government."
Q_CHTM = "we established Chunghwa Telecom Malaysia Sdn. Bhd. (“CHTM”) in June 2025 through our Singapore subsidiary"
Q_SENAO = "As of December 31, 2025, our subsidiary, Senao International Co., Ltd. had short-term unsecured loans of NT$0.3 billion (US$10.8 million) at interest rates ranging from 2.05% to 2.08%."
Q_LED = "Light Era Development Co., Ltd. (“LED”) , a wholly owned subsidiary of the Company, engages mainly in development of property for rent and sale."
Q_SEC = "In addition, we cooperate with our subsidiary, CHT Security Co., Ltd., to provide HiNet Advanced Networks Defense System, or ANDs, and Web Application Firewall, or WAF."
Q_CHPT = "This trend was mainly due to changes in the contribution from one of our subsidiaries, CHPT, which is a semiconductor testing company."
Q_CHTJ = "Providing diversified family education digital services 65 65 Chunghwa Telecom Japan Co., Ltd. (“CHTJ”)"
Q_CHPTJ = "Design and after-sale services of semiconductor testing components and printed circuit board 100 100 CHPT Japan Co., Ltd."
Q_PRIME = "Sale and manufacturing of smart equipment, smart factory software and hardware integration and technical consulting service 54 54 Prime Asia Investments Group Ltd."
Q_SEA = "The Company invested and established a joint venture, CHT SEA, with Delta Electronics, Inc. and Kwang Hsing Industrial Co., Ltd. and obtained 51 % ownership interest of CHT SEA."
Q_CULT = "h. Chunghwa’s Board of Directors approved an investment in Cultural Content Industry Fund in February 2024."
Q_CDCC = "Chunghwa and CDCC Capital invested a total of $ 650 million in December 2025 (classified as other assets - prepayments for investments)."
Q_ASSOC = "Associate Taiwan International Ports Logistics Corporation Associate Senao Networks, Inc."
Q_PT = "Associate PT. CHT Infinity Indonesia Subsidiary of the Company’s associate, CISG Click Force Co., Ltd."
Q_RP = "Ba Gua Liao Foundation Substantial related party of SENAO Chi Yue Charity Foundation Substantial related party of SENAO Tsann Kuen Enterprise Co., Ltd."
Q_FARG = "The Board of Directors of LED resolved to sign a joint construction and separate sale contract with Farglory Land Development Co., Ltd. in June 2021."
Q_LBT = "LED entrusts Land Bank of Taiwan to execute fund control and property right management for the land held under development."
Q_FUBON = "Chunghwa acquired the 10-year unsecured cumulative subordinated corporate bond of Fubon Life Insurance Co., Ltd. at the amount of $ 2,000 million in October 2024."
Q_MERC = "CHTSC acquired the 10-year secured cumulative subordinated corporate bond of Mercuries Life Insurance Co., Ltd. at the amount of $ 20 million in December 2025."
Q_LFC = "Dr. Chien is currently the independent director of Appier Group Inc., Japan, Airoha Technology Corp., Uni-President Enterprises Corp., and ASUSTeK Computer Inc."
Q_SML = "He also serves as the independent director of Taiwan Fertilizer Co., Ltd. since July 2021 and the independent director of AP Biosciences Inc., and Sunny Friend Environmental Technology Co., Ltd. since 2023."
Q_YCT = "Mr. Tu also serves as an independent director of PChome Online Inc. since 2023."
Q_IKO = "Mr. Ko currently serves as the Chairman of Creative Sensor Inc. and Teco Image Systems Co., Ltd., and also serves as the independent director of Genetics Generation Advancement Corp. since 2020."
Q_JLY = "He has served as an independent director of TATUNG COMPANY since December 2025."
Q_WHH = "She has held independent directorship at Unitech Printed Circuit Board Corp., Ltd. since June 2018, United Microelectronics Co., Ltd. since June 2021 and ANT Precision Industry Co., Ltd. since August 2021."
Q_WCL = "He is also a director of SENAO International Co., Ltd. since 2023."
rows = [
 ("Fujitsu", "partner", "peer", Q_FUJ, "stated"),
 ("NTT Corporation", "partner", "peer", Q_NTT, "stated"),
 ("Microelectronics Technology Inc. (MTI)", "partner", "peer", Q_MTI, "stated"),
 ("Astranis", "partner", "peer", Q_AST, "stated"),
 ("Astranis Space Technologies Corp.", "supplier", "filer_buys_from", Q_AST2, "stated"),
 ("SES", "distributor", "filer_buys_from", Q_SES, "stated"),
 ("Eutelsat Group", "distributor", "filer_buys_from", Q_EUT, "stated"),
 ("Singapore Telecommunications Limited", "partner", "peer", Q_STL, "stated"),
 ("Asia Pacific Telecom Co. Ltd.", "other", "filer_buys_from", Q_APT, "stated"),
 ("Taiwan Fixed Network Co., Ltd", "competitor", "peer", Q_LL, "stated"),
 ("New Century Infocomm Tech. Co., Ltd.", "competitor", "peer", Q_LL, "stated"),
 ("Far EasTone Telecommunications Co., Ltd.", "competitor", "peer", Q_LL, "stated"),
 ("Acer Cyber Security Inc.", "competitor", "peer", Q_CYB, "stated"),
 ("ISSDU Inc.", "competitor", "peer", Q_CYB, "stated"),
 ("TAIWAN-CA Inc.", "competitor", "peer", Q_CYB, "stated"),
 ("SENAO", "distributor", "filer_sells_to", Q_CH, "stated"),
 ("Synnex Technology", "distributor", "filer_sells_to", Q_CH, "stated"),
 ("Google Cloud Platform", "partner", "peer", Q_CLOUD, "conditional"),
 ("Amazon Web Service", "partner", "peer", Q_CLOUD, "conditional"),
 ("Microsoft Azure", "partner", "peer", Q_CLOUD, "conditional"),
 ("CHT InventAI Co., Ltd.", "subsidiary", "filer_owns", Q_INV, "stated"),
 ("Chunghwa Telecom Malaysia Sdn. Bhd.", "subsidiary", "filer_owns", Q_CHTM, "stated"),
 ("Senao International Co., Ltd.", "subsidiary", "filer_owns", Q_SENAO, "stated"),
 ("Light Era Development Co., Ltd.", "subsidiary", "filer_owns", Q_LED, "stated"),
 ("CHT Security Co., Ltd.", "subsidiary", "filer_owns", Q_SEC, "stated"),
 ("CHPT", "subsidiary", "filer_owns", Q_CHPT, "stated"),
 ("Chunghwa Telecom Japan Co., Ltd.", "subsidiary", "filer_owns", Q_CHTJ, "stated"),
 ("CHPT Japan Co., Ltd.", "subsidiary", "filer_owns", Q_CHPTJ, "stated"),
 ("Prime Asia Investments Group Ltd.", "subsidiary", "filer_owns", Q_PRIME, "stated"),
 ("CHT SEA", "joint_venture", "filer_owns", Q_SEA, "stated"),
 ("Delta Electronics, Inc.", "joint_venture", "peer", Q_SEA, "stated"),
 ("Kwang Hsing Industrial Co., Ltd.", "joint_venture", "peer", Q_SEA, "stated"),
 ("Cultural Content Industry Fund", "investee", "filer_owns", Q_CULT, "stated"),
 ("CDCC Capital", "partner", "peer", Q_CDCC, "stated"),
 ("Taiwan International Ports Logistics Corporation", "investee", "filer_owns", Q_ASSOC, "stated"),
 ("Senao Networks, Inc.", "investee", "filer_owns", Q_ASSOC, "stated"),
 ("PT. CHT Infinity Indonesia", "investee", "other", Q_PT, "stated"),
 ("CISG Click Force Co., Ltd.", "other", "other", Q_PT, "stated"),
 ("Tsann Kuen Enterprise Co., Ltd.", "other", "other", Q_RP, "stated"),
 ("Farglory Land Development Co., Ltd.", "partner", "peer", Q_FARG, "stated"),
 ("Land Bank of Taiwan", "other", "other", Q_LBT, "stated"),
 ("Fubon Life Insurance Co., Ltd.", "lender_or_financing", "other", Q_FUBON, "stated"),
 ("Mercuries Life Insurance Co., Ltd.", "lender_or_financing", "other", Q_MERC, "stated"),
 ("Appier Group Inc.", "other", "other", Q_LFC, "stated"),
 ("Airoha Technology Corp.", "other", "other", Q_LFC, "stated"),
 ("Uni-President Enterprises Corp.", "other", "other", Q_LFC, "stated"),
 ("ASUSTeK Computer Inc.", "other", "other", Q_LFC, "stated"),
 ("Taiwan Fertilizer Co., Ltd.", "other", "other", Q_SML, "stated"),
 ("AP Biosciences Inc.", "other", "other", Q_SML, "stated"),
 ("Sunny Friend Environmental Technology Co., Ltd.", "other", "other", Q_SML, "stated"),
 ("PChome Online Inc.", "other", "other", Q_YCT, "stated"),
 ("Creative Sensor Inc.", "other", "other", Q_IKO, "stated"),
 ("Teco Image Systems Co., Ltd.", "other", "other", Q_IKO, "stated"),
 ("Genetics Generation Advancement Corp.", "other", "other", Q_IKO, "stated"),
 ("TATUNG COMPANY", "other", "other", Q_JLY, "stated"),
 ("Unitech Printed Circuit Board Corp., Ltd.", "other", "other", Q_WHH, "stated"),
 ("United Microelectronics Co., Ltd.", "other", "other", Q_WHH, "stated"),
 ("ANT Precision Industry Co., Ltd.", "other", "other", Q_WHH, "stated"),
 ("SENAO International Co., Ltd.", "other", "other", Q_WCL, "stated"),
]
emit('CHT', rows)
