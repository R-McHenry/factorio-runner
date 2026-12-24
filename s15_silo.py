"""Stage 15: the tee to the northern district is joined, the fleet grows, and the silo gets its parts."""
from s14_north import *
from town1 import tie
import town3
LEARN15 = ["inserter-capacity-bonus-2", "production-science-pack", "utility-science-pack", "worker-robots-storage-1", "low-density-structure", "electric-energy-distribution-2", "braking-force-1", "braking-force-2", "stronger-explosives-3", "productivity-module", "mining-productivity-2", "laser-turret", "speed-module", "advanced-material-processing-2", "effect-transmission", "inserter-capacity-bonus-3", "worker-robots-speed-3", "research-speed-5", "uranium-processing"]
def begin15(name):
    r, sp, w, g = begin(name, {}); armsblock.on_belts(); w.benches = [0, 101]; g_coal(); r.agenda = list(LEARN15); r.study()
    g.sheets = dict(g.sheets, **{"town 1": town1_now, "town 2": town3.town2_now, "north": lambda: town4.district()[0]}); g.road = g.road + ROAD14; g.sites += [(380, -147), (425, -120), (430, -60), (450, -40), (530, -75)]; return r, sp, w, g
def join(r, sp, w, g):
    """The big pole and the signal where the tee goes: the spider's robots lift them, then the last pieces of the drawing go down."""
    S = town4.district()[0]; k = lost(r, S); r.say("still lacking", k); need = Counter(bill(patch(S, k))) if k else Counter()
    g.hunt(30); crew(r, sp); sp.load({**{a: n for a, n in need.items() if r.stock(a) >= n}, "rail": 20, "rail-signal": 4, "rail-chain-signal": 2, "medium-electric-pole": 5}, limit=5 * MIN); sp.crew_in(); sp.walk((120, 24), (420, 40), (455, 50))
    r.decon(449, 46, 451, 48, ["big-electric-pole"]); r.decon(460, 43, 460, 43, ["rail-signal"]); r.go(30 * SEC); r.lay(patch(S, k), "the tee"); sp.build([(455, 48), (524, -76)]); sp.crew_in(); r.say("lacking after", lost(r, S)); r.save("s15a")
def bay():
    """The home depot's inner bay becomes the Drop for steel: provider chests on the right, the cabinet on the left, the radar behind the fuel stop."""
    from railkit import RED, OUT_RED
    S = Sheet2(); nose = town1.N["depot"][0]; x, y, _ = nose; station(S, nose, "steel-plate", "drop", keep=1, chest="passive-provider-chest", unload=False, radar=False, cab_left=True)
    cab = next(k for k in S.e if k[0] == MP and k[1:3] == (x - 3.5, y - 1.5)); count = next(k for k in S.e if k[0] == "arithmetic-combinator" and k[1] == x - 4.5); f = S.put(MP, 124.5, 34.5); q = S.put(MP, 125.5, 40.5); R = S.put("radar", 125.5, 37.5)
    for a, ca, b, cb in ((count, OUT_RED, cab, RED), (cab, RED, f, RED), (f, RED, R, RED), (cab, 5, f, 5), (f, 5, q, 5)): S.wires.append((a, ca, b, cb))
    return S
def steel_home(r):
    x, y, _ = town1.N["depot"][0]; r.decon(int(x) - 3, int(y), int(x), int(y) + 2, ["train-stop"]); r.go(20 * SEC); r.lay(bay(), "Drop steel in the home bay")
def sulfur(r, bar=12):
    """Sulfur takes the gas from plastic: its chest gets a red bar at 600."""
    r.say("bar", r.lua(f"local c=game.surfaces.nauvis.find_entities_filtered{{name='passive-provider-chest',position={{29.5,-16.5}},radius=.4}}[1] c.get_inventory(1).set_bar({bar}) rcon.print(c.get_inventory(1).get_item_count())"))
def limits(r):
    """Every Depot takes one train: a train that finds none free stays at its platform, not on the lane."""
    r.say("depots limited", r.lua("local n=0 for _,t in pairs(game.surfaces.nauvis.find_entities_filtered{name='train-stop'}) do if t.backer_name=='Depot' then t.trains_limit=1 n=n+1 end end for _,t in pairs(game.train_manager.get_trains{}) do t.recalculate_path(true) end rcon.print(n)"))
def spare_bay(r):
    """Nobody asks for iron plate by train: until its bay gets a better use, it is a depot."""
    x, y, h = town1.N["load_plate"][0]; r.decon(int(x) - 1, int(y) - 3, int(x) + 2, int(y), ["train-stop"]); r.go(25 * SEC); S = Sheet2(); from railkit import Turtle; Turtle(S, x, y, h).stop("Depot", manual_trains_limit=1); r.lay(S, "the plate bay is a depot"); print(S.e)
def plastic_drop():
    S = Sheet2(); station(S, town1.N["load_plate"][0], "plastic-bar", "drop", keep=1, chest="passive-provider-chest", unload=False); S.put("roboport", 186, 9); S.tile(MP, 181, 9); tie(S, (181.5, 9.5), (177.5, 13.5)); return S
