"""Stage 1, home: power, two pods, electric mines and one double smelter row, by robots. Run: python s1_home.py [part ...]"""
import os, sys, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tf"))
from bp import *
ROOT = os.path.abspath(os.path.join(HERE, "../.."))
def fk(*a):
    r = subprocess.run([sys.executable, "-m", "fk", *a, "--sim", "--folder", FOLDER], cwd=ROOT, capture_output=True, text=True)
    print("  fk", *a[:2], ":", (r.stdout + r.stderr).strip()[-400:])
A = (30, 12)     # pod A: cable, circuits, and the odd-job bench on its west side
def poles(p, pts, kind="medium-electric-pole"):
    for x, y in pts: p.add(kind, x, y)
def power():
    lua("game.tick_paused=true")
    fk("paste", "challenge/out/plant.fkp", "@0,0", "ghosts")
def podA(circ=40):
    p = Plan("pod A")
    pod(p, *A, {"N": "copper-cable", "E": "electronic-circuit", "W": "stone-furnace"},
        {"copper-plate": 50, "iron-plate": 50, "stone": 50},
        [(2, -3, "E", "passive-provider-chest", limit_kw("copper-cable", 60)), (3, -2, "S", None), (4, -2, "N", "passive-provider-chest", limit_kw("electronic-circuit", circ)),
         (-3, 2, "S", "passive-provider-chest")])
    poles(p, [(25, 15)])
    p.place()
def limit_kw(item, n): return Plan.limit(None, item, n)
REC = json.load(open(os.path.join(HERE, "recipes.json")))
def unstick(x, y, rec, to=W):
    """a hand that holds what the new recipe does not take is taken up by the robots and set again"""
    run(120)
    h = lua(f"local e=S.find_entities_filtered{{position={{{x+.5},{y+.5}}},type='inserter'}}[1] P(e and e.held_stack.valid_for_read and e.held_stack.name or '')")
    if h and h not in REC[rec]["i"]:
        print("  hand held", h, "- set again"); decon(x, y, x+1, y+1); run(600); q = Plan("hand"); q.ins(x, y, to); q.place(poles=False, show=False); run(600)
def bench(recipe_, n, req, tag=None, maxmin=20):
    """the odd-job bench: pod A's west machine"""
    recipe(A[0]-3, A[1], recipe_)
    r = {"copper-plate": 50, "iron-plate": 50}; r.update(req); request(*A, r)
    unstick(A[0]-1, A[1], recipe_)
    b = made(recipe_)
    return wait(lambda: made(recipe_) - b >= n, maxmin, 300, f"{n} {recipe_}")

def ports():
    """the five spare roboports: once the reactor is warm"""
    p = Plan("ports")
    for x, y in ((38, 28), (-22, 43), (50, -16), (86, 28), (132, 28)): p.add("roboport", x, y)
    line = [(8, 11)]
    poles(p, [(26, 23), (31, 29), (37, 32), (45, 33), (53, 33), (61, 33), (69, 33), (77, 33), (85, 33)])          # home to 86,28
    poles(p, [(93, 33), (101, 33), (109, 33), (117, 33), (125, 33), (131, 33)])
    poles(p, [(42, 27), (42, 20), (46, 14), (46, 5), (46, -3), (49, -11)])          # to the stone port
    p.place()
