-- Asteroid chunks do not stack: hands that worked before their wires stood fill a hub with them, and a silo sends nothing to a hold without room.
-- What is over N of a kind goes into the hub's own trash slots (as a player moves it); the hub throws it out. ARGS [keep=6]
local n=0 for _,p in pairs(game.forces.player.platforms) do local h=p.hub if h and h.valid then local a,b=h.get_inventory(defines.inventory.hub_main),h.get_inventory(defines.inventory.hub_trash)
 for _,c in pairs(a.get_contents()) do if c.name:find("asteroid%-chunk") and c.count>tonumber(ARGS.kv.keep or 6) then local q={name=c.name,quality=c.quality,count=c.count-tonumber(ARGS.kv.keep or 6)} local d=b.insert(q) if d>0 then q.count=d a.remove(q) n=n+d end end end end end rcon.print(n.." chunks into the trash")
