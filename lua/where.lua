local s=game.surfaces.nauvis
for _,n in pairs{"passive-provider-chest","storage-chest","steel-chest"} do for _,e in pairs(s.find_entities_filtered{force="player"}) do local c=0 for i=1,8 do local v=e.get_inventory and e.get_inventory(i) if v then c=c+v.get_item_count(n) end end if c>0 then rcon.print(n.." "..c.." in "..e.name.." "..e.position.x..","..e.position.y) end end end
