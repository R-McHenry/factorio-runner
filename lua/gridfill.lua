-- bench only: a free spider gets the kit's grid
for _,s in pairs(game.surfaces) do for _,e in pairs(s.find_entities_filtered{name="spidertron"}) do for _,n in ipairs{"fission-reactor-equipment","personal-roboport-equipment","personal-roboport-equipment"} do e.grid.put{name=n} end end end
