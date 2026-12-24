"""power: what keeps the lights on. The reactor's spent cells leave by a hand; a coal block beside the town's coal belt takes the load off it."""
from works import *
def taken(r, x0, y0, x1, y1):
    """Tiles something of ours, a cliff or water stands on."""
    return {tuple(p) for p in r.js(f"""local o={{}} local S=game.surfaces.nauvis local A={{{{{x0},{y0}}},{{{x1},{y1}}}}} for _,e in pairs(S.find_entities_filtered{{area=A}}) do if e.force.name=='player' and e.type~='construction-robot' and e.type~='logistic-robot' and e.type~='spider-vehicle' and e.type~='spider-leg' or e.type=='cliff' then local b=e.bounding_box for x=math.floor(b.left_top.x),math.ceil(b.right_bottom.x)-1 do for y=math.floor(b.left_top.y),math.ceil(b.right_bottom.y)-1 do o[#o+1]={{x,y}} end end end end for _,t in pairs(S.find_tiles_filtered{{area=A,collision_mask='water_tile'}}) do o[#o+1]={{t.position.x,t.position.y}} end o[#o+1]={{-9999,0}} return o""")}
def deep(S, no, *pts, reach=10):
    """A pipe below everything along straight legs: it comes up only where the ground is free. Plain pipe at each corner."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx = (x1 > x0) - (x1 < x0); dy = (y1 > y0) - (y1 < y0); n = abs(x1 - x0) + abs(y1 - y0); at = lambda i: (x0 + dx * i, y0 + dy * i); ok = lambda i: at(i) not in no
        f = {(0, -1): 0, (1, 0): 4, (0, 1): 8, (-1, 0): 12}[dx, dy]; best = {n: []}                      # best[i]: how to go on from tile i to the end
        for i in range(n - 1, 0, -1):
            if not ok(i): continue
            c = [(2 + len(best[j + 1]), [("u", i, j)] + best[j + 1]) for j in range(i + 1, min(i + reach, n - 1) + 1) if ok(j) and j + 1 in best]
            if i + 1 in best: c.append((1.5 + len(best[i + 1]), [("p", i, i)] + best[i + 1]))
            if c: best[i] = min(c, key=lambda q: q[0])[1]
        for k in ((x0, y0), (x1, y1)): S.tile("pipe", *k)
        if 1 not in best and n > 1: raise SystemExit(f"no way for a pipe {pts}")
        for k, i, j in best[1] if n > 1 else []:
            if k == "p": S.tile("pipe", *at(i))
            else: S.tile("pipe-to-ground", *at(i), (f + 8) % 16); S.tile("pipe-to-ground", *at(j), f)
def spent(S=None):
    """Spent cells leave the reactor for a provider chest: at fifty of them the reactor stops, and everything with it."""
    S = S or Sheet2(); S.tile("fast-inserter", -15, -13, 4); S.tile("passive-provider-chest", -16, -13); return S
def south_row(r):
    """Six boilers under the coal belt (y 47), each with a steam turbine of the kit: 10.8 MW. Water from the reactor's pump."""
    S = Sheet2()
    for x in (8, 11, 14, 17, 20, 24):
        S.tile("inserter", x + 1, 48, 0); S.tile("boiler", x, 49, 8); S.tile("steam-turbine", x, 51, 0)
    S.tile("pipe", 23, 49); deep(S, taken(r, -30, -30, 40, 70), (-7, -8), (-6, -8), (-6, 49), (7, 49)); S.chain(MP, [(21, 31), (21, 35), (23, 43), (22, 48), (27, 50)]); S.chain(MP, [(22, 48), (16, 48), (10, 48)]); return S
def north_row():
    """Eight boilers over the belt, fifteen steam engines, where the first iron furnaces stood: 13.5 MW."""
    S = Sheet2(); S.tile("pipe", 23, 45); S.tile("pipe-to-ground", 23, 46, 0); S.tile("pipe-to-ground", 23, 48, 8)
    for x in (5, 8, 11, 14, 17, 20, 24, 27):
        S.tile("inserter", x + 1, 46, 8); S.tile("boiler", x, 44, 0); S.tile("steam-engine", x, 39, 0)
        if x != 20: S.tile("steam-engine", x, 34, 0)
    S.chain(MP, [(10, 48), (7, 46)]); S.chain(MP, [(10, 48), (13, 46)]); S.chain(MP, [(16, 48), (19, 46)]); S.chain(MP, [(22, 48), (29, 46)]); S.chain(MP, [(21, 35), (15, 33), (9, 33)]); S.chain(MP, [(21, 35), (28, 33)]); return S
def state(r):
    """Megawatts wanted and made over the last minute, whether machines get all they ask, the reactor's heat and cells."""
    return r.js("local S=game.surfaces.nauvis local e=S.find_entities_filtered{name='nuclear-reactor',force='player'}[1] local p=S.find_entities_filtered{name='roboport',force='player',position={8,8},radius=3}[1] local n=S.find_entities_filtered{type='electric-pole',force='player',position={2,4},radius=20}[1] local st=n.electric_network_statistics local m=0 for k in pairs(st.output_counts) do m=m+st.get_flow_count{name=k,category='output',precision_index=defines.flow_precision_index.one_minute} end return {mw=math.floor(m*60/1e5)/10,low=p.energy<1e6,heat=e and math.floor(e.temperature) or 0,cells=e and e.get_fuel_inventory().get_item_count() or 0}")
