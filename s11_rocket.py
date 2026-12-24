"""Stage 11: more labs, robots further out, the new chemistry, the space works, the silo."""
import sys
from s10_works import *
import rocket
from rocket import *
from guard import mine_posts
from fk.api import Catalog
_c = Catalog.load()
def pieces(fkp):
    """An entity by name, first cell and direction: a drawing compared with another."""
    L = read_layout(fkp); o = {}
    for e in L.entities.values(): o[e.name, min(tuple(c)[:2] for c in L.cells(_c, e)), repr(e.piece).split(",")[2]] = e
    return o
def swap(r, old, new):
    """Takes away what the old drawing has and the new one does not; the paste then finds free ground."""
    O, N_ = pieces(old), pieces(new); gone = [k for k in O if k not in N_ and k[0] != "medium-electric-pole"]; n = 0
    for k in gone:
        x, y = k[1]; n += int(r.decon(x, y, x, y, [k[0]]))
    r.say("swap: taken away", n, "of", len(gone)); r.wait(lambda: r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{to_be_deconstructed=true,force='player'}) do n=n+1 end rcon.print(n)") == "0", "", every=5 * SEC, limit=5 * MIN)
def ask_for(r, x, y, want):
    """The list of a requester chest, as set in its window."""
    slots = " ".join(f"sec.set_slot({i + 1},{{value={{type='item',name='{k}',quality='normal',comparator='='}},min={n}}})" for i, (k, n) in enumerate(want.items()))
    return r.lua(f"local q=game.surfaces.nauvis.find_entities_filtered{{name='requester-chest',position={{{x}+.5,{y}+.5}},radius=0.4}}[1] if not q then rcon.print('no chest at {x},{y}') return end local p=q.get_requester_point() while p.sections_count>0 do p.remove_section(1) end local sec=p.add_section() {slots} rcon.print('asks')")
def begin(name, want, sheets=None):
    r = Run(); r.load(name); sp = Spider(r); old = name == "s10c"; w = Workshop(r, Yard(benches(r), Quads(r, QUAD)) if old else yard(r), want); w.benches = [0, 1, 100, 101] if old else [0, 100, 101] if name in ("s11a", "s11r", "s11b", "s11c") else [0, 100]; w.speed = .75; g = Guard(r, w, sp); g.sheets = {**SHEETS, "town 1": works.town_now, "mine posts": mine_posts, **(sheets or {})}; works.town_now.__defaults__[0][0] = name == "live" or name > "s11a"; return r, sp, w, g
FIRST = ["research-speed-3", "advanced-oil-processing", "low-density-structure", "lubricant", "electric-engine", "processing-unit", "rocket-fuel", "advanced-material-processing-2", "robotics", "construction-robotics", "logistic-robotics", "rocket-silo", "worker-robots-speed-2", "laser", "research-speed-4"]
def borrow(r):
    """Home's iron is gone, and without iron no provider chest can be made to tap the line's: three storage chests move there instead."""
    for x, y in ((4, 9), (3, 9), (4, 8)): r.decon(x, y, x, y, ["storage-chest"])
    r.wait(lambda: r.stock("storage-chest") >= 3, "three chests lifted", every=5 * SEC, limit=5 * MIN); S = Sheet2(); r.decon(121, 1, 123, 1); [S.tile("storage-chest", x, 1) for x in (121, 122, 123)]; r.lay(S, "chests at the iron taps"); r.go(60 * SEC); r.say(r.ghosts())
