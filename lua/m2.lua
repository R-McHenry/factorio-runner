-- every assembler/plant in a box: recipe, status, contents, fluids   m2.lua box=x0,y0,x1,y1
local a,b,c,d=ARGS.kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local N={} for k,v in pairs(defines.entity_status) do N[v]=k end local o={}
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{a,b},{c,d}},type={"assembling-machine","furnace"},force="player"}) do local r=e.get_recipe() local inv={} for _,i in pairs{2,3} do local v=e.get_inventory(i) if v then for _,x in pairs(v.get_contents()) do inv[#inv+1]=x.name:sub(1,14).."="..x.count end end end for n,v in pairs(e.get_fluid_contents()) do inv[#inv+1]=n.."~"..math.floor(v) end
 o[#o+1]=(r and r.name or "?").." "..math.floor(e.position.x)..","..math.floor(e.position.y).." "..N[e.status].." made "..e.products_finished.." ["..table.concat(inv,",").."]" end
rcon.print(table.concat(o,"\n"))
