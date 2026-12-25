"""Second game, step 50 (116h): blackout, the coal drills dry. The spider's robots need no grid: the dry drills and the one in its trunk go to rich coal beside the old belt, and its last 43 coal go into two boilers as item requests. The drills then feed the station themselves."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
import importlib; from brain import *; k = importlib.import_module("40_drills")
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.studies = False; area, place, line, spots = k.FIELDS["coal"]; b = BP(); line(b)
    g.lua("for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do e.destroy() end for _,e in pairs(S.find_entities_filtered{name='electric-mining-drill',area="+area+"}) do if e.status==defines.entity_status.no_minable_resources then e.order_deconstruction(F) end end")
    spid(g, "go", "47,46"); print("up", g.until(f"S.count_entities_filtered{{to_be_deconstructed=true,area={area}}}==0", 300, 5)); print(g.paste(b)); n = 0
    for x, y, d in spots[:4]: print((x, y), k.ore(g, x, y)); q = BP(); E(q, "electric-mining-drill", x, y, d, w=3, h=3); g.paste(q)
    g.run(60); print("ghosts", g.lua("for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do rcon.print(e.ghost_name..' '..e.position.x..','..e.position.y) end"), g.clock(), flush=True)
    for y, c in ((43.5, 20), (40.5, 20)): g.lua(f"local e=S.find_entity('boiler',{{50,{y}}}) S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='coal'}},items={{in_inventory={{{{inventory=defines.inventory.fuel,stack=0,count={c}}}}}}}}}}}}}")
    for i in range(12): g.run(20); print(g.clock(), g.lua("local s='' for _,e in pairs(S.find_entities_filtered{name={'boiler','electric-mining-drill'}}) do if e.position.x>38 and e.position.y>30 then s=s..e.position.x..','..e.position.y..'='..e.status..' ' end end rcon.print(s..' roboport '..math.floor(S.find_entity('roboport',{8,8}).energy/1e6))"), flush=True)
    spid(g, "go", "14,4"); g.save("s50")
