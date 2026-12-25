import glob, json, os, re, sys

BASE = '/tmp/claude-0/s/701532693709/scratchpad'
CAND = BASE + '/cand2'
OUT = BASE + '/out2'

RELS = {'supplier', 'foundry', 'assembly_test_packaging', 'contract_manufacturer', 'component_supplier',
        'customer', 'distributor', 'licensor', 'licensee', 'partner', 'joint_venture', 'investee',
        'subsidiary', 'acquirer_of', 'acquired_by', 'lender_or_financing', 'litigation_counterparty',
        'competitor', 'other'}
DIRS = {'filer_buys_from', 'filer_sells_to', 'filer_owns', 'owned_by', 'peer', 'other'}

S = 'stated'
C = 'conditional'

# (ticker, target, relation, direction, anchor-or-None (None = target string), certainty)
SPEC = []
def add(t, target, rel, d, anchor=None, cert=S):
    SPEC.append((t, target, rel, d, anchor, cert))

# ---------------- CIEN ----------------
for x in ['Marvell Technology', 'Credo Technology Group', 'Broadcom']:
    add('CIEN', x, 'competitor', 'peer', 'we expect to increasingly compete with additional companies')
for x in ['Cisco', 'Nokia', 'Amdocs', 'ServiceNow', 'Netcracker', 'Ericsson']:
    add('CIEN', x, 'competitor', 'peer', 'Competitors for our Blue Planet Automation Software')
add('CIEN', 'Nubis Communications', 'acquirer_of', 'filer_owns', 'On October 7, 2025, Ciena acquired')
add('CIEN', 'Nortel Networks Limited', 'other', 'other', 'Intellectual Property License Agreement dated as of March 19, 2010')
add('CIEN', 'Nortel', 'acquirer_of', 'filer_owns', 'acquisition of Nortel')

# ---------------- MPWR ----------------
for x in ['Analog Devices', 'Infineon Technologies', 'NXP Semiconductors', 'ON Semiconductor', 'Power Integrations',
          'Renesas Electronics', 'ROHM Semiconductor', 'Semtech', 'STMicroelectronics', 'Texas Instruments']:
    add('MPWR', x, 'competitor', 'peer', 'We consider our primary competitors to include')

# ---------------- CDNS ----------------
add('CDNS', 'Arm Limited', 'acquirer_of', 'filer_owns', 'On August 26, 2025, Cadence acquired')
add('CDNS', 'Rambus Inc.', 'acquirer_of', 'filer_owns', 'On September 6, 2023, Cadence acquired')
add('CDNS', 'Intrinsix Corporation', 'acquirer_of', 'filer_owns', 'On October 2, 2023, Cadence acquired')
add('CDNS', 'CEVA, Inc.', 'other', 'other', 'On October 2, 2023, Cadence acquired')
add('CDNS', 'Hexagon Smart Solutions AB', 'acquirer_of', 'filer_owns',
    'On September 4, 2025, Cadence entered into a definitive agreement', C)
add('CDNS', 'BETA CAE', 'acquirer_of', 'filer_owns', 'acquisition of BETA CAE in fiscal 2024')
add('CDNS', 'VLAB Works', 'acquirer_of', 'filer_owns', 'our acquisition of a holding company containing the VLAB Works business')
add('CDNS', 'Secure-IC', 'acquirer_of', 'filer_owns', 'our acquisition of Secure-IC')
add('CDNS', 'Synopsys, Inc.', 'competitor', 'peer', 'Key competitors include')
add('CDNS', 'Ansys, Inc.', 'competitor', 'peer', 'Key competitors include')
add('CDNS', 'Siemens EDA', 'competitor', 'peer', 'Key competitors include')
for x in ['Keysight Technologies, Inc.', 'Schrödinger, Inc.', 'CEVA, Inc.']:
    add('CDNS', x, 'competitor', 'peer', 'U.S.-based competitors include')
add('CDNS', 'Altium Limited', 'competitor', 'peer', 'international competitors include')
add('CDNS', 'Zuken, Inc.', 'competitor', 'peer', 'international competitors include')
for x in ['Huada Empyrean', 'Xpeedic Technology', 'X-EPIC', 'Primarius Technologies', 'Univista', 'Giga Design Automation']:
    add('CDNS', x, 'competitor', 'peer', 'emerging players in China such as')

