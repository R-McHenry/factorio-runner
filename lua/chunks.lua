-- The Swift's collectors each filled with the one chunk that no hand beside them takes (left metallic, right carbonic), and the ship made nothing.
-- The two hands change places in what they take, and each collector catches only what its own hands lift. ARGS on=PLATFORM
local p for _,q in pairs(game.forces.player.platforms) do if q.name==ARGS.kv.on then p=q end end if not p then return rcon.print("no platform") end
local s=p.surface local function hand(x,y) return s.find_entities_filtered{type="inserter",position={x,y}}[1] end
local function set(h,n) h.set_filter(1,n) local b=h.get_control_behavior() local c=b.circuit_condition c.first_signal={type="item",name=n} c.fulfilled=nil b.circuit_condition=c end
set(hand(-4.5,-2.5),"metallic-asteroid-chunk") set(hand(4.5,-2.5),"carbonic-asteroid-chunk")
for _,c in pairs(s.find_entities_filtered{type="asteroid-collector"}) do local side=c.position.x<0 and -4.5 or 4.5 local w={}
 for _,y in pairs{-2.5,-1.5} do local f=hand(side,y).get_filter(1) w[#w+1]=type(f.name)=="string" and f.name or f.name.name end
 for i,n in pairs(w) do c.set_filter(i,n) end rcon.print(side.." catches "..table.concat(w," ")) end
-- chunks do not stack: fifteen of each filled the last slots of a loaded hub and stopped every hand. Three of each are enough.
for _,h in pairs(s.find_entities_filtered{type="inserter"}) do local f=h.get_filter(1) local n=f and (type(f.name)=="string" and f.name or f.name.name) local b=h.get_control_behavior()
 if n and n:find("asteroid%-chunk") and h.pickup_target and h.pickup_target.type=="asteroid-collector" and b then local c=b.circuit_condition c.fulfilled=nil c.constant=3 b.circuit_condition=c end end
