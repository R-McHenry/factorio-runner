from s21_fire import *
r=Run(log=False)
print(r.lua("""local p for _,q in pairs(game.forces.player.platforms) do p=q end local S=p.surface local o={} for _,a in pairs(S.find_entities_filtered{type='assembling-machine'}) do a.set_recipe('space-science-pack') o[#o+1]=a.name..' '..(a.get_recipe() and a.get_recipe().name or 'none')..' st'..a.status end
for _,e in pairs(S.find_entities_filtered{type={'furnace','inserter','asteroid-collector','solar-panel','assembling-machine'}}) do o[#o+1]=e.name..' '..e.position.x..','..e.position.y..' st'..e.status..' '..(pcall(function() return e.get_recipe().name end) and e.get_recipe().name or '') end rcon.print(table.concat(o,'\\n'))"""))