NEWQUAD, NEWBENCH = [(80, 9), (91, 10)], [(97, 5)]
def yard(r): return Yard(Benches(r, NEWBENCH), Quads(r, NEWQUAD))
def move_yard(r, w):
    """The workshop moves to the works' taps: fifty robots with two plates each over 130 tiles were the slowest thing in the factory."""
    P = w.B.B.plots; r.say("robots carry", r.stock("iron-plate"))
    for i in (0, 1): x, y = P[i]; r.decon(x, y, x + 6, y + 2)
    for x, y in QUAD: r.decon(x - 4, y - 4, x + 4, y + 4, ["assembling-machine-1", "assembling-machine-2", "requester-chest", "inserter", "fast-inserter", "storage-chest"])
    r.wait(lambda: r.stock("requester-chest") >= 3, "the old yard lifted", every=5 * SEC, limit=15 * MIN); S = Sheet2()
    for q in NEWQUAD: k = quad(S, *q, machine="assembling-machine-2"); S.wire(k[0], S.put(BIG, 86, 6)) if q[0] == 80 else S.wire(k[0], S.tile(MP, 97, 9))
    S.merge(Benches(r, NEWBENCH).sheet(0, "assembling-machine-2")); S.chain(MP, [(97, 9), (101, 8)]); r.lay(S, "the new yard"); w.B = yard(r); w.benches = [0, 100, 101]; w.want = {}
    w.until(lambda: r.ghosts()["_"] == 0, "the new yard", limit=20 * MIN); r.say(r.ghosts(), wires_ok(r))
def main(r, sp, w, g):
    r.agenda = list(FIRST); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study()
    ask_for(r, 78, -12, {"plastic-bar": 1})                         # 2,000 blue packs wait for red and green ones: the plastic goes to the benches first
    borrow(r); move_yard(r, w); T = works.town_now(); r.lay(patch(T, [k for k in lost(r, T) if k[1] < 190 and k[0] != "passive-provider-chest"]), "taps with power"); r.lay(more_labs(), "nine more labs")
    w.until(lambda: r.ghosts().get("lab", 0) == 0, "labs", limit=60 * MIN, hook=g.look)
    # roboports and provider chests can be made only once construction robots are known: the quads go back to red and green packs until then
    Q = w.B.Q; Q.set(0, "automation-science-pack", 400); Q.set(1, "logistic-science-pack", 400); w.benches = [0]; w.want = {"inserter": 120, "transport-belt": 200, "iron-gear-wheel": 200, "advanced-circuit": 95}
    r.agenda = ["lubricant", "electric-engine", "robotics", "construction-robotics"] + FIRST; r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study()
    w.until(lambda: r.known("construction-robotics"), "construction robots known", limit=180 * MIN, hook=g.look); w.benches = [0, 100, 101]; w.want = {"roboport": 2, "passive-provider-chest": 3}
    w.until(lambda: r.stock("roboport") >= 2 and r.stock("passive-provider-chest") >= 3, "roboports", limit=60 * MIN, hook=g.look); w.want = {"iron-gear-wheel": 200, "electronic-circuit": 200}
    r.lay(ports(), "robots further out"); w.until(lambda: r.ghosts()["_"] == 0, "robots further out", limit=20 * MIN, hook=g.look); r.save("s11a")
def chem(r, sp, w, g):
    """The parts are made first, so the old oil works stands still only while robots swap the pipes."""
    B = {"advanced-circuit": 60, "pipe": 160, "pipe-to-ground": 60, "chemical-plant": 5, "assembling-machine-2": 39, "long-handed-inserter": 40, "inserter": 46, "fast-inserter": 46, "storage-tank": 1, "transport-belt": 1150, "underground-belt": 46, "splitter": 12, "medium-electric-pole": 66, "passive-provider-chest": 6, "roboport": 1}
    w.want = {**B, "electronic-circuit": 200, "iron-gear-wheel": 200}
    w.until(lambda: not {k for k in B if r.stock(k) < B[k]}, "parts of the rocket works", limit=180 * MIN, hook=g.look); r.save("s11b")
def wires_ok(r):
    """Machines without power, by place: a missing wire shows here."""
    return r.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player',type={'assembling-machine','inserter','roboport','chemical-plant','oil-refinery','lab','mining-drill','radar','rocket-silo'}}) do if e.status==defines.entity_status.no_power or (e.type~='inserter' and not e.is_connected_to_electric_network()) then o[#o+1]=e.name..' '..math.floor(e.position.x)..','..math.floor(e.position.y) end end o[#o+1]='' return o")[:-1]
