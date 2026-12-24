"""Writes the plans, stage by stage (s1.plan, s2.plan ...). A stage starts from the save of the one before."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
G = lambda s: f"  game --file lua/{s}"
DONE = {}      # crafts each machine has been told to do so far
def job(x, y, recipe, n, asm="assembling-machine-1", wait=True):
    """The machine on that cell makes a recipe until N more of its item have been made in all; the next line waits for them."""
    DONE[recipe] = DONE.get(recipe, 0) + n
    return [f"  recipe @{x},{y} {asm} {recipe}"] + ([f"  when made {recipe} >= {DONE[recipe]}"] if wait else [])
def rehand(x, y, d, kind="fast-inserter"):
    """A hand that still holds what the last recipe wanted is taken up by robots and set down again."""
    return ["  when robots construction idle >= 15", f"  decon {x},{y},{x},{y}", "  at +30s", f"  h{x}_{y}_{len(DONE)}{sum(DONE.values())}: paste {kind} @{x},{y} {d} ghosts", f"  when built h{x}_{y}_{len(DONE)}{sum(DONE.values())}"]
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
unload = lambda m=4, keep="": [G("unload.lua" + (f" keep={keep}" if keep else "")), f"  at +{m}m"]
plan("s1", None, [
    block("the reactor first, two cells carried in by hand while the robots are full; six panels cannot feed a port's chargers", ["  pl: paste out/plant.fkp @0,0 ghosts"], paste("plantpoles"), ["  when built pl", "  carry uranium-fuel-cell 2 in @80,77",
        "  at +4m"], paste("int", "i"), paste("labs1", "lb"), [G("pick_base.lua copper-stromatolite 56,116,84,144"), "  when built i"], job(47, 95, "stone-furnace", 10), ask(50, 95, iron_plate=100, copper_plate=60), rehand(49, 95, "E"), job(47, 95, "iron-gear-wheel", 90),
        ask(50, 95, iron_plate=50, copper_plate=50, electronic_circuit=20, iron_gear_wheel=20, transport_belt=8), rehand(49, 95, "E"), job(47, 95, "lab", 2), rehand(49, 95, "E"),
        ["  research automation logistic-science-pack gun-turret steel-processing logistics"], job(47, 95, "automation-science-pack", 10), rehand(49, 95, "E"), ["  when research automation"],
        ask(50, 95, iron_plate=100, copper_plate=100, electronic_circuit=20, iron_gear_wheel=20), job(47, 95, "assembling-machine-1", 8), rehand(49, 95, "E"), job(47, 95, "iron-gear-wheel", 1, wait=False), paste("f1"), paste("red", "r"), ["  when built r"],
        paste("labs2"), ["  when research logistic-science-pack", "  save s1"]),
    block("smelters as soon as there is power; fuel for them is the wood of the plateau", ["  at +5m"], paste("s1a", "a"), ["  at +2m", G("pick_base.lua trees 24,70,125,135")]),
    block("the spider and the first iron", fetch(*IRON1, "iron-stromatolite", 5, 1), home(), unload(3), fetch(*IRON2, "iron-stromatolite", 6, 1), home(), unload(4), fetch(*IRON2, "iron-stromatolite", 6, 1), home(), unload(4)),
], "60m")
