-- Holmium ore filled its chest and then the whole belt, and the scrap works stood still. The recycler at -51 eats the surplus (a quarter comes back, some of it better), and better gears no longer go there.
local s=game.surfaces.fulgora local function k(x) return s.find_entities_filtered{name="requester-chest",position={x,-93.5}}[1].get_logistic_sections().sections[1] end
local function set(sec,i,n,q,c) sec.set_slot(i,{value={type="item",name=n,quality=q,comparator="="},min=c}) end
set(k(-51.5),1,"holmium-ore","normal",600) set(k(-51.5),2,"iron-gear-wheel","rare",30) set(k(-51.5),3,"copper-plate","normal",400) set(k(-51.5),4,"copper-cable","normal",600)
k(-53.5).clear_slot(1) local c=s.find_entities_filtered{name="requester-chest",position={-49.5,-91.5}}[1].get_logistic_sections().sections[1] c.clear_slot(1)
rcon.print("ok")