# ---------------- DIOD ----------------
JV_ANCHOR = 'In June 2025, the Company entered into a joint venture agreement with Global'
add('DIOD', 'Global Advanced Packaging Test Limited', 'partner', 'peer', JV_ANCHOR)
add('DIOD', 'ATX Semiconductor SDN', 'joint_venture', 'peer', JV_ANCHOR)
add('DIOD', 'ATX Semiconductor SDN', 'investee', 'filer_owns', JV_ANCHOR)
add('DIOD', 'Fortemedia, Inc.', 'acquirer_of', 'filer_owns', 'In October 2024, we completed our acquisition of Fortemedia, Inc.')
add('DIOD', 'Lite-On Semiconductor', 'acquirer_of', 'filer_owns', 'In 2020, we acquired Lite-On Semiconductor')
add('DIOD', 'Atlas Magnetics, Co', 'investee', 'filer_owns',
    'Atlas is an early stage privately held fabless wafer design company in which the Company holds a majority equity interest')
RP_ANCHOR = 'We conduct business with the following related parties'
add('DIOD', 'Keylink International (B.V.I.) Inc.', 'other', 'other', RP_ANCHOR)
add('DIOD', 'Nuvoton Technology Corporation', 'other', 'other', RP_ANCHOR)
add('DIOD', 'Jiyuan Crystal Photoelectric Frequency Technology Ltd.', 'other', 'other', RP_ANCHOR)
add('DIOD', 'Atlas Magnetics, Co', 'other', 'other', RP_ANCHOR)
add('DIOD', 'TF Semiconductor Solutions, Inc.', 'other', 'other', 'related to the sale of TF Semiconductor Solutions, Inc.')
add('DIOD', 'Bank of America N.A.', 'lender_or_financing', 'other', 'Third Amended and Restated Credit Agreement')

# ---------------- RMBS ----------------
LIC_ANCHOR = 'Leading semiconductor and electronic system companies, such as'
for x in ['AMD', 'Amlogic', 'Broadcom', 'CXMT', 'IBM', 'Infineon', 'Kioxia', 'Marvell', 'MediaTek', 'Micron', 'Nanya',
          'Nuvoton', 'NVIDIA', 'Phison', 'Qualcomm', 'Samsung', 'Silicon Motion', 'SK hynix', 'Socionext',
          'STMicroelectronics', 'Toshiba', 'Western Digital', 'Winbond']:
    add('RMBS', x, 'licensee', 'filer_sells_to', LIC_ANCHOR)
CUST_ANCHOR = 'Our memory interface chips are sold to major DRAM manufacturers'
for x in ['Micron', 'Samsung', 'SK hynix']:
    add('RMBS', x, 'customer', 'filer_sells_to', CUST_ANCHOR)
COMP_ANCHOR = 'In the memory interface chip market, we compete'
for x in ['Monolithic Power Systems', 'Montage Technology', 'Renesas', 'Texas Instruments']:
    add('RMBS', x, 'competitor', 'peer', COMP_ANCHOR)
add('RMBS', 'Cadence', 'competitor', 'peer', 'such as Cadence and Synopsys')
add('RMBS', 'Synopsys', 'competitor', 'peer', 'such as Cadence and Synopsys')
add('RMBS', 'PLDA Group', 'acquirer_of', 'filer_owns', '2021 acquisition of the PLDA Group')
add('RMBS', '237 North First Street Holdings, LLC', 'other', 'other',
    'The Company has a lease agreement with 237 North First Street Holdings, LLC')

# ---------------- JBL ----------------
add('JBL', 'Hanley Energy Group', 'acquirer_of', 'filer_owns', 'we completed the acquisition of Hanley Energy Group')
add('JBL', 'Rebound Technologies Group Holdings Limited', 'acquirer_of', 'filer_owns',
    'completed the acquisition of Rebound Technologies Group Holdings Limited')
add('JBL', 'Mikros Technologies LLC', 'acquirer_of', 'filer_owns', 'completed the acquisition of Mikros Technologies LLC')
add('JBL', 'ProcureAbility Inc.', 'acquirer_of', 'filer_owns', 'completed the acquisition of ProcureAbility Inc.')
add('JBL', 'Pharmaceutics International, Inc.', 'acquirer_of', 'filer_owns', 'In connection with the acquisition of Pii')
add('JBL', 'BYD Electronic (International) Co. Ltd.', 'other', 'filer_sells_to', 'agreed to sell to an affiliate of BYD Electronic')

