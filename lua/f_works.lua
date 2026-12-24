-- every maker on Fulgora: what it makes, its status, how much it has made
local s=game.surfaces.fulgora local st={} for k,v in pairs(defines.entity_status) do st[v]=k end
for _,e in pairs(s.find_entities_filtered{type={'assembling-machine','furnace','rocket-silo','lab','mining-drill','generator','boiler'}}) do local r=e.type~='mining-drill' and e.type~='generator' and e.type~='boiler' and e.type~='lab' and e.get_recipe()
 rcon.print(e.name..' '..math.floor(e.position.x)..','..math.floor(e.position.y)..' '..(r and r.name or '-')..' '..(st[e.status] or '?')..' made '..((e.type=='assembling-machine' or e.type=='furnace') and e.products_finished or '')) end
for _,k in pairs{'item','fluid'} do local p=game.forces.player['get_'..k..'_production_statistics'](s) local o={} for n,c in pairs(p.input_counts) do o[#o+1]=n..'='..math.floor(c) end rcon.print(k..' '..table.concat(o,' ')) end
local a=s.find_entities_filtered{type='accumulator'} rcon.print('accumulators '..#a..' energy '..(a[1] and a[1].energy or 0))
