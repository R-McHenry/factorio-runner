-- every assembler and chemical plant that has a recipe: how many, how many work, what holds the others up.
local s=game.surfaces.nauvis
local out={}
local names={} for k,v in pairs(defines.entity_status) do names[v]=k end
for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","rocket-silo"}}) do
  local r=e.get_recipe()
  local n=r and r.name or "none"
  out[n]=out[n] or {}
  local st=names[e.status] or "?"
  out[n][st]=(out[n][st] or 0)+1
end
local l={}
for n,t in pairs(out) do local q={} for k,v in pairs(t) do q[#q+1]=k.."="..v end l[#l+1]=n..": "..table.concat(q," ") end
table.sort(l)
rcon.print(table.concat(l,"\n"))