# ---------------- FSLR ----------------
SR_ANCHOR = 'Silicon Ranch Corporation and NextEra Energy each accounted for 10% or more of our modules business'
add('FSLR', 'Silicon Ranch Corporation', 'customer', 'filer_sells_to', SR_ANCHOR)
add('FSLR', 'NextEra Energy', 'customer', 'filer_sells_to', SR_ANCHOR)
add('FSLR', 'BP Solar Holding LLC', 'customer', 'filer_sells_to', 'we terminated various master supply agreements with BP Solar Holding LLC')
BP_ANCHOR = 'On September 30, 2025, First Solar filed a complaint in the Supreme Court of the State of New York asserting that BP Solar Holding LLC'
add('FSLR', 'BP Solar Holding LLC', 'litigation_counterparty', 'other', BP_ANCHOR)
add('FSLR', 'Lightsource Renewable Energy Trading, LLC', 'litigation_counterparty', 'other', BP_ANCHOR)
add('FSLR', 'Mundra Solar PV Limited', 'litigation_counterparty', 'other', 'On April 15, 2025, Mundra Solar PV Limited')
MUN_ANCHOR = 'alleging that Mundra as well as its affiliates'
for x in ['Mundra Solar Energy Ltd.', 'Adani Solar USA Inc.', 'Adani Solar USA LLC', 'Adani Solar']:
    add('FSLR', x, 'litigation_counterparty', 'other', MUN_ANCHOR)
JIN_ANCHOR = 'On February 25, 2025, First Solar filed suit'
for x in ['JinkoSolar Holding Co., Ltd.', 'Jinko Solar Co., Ltd.', 'Jinko Solar (Vietnam) Industries Co. Ltd.',
          'Jinko Solar Technology Sdn. Bhd.', 'Zhejiang Jinko Solar Co., Ltd.', 'JinkoSolar (U.S.) Holding Inc.',
          'JinkoSolar (U.S.) Inc.', 'Jinko Solar (U.S.) Manufacturing Inc.', 'Jinko Solar (U.S.) Industries Inc.']:
    add('FSLR', x, 'litigation_counterparty', 'other', JIN_ANCHOR)
CAN_ANCHOR = 'On May 9, 2025, First Solar filed suit'
for x in ['Canadian Solar Inc.', 'CSI Solar Co., Ltd.', 'Canadian Solar Manufacturing (Thailand) Co., Ltd.',
          'Canadian Solar International Limited', 'Canadian Solar (USA) Inc.', 'Canadian Solar US Module Manufacturing Corporation']:
    add('FSLR', x, 'litigation_counterparty', 'other', CAN_ANCHOR)
add('FSLR', 'Southern Power Company', 'litigation_counterparty', 'other', 'In July 2021, Southern Power Company filed an arbitration demand')
add('FSLR', 'FS India Solar Ventures Private Limited', 'subsidiary', 'filer_owns',
    'our indirect wholly-owned subsidiary, entered into a finance agreement')
JY_ANCHOR = 'the joint yieldco formed by First Solar and SunPower Corporation'
add('FSLR', '8point3 Energy Partners LP', 'joint_venture', 'peer', JY_ANCHOR)
add('FSLR', 'SunPower Corporation', 'joint_venture', 'peer', JY_ANCHOR)

# ---------------- HPE ----------------
for x in ['Cisco Systems, Inc.', 'Arista Networks Inc', 'Nokia Corporation', 'Huawei Technologies Co. Ltd.',
          'Ciena Corporation', 'NVIDIA Corporation', 'Extreme Networks, Inc.', 'Palo Alto Networks, Inc.',
          'Fortinet, Inc.', 'Zscaler, Inc.', 'Netskope, Inc.', 'RUCKUS Networks', 'Ubiquiti, Inc.', 'Nile, Inc.',
          'Meter, Inc.']:
    add('HPE', x, 'competitor', 'peer')
for x in ['Dell Technologies Inc.', 'Super Micro Computer, Inc.', 'Lenovo Group Ltd.',
          'Fujitsu Network Communications, Inc.', 'Atos Information Technology Incorporated']:
    add('HPE', x, 'competitor', 'peer')
