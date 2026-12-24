-- the sum of every giving and storing chest, network or not
local s=game.surfaces[(ARGS and ARGS.kv.surface) or "nauvis"] local t={}
for _,e in pairs(s.find_entities_filtered{force="player",type="logistic-container"}) do if e.prototype.logistic_mode~="requester" then for _,i in pairs(e.get_inventory(1).get_contents()) do t[i.name]=(t[i.name] or 0)+i.count end end end
local o={} for k,v in pairs(t) do o[#o+1]=k.."="..v end table.sort(o) rcon.print(table.concat(o," "))
