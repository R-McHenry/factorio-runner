"""Second game, step 47 (104h): smelting is the ceiling, the assemblers often wait: the one beacon moves from assemblers 2 and 3 to the electric furnace (speed 2.8 -> 4)."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s11 = importlib.import_module("11_modules"); from brain import *
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.lua("for _,e in pairs(S.find_entities_filtered{name='beacon'}) do e.order_deconstruction(F) end"); g.until("S.count_entities_filtered{name='beacon'}==0", 600, 5, "up")
    b = BP(); E(b, "beacon", -8, 31, w=3, h=3); print(g.paste(b), g.until("S.count_entities_filtered{name='beacon'}==1", 900, 5, "beacon")); s11.modules(g, "beacon", -6.5, 32.5, {"speed-module": [0, 1]}, 1); g.run(120)
    print(g.clock(), g.lua("for _,e in pairs(S.find_entities_filtered{name={'electric-furnace','assembling-machine-3','assembling-machine-2'}}) do rcon.print(e.name..' '..e.crafting_speed) end"))
