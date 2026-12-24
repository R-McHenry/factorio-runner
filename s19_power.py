"""Stage 19: power that lasts. The home seam is shared out, and coal comes from the north by train."""
from s17_order import *
from s15_silo import COAL
def coal_now(r):
    power.seam_split(r); r.go(90 * SEC); r.say(power.state(r)); r.save("s19a")
def solid_now(r):
    """The pole that stands in the pipe's column moves one tile: the pipe goes under it instead."""
    r.lay(power.solid(r), "solid fuel for the boilers"); r.wait(lambda: not r.ghosts().get("chemical-plant"), "the fuel plants stand", every=10 * SEC, limit=15 * MIN); r.go(3 * MIN); r.say(power.state(r)); r.save("s19b")
def over(S):
    """Town 1's drawing with the coal bay put over it: whatever stood on the same tiles goes, and the stretch of the old fuel belt."""
    N = coal_drop(); new = {c for k in N.e for c in tiles(*k)}; gone = {k for k in S.e if k not in N.e and set(tiles(*k)) & new or k[0] == "transport-belt" and k[1] == 121.5 and 35 < k[2] < 42}
    for k in gone: S.e.pop(k)
    S.wires = [w for w in S.wires if w[0] not in gone and w[2] not in gone]; S.merge(N); return S
HOOK = lambda g: (lambda: (g.small(), defence.staff(g.r)))
def trip(r, sp, w, g, area, road, back, name, extra={}):
    """One walk of the spider for what is missing in an area: whole, with full tubes, along proven ground."""
    left = {**bill_of_ghosts(r, *area), **extra}; left.pop("_", None); r.say("wanted for", name, left); w.want = {**left, "repair-pack": 40}
    w.until(lambda: g.shots() >= 330 and all(r.stock(k) + sp.trunk().get(k, 0) >= v for k, v in left.items()), "parts for " + name, limit=60 * MIN, hook=HOOK(g)); g.heal(2700)
    crew(r, sp); t = sp.trunk(); sp.load({**left, "rocket": min(700, r.stock("rocket") + t.get("rocket", 0))}, limit=6 * MIN); g.tubes(); sp.bold = 60; sp.back = back; r.say("off to", name, "rockets", g.rockets(), "health", int(sp.hp()))
    sp.build(road); sp.crew_in(); sp.walk(*back, (14, 4)); sp.bold = 0; sp.back = []; r.say("still missing", bill_of_ghosts(r, *area))
def poles(r, sp, w, g):
    """A pole on the way to the wells fell: seven pumpjacks without power. It gets eight guns beside it."""
    G = Sheet2(); G.merge(turrets(cluster(194, 140, 8, 4))); r.lay(G, "guns at the pole"); trip(r, sp, w, g, (180, 62, 215, 260), [(187, 64), (187, 82), (187, 100), (187, 118), (187, 134)], [(187, 100), (196, 62), (204, 30), (120, 24)], "the wells' line", {"piercing-rounds-magazine": 80}); r.save("s19e")
NORTH = [(440, 40), (447, 0), (447, -60), (430, -100), (425, -132), (410, -146), (394, -148)]
def north_coal(r, sp, w, g):
    S = town4.district()[0]; k = lost(r, S); r.lay(patch(S, k), "what the north lacks"); G = Sheet2(); G.merge(turrets(cluster(384, -156, 8, 4))); r.lay(G, "guns at the coal")
    trip(r, sp, w, g, (365, -170, 460, 40), NORTH, NORTH[::-1][1:] + [(120, 24)], "the northern coal", {"piercing-rounds-magazine": 80}); r.save("s19f")
