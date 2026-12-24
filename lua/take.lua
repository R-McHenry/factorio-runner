-- item=N box=X0,Y0,X1,Y1: all of it in the chests there ordered out, by whoever's robots reach (the spider's, far out)
local ARGS=ARGS or {kv={},words={}} local s=game.surfaces.gleba local a,b,c,d=ARGS.kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local n=0
for _,e in pairs(s.find_entities_filtered{type={"container","logistic-container"},area={{tonumber(a),tonumber(b)},{tonumber(c)+1,tonumber(d)+1}}}) do local v=e.get_inventory(1) local L={} for i=1,#v do local st=v[i] if st.valid_for_read and st.name==ARGS.kv.item then L[#L+1]={inventory=1,stack=i-1,count=st.count} n=n+st.count end end
 for _,p in pairs(s.find_entities_filtered{name="item-request-proxy",position=e.position,radius=0.4}) do p.destroy() end
 if #L>0 then s.create_entity{name="item-request-proxy",position=e.position,force=e.force,target=e,modules={},removal_plan={{id={name=ARGS.kv.item},items={in_inventory=L}}}} end end rcon.print(n.." "..ARGS.kv.item.." ordered out")
