-- Sets what a free builder keeps in the hub (the numbers in its constant combinator, as its window does). ARGS u=1|2 surface=platform-N ITEM=N ...   Also ring=N|S ITEM=N: changes single numbers of a ring's bill.
local kv=ARGS.kv local s=game.surfaces[kv.surface or "platform-1"]
local at=kv.u=="1" and {12.5,-6.5} or kv.u=="2" and {-7.5,-6.5} or kv.ring=="N" and {6.5,-6.5} or kv.ring=="S" and {6.5,6.5}
local c=s.find_entity("constant-combinator",at) if not c then rcon.print("no combinator") return end
local b=c.get_control_behavior() local sec=b.get_section(1)
if kv.u then sec.filters={} end
local have={} for i,f in pairs(sec.filters) do if f.value then have[f.value.name]={i,f.min} end end
local n=#sec.filters
for k,v in pairs(kv) do if prototypes.item[k] then v=tonumber(v) if have[k] then sec.set_slot(have[k][1],{value={type="item",name=k,quality="normal",comparator="="},min=v}) else n=n+1 sec.set_slot(n,{value={type="item",name=k,quality="normal",comparator="="},min=v}) end end end
local r={} for _,f in pairs(sec.filters) do if f.value then r[#r+1]=f.value.name.."="..f.min end end rcon.print(table.concat(r," "))
