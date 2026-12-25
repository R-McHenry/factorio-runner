"""Step 62 (167h): blackout, the four coal drills of 151h had eaten 60,000 coal. The line's crossing moves one row south, off the richest ground left (26,000 under the belts themselves); two more spots get branches. Black start as in step 50."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *
def pieces():
    b = BP(); belt(b, [(49, 49), (47, 49)]); b.ents[-1]["direction"] = 0; belt(b, [(55, 53), (49, 53)]); belt(b, [(43, 58), (47, 58)])
    for x, y, d in ((48, 46, 12), (54, 54, 0), (40, 57, 4)): E(b, "electric-mining-drill", x, y, d, w=3, h=3)
    p = E(b, "medium-electric-pole", 46, 60); q = E(b, "medium-electric-pole", 43, 57); b.wire(p, 5, q, 5); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.studies = False; CH = "S.find_entity('passive-provider-chest',{31.5,32.5})"
    if g.lua("rcon.print(S.find_entity('boiler',{50,34.5}).status)") == "59":
        spid(g, "requests", "clear", "construction-robot=10:10"); spid(g, "go", "37,28"); g.run(12); g.lua(CH+".order_deconstruction(F)"); g.until(CH+"==nil", 200, 5, "chest"); g.lua("S.create_entity{name='entity-ghost',inner_name='passive-provider-chest',position={31.5,32.5},force=F}"); g.run(10)
    spid(g, "go", "49,42")
    g.lua("for _,p in pairs{{48.5,48.5},{49.5,48.5},{48.5,49.5},{49.5,49.5}} do local e=S.find_entity('transport-belt',p) if e then e.order_deconstruction(F) end end for _,e in pairs(S.find_entities_filtered{name='electric-mining-drill',area={{36,40},{62,66}}}) do if e.status==defines.entity_status.no_minable_resources or e.position.x==51.5 then e.order_deconstruction(F) end end")
    g.until("S.find_entity('transport-belt',{48.5,48.5})==nil and S.find_entity('transport-belt',{49.5,49.5})==nil and S.find_entity('transport-belt',{48.5,49.5})==nil and S.find_entity('electric-mining-drill',{51.5,47.5})==nil", 100, 2, "belts up"); print(g.paste(pieces()))
    for y in (43.5, 40.5, 37.5, 34.5): g.lua(f"local e=S.find_entity('boiler',{{50,{y}}}) S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='coal'}},items={{in_inventory={{{{inventory=defines.inventory.fuel,stack=0,count=50}}}}}}}}}}}}")
    g.run(20); spid(g, "go", "47,52"); g.run(60)
    print(g.clock(), g.lua("for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do rcon.print('ghost '..e.ghost_name..e.position.x..','..e.position.y) end for _,e in pairs(S.find_entities_filtered{name={'electric-mining-drill','roboport','boiler'}}) do if e.position.x>0 then rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..e.status) end end"))
