-- asks robots to take NAME COUNT out of the chest at X,Y (a removal request)
local w=ARGS.words local s=game.surfaces.nauvis local e=s.find_entities_filtered{type={"container","logistic-container"},position={tonumber(w[3]),tonumber(w[4])},radius=.5}[1]
local inv=e.get_inventory(defines.inventory.chest) local left,L=tonumber(w[2]),{} for i=1,#inv do local k=inv[i] if left>0 and k.valid_for_read and k.name==w[1] then local n=math.min(left,k.count) L[#L+1]={inventory=defines.inventory.chest,stack=i-1,count=n} left=left-n end end
s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={},removal_plan={{id={name=w[1]},items={in_inventory=L}}}} rcon.print(#L.." stacks")
