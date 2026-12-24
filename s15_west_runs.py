"""Stage 15: the west works get their trains: crude by tank train, iron and copper by a train of their own, coal and steel as extra stops."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s14_rockets import *
YARD = dict(c=-17, side="s", end=98)
FL = lambda n, k: {"type": "fluid_count", "compare_type": "or", "condition": {"first_signal": {"type": "fluid", "name": n}, "constant": k, "comparator": "≥"}}
def crude_train():
    p = Plan("crude train"); train(p, YARD, None, "Crude oil", "West oil", wagon="fluid-wagon", group="Crude", cond=[{"type": "full", "compare_type": "or"}, {"type": "inactivity", "compare_type": "or", "ticks": 3600}, {"type":"time","compare_type":"or","ticks":36000}]); return p
def plate_train(group="West plates"):
    p = Plan("west plates"); train(p, YARD, "iron-plate", "Iron", "West metals", group=group); return p
def west_calls():
    print(calls("West plates", [("Iron", {"iron-plate": 4000}, 120), ("Copper", {"copper-plate": 3000}, 60), ("West metals", "empty", 200)]))
    print(calls("Coal 2", [("Coal mine", "full", 120), ("Steel works", "empty", 60), ("Oil works", "empty", 40), ("West oil", "empty", 60)]))
    print(calls("Steel", [("Steel", {"steel-plate": 1600}, 600), ("Oil works", "empty", 40), ("West oil", "empty", 60), ("Blue works goods", "empty", 40)]))
def spent_cells():
    """the reactor stops when 50 spent cells lie in it: a hand takes them out into a chest"""
    p = Plan("spent cells"); p.ins(-13, -17, N, **fl("depleted-uranium-fuel-cell")); p.chest(-13, -18, "iron-chest"); poles(p, [(-14, -17)]); return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
