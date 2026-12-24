-- turrets by place (16-tile squares): how many stand, how many ghosts, the least and mean count of rounds, health; medium range.
local s=game.surfaces.nauvis local g={}
local function k(e) return (math.floor(e.position.x/24)*24)..","..(math.floor(e.position.y/24)*24) end
for _,e in pairs(s.find_entities_filtered{type="ammo-turret",force="player"}) do local q=k(e) g[q]=g[q] or {n=0,gh=0,min=999,sum=0,p=0}
 local c=0 for _,i in pairs(e.get_inventory(1).get_contents()) do c=c+i.count if i.name:find("piercing") then g[q].p=g[q].p+1 end end
 g[q].n=g[q].n+1 g[q].min=math.min(g[q].min,c) g[q].sum=g[q].sum+c end
for _,e in pairs(s.find_entities_filtered{type="entity-ghost"}) do if e.ghost_name=="gun-turret" then local q=k(e) g[q]=g[q] or {n=0,gh=0,min=999,sum=0,p=0} g[q].gh=g[q].gh+1 end end
for q,t in pairs(g) do rcon.print(q..": "..t.n.." ghosts "..t.gh.." least "..t.min.." all "..t.sum.." piercing "..t.p) end
