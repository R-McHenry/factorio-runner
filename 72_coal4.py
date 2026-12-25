"""Step 72 (203h53): blackout; 2,000 packs had burnt 25,000 coal in ten hours and three of four coal drills were dry. The spidertron comes back down from the ship. Black start as in step 50; two drills to the last rich spots (9,200 under the dead west line, 9,300 at its foot)."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *
def pieces():
    b = BP(); E(b, "electric-mining-drill", 43, 46, 4, w=3, h=3); belt(b, [(46, 47), (47, 47)]); b.ents.pop(); E(b, "medium-electric-pole", 46, 48)
    E(b, "electric-mining-drill", 35, 55, 4, w=3, h=3); belt(b, [(38, 56), (40, 56), (40, 58), (43, 58)]); b.ents.pop(); E(b, "medium-electric-pole", 38, 57); E(b, "medium-electric-pole", 41, 57); return b
AREA = "{{34,40},{62,66}}"
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.studies = False; CH = "S.find_entity('passive-provider-chest',{31.5,32.5})"
    spid(g, "requests", "clear", "construction-robot=10:10", "trash=no"); spid(g, "go", "37,28"); g.run(8); g.lua(CH+".order_deconstruction(F)"); print("chest", g.until(CH+"==nil", 200, 5, "chest")); g.run(5); g.lua("S.create_entity{name='entity-ghost',inner_name='passive-provider-chest',position={31.5,32.5},force=F}"); g.run(10)
    spid(g, "go", "46,50"); g.run(12)
    g.lua(f"for _,e in pairs(S.find_entities_filtered{{name='electric-mining-drill',area={AREA}}}) do if e.status==defines.entity_status.no_minable_resources then e.order_deconstruction(F) end end for x=42,46 do local e=S.find_entity('transport-belt',{{x+.5,46.5}}) if e then e.order_deconstruction(F) end end for y=47,49 do local e=S.find_entity('transport-belt',{{42.5,y+.5}}) if e then e.order_deconstruction(F) end end local p=S.find_entity('medium-electric-pole',{{45.5,48.5}}) if p then p.order_deconstruction(F) end")
    print("up", g.until(f"S.count_entities_filtered{{to_be_deconstructed=true,area={AREA}}}==0", 120, 3, "up")); g.run(3); print(g.lua("rcon.print(serpent.line(S.find_entities_filtered{name='spidertron'}[1].get_inventory(2).get_contents()))")); print(g.paste(pieces()))
    for y in (43.5, 40.5, 37.5, 34.5): g.lua(f"local e=S.find_entity('boiler',{{50,{y}}}) S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='coal'}},items={{in_inventory={{{{inventory=defines.inventory.fuel,stack=0,count=50}}}}}}}}}}}}")
    g.run(30); spid(g, "go", "44,48"); g.run(40)
    print(g.clock(), g.lua("for _,e in pairs(S.find_entities_filtered{name={'entity-ghost'}}) do rcon.print('ghost '..e.ghost_name..e.position.x..','..e.position.y) end for _,e in pairs(S.find_entities_filtered{name={'electric-mining-drill','roboport','boiler'}}) do if e.position.x>0 then rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..e.status) end end"))