def smelter_frame():
    """row A: iron ore on belt y 34, 18 furnaces; row B: copper ore on belt y 44; both plates on belt y 39 (iron south lane, copper north)"""
    p = Plan("smelter")
    nA, nB = 14, 10
    p.belt([(-3, 37), (-2, 37), (-2, 34), (4+2*nA-1, 34)])
    p.belt([(-3, 41), (-4, 41), (-4, 44), (4+2*nB-1, 44)])
    p.chest(-3, 39, "requester-chest", req={"coal": 100})
    p.ins(-3, 38, N); p.ins(-3, 40, S)
    for i in range(nA):
        x = 4 + 2*i
        p.ins(x, 35, S); p.add("stone-furnace", x, 36); p.ins(x, 38, S)
    for i in range(nB):
        x = 4 + 2*i
        p.ins(x, 43, N); p.add("stone-furnace", x, 41); p.ins(x, 40, N)
    p.belt([(4, 39), (36, 39)])
    # the row's end: iron and copper each into two chests
    for x, it in ((33, "iron-plate"), (35, "iron-plate")):
        p.ins(x, 40, S, "fast-inserter", filters=[{"index": 1, "name": it, "quality": "normal", "comparator": "="}], use_filters=True); p.chest(x, 41, "storage-chest")
    p.ins(34, 38, N, "fast-inserter", filters=[{"index": 1, "name": "copper-plate", "quality": "normal", "comparator": "="}], use_filters=True); p.chest(34, 37, "storage-chest")
    # poles in the free cells of the hand rows: a pole at y 38 reaches the hands on y 35, 38 and 40
    poles(p, [(x, 38) for x in (5, 11, 17, 23, 29)] + [(7, 43), (13, 43), (19, 43)])
    p.add("medium-electric-pole", -2, 39); p.add("medium-electric-pole", 33, 38); p.add("medium-electric-pole", 34, 32)
    p.add("medium-electric-pole", -10, 42); p.add("medium-electric-pole", -17, 44)
    p.place()
