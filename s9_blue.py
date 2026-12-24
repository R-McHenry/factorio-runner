"""Stage 9: trains for copper; blue packs from the benches; the studies behind them."""
from mend import *
def labs_ask(r, *packs, n=20):
    slots = " ".join(f"sec.set_slot({i + 1},{{value={{type='item',name='{p}',quality='normal',comparator='='}},min={n}}})" for i, p in enumerate(packs))
    return r.lua(f"local q=game.surfaces.nauvis.find_entities_filtered{{name='requester-chest',position={{-0.5,27.5}},radius=0.6}}[1] local p=q.get_requester_point() while p.sections_count>0 do p.remove_section(1) end local sec=p.add_section() {slots} rcon.print('labs ask for {len(packs)} packs')")
BLUE = "advanced-oil-processing low-density-structure advanced-material-processing-2 lubricant electric-engine robotics construction-robotics logistic-robotics processing-unit rocket-fuel".split()
KEEP = {"iron-gear-wheel": 200, "electronic-circuit": 300, "copper-cable": 200, "inserter": 60, "transport-belt": 100, "advanced-circuit": 60, "engine-unit": 40, "chemical-science-pack": 60}
def main(r):
    Q = Quads(r, QUAD); w = Workshop(r, benches(r), KEEP); w.benches.remove(6); w.speed = .75
    r.say(labs_ask(r, "automation-science-pack", "logistic-science-pack", "chemical-science-pack")); r.agenda = list(BLUE)
    for n in town2.net2.draw()[1]["depot"]: put_train(r, n)
    sp = Spider(r); mend(r, w, sp, extra=[("coal", 20)]); r.say(start_trains(r)); return w
def works(r, w):
    """Blue packs until the robots, the lasers and the refining are known."""
    w.until(lambda: r.known("construction-robotics"), "robots", limit=150 * MIN)
if __name__ == "__main__":
    r = Run(); r.load("s8c"); main(r); r.save("s9a")
