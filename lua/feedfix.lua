-- The jellynut lane before the ring's press (belt y 66, x 24..28): spoilage standing there stops the press, and with it the ring. A belt tile that holds spoilage is taken up by robots and set down again; spoilage in the jellynut requester is carried out.
local s=game.surfaces.gleba local r="" storage.lane=storage.lane or {}
for x=24,28 do local b=s.find_entities_filtered{name={"transport-belt","fast-transport-belt"},position={x+.5,66.5}}[1] local g=s.find_entities_filtered{name="entity-ghost",position={x+.5,66.5}}[1]
 if b then local c=0 for i=1,2 do c=c+b.get_transport_line(i).get_item_count("spoilage") end if c>0 and not b.to_be_deconstructed() then storage.lane[x]={b.name,b.direction} b.order_deconstruction("player") r=r.." up "..x end
 elseif not g then local q=storage.lane[x] or {"transport-belt",defines.direction.west} s.create_entity{name="entity-ghost",inner_name=q[1],position={x+.5,66.5},direction=q[2],force="player",expires=false} r=r.." back "..x end end
local e=s.find_entities_filtered{name="requester-chest",position={30.5,64.5}}[1] if e then local v=e.get_inventory(1) local L={} for i=1,#v do if v[i].valid_for_read and v[i].name=="spoilage" then L[#L+1]={inventory=1,stack=i-1,count=v[i].count} end end
 if #L>0 and #s.find_entities_filtered{name="item-request-proxy",position=e.position,radius=0.6}==0 then s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={},removal_plan={{id={name="spoilage"},items={in_inventory=L}}}} r=r.." chest cleared" end end
rcon.print("feed:"..r)
