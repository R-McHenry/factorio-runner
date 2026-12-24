"""Stage 12: the factory learns by itself; meanwhile the parts for the coal branch, the lake district and the home yard are made."""
from collections import Counter
from s11_rocket import *
import town3
from scripts.bill import bill_of
def bill(*sheets, fkp=()):
    b = Counter()
    for S in sheets: b.update(S.bill())
    for n in fkp: b.update({l.item: l.count for l in bill_of(read_layout(f"out/{n}.fkp")).lines})
    return dict(b)
LEARN = ["rocket-fuel", "advanced-material-processing-2", "rocket-silo", "logistic-robotics", "worker-robots-speed-2", "uranium-mining", "research-speed-3", "laser", "research-speed-4", "mining-productivity-1"]
def start(r, sp, w, g):
    r.agenda = list(LEARN); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study()
    r.say(ask_for(r, 78, -12, {"plastic-bar": 200}), r.lua(f"local q=game.surfaces.nauvis.find_entities_filtered{{name='requester-chest',position={{-0.5,27.5}},radius=0.6}}[1] local p=q.get_requester_point() local sec=p.get_section(1) for i=1,3 do local s=sec.get_slot(i) if s.value then s.min=60 sec.set_slot(i,s) end end rcon.print('labs keep sixty')"))
    finish_works(r, sp, w, g)
PARTS = {"coal": lambda: bill(town3.coal_north()[0]), "lake": lambda: bill(town3.south()[0], fkp=("chemeast", "oilfield")), "yard": lambda: bill(town3.yard()[0])}
TRAINS = {"locomotive": 5, "cargo-wagon": 6, "fluid-wagon": 4, "gun-turret": 40, "piercing-rounds-magazine": 800, "rocket": 600, "repair-pack": 40, "military-science-pack": 220}
def parts(r, sp, w, g):
    need = Counter(TRAINS); [need.update(f()) for f in PARTS.values()]; r.say("the districts want", dict(need)); w.want = dict(need)
    w.until(lambda: not {k for k, n in need.items() if r.stock(k) < n}, "parts for the districts", limit=240 * MIN, hook=g.look); w.want = {}; r.save("s13a")
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s11d"; r, sp, w, g = begin(a, {})
    if a == "s11d": start(r, sp, w, g); a = "s11w"; r.save("s12s"); a = "s12s"
    if a == "s12s": parts(r, sp, w, g)
