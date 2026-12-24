"""Writes the plans, stage by stage (s1.plan, s2.plan ...). A stage starts from the save of the one before."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
G = lambda s: f"  game --file lua/{s}"
DONE = {}      # crafts each machine has been told to do so far
def job(x, y, recipe, n, asm="assembling-machine-1", wait=True):
    """The machine on that cell makes N crafts of a recipe; the next line waits for them."""
    DONE[x, y] = DONE.get((x, y), 0) + n
    return [f"  recipe @{x},{y} {asm} {recipe}"] + ([f"  when finished @{x},{y} >= {DONE[x, y]}"] if wait else [])
def ask(x, y, **kv): return [f"  request @{x},{y} requester-chest " + " ".join(f"{k.replace('_', '-')}={v}" for k, v in kv.items())]
def paste(name, tag=None): return [f"  {tag + ': ' if tag else ''}paste out/{name}.fkp @0,0 ghosts", G("wireup.lua surface=gleba")]
def go(x, y): return [G(f"spider.lua go {x},{y}"), "  at +25s", G(f"spider.lua go {x},{y}"), "  at +6s"]
def home(): return go(84, 119) + go(84, 119)
def fetch(x, y, what, mins, again=0):
    o = go(x, y)
    for i in range(1 + again): o += [G(f"pick.lua {what}"), f"  at +{mins}m"]
    return o + [G("spi.lua")]
def block(title, *parts):
    L = [l for p in parts for l in p]
    while L[-1].strip().startswith(("at ", "when ")): L.pop()
    return ["[ # " + title] + L + ["]"]
def plan(name, start, blocks, end, save=None):
    t = [f"# written by plans.py"] + ([f"from {start}"] if start else []) + [l for b in blocks for l in b] + [f"end +{end}", ""]
    open(os.path.join(HERE, name + ".plan"), "w").write("\n".join(t))

IRON1, IRON2 = (132, -70), (216, -38)
plan("s1", None, [
    block("the reactor first, two cells carried in by hand while the robots are full; six panels cannot feed a port's chargers", ["  pl: paste out/plant.fkp @0,0 ghosts"], paste("plantpoles"), ["  when built pl", "  carry uranium-fuel-cell 2 in @80,77",
        "  at +4m"], paste("s1a", "a"), paste("labs1", "lb"), paste("dock", "dk"), [G("pick_base.lua copper-stromatolite 56,116,84,144")],
        ask(50, 95, iron_plate=100, copper_plate=60, stone=50), job(47, 95, "stone-furnace", 10), job(47, 95, "iron-gear-wheel", 36),
        ask(50, 95, iron_plate=50, copper_plate=50, electronic_circuit=20, iron_gear_wheel=20, transport_belt=8), job(47, 95, "lab", 2),
        ["  research automation logistics logistic-science-pack gun-turret steel-processing"], job(47, 95, "automation-science-pack", 10), ["  when research automation"],
        ask(50, 95, iron_plate=100, copper_plate=100), job(47, 95, "iron-gear-wheel", 45), ["  save s1"]),
    block("the spider and the first iron", fetch(*IRON1, "iron-stromatolite", 6, 1), home(), ["  at +4m", G("spi.lua")], fetch(*IRON1, "iron-stromatolite", 3), home()),
], "35m")
