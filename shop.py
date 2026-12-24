"""The workshop without belts: two medium poles, eight assemblers round them, and rules that send robots with what they want and for what they made."""
A = {"f1": (58, 12, "firearm-magazine"), "f2": (62, 12, "gun-turret"), "pi": (58, 16, "piercing-rounds-magazine"), "g1": (62, 16, "grenade"),
     "g2": (58, 5, "piercing-rounds-magazine"), "wa": (62, 5, "stone-wall"), "m1": (58, 9, "military-science-pack"), "f3": (62, 9, "iron-gear-wheel")}
LABS = [(x, -51) for x in range(8, 30, 3)] + [(x, -21) for x in range(4, 26, 3)]
def build(): return "[ w1: paste medium-electric-pole @60,14\n  paste medium-electric-pole @60,7\n  paste medium-electric-pole @52,7\n" + "".join(f"  paste assembling-machine-2 @{x},{y} N force\n" for x, y, r in A.values()) + "  at +3m\n" + "".join(f"  recipe @{x},{y} assembling-machine-2 {r}\n" for x, y, r in A.values()) + "]\n"
def go(m, every, ins, out, n):
    x, y, r = A[m]; at = f"@{x},{y} --name assembling-machine-2"
    return "".join(f"on sh_{m}{i} repeat {every} when {f'have iron-plate >= {200 if m == "f2" else 800}' if k == 'iron_plate' else 'time >= 11h'} do carry {k.replace('_','-')} {v} in {at}\n" for i, (k, v) in enumerate(ins.items())) + f"on sh_{m}o repeat {every} when time >= 11h do carry {out} {n} out {at}\n"
def rules():
    return ("".join(f"on ecout{i} repeat 1m when time >= 11h do carry electronic-circuit 20 out @{c} --name assembling-machine-2\n" for i, c in enumerate(("-39,13", "5,0", "13,10", "37,-70")))
            + go("f1", "1m", dict(iron_plate=100), "firearm-magazine", 40) + go("f2", "1m", dict(iron_plate=100, copper_plate=50, iron_gear_wheel=50), "gun-turret", 10) + go("f3", "1m", dict(iron_plate=100), "iron-gear-wheel", 50)
            + go("pi", "3m", dict(copper_plate=45, steel_plate=25, firearm_magazine=45), "piercing-rounds-magazine", 45)
            + go("g1", "3m", dict(coal=50, iron_plate=25), "grenade", 10) + go("g2", "3m", dict(copper_plate=45, steel_plate=25, firearm_magazine=45), "piercing-rounds-magazine", 45)
            + go("wa", "3m", dict(stone_brick=100), "stone-wall", 40) + go("m1", "2m", dict(piercing_rounds_magazine=10, grenade=10, stone_wall=20), "military-science-pack", 20)
            + "".join(f"on lab{i} repeat 5m when have military-science-pack >= 100 do carry military-science-pack 5 in @{x},{y} --name lab\n" for i, (x, y) in enumerate(LABS)))
