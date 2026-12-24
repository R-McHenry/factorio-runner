-- status.lua: every crafting machine by recipe: how many work, how many lack what
local s=game.surfaces.nauvis local T={} local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","rocket-silo"},force="player"}) do local r=e.get_recipe() local k=(r and r.name or "-").."|"..e.name T[k]=T[k] or {} local st=N[e.status] or "?" T[k][st]=(T[k][st] or 0)+1 end
local M={} for _,e in pairs(s.find_entities_filtered{type={"mining-drill","lab"},force="player"}) do local k=e.name.."@"..(e.position.x<-200 and "W" or e.position.x>200 and "E" or "home") M[k]=M[k] or {} local st=N[e.status] or "?" M[k][st]=(M[k][st] or 0)+1 end
local o={} for k,v in pairs(T) do o[#o+1]=k..serpent.line(v) end for k,v in pairs(M) do o[#o+1]=k..serpent.line(v) end table.sort(o) rcon.print(table.concat(o,"\n"))