def town1_now():
    """Town 1 as it is meant to stand today. The drawings are what the guard mends by: when a bay changes its trade and the drawing does not, the guard puts
    the old station back over the new one (36:59: that shut the main line for an hour)."""
    S = works.town_now(); P = Sheet2(); station(P, town1.N["load_plate"][0], "iron-plate", "load", belt_dir=0); x, y, _ = town1.N["depot"][0]
    gone = set(P.e) | {k for k in S.e if k[0] == "train-stop" and abs(k[1] - x) < 3 and abs(k[2] - y - 2) < 1.5}
    for k in gone: S.e.pop(k, None)
    S.wires = [w for w in S.wires if w[0] not in gone and w[2] not in gone]; S.merge(plastic_drop()); S.merge(bay())
    if COAL: S = COAL[0](S)
    return S
COAL = []                                                    # stage 19 puts its change of the drawing here
def plastic_bay(r):
    """The plate bay becomes Drop plastic. Its steel chests are upgraded where they stand, so the plates in them become the robots' own; the hands are turned."""
    nose = town1.N["load_plate"][0]; S = Sheet2(); station(S, nose, "plastic-bar", "drop", keep=1, chest="passive-provider-chest", unload=False)
    xs = [k[1] for k in S.e if k[0] == "passive-provider-chest"]; y = next(k[2] for k in S.e if k[0] == "passive-provider-chest"); x0, x1 = min(xs), max(xs)
    r.say("chests upgraded", r.lua(f"local n=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{{name='steel-chest',area={{{{{x0 - 1},{y - .5}}},{{{x1 + 1},{y + .5}}}}}}}) do if c.order_upgrade{{target='passive-provider-chest',force='player'}} then n=n+1 end end rcon.print(n)"))
    r.decon(int(x0), int(y) - 1, int(x1), int(y) + 1, ["fast-inserter", "inserter"]); r.decon(int(nose[0]), int(nose[1]) - 7, int(nose[0]) + 5, int(nose[1]) - 3, ["arithmetic-combinator", "decider-combinator"]); r.decon(int(nose[0]), int(nose[1]) - 3, int(nose[0]) + 1, int(nose[1]) - 2, ["train-stop"])
    r.wait(lambda: r.lua(f"rcon.print(game.surfaces.nauvis.count_entities_filtered{{area={{{{{x0 - 12},{y - 8}}},{{{x1 + 2},{y + 3}}}}},to_be_deconstructed=true}}+game.surfaces.nauvis.count_entities_filtered{{area={{{{{x0 - 12},{y - 8}}},{{{x1 + 2},{y + 3}}}}},to_be_upgraded=true}})") == "0", "the plate bay cleared", every=10 * SEC, limit=20 * MIN)
    S = plastic_drop(); r.lay(S, "Drop plastic"); r.say("open bars", r.lua(f"local n=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{{name='passive-provider-chest',area={{{{{x0 - 1},{y - .5}}},{{{x1 + 1},{y + .5}}}}}}}) do c.get_inventory(1).set_bar() n=n+1 end rcon.print(n)")); return S
def smelter_posts(r):
    """The smelter's western half and its coal belt fell at 34:30 while every builder sat in the spider: guns to the south of it."""
    r.lay(defence.posts(r, [(148, 64), (166, 64), (184, 64), (205, 64), (-28, 90)]), "posts south of the smelter")
def short_exit(r):
    """Behind the first tee a train finds less than its own length before the next bay: the exit signal becomes a chain signal, and it waits before the tee."""
    S = town1_now(); k = [q for q in lost(r, S) if q[0] == "rail-chain-signal"]; r.say("signals to turn into chain", k)
    for n, x, y, d in k: r.decon(int(x // 1), int(y // 1), int(x // 1), int(y // 1), ["rail-signal"])
    r.go(40 * SEC); r.lay(patch(S, k), "chain signals")
def silo(r, sp, w, g):
    """The silo: its steel is kept from everything else, one quad makes it, and it stands between the two belts that wait for it."""
    import rocket, rocket as R; armsblock.FEED = [f for f in armsblock.FEED if f[2] != "steel-plate"]
    r.wait(lambda: r.stock("processing-unit") >= 200, "200 processing units", every=30 * SEC, limit=60 * MIN)
    w.benches = [101]; w.want = {"pipe": 220, "transport-belt": 700, "underground-belt": 80}; w.B.set(0, "rocket-silo", 1, secs=1)          # not a quad: its four machines would share out the steel and none get enough
    w.until(lambda: r.stock("rocket-silo") > 0, "a rocket silo", limit=180 * MIN, hook=g.small); w.only = False; w.benches = [0, 101]
    S = R.silo(); r.lay(S, "the rocket silo"); w.want = {"locomotive": 5, "cargo-wagon": 8, "fluid-wagon": 2}; w.until(lambda: not r.ghosts().get("rocket-silo"), "the silo stands", limit=20 * MIN, hook=g.small); r.say(r.ghosts()); r.save("s15b")
def fleet(r, g, n):
    import guard; guard.FLEET = n
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s14b"; r, sp, w, g = begin15(a)
    if a in ("s14b", "s14c"): join(r, sp, w, g); a = "s15a"
    if a == "s15a3": smelter_posts(r); fleet(r, g, 5); silo(r, sp, w, g)
    if a == "s15a": sulfur(r); steel_home(r); fleet(r, g, 6); silo(r, sp, w, g)
