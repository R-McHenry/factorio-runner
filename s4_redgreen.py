"""Stage 4: a north block on its own stub (c 175). A mixed train brings iron and copper; red and green packs; twenty labs north of it."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s3_copper import *
RG = dict(c=175, side="n", end=8, name="Red-green works")
AM = "assembling-machine-1"
LH = "long-handed-inserter"
def rg_block():
    p = Plan("red-green")
    unload(p, RG, True, "iron-plate", belt_to=-1); unload(p, RG, False, "copper-plate", belt_to=-1)
    a, b = 172, 182
    # iron from the west and copper from the east meet on belt A, one lane each
    p.belt([(170, 6), (171, 6)]); p.belt([(179, 6), (173, 6)])
    p.belt([(a, 6), (a, 5)]); p.add("splitter", a, 4, N); p.belt([(a, 3), (a, 0)]); p.belt([(a+1, 3), (b, 3), (b, -21)])
    # cable -> circuit -> belt B (east lane)
    p.asm(a+2, 0, "copper-cable", AM); p.ins(a+1, 1, E, "fast-inserter"); p.ins(a+5, 1, E, "fast-inserter"); p.asm(a+6, 0, "electronic-circuit", AM)
    p.ins(b-1, 1, W); p.ins(b-1, 0, E, LH)
    # gears -> belt B (west lane)
    for y in (0, -3): p.asm(b+3, y, "iron-gear-wheel", AM); p.ins(b+2, y, E, LH); p.ins(b+2, y+1, W)
    p.belt([(b+1, 2), (b+1, -21)])
    # inserters and belts -> belt C
    p.asm(b-4, -4, "inserter", AM); p.ins(b-1, -3, W); p.ins(b-1, -4, W, LH); p.ins(b-5, -3, W, LH)
    p.asm(b-4, -8, "transport-belt", AM); p.ins(b-1, -7, W); p.ins(b-1, -8, W, LH); p.ins(b-5, -7, W)
    p.belt([(b-6, -6), (b-6, -8)]); p.add("transport-belt", b-6, -9, W)
    p.belt([(b-7, -2), (b-7, -19)])
    for y in (-12, -15, -19):
        p.asm(b-11, y, "logistic-science-pack", AM); p.ins(b-8, y+1, W); p.ins(b-12, y+1, W)
        p.asm(b-5, y, "logistic-science-pack", AM); p.ins(b-6, y+1, E); p.ins(b-2, y+1, E)
    for y in (-7, -10, -14, -17, -21):
        p.asm(b+3, y, "automation-science-pack", AM); p.ins(b+2, y, E, LH); p.ins(b+2, y+1, E); p.ins(b+6, y+1, E)
    # packs to the labs' first belt: green on its west lane, red on its east lane
    p.belt([(b-13, -10), (b-13, -26), (b+2, -26)]); p.belt([(b-1, -10), (b-1, -25)]); p.belt([(b+7, -5), (b+7, -26), (b+4, -26)])
    poles(p, [(b-1, -1), (b-5, -1), (a+1, -1), (b-1, -5), (b-5, -5), (b+2, -4), (b+6, -4), (b+2, -11), (b+6, -11), (b+2, -18), (b+6, -18),
              (b-8, -16), (b-8, -9), (b-12, -16), (b-12, -9), (b-2, -16), (b-2, -9), (a+2, 6-1), (b, 6), (b+7, 1), (b+5, -25)])
    return p
def rg_labs(rows=5):
    """two belts side by side (x 185 north, x 186 south), a lab on each side of the pair and one more behind it, handed on"""
    p = Plan("labs"); x = 185
    ys = [-30, -33, -37, -40, -44][:rows]
    p.belt([(x, -26), (x, -44)]); p.belt([(x+1, -44), (x+1, -28)])
    for y in ys:
        p.add("lab", x-4, y); p.ins(x-1, y, W); p.ins(x-1, y+1, W, LH); p.add("lab", x-8, y); p.ins(x-5, y+1, W)
        p.add("lab", x+3, y); p.ins(x+2, y, E); p.ins(x+2, y+1, E, LH); p.add("lab", x+7, y); p.ins(x+6, y+1, E)
    for y in (-34, -41, -27):
        poles(p, [(x-1, y), (x+2, y)] + ([(x-5, y), (x+6, y)] if y != -27 else []))
    return p
def rg_all():
    p = Plan("stub RG"); r = stub(p, RG["c"], "n", RG["name"]); assert r["end"] == RG["end"]
    p.add("big-electric-pole", 187, 22); poles(p, [(182, 21), (182, 13)]); return p
def home_coal():
    """the home chest is filled off the coal belt: the two home drills join the row on y 46"""
    decon(48, 41, 51, 45); decon(48, 45, 51, 48); decon(51, 44, 52, 45); decon(47, 46, 48, 47); decon(51, 46, 52, 47); decon(48, 48, 49, 49); run(1500)
    p = Plan("home coal"); p.belt([(39, 46), (58, 46)]); p.add(DR, 48, 43, S); p.add(DR, 48, 47, N)
    p.chest(51, 44, "storage-chest"); p.ins(51, 45, N, "fast-inserter", **K("coal", 1500)); poles(p, [(51, 48), (51, 42)]); p.place()
def trains4():
    p = Plan("mixed train"); mixed(p, FE_OUT, "iron-plate", "copper-plate", "Iron", "Copper", RG["name"], 3000, 1500, group="Plates to red-green"); return p
def coal_times(sec=40):
    """at a smelter the coal train stands no longer than sec: the hands drip for ever while the furnaces burn"""
    return lua(f"""for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group=='Coal' then local r=s.get_records() local n=0
      for i=#r,1,-1 do if r[i].station~='Coal mine' then s.remove_record({{schedule_index=i}}) end end
      for i=1,#r do if r[i].station~='Coal mine' and not r[i].temporary then s.add_record{{station=r[i].station,wait_conditions={{{{type='time',compare_type='or',ticks={sec*60}}}}}}} n=n+1 end end P('coal calls',n) end end""")
