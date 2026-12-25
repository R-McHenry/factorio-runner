-- The reactor kept alive: a hand and a chest take the spent cells out (at 50 it stops for good). Fresh cells need no gate: the hand that brings them waits by itself while it is hot.   spent.lua a=1
local s=game.surfaces.nauvis local F="player"
if #s.find_entities_filtered{area={{-15,-13},{-14,-12}}}==0 then s.create_entity{name="entity-ghost",inner_name="inserter",position={-14.5,-12.5},direction=defines.direction.east,force=F} s.create_entity{name="entity-ghost",inner_name="passive-provider-chest",position={-15.5,-12.5},force=F} end
local r=s.find_entities_filtered{name="nuclear-reactor"}[1] rcon.print("N reactor "..math.floor(r.temperature).." cells in it "..r.get_fuel_inventory().get_item_count().." spent "..r.get_burnt_result_inventory().get_item_count())
