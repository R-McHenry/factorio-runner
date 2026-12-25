"""Step 26: the one rocket silo in the north-east, fed out of the last of the kit's ten request chests."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s19 = importlib.import_module("19_third"); from brain import *
def silo():
    b = BP(); E(b, "rocket-silo", 21, -17, w=9, h=9, recipe="rocket-part", use_transitional_requests=True); E(b, "fast-inserter", 28, -8, 8)
    E(b, "requester-chest", 28, -7, **req({"processing-unit": 10, "low-density-structure": 10, "rocket-fuel": 10})); return b
def pad(): b = BP(); E(b, "cargo-landing-pad", 20, 21, w=8, h=8); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); h = Hand(g)
    targets(g, 10, processing_unit=200, electric_engine_unit=200, concrete=1000, rocket_silo=0); targets(g, 25, steel_plate=600); targets(g, 0, electric_engine_unit=200)      # the plant makes lubricant only while its own row asks for engines
    g.until("F.technologies['rocket-silo'].researched", 200000, 60, "rocket-silo known"); print("known", g.clock(), flush=True)
    targets(g, 15, rocket_silo=1); targets(g, 25, steel_plate=1100); targets(g, 30, steel_plate=1100); targets(g, 5, pipe=100)
    print("silo", bring(g, {"rocket-silo": 1}, 200000), g.clock(), flush=True)
    targets(g, 15, rocket_silo=0); targets(g, 0, electric_engine_unit=40); targets(g, 10, electric_engine_unit=40, concrete=0); targets(g, 25, steel_plate=300); targets(g, 30, steel_plate=300); targets(g, 5, pipe=20)
    g.paste(silo()); built(g, 1200, "silo"); g.save("s26")