def home_bricks():
    """the west lab of the home pod makes room for a stone furnace: bricks"""
    decon(44, 20, 47, 23, ["lab"]); decon(45, 15, 46, 16); run(1500)
    p = Plan("bricks"); p.add("stone-furnace", 45, 20); p.ins(44, 21, W, **K("stone-brick", 100)); p.chest(43, 21, "storage-chest"); p.place()
    labs({"automation-science-pack": 12, "logistic-science-pack": 12, "stone": 20, "coal": 10})
SPOT = {"N": (0, -3, 2, -3, 0, -1, N), "E": (3, 0, 3, -2, 1, 0, E), "S": (0, 3, -2, 3, 0, 1, S), "W": (-3, 0, -3, 2, -1, 0, W)}
def parts_pod(cx, cy, mach, extra=None):
    """a pod that made packs turns to parts: mach {side: (recipe, how many to keep)}"""
    req = {}
    for s_, (r, n) in mach.items():
        for k, v in REC[r]["i"].items(): req[k] = max(req.get(k, 0), 2*v)
    req.update(extra or {}); request(cx, cy, req)
    for s_, (r, n) in mach.items():
        dx, dy, hx, hy, ix, iy, to = SPOT[s_]
        print("  ", s_, r, recipe(cx+dx, cy+dy, r), hand_limit(cx+hx, cy+hy, r, n)); unstick(cx+ix, cy+iy, r, to)
def home_parts():
    parts_pod(39, 12, {"N": ("medium-electric-pole", 80), "E": ("assembling-machine-2", 20), "S": ("oil-refinery", 4), "W": ("chemical-plant", 4)})
    parts_pod(48, 12, {"N": ("pipe-to-ground", 60), "E": ("train-stop", 6), "S": ("rail-signal", 40)} if False else {"N": ("pipe-to-ground", 60), "E": ("locomotive", 6)})
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
