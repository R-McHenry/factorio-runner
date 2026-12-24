"""Stage 11: more labs, robots further out, the new chemistry, the space works, the silo."""
from s10_works import *
import rocket
from rocket import *
from fk.api import Catalog
_c = Catalog.load()
def pieces(fkp): return {(e.name, repr(e.piece).rsplit(',', 1)[0]): e for e in read_layout(fkp).entities.values()}
def swap(r, old, new):
    """Takes away what the old drawing has and the new one does not; the paste then finds free ground."""
    O, N_ = pieces(old), pieces(new); gone = [k for k in O if k not in N_ and k[0] != "medium-electric-pole"]; L = read_layout(old); n = 0
    for k in gone:
        x, y = min((tuple(c)[:2] for c in L.cells(_c, O[k]))); n += int(r.decon(x, y, x, y, [k[0]]))
    r.say("swap: taken away", n, "of", len(gone)); r.wait(lambda: r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{to_be_deconstructed=true,force='player'}) do n=n+1 end rcon.print(n)") == "0", "", every=5 * SEC, limit=5 * MIN)
def ask_for(r, x, y, want):
    """The list of a requester chest, as set in its window."""
    slots = " ".join(f"sec.set_slot({i + 1},{{value={{type='item',name='{k}',quality='normal',comparator='='}},min={n}}})" for i, (k, n) in enumerate(want.items()))
    return r.lua(f"local q=game.surfaces.nauvis.find_entities_filtered{{name='requester-chest',position={{{x}+.5,{y}+.5}},radius=0.4}}[1] if not q then rcon.print('no chest at {x},{y}') return end local p=q.get_requester_point() while p.sections_count>0 do p.remove_section(1) end local sec=p.add_section() {slots} rcon.print('asks')")
def begin(name, want, sheets=None):
    r = Run(); r.load(name); sp = Spider(r); w = Workshop(r, Yard(benches(r), Quads(r, QUAD)), want); w.benches = [0, 1, 100, 101]; w.speed = .75; g = Guard(r, w, sp); g.sheets = {**SHEETS, "town 1": works.town_now, **(sheets or {})}; return r, sp, w, g
FIRST = ["research-speed-3", "advanced-oil-processing", "low-density-structure", "lubricant", "electric-engine", "processing-unit", "rocket-fuel", "advanced-material-processing-2", "robotics", "construction-robotics", "logistic-robotics", "rocket-silo", "worker-robots-speed-2", "laser", "research-speed-4"]
def borrow(r):
    """Home's iron is gone, and without iron no provider chest can be made to tap the line's: three storage chests move there instead."""
    for x, y in ((4, 9), (3, 9), (4, 8)): r.decon(x, y, x, y, ["storage-chest"])
    r.wait(lambda: r.stock("storage-chest") >= 3, "three chests lifted", every=5 * SEC, limit=5 * MIN); S = Sheet2()
    r.decon(121, 1, 123, 1); [S.tile("storage-chest", x, 1) for x in (121, 122, 123)]; r.lay(S, "chests at the iron taps"); r.go(60 * SEC); r.say(r.ghosts())
def main(r, sp, w, g):
    r.agenda = list(FIRST); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study()
    borrow(r); r.lay(more_labs(), "nine more labs"); w.want = {"passive-provider-chest": 3, "inserter": 80, "transport-belt": 260, "roboport": 2, "electronic-circuit": 200, "iron-gear-wheel": 150, "copper-cable": 200}
    w.until(lambda: r.ghosts().get("lab", 0) == 0, "labs", limit=60 * MIN, hook=g.look)
    w.until(lambda: r.stock("roboport") >= 2, "roboports", limit=60 * MIN, hook=g.look); r.lay(ports(), "robots further out"); w.until(lambda: r.ghosts()["_"] == 0, "robots further out", limit=20 * MIN, hook=g.look); r.save("s11a")
def chem(r, sp, w, g):
    """The parts are made first, so the old oil works stands still only while robots swap the pipes."""
    B = {"pipe": 160, "pipe-to-ground": 60, "chemical-plant": 5, "assembling-machine-2": 39, "long-handed-inserter": 40, "inserter": 46, "fast-inserter": 46, "storage-tank": 1, "transport-belt": 1150, "underground-belt": 46, "splitter": 12, "medium-electric-pole": 66, "passive-provider-chest": 6, "roboport": 1}
    w.want = {**B, "electronic-circuit": 200, "iron-gear-wheel": 200}
    w.until(lambda: not {k for k in B if r.stock(k) < B[k]}, "parts of the rocket works", limit=180 * MIN, hook=g.look); r.save("s11b")
if __name__ == "__main__":
    r, sp, w, g = begin("s10c", {}); main(r, sp, w, g); chem(r, sp, w, g)
