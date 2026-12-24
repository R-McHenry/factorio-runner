-- bench only: which outside cell of a machine facing north takes which fluid, for each fluid recipe
local S=game.surfaces.nauvis local o={}
for _,t in pairs(game.forces.player.technologies) do t.researched=true end
local M={['oil-refinery']={'basic-oil-processing','advanced-oil-processing','coal-liquefaction'},
 ['chemical-plant']={'sulfur','plastic-bar','sulfuric-acid','heavy-oil-cracking','light-oil-cracking','lubricant','battery','solid-fuel-from-light-oil','solid-fuel-from-petroleum-gas','solid-fuel-from-heavy-oil','explosives'},
 ['assembling-machine-2']={'processing-unit','concrete','electric-engine-unit','rocket-fuel'}}
for m,rs in pairs(M) do for _,r in ipairs(rs) do
 local e=S.create_entity{name=m,position={100.5,0.5},force='player'} e.set_recipe(r)
 local t={}
 for i=1,#e.fluidbox do local f=e.fluidbox.get_locked_fluid(i) for _,c in pairs(e.fluidbox.get_pipe_connections(i)) do t[#t+1]=tostring(f)..' '..c.flow_direction..' '..(c.target_position.x-100.5)..','..(c.target_position.y-.5) end end
 o[#o+1]=m..' '..r..' '..prototypes.recipe[r].energy..'s: '..table.concat(t,' | ') e.destroy() end end
for _,n in ipairs{"pumpjack","oil-refinery","chemical-plant","pipe-to-ground","storage-tank","fast-inserter","concrete","steel-furnace","uranium-fuel-cell","electric-engine-unit","battery","plastic-bar","sulfur","sulfuric-acid","advanced-circuit","engine-unit","logistic-robot","construction-robot","flying-robot-frame","production-science-pack","utility-science-pack","beacon","solar-panel"} do local r=prototypes.recipe[n] if r then local i={} for _,x in ipairs(r.ingredients) do i[#i+1]=x.amount.." "..x.name end o[#o+1]=n..' '..r.energy.."s: "..table.concat(i,", ")..' -> '..tostring(r.products[1].amount) end end
rcon.print(table.concat(o,'\n'))
