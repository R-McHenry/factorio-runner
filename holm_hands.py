"""holm_hands.py: the hands and chests of the holmium works, by machine: (hand x, y, side it takes from; chest x, y; asked items or None for a giving chest)."""
IN = {  # machine: (hx, hy, dir, cx, cy, asks)
 "wm": (-44, -127, "W", -45, -127, dict(ice=50)),
 "hs": (-37, -127, "W", -38, -127, {"holmium-ore": 20, "stone": 20}),
 "rc": (-41, -121, "W", -42, -121, {"steel-plate": 10, "iron-stick": 40, "concrete": 100}),
 "el": (-46, -115, "N", -46, -116, dict(stone=20)),
 "sc": (-38, -115, "N", -38, -116, {"copper-plate": 10, "plastic-bar": 10, "holmium-plate": 10}),
 "cap": (-31, -115, "N", -31, -116, {"battery": 10, "electronic-circuit": 20, "holmium-plate": 10, "superconductor": 10}),
 "pk": (-24, -115, "N", -24, -116, {"supercapacitor": 5, "accumulator": 5})}
OUT = {"rc": (-39, -119, "N", -39, -118), "pl": (-29, -118, "N", -29, -117), "sc": (-35, -115, "S", -35, -116), "cap": (-28, -115, "S", -28, -116), "pk": (-21, -115, "S", -21, -116)}
MK = [(-31, -130, "N", -31, -131), (-28, -130, "S", -28, -131)]
def cells():
    c = set()
    for v in IN.values(): c |= {(v[0], v[1]), (v[3], v[4])}
    for v in OUT.values(): c |= {(v[0], v[1]), (v[3], v[4])}
    return c