def iron2(r, sp, w, g):
    """The second row of the iron mine, by the spider; the loading hands become fast ones."""
    works.town_now.__defaults__[0][0] = True; g.__dict__.pop("_d", None); S = works.second_row(Sheet2()); sp.crew_in(); need = {"fast-inserter": 12, "splitter": 1, **patch(S, lost(r, S)).bill()}; need.pop("rail", 0)
    w.until(lambda: all(r.stock(k) >= n for k, n in need.items()), "parts of the second row", limit=60 * MIN, hook=g.look); sp.load({**need, "transport-belt": need["transport-belt"] + 4}); sp.walk((120, 24), (237, -30), (252, -48))
    r.say(r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='inserter',area={{240,-46},{246,-24}}}) do if e.order_upgrade{target='fast-inserter',force='player'} then n=n+1 end end rcon.print(n..' hands to be faster')"))
    r.lay(patch(S, [k for k in lost(r, S) if k[0] != "splitter"]), "second row"); r.splice((249, -45, 8)); sp.build([(252, -48), (252, -40), (262, -58), (284, -58), (300, -58)]); r.say("left", lost(r, S)); sp.walk((14, 4)); r.save("s11r")
def lay_works(r, sp, w, g):
    """Packs first, then the space works; the science quads give their chests to the chemistry."""
    sp.unload(); r.lay(packs_hook(), "packs on the line"); r.built("a port for the packs", limit=20 * MIN, leave=0) ; r.paste("out/packs.fkp"); r.splice(SPLITS[2])
    r.paste("out/space.fkp"); r.lay(feeds(), "feeds of the space works"); r.splice(SPLITS[0]); r.splice(SPLITS[1])
    w.want = {"electronic-circuit": 100, "iron-gear-wheel": 100, "engine-unit": 150}
    w.until(lambda: r.ghosts()["_"] == 0, "packs and space works", limit=60 * MIN, hook=g.look); r.go(60 * SEC); r.say("no power:", wires_ok(r)); r.save("s11c")
def finish_works(r, sp, w, g):
    """What the drawings of the works say and the map lacks, until nothing is missing and nothing is dark."""
    for f in (packs_hook, feeds, ports): S = f(); k = [q for q in lost(r, S)]; r.lay(patch(S, k), "still to stand") if k else None
    w.until(lambda: r.ghosts()["_"] == 0, "the works whole", limit=60 * MIN, hook=g.look); r.go(60 * SEC); r.say("no power:", wires_ok(r)); r.save("s11w")
def lay_chem(r, sp, w, g):
    x, y = NEWQUAD[1]; r.decon(x - 4, y - 4, x + 4, y + 4); w.benches.remove(101); w.B.job.pop(101, None); r.go(60 * SEC)
    swap(r, "out/oil.fkp", "out/chem.fkp"); r.paste("out/chem.fkp"); w.until(lambda: r.ghosts()["_"] == 0, "the chemistry", limit=40 * MIN, hook=g.look)
    r.say(ask_for(r, 29, -14, {"coal": 60, "iron-plate": 20}), ask_for(r, 24, -31, {"engine-unit": 10, "electronic-circuit": 40, "stone-brick": 50, "iron-ore": 20}), ask_for(r, 78, -12, {"plastic-bar": 200}), ask_for(r, 78, -9, {"steel-plate": 200}))
    r.go(60 * SEC); r.say("no power:", wires_ok(r)); r.save("s11d")
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s10c"; r, sp, w, g = begin(a, {})
    if a == "s10c": main(r, sp, w, g); a = "s11a"
    if a == "s11a": iron2(r, sp, w, g); a = "s11r"
    if a == "s11r": chem(r, sp, w, g); a = "s11b"
    if a == "s11b": lay_works(r, sp, w, g); a = "s11c"
    if a == "s11c": finish_works(r, sp, w, g); a = "s11w"
    if a == "s11w": lay_chem(r, sp, w, g)
