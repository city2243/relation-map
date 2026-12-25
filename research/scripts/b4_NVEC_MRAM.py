import sys; sys.path.insert(0, '/tmp/claude-0/s/701532693709/scratchpad')
from b4lib_relmap import emit
NVEC = [
 ("America II Electronics, Inc.", "distributor", "filer_sells_to", "Distributors of our products include America II Electronics, Inc., Angst+Pfister Sensors and Power, and Digi-Key Corporation.", "stated"),
 ("Angst+Pfister Sensors and Power", "distributor", "filer_sells_to", "Distributors of our products include America II Electronics, Inc., Angst+Pfister Sensors and Power, and Digi-Key Corporation.", "stated"),
 ("Digi-Key Corporation", "distributor", "filer_sells_to", "Distributors of our products include America II Electronics, Inc., Angst+Pfister Sensors and Power, and Digi-Key Corporation.", "stated"),
]
MRAM_Q_COMP1 = "Our principal competitors to our Toggle MRAM products include companies that offer nonvolatile SRAM (NVSRAM), SRAM, and FRAM products, such as Infineon, Fujitsu, Integrated Silicon Solution (ISSI), Macronix, Microchip, Micron, Renesas, Samsung and Toshiba."
MRAM_Q_COMP2 = "Our STT-MRAM products replace discrete NOR, DRAM and NVSRAM where persistence is required and thus compete with DRAM and NVSRAM suppliers such as Hynix, Micron, Winbond, Samsung, and several other smaller companies."
MRAM_Q_AVAL = "In the future we may also face competition from companies developing MRAM technologies, such as Avalanche, Samsung and other larger and smaller semiconductor companies."
MRAM_Q_ATP = "We utilize third-party industry-leading assembly and test sub-contractors, including Amkor, OSE, GTC, ChipMos and Sigurd UTC."
MRAM = [
 ("GLOBALFOUNDRIES Singapore Pte. Ltd.", "foundry", "filer_buys_from", "We use a single foundry, GLOBALFOUNDRIES Singapore Pte. Ltd., for production of higher density products on advanced technology nodes.", "stated"),
 ("GLOBALFOUNDRIES Inc.", "partner", "peer", "Since October 17, 2014, the Company has participated in a joint development agreement (JDA) with GLOBALFOUNDRIES Inc. (GF), a semiconductor foundry, for the joint development of STT-MRAM technology to produce a family of discrete and embedded MRAM technologies.", "stated"),
 ("Amkor", "assembly_test_packaging", "filer_buys_from", MRAM_Q_ATP, "stated"),
 ("OSE", "assembly_test_packaging", "filer_buys_from", MRAM_Q_ATP, "stated"),
 ("GTC", "assembly_test_packaging", "filer_buys_from", MRAM_Q_ATP, "stated"),
 ("ChipMos", "assembly_test_packaging", "filer_buys_from", MRAM_Q_ATP, "stated"),
 ("Sigurd UTC", "assembly_test_packaging", "filer_buys_from", MRAM_Q_ATP, "stated"),
 ("Infineon", "competitor", "peer", MRAM_Q_COMP1, "stated"),
 ("Fujitsu", "competitor", "peer", MRAM_Q_COMP1, "stated"),
 ("Integrated Silicon Solution (ISSI)", "competitor", "peer", MRAM_Q_COMP1, "stated"),
 ("Macronix", "competitor", "peer", MRAM_Q_COMP1, "stated"),
 ("Microchip", "competitor", "peer", MRAM_Q_COMP1, "stated"),
 ("Micron", "competitor", "peer", MRAM_Q_COMP1, "stated"),
 ("Renesas", "competitor", "peer", MRAM_Q_COMP1, "stated"),
 ("Samsung", "competitor", "peer", MRAM_Q_COMP1, "stated"),
 ("Toshiba", "competitor", "peer", MRAM_Q_COMP1, "stated"),
 ("Hynix", "competitor", "peer", MRAM_Q_COMP2, "stated"),
 ("Winbond", "competitor", "peer", MRAM_Q_COMP2, "stated"),
 ("Avalanche", "competitor", "peer", MRAM_Q_AVAL, "conditional"),
 ("Freescale Semiconductor, Inc.", "other", "other", "In June 2008, Freescale Semiconductor, Inc. (now a wholly-owned subsidiary of NXP Semiconductors N.V.), spun-out its MRAM business as Everspin.", "stated"),
]
emit('NVEC', NVEC)
emit('MRAM', MRAM)
