-- unmodule.lua MODULE N X0,Y0,X1,Y1: robots take up to N of the module out of the mining drills of a box
local w=ARGS.words local a={} for n in w[3]:gmatch("-?%d+") do a[#a+1]=tonumber(n) end local s=game.surfaces.nauvis local n=0 local N=tonumber(w[2])
for _,e in pairs(s.find_entities_filtered{type="mining-drill",force="player",area={{a[1],a[2]},{a[3],a[4]}}}) do if n<N then local v=e.get_module_inventory() local L={} for k=1,#v do if v[k].valid_for_read and v[k].name==w[1] then L[#L+1]={inventory=v.index,stack=k-1,count=1} end end
 if #L>0 then s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={},removal_plan={{id={name=w[1],quality="normal"},items={in_inventory=L}}}} n=n+#L end end end rcon.print("out "..n)
