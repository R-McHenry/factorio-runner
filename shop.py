"""The workshop without belts: two medium poles, eight assemblers round them, and rules that send robots with what they want and for what they made."""
A = {"f1": (58, 12, "electronic-circuit"), "f2": (62, 12, "flying-robot-frame"), "pi": (58, 16, "piercing-rounds-magazine"), "g1": (62, 16, "grenade"),
     "g2": (58, 5, "construction-robot"), "wa": (62, 5, "stone-wall"), "m1": (58, 9, "military-science-pack"), "f3": (62, 9, "flying-robot-frame")}
LABS = [(x, -51) for x in range(8, 30, 3)] + [(x, -21) for x in range(4, 26, 3)]
def build(): return "[ w1: paste medium-electric-pole @60,14\n  paste medium-electric-pole @60,7\n  paste medium-electric-pole @52,7\n" + "".join(f"  paste assembling-machine-2 @{x},{y} N force\n" for x, y, r in A.values()) + "  at +3m\n" + "".join(f"  recipe @{x},{y} assembling-machine-2 {r}\n" for x, y, r in A.values()) + "]\n"
def go(m, every, ins, out, n):
    x, y, r = A[m]; at = f"@{x},{y} --name assembling-machine-2"
    return "".join(f"on sh_{m}{i} repeat {every} when {f'have iron-plate >= {200 if m in ("f1", "f2") else 800}' if k == 'iron_plate' else 'time >= 11h'} do carry {k.replace('_','-')} {v} in {at}\n" for i, (k, v) in enumerate(ins.items())) + f"on sh_{m}o repeat {every} when time >= 11h do carry {out} {n} out {at}\n"
def recipes(): return "".join(f"recipe @{x},{y} assembling-machine-2 {r}\n" for x, y, r in A.values())
def rules():
    FR = dict(steel_plate=8, battery=16, electronic_circuit=24, electric_engine_unit=8)
    return (go("f1", "2m", dict(iron_plate=66, copper_cable=200), "electronic-circuit", 100) + go("f2", "3m", FR, "flying-robot-frame", 8) + go("f3", "3m", FR, "flying-robot-frame", 8)
            + go("g2", "2m", dict(flying_robot_frame=8, electronic_circuit=16), "construction-robot", 8)
            + go("pi", "3m", dict(copper_plate=45, steel_plate=25, firearm_magazine=45), "piercing-rounds-magazine", 45) + go("g1", "3m", dict(coal=50, iron_plate=25), "grenade", 10) + go("m1", "3m", dict(grenade=10, stone_wall=20, piercing_rounds_magazine=10), "military-science-pack", 20)
            + "".join(f"on lab{i} repeat 5m when have military-science-pack >= 100 do carry military-science-pack 5 in @{x},{y} --name lab\n" for i, (x, y) in enumerate(LABS)))
