"""fuel2.py: the coal under the smelters' own eight drills is gone (38 h). Two more solid fuel plants in the eastern works, two hands that put what the boilers leave into the store, and a chest and a hand that lay it on the smelters' coal belt."""
from feed import *
def fuel2(w):
    N = "power"
    with w.stage("fuel2"):
        for y in range(10, 2, -1): w.put("pipe", 135, y)
        last = w.at[137, 12]
        for y in (8, 4):
            g = dict(on=("petroleum-gas", ">", 3000)); p = w.put("chemical-plant", 137, y, "W", recipe="solid-fuel-from-petroleum-gas", **g); h = w.put("inserter", 139, y, "W", **g)
            w.link(last, p, "red"); w.link(p, h, "red"); last = p
        for y in (9, 11): w.put("inserter", 141, y, "W", logi=("solid-fuel", "<", 600)); w.put("passive-provider-chest", 142, y)
        w.put("fast-inserter", 50, 57, "E", logi=("solid-fuel", ">", 20)); w.put("requester-chest", 51, 57, request_filters=request(solid_fuel=100))
    return w
def all_fuel2(): return fuel2(all_feed())
if __name__ == "__main__": w = all_fuel2(); w.write(only=["fuel2"]); print(w.bill("fuel2"))
