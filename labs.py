"""labs: a block of eighteen labs round one requester chest, no lab more than four hands from it. Set it down where the packs are made."""
from works import *
PACKS = ("automation-science-pack", "logistic-science-pack", "chemical-science-pack", "military-science-pack")
def lab_block(cx, cy, packs=PACKS, keep=60, poles_to=()):
    S = Sheet2(); S.tile("requester-chest", cx, cy, request_filters=dict(sections=[dict(index=1, filters=[dict(index=i + 1, name=p, quality="normal", comparator="=", count=keep) for i, p in enumerate(packs)])]))
    for q in range(3):
        for x, i, d in ((cx + 2 + 4 * q, cx + 1 + 4 * q, 12), (cx - 4 - 4 * q, cx - 1 - 4 * q, 4)):
            S.tile("lab", x, cy - 1); S.tile("fast-inserter", i, cy, d)
            S.tile("lab", x, cy - 5); S.tile("inserter", x + 1, cy - 2, 8); S.tile("lab", x, cy + 3); S.tile("inserter", x + 1, cy + 2, 0)
    a = S.chain(MP, [(cx - 9, cy - 2), (cx - 5, cy - 2), (cx, cy - 3), (cx + 5, cy - 2), (cx + 9, cy - 2)]); b = S.chain(MP, [(cx - 9, cy + 2), (cx - 5, cy + 2), (cx, cy + 3), (cx + 5, cy + 2), (cx + 9, cy + 2)]); S.wire(a[2], b[2])
    if poles_to: S.chain(MP, [(cx - 9, cy + 2), *poles_to])
    return S
AT = (181, -50)
def east(): return lab_block(*AT, poles_to=[(173, -46), (173, -39)])
def move(r):
    """The labs go to the packs: seventy packs a minute over 180 tiles were more than all robots could carry."""
    n = r.decon(-20, 21, 21, 33, ["lab", "requester-chest"]); r.say("labs lifted", n); r.wait(lambda: r.stock("lab") >= 14 and r.stock("requester-chest") >= 1, "labs in store", every=10 * SEC, limit=10 * MIN); r.lay(east(), "labs by the pack works")
def north_port():
    """Robots for the parts of the home chemistry: its second chest stood outside every network."""
    S = Sheet2(); S.put("roboport", 38, -30); S.chain(MP, [(27, -28), (34, -28)]); return S
if __name__ == "__main__":
    from s11_rocket import *
    r = Run(); S = east(); print(clashes(S), S.bill())
    r.lay(north_port(), "a port for the chemistry"); move(r)