SUP_ANCHOR = 'Intel and AMD as suppliers of certain x86 processors'
add('HPE', 'Intel', 'supplier', 'filer_buys_from', SUP_ANCHOR)
add('HPE', 'AMD', 'supplier', 'filer_buys_from', SUP_ANCHOR)
add('HPE', 'Broadcom', 'supplier', 'filer_buys_from', 'Broadcom and others for industry standard')
add('HPE', 'NVIDIA', 'supplier', 'filer_buys_from', 'NVIDIA for Graphics Processing Units')
add('HPE', 'NVIDIA', 'partner', 'peer', 'co-engineered with NVIDIA')
add('HPE', 'Juniper Networks, Inc.', 'acquirer_of', 'filer_owns', 'completed the Juniper Networks, Inc.')
add('HPE', 'OpsRamp', 'acquirer_of', 'filer_owns', 'through the acquisitions of OpsRamp')
add('HPE', 'Morpheus Data', 'acquirer_of', 'filer_owns', 'completed the acquisition of Morpheus Data')
add('HPE', 'H3C Holdings Limited', 'subsidiary', 'filer_owns', 'our then subsidiary, H3C Holdings Limited')
add('HPE', 'H3C Technologies Co., Limited', 'subsidiary', 'filer_owns', 'total issued share capital of H3C Technologies')
add('HPE', 'Unisplendour International Technology Limited', 'other', 'filer_sells_to')
add('HPE', 'Shenzhen Zhaohua Information and Communication Technology Phase I Private Equity Investment Fund Partnership (Limited Partnership)', 'other', 'filer_sells_to')
add('HPE', 'Hefei Huaxin Mingzhu Equity Investment Partnership L.P.', 'other', 'filer_sells_to')
add('HPE', 'Ningbo Yongning Yinshu Venture Capital Partnership (Limited Partnership)', 'other', 'filer_sells_to')
add('HPE', 'JPMorgan Chase Bank, N.A.', 'lender_or_financing', 'other')
add('HPE', 'Citibank, N.A.', 'lender_or_financing', 'other')
add('HPE', 'Hewlett-Packard India Sales Private Ltd', 'other', 'other')
add('HPE', 'HP Inc.', 'other', 'other', 'Shared Litigation with HP Inc.')
add('HPE', 'DXC Technology Company', 'other', 'other')
add('HPE', 'Micro Focus International plc', 'other', 'other')
add('HPE', 'Seattle SpinCo, Inc.', 'other', 'other')
add('HPE', 'Everett SpinCo, Inc.', 'other', 'other')


# ---------------- builder ----------------
def window(text, anchor, target):
    p = text.find(anchor)
    if p < 0:
        raise ValueError('anchor not found: %r' % anchor)
    ls = text.rfind('\n', 0, p) + 1
    ds = text.rfind('. ', 0, p)
    s = max(ls, ds + 2 if ds >= 0 else 0)
    qe = p + len(anchor)
    cands = []
    d = text.find('. ', qe)
    if d >= 0:
        cands.append(d + 1)
    n = text.find('\n', qe)
    line_end = n if n >= 0 else len(text)
    if n >= 0:
        cands.append(n)
    e = min(cands) if cands else len(text)
    tp = text.find(target, s, line_end)
    if tp >= 0 and tp + len(target) > e:
        e = line_end
    tp = text.find(target, s, e)
    if e - s <= 400:
        q = text[s:e]
    else:
        if tp >= 0:
            start = max(s, min(tp - 150, e - 400))
        else:
            start = p
        q = text[start:start + 400]
    if target not in q and tp >= 0:
        te = tp + len(target)
        st = max(s, te - 400)
        q = text[st:te]
        k = q.find(' ')
        if k > 0 and st > s:
            q = q[k + 1:]
    if '\n' in q:
        q = q[:q.index('\n')]
    if len(q) >= 400 and target not in q[:-1]:
        k = q.rfind(' ')
        if k > 300:
            q = q[:k]
    return q.strip()


def header(text):
    first = text.split('\n', 1)[0]
    m = re.search(r'# \S+ (10-K|20-F|40-F) period (\S+)', first)
    if not m:
        raise ValueError('bad header: ' + first)
    return m.group(1), m.group(2)


def main():
    texts = {}
    rows = {}
    seen = set()
    warnings = []
    for (t, target, rel, d, anchor, cert) in SPEC:
        assert rel in RELS, rel
        assert d in DIRS, d
        assert cert in (S, C), cert
        key = (t, target, rel)
        assert key not in seen, 'duplicate ' + str(key)
        seen.add(key)
        if t not in texts:
            files = glob.glob(CAND + '/%s_*.txt' % t)
            assert len(files) == 1, (t, files)
            with open(files[0], encoding='utf-8') as f:
                txt = f.read()
            form, period = header(txt)
            texts[t] = (txt, form, period)
        txt, form, period = texts[t]
        a = anchor if anchor is not None else target
        q = window(txt, a, target)
        assert q in txt, ('not substring', t, target)
        assert len(q) <= 400, ('too long', t, target, len(q))
        if target not in q:
            warnings.append('target not in quote: %s %s | %s' % (t, target, q[:120]))
        rows.setdefault(t, []).append({
            'source': t, 'target': target, 'relation': rel, 'direction': d, 'quote': q,
            'form': form, 'period': period, 'certainty': cert})
    os.makedirs(OUT, exist_ok=True)
    for t, rs in rows.items():
        with open(OUT + '/%s.jsonl' % t, 'w', encoding='utf-8') as f:
            for r in rs:
                f.write(json.dumps(r, ensure_ascii=False) + '\n')
        print(t, len(rs))
    print('WARNINGS:')
    for w in warnings:
        print(' -', w)


if __name__ == '__main__':
    main()
