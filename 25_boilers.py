"""Step 25 (101h): uranium cells run out (9 left) and a blackout is behind us: power's limit raised by two boilers and two more of the kit's turbines. They burn the solid fuel nobody else wants,
out of one of step 24's request chests: a hand to the first, a short belt to the second. The reactor stays as the reserve (its hand waits for a cold core)."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s18 = importlib.import_module("18_storage"); from brain import *
def boilers():
    b = BP(); pipes(b, [(5, -21), (5, -24), (19, -24), (19, -4), (18, -4), (18, 16), (22, 16), (22, 14)]); pipes(b, [(26, 14), (26, 14)])
    for x in (23, 27): E(b, "boiler", x, 14, 8, w=3, h=2); E(b, "steam-turbine", x, 16, w=3, h=5)
    E(b, "inserter", 23, 13, 0); E(b, "inserter", 24, 12, 12); belt(b, [(25, 12), (28, 12)]); E(b, "inserter", 28, 13, 0); poles(b, [(21, 13), (26, 13)], links=[((21, 13), (26, 13))]); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); h = Hand(g); learn(g); targets(g, 5, boiler=0, stone_furnace=0)
    g.lua("for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do e.destroy() end for _,e in pairs(S.find_entities_filtered{area={{-6,-18},{2,-9}},force=F}) do if e.name~='decider-combinator' and e.position.y<-9 and not (e.name=='pipe' and e.position.x>1) then e.order_deconstruction(F) end end")
    g.until("S.count_entities_filtered{name='boiler'}==0", 900, 5, "first place cleared"); b = boilers(); print(g.paste(b), len(b.ents)); built(g, 1800, "boilers")
    g.run(120); print(g.lua("local st={} for k,v in pairs(defines.entity_status) do st[v]=k end for _,e in pairs(S.find_entities_filtered{name={'boiler','steam-turbine'}}) do rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..st[e.status]) end for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do rcon.print(e.ghost_name..' '..e.position.x..','..e.position.y) end")); g.save("s25")
