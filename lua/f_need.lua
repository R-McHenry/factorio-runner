-- what a maker holds and what is laid next to it: ARGS surface X Y
local s=game.surfaces[ARGS.words[1]] local e=s.find_entities_filtered{type={'assembling-machine','furnace'},position={tonumber(ARGS.words[2])+.5,tonumber(ARGS.words[3])+.5},radius=2}[1]
local r=e.get_recipe() rcon.print(serpent.line(r.ingredients,{comment=false})) for _,i in ipairs{defines.inventory.crafter_input,defines.inventory.crafter_output} do rcon.print(serpent.line(e.get_inventory(i).get_contents())) end
rcon.print(serpent.line(e.get_fluid_contents and e.get_fluid_contents()or {})) for _,c in pairs(s.find_entities_filtered{type='logistic-container',position=e.position,radius=6}) do rcon.print(c.name..' '..c.position.x..','..c.position.y..' '..serpent.line(c.get_inventory(1).get_contents())) end
