-- a machine keeps standing and changes its work, as a player does it by hand: on= x= y= recipe= ; what lay in it goes to the network's chests. An order to take it down is taken back, a ghost on its place goes.
-- the network takes one stack a call: the first version asked once and 350 electric engines were lost
local kv=ARGS.kv local s=game.surfaces[kv.on] local p={tonumber(kv.x)+.5,tonumber(kv.y)+.5}
for _,g in pairs(s.find_entities_filtered{position=p,radius=1.2,type="entity-ghost"}) do g.destroy() end
local m=s.find_entities_filtered{position=p,radius=1,type={"assembling-machine","furnace"}}[1] if not m then rcon.print("nothing there") return end
if m.to_be_deconstructed() then m.cancel_deconstruction("player") end
local net=s.find_logistic_network_by_position(m.position,"player") local o={}
for _,i in pairs(m.set_recipe(kv.recipe) or {}) do local n=i.count while n>0 do local k=net.insert({name=i.name,count=n,quality=i.quality}) if k==0 then break end n=n-k end if n>0 then s.spill_item_stack{position=p,stack={name=i.name,count=n},force="player",allow_belts=false} end o[#o+1]=i.name.."="..i.count..(n>0 and "(on the ground "..n..")" or "") end rcon.print("now "..m.get_recipe().name.." back: "..table.concat(o," "))
