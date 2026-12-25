-- Fulgora's last recyclers ate the better gears, cables and concrete as rubbish; now the third sorter at the end of the top row keeps them for the quality workshop.
local s=game.surfaces.fulgora local function h(x,y) return s.find_entities_filtered{type="inserter",position={x,y}}[1] end
local function set(i,l) for k=1,5 do i.set_filter(k,l[k] and {name=l[k],quality="normal",comparator=">"} or nil) end end
set(h(-66.5,-101.5),{"stone","ice","solid-fuel"}) set(h(-69.5,-101.5),{"iron-ore","stone-brick"}) set(h(-69.5,-103.5),{"iron-gear-wheel","copper-cable","concrete","electronic-circuit","copper-plate"}) rcon.print("kept")
