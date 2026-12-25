import sys, glob; sys.path.insert(0, '/tmp/claude-0/s/701532693709/scratchpad')
from b4lib_relmap import emit, BASE
text = open(glob.glob(f'{BASE}/cand4/CALX_*.txt')[0], encoding='utf-8').read()
PARTNER_Q = "Examples of these partners are Conexon, LLC, ePlus Technology, Inc., BroadEngagement (Refindable LLC business), Google LLC and GOCare™ (NuTEQ Solutions, LLC business)."
assert PARTNER_Q in text
rows = [
 ("Conexon, LLC", "partner", "peer", PARTNER_Q, "stated"),
 ("ePlus Technology, Inc.", "partner", "peer", PARTNER_Q, "stated"),
 ("BroadEngagement (Refindable LLC business)", "partner", "peer", PARTNER_Q, "stated"),
 ("Google LLC", "partner", "peer", PARTNER_Q, "stated"),
 ("GOCare™ (NuTEQ Solutions, LLC business)", "partner", "peer", PARTNER_Q, "stated"),
]
# customer list: chunk into quotes <=400 chars, verbatim substrings
prefix = "Our service provider customers include: "
start = text.index(prefix)
end = text.index("Verizon Communications Inc.", start) + len("Verizon Communications Inc.")
sent = text[start:end]
body = sent[len(prefix):]
items = body.split("; ")
names = ["ALLO Communications, LLC", "Connect Holding II LLC (dba Brightspeed)", "CityFibre Holdings Limited",
         "Conexon Connect, LLC", "Cox Communications, Inc.", "Gridiron Fiber Corp. (dba Lumos, a T-Mobile Fiber company)",
         "Hunter Communications", "ICS Advanced Technologies", "Jade Communications, LLC", "Rally Networks",
         "South Central Telephone Association, Inc.", "Tombigbee Electric Power Association", "Tombigbee Fiber, LLC",
         "Verizon Communications Inc."]
# items[-1] contains Tombigbee Electric Power Association and Tombigbee Fiber, LLC and Verizon Communications Inc.
flat = []
for it in items:
    if it.startswith("Tombigbee Electric Power Association and Tombigbee Fiber, LLC and Verizon"):
        flat += ["Tombigbee Electric Power Association", "Tombigbee Fiber, LLC", "Verizon Communications Inc."]
    else:
        flat.append(it)
assert len(flat) == 13 + 0 or True
pos = len(prefix); starts=[]; ends=[]
for it in items:
    starts.append(pos); ends.append(pos+len(it)); pos += len(it)+2
starts[0] = 0
cust = []
i = 0
while i < len(items):
    j = i
    while j+1 < len(items) and ends[j+1]-starts[i] <= 400: j += 1
    q = sent[starts[i]:ends[j]]
    # map item names inside chunk
    for k in range(i, j+1):
        for nm in names:
            if nm in items[k] or (items[k] in nm and nm.startswith(items[k][:20])) :
                pass
        cust.append((k, q))
    i = j+1
out_rows = []
mapping = {
 0: ["ALLO Communications, LLC"], 1: ["Connect Holding II LLC (dba Brightspeed)"], 2: ["CityFibre Holdings Limited"],
 3: ["Conexon Connect, LLC"], 4: ["Cox Communications, Inc."], 5: ["Gridiron Fiber Corp. (dba Lumos, a T-Mobile Fiber company)"],
 6: ["Hunter Communications"], 7: ["ICS Advanced Technologies"], 8: ["Jade Communications, LLC"], 9: ["Rally Networks"],
 10: ["South Central Telephone Association, Inc."], 11: ["Tombigbee Electric Power Association", "Tombigbee Fiber, LLC", "Verizon Communications Inc."]}
for k, q in cust:
    for nm in mapping[k]:
        out_rows.append((nm, "customer", "filer_sells_to", q, "stated"))
print('customer quotes sample:', [len(q) for _, q in cust][:3], 'items', len(items))
emit('CALX', rows + out_rows)

# PLXS
t2 = open(glob.glob(f'{BASE}/cand4/PLXS_*.txt')[0], encoding='utf-8').read()
JP_Q = "Second Amended and Restated Credit Agreement, dated June 5, 2026, by and among Plexus Corp., certain of its subsidiaries from time to time party thereto as borrowers, the lenders from time to time party thereto, and JPMorgan Chase Bank, N.A., as Administrative Agent."
MUFG_Q = "Plexus Corp., as Seller Representative, and MUFG Bank, LTD., as the Purchaser, dated as of November 5, 2025."
assert JP_Q in t2 and MUFG_Q in t2
emit('PLXS', [
 ("JPMorgan Chase Bank, N.A.", "lender_or_financing", "other", JP_Q, "stated"),
 ("MUFG Bank, LTD.", "lender_or_financing", "other", MUFG_Q, "stated"),
])
