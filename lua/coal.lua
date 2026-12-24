-- the coal: each field's patches, the drills on it, the furnaces and boilers without it
local s=game.surfaces.nauvis
local cells={}
for _,r in pairs(s.find_entities_filtered{name="coal",area={{-300,-300},{300,300}}}) do local k=math.floor(r.position.x/32)*32 ..","..math.floor(r.position.y/32)*32 cells[k]=(cells[k] or 0)+r.amount end
local o={} for k,v in pairs(cells) do o[#o+1]=k.."="..math.floor(v/1000).."k" end rcon.print("coal "..table.concat(o," "))
local d={}
for _,e in pairs(s.find_entities_filtered{type="mining-drill",force="player"}) do
 local n=0 local c=0
 for _,r in pairs(s.find_entities_filtered{type="resource",area={{e.position.x-2.5,e.position.y-2.5},{e.position.x+2.5,e.position.y+2.5}}}) do if r.name=="coal" then c=c+r.amount end n=n+1 end
 if c>0 then d[#d+1]=e.position.x..","..e.position.y..":"..math.floor(c/100)/10 .."k" end end
rcon.print(#d.." coal drills "..table.concat(d," "))
