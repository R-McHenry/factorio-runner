"""fuel3.py: a long hand from the station's coal line to the smelters' (three cells apart), open while the station's line holds plenty; the smelters live on coal again when the gas is short."""
from fuel2 import *
def fuel3(w):
    with w.stage("fuel3"):
        w.put("long-handed-inserter", 33, 52, "N", on=("coal", ">", 300), wire="red:pcoal"); w.pole(34, 52, "pcoal")
    return w
def all_fuel3(): return fuel3(all_fuel2())
if __name__ == "__main__": w = all_fuel3(); w.write(only=["fuel3"]); print(w.bill("fuel3"))
