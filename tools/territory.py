"""The territory of the main run: the cell of prospect.py (four brains for its neighbours, four for mines, one for guns)
with the page numbers it has in the main genome. Behind the tape (pages 10 to 42) and the lap (43 to 59) stand the pages
of the mining tile, for its four sides and for the four places where a cell plants the first, the guard post,
and the second generation of the packs organ.
"""
import flood, organs, prospect
CELL, LOOP, TILE, PACKS2 = 9, 43, 60, 69        # pages: the cell, the first of the lap, the first mining tile
NEEDS = {"iron-ore": 5000, "copper-ore": 5000, "coal": 3000, "stone": 2000}     # an ore is dug while less than this lies in stock


ROBOTS = 10                         # a cell brings its own carriers (replicator.py): they come into the port's last slot


def cell(first=False):
    c = prospect.cell(CELL, TILE + 4, TILE + 8, first, more={"logistic-robot": ROBOTS})
    if not first:
        c.ents["port"]["kw"]["items"] = [{"id": {"name": "logistic-robot"}, "items": {"in_inventory": [{"inventory": 1, "stack": 6, "count": ROBOTS}]}}]
    return c


BILL = {**cell().bill(), "logistic-robot": ROBOTS}                # what a cell waits for
STANDING = {n: max(BILL.get(n, 0), flood.BILL.get(n, 0) * 2, prospect.POST.get(n, 0) * 2) for n in {**BILL, **flood.BILL, **prospect.POST}}


def pages():
    return [flood.tile(i, base=TILE, needs=NEEDS).page("ore " + flood.SIDES[i][0]) for i in range(4)] \
        + [flood.tile(base=TILE, needs=NEEDS, before=(p[0] - x, p[1] - y)).page("find " + k) for k, (x, y, p) in prospect.SITES.items()] \
        + [prospect.post().page("guns"), organs.flower2(PACKS2)[0].page("packs II", organs.flower2(PACKS2)[1])]
