-- A return hand at an ore chamber whose bacterium spoiled into ore in its grip never lets go: robots take it up, the next call sets a ghost of it down again
local s=game.surfaces.gleba local r="" for _,h in pairs({{7,83,"copper-bacteria"},{11,83,"copper-bacteria"},{23,83,"iron-bacteria"},{27,83,"iron-bacteria"}}) do local x,y=h[1]+0.5,h[2]+0.5
 local c=s.find_entities_filtered{name="biochamber",position={x-1,y-2},radius=1}[1]
 if c then local e=s.find_entities_filtered{type="inserter",position={x,y},radius=0.4}[1] local g=s.find_entities_filtered{name="entity-ghost",position={x,y},radius=0.4}[1]
  if e and e.held_stack.valid_for_read and e.held_stack.name~=h[3] and not e.to_be_deconstructed() then e.order_deconstruction("player") r=r.." up "..h[1]
  elseif not e and not g then local n=s.create_entity{name="entity-ghost",inner_name="inserter",position={x,y},direction=defines.direction.south,force="player",expires=false} n.use_filters=true n.set_filter(1,h[3]) r=r.." back "..h[1] end end end
rcon.print("unjam:"..r)
