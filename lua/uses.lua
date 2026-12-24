-- uses.lua ITEM: machines whose recipe takes ITEM, by recipe and side of the map: how many, how many at work, crafts finished so far; then the stock and who holds it
local s=game.surfaces.nauvis local w=ARGS.words[1] local N={} for k,v in pairs(defines.entity_status) do N[v]=k end local o={}
for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","rocket-silo"},force="player"}) do local r=e.get_recipe() if r then for _,i in pairs(r.ingredients) do if i.name==w then local k=r.name.."@"..math.floor(e.position.x/100)..","..math.floor(e.position.y/50) o[k]=o[k] or {n=0,work=0,done=0,need=i.amount} local t=o[k] t.n=t.n+1 if e.status==defines.entity_status.working then t.work=t.work+1 end t.done=t.done+e.products_finished end end end end
for k,t in pairs(o) do rcon.print(k.." "..serpent.line(t)) end
local st=0 for _,n in pairs(game.forces.player.logistic_networks.nauvis or {}) do st=st+n.get_item_count(w) end rcon.print("stock "..st)