def coal_home(r, sp, w, g):
    need = Counter(bill(coal_drop())); need["transport-belt"] = 90; w.want = {k: n for k, n in need.items()}; w.until(lambda: all(r.stock(k) >= n for k, n in need.items()), "parts for the coal bay", limit=60 * MIN, hook=HOOK(g))
    r.decon(121, 35, 121, 56, ["transport-belt"]); r.decon(121, 35, 126, 35, ["transport-belt"]); r.decon(126, 34, 126, 34, ["fast-inserter"]); r.decon(120, 56, 120, 57, ["splitter"]); r.decon(128, 34, 129, 35, ["train-stop"])
    r.decon(62, 57, 124, 57, ["transport-belt"]); r.decon(62, 51, 62, 57, ["transport-belt"]); r.decon(46, 51, 62, 51, ["transport-belt"])
    r.wait(lambda: r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player',area={{45,30},{135,58}},to_be_deconstructed=true}) do n=n+1 end rcon.print(n)") == "0", "the old coal line lifted", every=3 * SEC, limit=10 * MIN)
    S = coal_drop(); r.lay(S, "Drop coal at home"); COAL.append(over); g.sheets["town 1"] = town1_now; g.__dict__.pop("_d", None)
    r.wait(lambda: not lost(r, S) and not {k: v for k, v in bill_of_ghosts(r, 60, 30, 135, 60).items() if "turret" not in k}, "the coal bay stands", every=10 * SEC, limit=20 * MIN); r.go(2 * MIN); r.say(power.state(r), "lacks", lost(r, town1_now())[:5]); r.save("s19g")
def rest(r):
    """The shared timetable, changed once for every train of the group: after Fuel a train goes to a Depot. Without that line its next stop is Load, and when
    nobody asks for anything it rests on the fuel track, with the coal train behind it (47:56)."""
    r.say("after Fuel to a Depot", r.lua("""local d=0 for _,t in pairs(game.train_manager.get_trains{}) do if t.group=='Cargo' and d==0 then local s=t.get_schedule() local I=s.get_interrupts() for _,i in pairs(I) do if i.name=='Refuel' and #i.targets==1 then i.targets[2]={station='Depot',wait_conditions={{type='inactivity',compare_type='or',ticks=120}}} d=d+1 end end s.set_interrupts(I) end end
for _,t in pairs(game.train_manager.get_trains{}) do if t.state==defines.train_state.destination_full and t.station and t.station.backer_name~='Depot' then local s=t.get_schedule() for i,q in pairs(s.get_records()) do if q.station=='Depot' then s.go_to_station(i) end end end end rcon.print(d)"""))
def turn_main(r):
    """The coal main is turned round on the spot: lifted and laid the other way."""
    r.decon(62, 57, 120, 57, ["transport-belt"]); r.decon(62, 51, 62, 57, ["transport-belt"]); r.decon(46, 51, 62, 51, ["transport-belt"])
    r.wait(lambda: r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player',area={{45,50},{122,58}},to_be_deconstructed=true}) do n=n+1 end rcon.print(n)") == "0", "the coal main lifted", every=3 * SEC, limit=10 * MIN)
    r.lay(coal_main(), "the coal main, turned"); r.wait(lambda: not bill_of_ghosts(r, 45, 50, 125, 58), "it runs", every=5 * SEC, limit=10 * MIN)
def shop(r, w):
    """Two more quads. Requester chests cannot be made yet: one comes from the reactor that has had no cells for days, one from the line of blue packs that stands full."""
    import s11_rocket; from parts import quad
    r.decon(-16, -14, -16, -14, ["requester-chest"]); r.decon(78, -13, 78, -13, ["requester-chest"]); S = Sheet2()
    for x, y, p in ((80, 9, None), (70, 0, (75.5, -7.5))):
        k = quad(S, x, y, machine="assembling-machine-2")
        if p: q = S.chain(MP, [(72, -2), (75, -8)])
    r.lay(S, "two quads"); w.want = {"assembling-machine-2": 7, "fast-inserter": 10, "inserter": 14, "storage-chest": 10, "medium-electric-pole": 4}; w.only = True
    w.until(lambda: not bill_of_ghosts(r, 64, -9, 88, 15), "two more quads", limit=40 * MIN); quads(w); r.save("s20b")
def quads(w):
    w.B.Q.plots = [(80, 9), (91, 10), (70, 0)]; w.benches = [0, 100, 101, 102]
EAST = [(208, 30), (224, 40), (237, -20), (237, -44), (252, -52), (266, -56), (284, -56), (298, -56), (306, -60), (284, -66)]
def iron(r, sp, w, g):
    """The eastern iron mine again, and lasers with it: guns alone fell three times. Everything else waits, for without it no plate is made."""
    w.only = True; w.want = {"laser-turret": 18}; g.guns_off = True
    S = Sheet2()
    if not bill_of_ghosts(r, 205, -90, 330, 0).get("laser-turret"): [laser_post(r, *q) for q in ((290, -66), (308, -50), (270, -64))]
    left = bill_of_ghosts(r, 205, -90, 330, 0); left.pop("_", None); left.pop("gun-turret", 0); w.want = {"storage-chest": 8, **left, "repair-pack": 40, "firearm-magazine": 200}; r.say("the iron mine wants", left)
    ok = lambda: all(r.stock(k) + sp.trunk().get(k, 0) >= v for k, v in left.items())
    w.until(ok, "parts for the iron mine", limit=150 * MIN, hook=HOOK(g)); g.heal(2700)
    n = sp.trunk().get("gun-turret", 0); crew(r, sp); t = sp.trunk(); sp.load({**left, "gun-turret": n, "firearm-magazine": min(200, r.stock("firearm-magazine")), "rocket": min(600, r.stock("rocket") + t.get("rocket", 0))}, limit=8 * MIN); g.tubes(); sp.bold = 40; r.say("off to the iron mine, rockets", g.rockets(), "health", int(sp.hp()))
    sp.build(EAST); sp.crew_in(); sp.walk((237, -20), (224, 40), (120, 24), (14, 4)); sp.bold = 0; r.say("still missing", bill_of_ghosts(r, 205, -90, 330, 0)); r.save("s20c")
def staff_now(r, sp, w, g):
    """Builders first: with one robot in the air nothing that is drawn gets built."""
    defence.staff(r); w.want = {"construction-robot": 40, "pipe-to-ground": 30, "pipe": 40, "medium-electric-pole": 20, "laser-turret": 6}; t0 = r.tick
    def ok():
        l = {k: v for k, v in bill_of_ghosts(r, -50, -60, 215, 75).items() if "turret" not in k}; r.say("ghosts", l, power.state(r)); return not l or r.tick - t0 > 40 * MIN
    def hook(): g.small(); defence.staff(r)
    w.until(ok, "house ghosts built", limit=45 * MIN, hook=hook); r.save("s19c")
def coal_drop():
    """Drop coal and Fuel on one track. The Drop stands at the nose, the Fuel stop two tiles behind it, so a locomotive reaches the fuel hand at either.
    The first chest fills the fuel belt. The rest goes down x 121 to the coal main, which it splits: east to the smelters, west to the boilers."""
    from railkit import OUT_RED, RED, Turtle, Frame
    S = Sheet2(); nose = town1.N["fuel"][0]; F = Frame(S, nose); x, y, h = nose
    a, b = station(S, nose, "coal", "drop", keep=1, radar=False, cab_a=(1.5, 2.5), pole_b=3.5); count = next(k for k in S.e if k[0] == "arithmetic-combinator" and k[1] == x - .5)
    from railkit import arith, sig, OUT_GREEN
    fuel = Turtle(S, x - 2, y, h).stop("Fuel", manual_trains_limit=1, control_behavior={"set_trains_limit": True, "trains_limit_signal": sig("signal-L")}); F.put("fast-inserter", 4.5, 1.5, 4); F.put("fast-inserter", 6.5, 2.5, 8); F.put("transport-belt", 5.5, 2.5, 0); F.put("transport-belt", 4.5, 2.5, 0)
    from railkit import GREEN                      # a train at Fuel stands two tiles short of the nose: the hands at its locomotive's tail emptied it as fast as the other filled it (44:52). Two chests fewer; the third is the locomotives' own
    off = {("fast-inserter", 122.5, 34.5), ("fast-inserter", 121.5, 34.5), ("inserter", 122.5, 36.5), ("inserter", 121.5, 36.5), ("inserter", 120.5, 36.5), ("steel-chest", 122.5, 35.5), ("steel-chest", 121.5, 35.5), ("fast-inserter", 123.5, 35.5)}
    S.e = {k: v for k, v in S.e.items() if k[:3] not in off}; S.wires = [w for w in S.wires if w[0][:3] not in off and w[2][:3] not in off]; own = next(k for k in S.e if k[:3] == ("steel-chest", 120.5, 35.5))
    S.wires.append((own, GREEN, next(k for k in S.e if k[0] == "constant-combinator"), GREEN)); F.put("fast-inserter", 8.5, 2.5, 8); F.put("transport-belt", 7.5, 2.5, 0); F.put("transport-belt", 6.5, 2.5, 0)
    from railkit import const                      # the chest of the locomotives never empties, so a target of one trainload was never a whole trainload short: 38 coal kept both smelters dark for hours (46:50). The target is a trainload over that chest's fill
    S.e[next(k for k in S.e if k[0] == "constant-combinator")].update(const(coal=-10400))
    gate = S.put("decider-combinator", 122, 36.5, 12, control_behavior={"decider_conditions": {"conditions": [{"first_signal": sig("coal"), "comparator": "≥", "constant": 200}], "outputs": [{"signal": sig("signal-L"), "copy_count_from_input": False}]}})          # Fuel opens only while that chest holds a filling: an empty locomotive on this track keeps out the coal it waits for
    S.wires += [(own, RED, gate, RED), (gate, OUT_GREEN, fuel, GREEN)]
    R = S.put("radar", 125.5, 37.5); S.wires.append((count, OUT_RED, R, RED)); f = S.put(MP, 124.5, 34.5); tie(S, (124.5, 34.5), (123.5, 36.5))
    S.belt((107, 38), (106, 38), (106, 41), (121, 41), (121, 54)); S.splitter(120, 55, 8); S._one("transport-belt", 120, 56, 8); S._one("transport-belt", 121, 56, 8); S.merge(coal_main()); return S
def coal_main():
    """Row 57 runs both ways from x 121; the western half gathers the home seam on its way to the boilers."""
    S = Sheet2()
    if WEST: S.belt((121, 57), (124, 57)); S.belt((120, 57), (62, 57), (62, 51), (34, 51))
    else: S.belt((46, 51), (62, 51), (62, 57), (124, 57)); S.belt((45, 51), (34, 51))
    return S
WEST = False                                                 # True while the northern coal arrives and the boilers want it; since 52:00 they burn solid fuel and the home seam feeds the smelters
if __name__ == "__main__":
    r, sp, w, g = begin17(sys.argv[1])
    if sys.argv[2] == "split": coal_now(r)
    if sys.argv[2] == "solid": solid_now(r)
    if sys.argv[2] == "staff": staff_now(r, sp, w, g)
    if sys.argv[2] == "parts":
        sp.unload(keep=("rocket", "piercing-rounds-magazine", "construction-robot")); r.go(60 * SEC); r.say(sp.trunk()); staff_now(r, sp, w, g)
    if sys.argv[2] == "east": power.seam_back(r); r.go(2 * MIN); r.say(power.state(r)); r.save("s19d")
    if sys.argv[2] == "coal":
        coal_home(r, sp, w, g); poles(r, sp, w, g); north_coal(r, sp, w, g)
    if sys.argv[2] == "poles": COAL.append(over); poles(r, sp, w, g); north_coal(r, sp, w, g)
    if sys.argv[2] == "north": COAL.append(over); north_coal(r, sp, w, g)
    if sys.argv[2] == "shop": shop(r, w)
    if sys.argv[2] == "iron": COAL.append(over); quads(w); iron(r, sp, w, g)