def kit_ore():
    """the kit's own ore and some coal go into the standing furnaces by robot, once"""
    A_ = jl("R={} for _,e in pairs(S.find_entities_filtered{name='stone-furnace'}) do R[#R+1]={math.floor(e.position.x),math.floor(e.position.y)} end")
    fe = [q for q in A_ if q[1] < 40]; cu = [q for q in A_ if q[1] >= 40]
    st = stock("iron-ore", "copper-ore")
    for it, L in (("iron-ore", fe), ("copper-ore", cu)):
        n = min(st[it]//max(len(L), 1), 50)
        for x, y in L:
            if n: fk("carry", it, str(n), "in", f"@{x},{y}")
            fk("carry", "coal", "3", "in", f"@{x},{y}")
def lab_pod():
    """one requester, four labs"""
    p = Plan("labs")
    pod(p, 48, 21, {s: "lab" for s in "NESW"}, {"automation-science-pack": 10}, hand="fast-inserter")
    p.place()
DR = "electric-mining-drill"; BD = "burner-mining-drill"
def iron_belt():
    """ore belt from the near iron's east side, under the rail line that is to come, to smelter row A"""
    p = Plan("iron belt")
    p.belt([(-5, 87), (-5, 60), (0, 60), (0, 57)])
    p.ug(0, 56, 0, 53); p.ug(0, 52, 0, 49); p.ug(0, 48, 0, 43)
    p.belt([(0, 42), (0, 36), (2, 36), (2, 35)])
    poles(p, [(-2, 46), (-2, 53), (-3, 61), (-6, 69), (-6, 76)])
    for y in (80, 82, 84, 86): p.add(BD, -7, y, E); p.add(BD, -4, y, W)
    p.place()
def iron_drills(rows=4):
    p = Plan("iron drills")
    for y in (66, 70, 73, 77)[:rows]: p.add(DR, -8, y, E); p.add(DR, -4, y, W)
    p.place()
def coal_mine(n=2):
    p = Plan("coal")
    p.chest(49, 44, "passive-provider-chest"); p.add(DR, 48, 41, S)
    if n > 1: p.add(DR, 48, 45, N)
    poles(p, [(52, 38), (51, 44)]); p.place()
def stone_mine():
    p = Plan("stone")
    p.chest(62, -12, "passive-provider-chest"); p.add(BD, 60, -12, E); p.add(BD, 63, -13, W); p.place()
def fuel(n=5, item="coal"):
    for x, y in jl("R={} for _,e in pairs(S.find_entities_filtered{name='burner-mining-drill'}) do if (e.get_fuel_inventory().get_item_count())<3 then R[#R+1]={math.floor(e.position.x),math.floor(e.position.y)} end end") or []:
        fk("carry", item, str(n), "in", f"@{x},{y}")
K = limit_kw
def podD(w="assembling-machine-1", wreq=None):
    """parts: inserters, belts, gears, and a second bench"""
    p = Plan("pod D")
    r = {"iron-plate": 60, "iron-gear-wheel": 20, "electronic-circuit": 15}; r.update(wreq or {})
    pod(p, 30, 21, {"S": "iron-gear-wheel", "W": w, "N": "inserter", "E": "transport-belt"}, r,
        [(-2, 3, "W", "passive-provider-chest", K("iron-gear-wheel", 100)), (-3, 2, "S", None),
         (2, -3, "E", "passive-provider-chest", K("inserter", 60)), (3, -2, "N", None, K("transport-belt", 150))])
    p.place()
def podB():
    """red packs: gears and copper by robot"""
    p = Plan("pod B")
    pod(p, 39, 12, {q: "automation-science-pack" for q in "NESW"}, {"copper-plate": 20, "iron-gear-wheel": 20},
        [(2, -3, "E", "storage-chest"), (3, -2, "N", None), (-2, 3, "W", "storage-chest"), (-3, 2, "S", None)])
    p.place()
def podC():
    """green packs: belts and inserters by robot"""
    p = Plan("pod C")
    pod(p, 48, 12, {q: "logistic-science-pack" for q in "NESW"}, {"inserter": 12, "transport-belt": 12},
        [(2, -3, "E", "storage-chest"), (3, -2, "N", None), (-2, 3, "W", "storage-chest"), (-3, 2, "S", None)])
    p.place()
def labs(req):
    return request(48, 21, req)
def dbench(rec, n, req, maxmin=20):
    """pod D's west machine makes n of rec"""
    r = {"iron-plate": 60, "iron-gear-wheel": 20, "electronic-circuit": 15}; r.update(req)
    recipe(27, 21, rec); request(30, 21, r); unstick(29, 21, rec); b = made(rec)
    return wait(lambda: made(rec) - b >= n, maxmin, 300, f"{n} {rec}")
def need(*items): print("  need", {i: v for i, v in stock(*items).items()})
def copper_belt():
    p = Plan("copper belt")
    p.belt([(-53, 33), (-37, 33)]); p.ug(-36, 33, -31, 33)
    p.belt([(-30, 33), (-16, 33), (-16, 47), (2, 47), (2, 45)])
    poles(p, [(-17, 36), (-24, 34), (-30, 34), (-37, 34), (-43, 32), (-50, 32)]); p.place()
def copper_drills(n=4):
    p = Plan("copper drills")
    for x, y, d in [(-42, 30, S), (-42, 34, N), (-46, 30, S), (-46, 34, N), (-49, 30, S), (-49, 34, N), (-53, 30, S), (-53, 34, N)][:n]: p.add(DR, x, y, d)
    p.place()
def stone_electric():
    decon(60, -13, 65, -10); run(900)
    p = Plan("stone")
    p.add(DR, 59, -13, E); p.add(DR, 63, -13, W); poles(p, [(56, -9), (62, -10)]); p.place()
BASE = {"A": {"copper-plate": 50, "iron-plate": 50}, "D": {"iron-plate": 60, "iron-gear-wheel": 20, "electronic-circuit": 15}}
def keep(b, rec, n, req=None, maxmin=0):
    """bench b (A or D: that pod's west machine) keeps n of rec in stock; waits for it when maxmin is given"""
    x, y = {"A": A, "D": (30, 21), "F": F_}[b]
    r = dict(BASE[b])
    ing = REC[rec]["i"]
    for k, v in ing.items(): r[k] = max(r.get(k, 0), 2*v)
    r.update(req or {})
    hand_limit(x-3, y+2, rec, n); recipe(x-3, y, rec); request(x, y, r); unstick(x-1, y, rec)
    if maxmin: return wait(lambda: stock(rec)[rec] >= n, maxmin, 300, f"{n} {rec} in stock")
def fast_hands(pts):
    """plain hands ordered up to fast ones"""
    for x, y in pts: fk("upgrade", f"@{x},{y}", "inserter", "fast-inserter")
def more_labs():
    p = Plan("more labs")
    for x, y in ((55, 21), (59, 21), (48, 28), (52, 28), (56, 28), (48, 32)): p.add("lab", x-1, y-1)
    for x, y, d in ((53, 21, E), (57, 21, E), (48, 26, S), (50, 28, E), (54, 28, E), (48, 30, S)): p.ins(x, y, d)
    poles(p, [(53, 19), (57, 19), (50, 26), (54, 26), (50, 30)]); p.place()
FL = lambda *n: dict(filters=[{"index": i+1, "name": q, "quality": "normal", "comparator": "="} for i, q in enumerate(n)], use_filters=True)
def steel(n=8, below=0):
    """one requester feeds a belt, plates on its north lane and coal on its south lane; furnaces above and below"""
    p = Plan("steel")
    p.chest(62, 39, "requester-chest", req={"iron-plate": 200, "coal": 50})
    p.ins(63, 39, E, "fast-inserter", **FL("iron-plate")); p.ins(62, 40, S, **FL("coal"))
    p.belt([(64, 39), (64, 40)]); p.belt([(62, 41), (81, 41)])
    for i in range(n):
        x = 66 + 2*i
        p.ins(x, 40, N); p.add("stone-furnace", x, 38); p.ins(x, 37, N)
    p.belt([(81, 36), (65, 36)]); p.ins(64, 36, W); p.chest(63, 36, "storage-chest")
    for i in range(below):
        x = 66 + 2*i
        p.ins(x, 42, S); p.add("stone-furnace", x, 43); p.ins(x, 45, S)
    if below: p.belt([(81, 46), (65, 46)]); p.ins(64, 46, W); p.chest(63, 46, "passive-provider-chest"); poles(p, [(65, 45), (71, 45), (77, 45)])
    poles(p, [(61, 38), (67, 40), (73, 40), (79, 40)]); p.place()
def iron_line():
    """the plate belt goes on: a splitter keeps the copper back, iron runs past two gear machines to the steel row"""
    for x in (33, 35): hand_limit(x, 40, "iron-plate", 800)
    hand_limit(34, 38, "copper-plate", 1500)
    decon(63, 39, 64, 40); run(300)
    p = Plan("iron line")
    p.belt([(36, 39), (37, 39)]); p.add("splitter", 38, 39, E, filter={"name": "iron-plate", "quality": "normal", "comparator": "="}, output_priority="left")
    p.belt([(39, 39), (59, 39)]); p.ug(60, 39, 63, 39)
    for x in (40, 44):
        p.ins(x+1, 40, S, "fast-inserter"); p.asm(x, 41, "iron-gear-wheel"); p.ins(x+1, 44, S, **K("iron-gear-wheel", 200)); p.chest(x+1, 45, "storage-chest")
    poles(p, [(43, 40), (43, 44)]); p.place()
    request(62, 39, {"coal": 50})
def podE():
    """engines"""
    p = Plan("pod E")
    pod(p, 57, 12, {q: "engine-unit" for q in "NESW"}, {"steel-plate": 12, "iron-gear-wheel": 12, "pipe": 24},
        [(2, -3, "E", "passive-provider-chest"), (3, -2, "N", None), (-2, 3, "W", "passive-provider-chest"), (-3, 2, "S", None)]); p.place()
F_ = (57, 3)
def podF():
    """rail works: rails, locomotives, wagons, and a west machine for stops and signals"""
    p = Plan("pod F")
    pod(p, *F_, {"N": "rail", "E": "locomotive", "S": "cargo-wagon", "W": "train-stop"},
        {"steel-plate": 60, "stone": 20, "iron-stick": 20, "electronic-circuit": 20, "engine-unit": 40, "iron-gear-wheel": 20, "iron-plate": 40},
        [(2, -3, "E", "storage-chest", K("rail", 400)), (3, -2, "N", None, K("locomotive", 8)),
         (-2, 3, "W", "active-provider-chest", K("cargo-wagon", 8)), (-3, 2, "S", None, K("train-stop", 10))],
        poles=((2, -2), (-2, 2), (2, 2))); p.place()
BASE["F"] = {"steel-plate": 60, "stone": 20, "iron-stick": 20, "electronic-circuit": 20, "engine-unit": 40, "iron-gear-wheel": 20, "iron-plate": 40}
def iron_more():
    """the burner drills give way to four electric ones; eight more furnaces on the north side of row A"""
    decon(-8, 79.5, -5, 88, [BD]); decon(-4, 79.5, -1, 88, [BD]); run(1200)
    p = Plan("iron more")
    for y in (80, 84): p.add(DR, -8, y, E); p.add(DR, -4, y, W)
    poles(p, [(-6, 83)])
    for k in range(8):
        x = 4 + 2*k
        p.ins(x, 33, N); p.add("stone-furnace", x, 31); p.ins(x, 30, N)
    p.belt([(4, 29), (21, 29)]); p.ins(22, 29, E); p.chest(23, 29, "passive-provider-chest")
    poles(p, [(5, 33), (11, 33), (17, 33), (22, 30)]); p.place()
def iron_west(n=8):
    """a second drill belt on the near iron: the four drills that stood off the ore, and four more"""
    for y in (66, 70, 73, 84): decon(-4, y, -1, y+3, [DR])
    p = Plan("iron west")
    p.belt([(-12, 87), (-12, 62), (-6, 62)])
    k = 0
    for y in (73, 77, 80, 84, 70, 66):
        for x, d in ((-15, E), (-11, W)):
            if k < n: p.add(DR, x, y, d); k += 1
    poles(p, [(-13, 69), (-13, 76), (-13, 83)]); p.place()
def packs(n):
    """the pack machines' hands stop when the store holds n of each"""
    for cx, it in ((39, "automation-science-pack"), (48, "logistic-science-pack")):
        for dx, dy in ((2, -3), (3, -2), (-2, 3), (-3, 2)): hand_limit(cx+dx, 12+dy, it, n)
def podG():
    """building parts: sticks, drills, medium poles, better assemblers"""
    p = Plan("pod G")
    pod(p, 66, 12, {"N": "iron-stick", "E": DR, "S": "medium-electric-pole", "W": "assembling-machine-2"},
        {"iron-plate": 60, "steel-plate": 30, "iron-gear-wheel": 30, "electronic-circuit": 20, "copper-cable": 16, "iron-stick": 30, "assembling-machine-1": 4},
        [(2, -3, "E", "storage-chest", K("iron-stick", 200)), (3, -2, "N", None, K(DR, 12)), (-2, 3, "W", "storage-chest", K("medium-electric-pole", 60)), (-3, 2, "S", None, K("assembling-machine-2", 20))])
    p.place()
def podE2():
    """pod E keeps two engine machines; its south one makes sticks, its west one drills"""
    recipe(57, 15, "iron-stick"); recipe(54, 12, DR)
    request(57, 12, {"steel-plate": 12, "iron-gear-wheel": 30, "pipe": 24, "iron-plate": 60, "electronic-circuit": 12})
    hand_limit(55, 15, "iron-stick", 200); hand_limit(54, 14, DR, 12)
    unstick(57, 13, "iron-stick", S); unstick(56, 12, DR, W)
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); eval(a)
