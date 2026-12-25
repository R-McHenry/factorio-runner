"""Step 94 (316h): Vulcanus' beacon, two speed modules, between assembler 2 and the foundry: it reaches both. 94_beacon.py GAME"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
D = importlib.import_module("82_doors"); O, M = D.O, D.M; from vulcan import *; V, SP, L, S9, P7 = O.V, O.SP, O.L, O.S9, O.P7
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; b = BP(); E(b, "beacon", -8, -27, w=3, h=3); AT = "{-6.5,-25.5}"      # one tile further south two pipes lie
    if M.lack(g, b).get("beacon"):
        M.fit(g, "speed-module", 2); M.fit(g, "beacon", 1); M.hand(g, M.A_, None, M.AC); print(D.aboard(g, beacon=1, speed_module=2)); L.walk(g, -4, -22); print(L.clear(g, b), paste_on(g, "vulcanus", b), L.ghosts(g, 60), M.lack(g, b))
    g.lua(f"local e={V}.find_entity('beacon',{AT}) if e and e.get_module_inventory().is_empty() then local t={{}} for i=0,1 do t[#t+1]={{inventory=defines.inventory.beacon_modules,stack=i,count=1}} end {V}.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='speed-module'}},items={{in_inventory=t}}}}}}}} end")
    L.walk(g, *S9.HOME); P7.ask(g, trash="yes"); print(g.until(f"#{V}.find_entities_filtered{{type='item-request-proxy'}}==0", 200, 5, "modules"), g.clock())
    print(g.lua(f"local e={V}.find_entity('beacon',{AT}) rcon.print(serpent.line(e.get_module_inventory().get_contents())..' '..e.status) for _,n in pairs{{'assembling-machine-2','foundry','assembling-machine-3'}} do local a={V}.find_entities_filtered{{name=n,force=F}}[1] rcon.print(n..' speed '..a.crafting_speed) end"))
