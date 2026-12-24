"""Stage 15: the tee to the northern district is joined, the fleet grows, and the silo gets its parts."""
from s14_north import *
import town3
LEARN15 = ["inserter-capacity-bonus-2", "production-science-pack", "utility-science-pack", "worker-robots-storage-1", "low-density-structure", "electric-energy-distribution-2", "braking-force-1", "braking-force-2", "stronger-explosives-3", "productivity-module", "mining-productivity-2", "laser-turret", "speed-module", "advanced-material-processing-2", "effect-transmission", "inserter-capacity-bonus-3", "worker-robots-speed-3", "research-speed-5", "uranium-processing"]
def begin15(name):
    r, sp, w, g = begin(name, {}); armsblock.on_belts(); w.benches = [0, 101]; g_coal(); r.agenda = list(LEARN15); r.study()
    g.sheets = dict(g.sheets, **{"town 2": town3.town2_now, "north": lambda: town4.district()[0]}); g.road = g.road + ROAD14; g.sites += [(380, -147), (425, -120), (430, -60), (450, -40), (530, -75)]; return r, sp, w, g
def join(r, sp, w, g):
    """The big pole and the signal where the tee goes: the spider's robots lift them, then the last pieces of the drawing go down."""
    S = town4.district()[0]; k = lost(r, S); r.say("still lacking", k); need = Counter(bill(patch(S, k))) if k else Counter()
    g.hunt(30); crew(r, sp); sp.load({**{a: n for a, n in need.items() if r.stock(a) >= n}, "rail": 20, "rail-signal": 4, "rail-chain-signal": 2, "medium-electric-pole": 5}, limit=5 * MIN); sp.crew_in(); sp.walk((120, 24), (420, 40), (455, 50))
    r.decon(449, 46, 451, 48, ["big-electric-pole"]); r.decon(460, 43, 460, 43, ["rail-signal"]); r.go(30 * SEC); r.lay(patch(S, k), "the tee"); sp.build([(455, 48), (524, -76)]); sp.crew_in(); r.say("lacking after", lost(r, S)); r.save("s15a")
def bay():
    """The home depot's inner bay becomes the Drop for steel: provider chests on the right, the cabinet on the left, the radar behind the fuel stop."""
    from railkit import RED, OUT_RED
    S = Sheet2(); nose = town1.N["depot"][0]; x, y, _ = nose; station(S, nose, "steel-plate", "drop", keep=1, chest="passive-provider-chest", unload=False, radar=False, cab_left=True)
    cab = next(k for k in S.e if k[0] == MP and k[1:3] == (x - 4.5, y - 1.5)); count = next(k for k in S.e if k[0] == "arithmetic-combinator" and k[1] == x - .5); f = S.put(MP, 125.5, 34.5); q = S.put(MP, 125.5, 40.5); R = S.put("radar", 125.5, 37.5)
    for a, ca, b, cb in ((count, OUT_RED, cab, RED), (cab, RED, f, RED), (f, RED, R, RED), (cab, 5, f, 5), (f, 5, q, 5)): S.wires.append((a, ca, b, cb))
    return S
def steel_home(r):
    x, y, _ = town1.N["depot"][0]; r.decon(int(x) - 3, int(y), int(x), int(y) + 2, ["train-stop"]); r.go(20 * SEC); r.lay(bay(), "Drop steel in the home bay")
def sulfur(r, bar=12):
    """Sulfur takes the gas from plastic: its chest gets a red bar at 600."""
    r.say("bar", r.lua(f"local c=game.surfaces.nauvis.find_entities_filtered{{name='passive-provider-chest',position={{29.5,-16.5}},radius=.4}}[1] c.get_inventory(1).set_bar({bar}) rcon.print(c.get_inventory(1).get_item_count())"))
def fleet(r, g, n):
    import guard; guard.FLEET = n
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s14b"; r, sp, w, g = begin15(a)
    if a in ("s14b", "s14c"): join(r, sp, w, g)
