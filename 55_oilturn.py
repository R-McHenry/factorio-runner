"""Step 55 (143h): rocket fuel is the ship's bottleneck: ten light oil and ten solid fuel each. Turns of advanced oil (until the heavy field is full), each closed by burning the heavy off or, when lubricant is short, by a lubricant batch.
Runs beside another script that keeps the time going (it only looks and switches). 55_oilturn.py GAME [turns]"""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
import importlib, time; h = importlib.import_module("46_heavy"); from brain import *
fuel = lambda g: int(g.lua("local n=S.find_logistic_network_by_position({8,8},F) rcon.print(n.get_item_count('rocket-fuel'))"))
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    def wait(done, hours):
        t = g.tick()
        while not done() and g.tick()-t < hours*216000: time.sleep(1.5)
    for k in range(n):
        targets(g, 0, solid_fuel=5000, plastic_bar=300, rocket_fuel=100); targets(g, 10, rocket_fuel=100); h.refine(g, "advanced"); wait(lambda: h.held(g, "heavy-oil") >= 1500, 2)
        print(g.clock(), "heavy", h.held(g, "heavy-oil"), "light", h.held(g, "light-oil"), "fuel", fuel(g), flush=True)
        h.refine(g, "basic"); targets(g, 0, plastic_bar=0, sulfur=0, electric_engine_unit=1000); purge(g); wait(lambda: h.held(g, "heavy-oil") <= 60 or h.held(g, "lubricant") > 2900, .7); targets(g, 0, plastic_bar=600, sulfur=50, electric_engine_unit=0); purge(g); time.sleep(1); purge(g)
        print(g.clock(), "heavy", h.held(g, "heavy-oil"), "light", h.held(g, "light-oil"), "lubricant", h.held(g, "lubricant"), "fuel", fuel(g), flush=True)
