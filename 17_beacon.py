"""Step 17: the one beacon between assembler 2 and the place of assembler 3 (it reaches rows 9 to 18), two speed modules in it, two in the electric furnace."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s14 = importlib.import_module("14_efurnace"); from brain import *
def beacon(): b = BP(); E(b, "beacon", *((-8, 31) if Brain.TRUNK else (-6, 12)), w=3, h=3); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); targets(g, 10, beacon=1, speed_module=4); print(bring(g, {"speed-module": 2}, 7200), g.clock(), flush=True)
    s14.s11.modules(g, "electric-furnace", 30.5, -2.5, {"speed-module": [0, 1]}, 4); g.run(120)
    print("beacon", bring(g, {"beacon": 1}, 14400), g.clock(), flush=True); targets(g, 10, beacon=0); g.paste(beacon()); built(g, 600, "beacon"); print(bring(g, {"speed-module": 2}, 7200)); targets(g, 10, speed_module=0)
    s14.s11.modules(g, "beacon", -4.5, 13.5, {"speed-module": [0, 1]}, 1); g.run(60)
    print(g.lua("for _,e in pairs(S.find_entities_filtered{name={'beacon','electric-furnace','assembling-machine-2'}}) do rcon.print(e.name..' '..serpent.line(e.get_module_inventory().get_contents())..' speed '..(e.type~='beacon' and e.speed_bonus or 0)..' '..e.status) end")); g.save("s17")