def seam():
    """Six of the eight drills on the rich seam send their coal west to the boilers; the last two go on feeding the trains' fuel stop."""
    S = Sheet2(); S.belt((56, 51), (34, 51)); return S
def seam_by_day(r):
    """The same with the house's own robots, while there is light."""
    r.decon(46, 51, 56, 51, ["transport-belt"]); r.wait(lambda: r.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{name='transport-belt',area={{46,51},{57,52}}})") == "0", "", every=3 * SEC, limit=8 * MIN); r.lay(seam(), "the seam's belt goes west")
def more_coal():
    """Thirteen more drills on the home coal: a grid that outgrows its coal slows the very drills that dig it, and goes dark for good."""
    S = Sheet2(); D = "electric-mining-drill"
    for x in (36, 39, 42): S.tile(D, x, 48, 8)
    for x in (34, 43): S.tile(D, x, 52, 0)
    S.chain(MP, [(45, 50), (40, 47), (35, 50)])
    S.belt((57, 58), (43, 58), (43, 57)); S._one("transport-belt", 43, 57, 12)
    for x in (44, 48, 51, 55): S.tile(D, x, 55, 8); S.tile(D, x, 59, 0)
    S.chain(MP, [(45, 50), (47, 56), (54, 56)]); return S
def seam_back(r):
    """The seam's belt runs east again: the furnaces of both smelters live on it. The boilers have the thirteen new drills by now."""
    r.decon(46, 51, 56, 51, ["transport-belt"]); r.wait(lambda: r.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{name='transport-belt',area={{46,51},{57,52}}})") == "0", "", every=3 * SEC, limit=8 * MIN)
    S = Sheet2(); S.belt((46, 51), (56, 51)); r.lay(S, "the seam's belt goes east again")
BOILERS = [(x + 1, 49) for x in (8, 11, 14, 17, 20, 24)] + [(x + 1, 44) for x in (5, 8, 11, 14, 17, 20, 24, 27)]
def black_start(r, sp, each=40):
    """A dead grid moves no robot of the house: the spider's crew takes the coal chest apart and carries its coal to the boilers."""
    sp.crew_in(); sp.walk((20, 58), (45, 62)); r.decon(46, 51, 56, 51, ["transport-belt"]); r.decon(52, 53, 52, 53, ["passive-provider-chest"])
    r.wait(lambda: sp.trunk().get("coal", 0) > 1200 and sp.trunk().get("passive-provider-chest", 0), "coal aboard", every=5 * SEC, limit=6 * MIN)
    S = seam(); S.tile("passive-provider-chest", 52, 53); r.lay(S, "the seam's belt goes west"); sp.build([(45, 62)])
    for x, y in BOILERS: r.carry(x, y, "coal", each, name="boiler")
    sp.build([(18, 58)]); r.go(MIN); r.say(state(r))
def seam_split(r, x1=51):
    """The seam shared: the drills west of x1 dig for the boilers, the rest for the smelters and the trains. A lit laser post costs 150 kW standing still and far more when it fires."""
    r.decon(46, 51, x1, 51, ["transport-belt"]); r.wait(lambda: r.lua(f"rcon.print(game.surfaces.nauvis.count_entities_filtered{{name='transport-belt',area={{{{46,51}},{{{x1}.9,51.9}}}}}})") == "0", "", every=3 * SEC, limit=8 * MIN)
    S = Sheet2(); S.belt((x1, 51), (45, 51)); r.lay(S, "the seam is split")
def solid(r, n=4):
    """Light oil is burnt: with the far field on the pipe there is more of it than cracking takes. n plants make solid fuel, and a belt of their own
    brings it to the boilers' belt from the north, so coal keeps the one lane and solid fuel gets the other."""
    S = Sheet2(); no = taken(r, -5, -50, 60, 60); y0 = 4; deep(S, no, (3, -28), (3, -7), (29, -7), (29, y0 + 1))
    for y in range(y0 + 1, y0 + 3 * n): S.tile("pipe", 29, y)
    for i in range(n): S.tile("chemical-plant", 30, y0 + 3 * i, 12, recipe="solid-fuel-from-light-oil"); S.tile("fast-inserter", 33, y0 + 3 * i + 1, 12)
    S.chain(MP, [(33, 9), (33, 15)])
    S.belt((34, 0), (34, 44)); S.tile("transport-belt", 34, 45, 12); S.tile("transport-belt", 33, 45, 8); S.tile("transport-belt", 33, 46, 8)
    return S
def solid_gas(r, n=3, y0=17):
    """Petroleum is burnt as well: when the plastic chests are full the refineries stop on it, and light oil stops with them. Same belt as the light oil's plants;
    a splitter at y 39 sends half of it to the smelters' coal main."""
    S = Sheet2(); no = taken(r, -5, -50, 75, 62); deep(S, no, (27, -25), (42, -25), (42, 28), (29, 28))
    for y in range(y0 + 2, 28): S.tile("pipe", 29, y)
    for i in range(n): S.tile("chemical-plant", 30, y0 + 3 * i, 12, recipe="solid-fuel-from-petroleum-gas"); S.tile("fast-inserter", 33, y0 + 3 * i + 1, 12)
    a = S.put(MP, 33.5, 15.5); b = S.tile(MP, 33, 20); c = S.tile(MP, 33, 26); S.wire(a, b); S.wire(b, c); return S
def solid_branch():
    S = Sheet2(); S.splitter(34, 39, 8); S.belt((35, 40), (35, 46), (63, 46), (63, 50)); S._one("transport-belt", 63, 51, 12); return S
