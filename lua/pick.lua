-- The deconstruction planner drawn round the spider: every NAME within its robots' reach is ordered out. words: NAME... kv: unit, max
local ARGS=ARGS or {kv={},words={}} local u=ARGS.kv.unit or "kit-spider" local e for _,s in pairs(game.surfaces) do for _,q in pairs(s.find_entities_filtered{name="spidertron"}) do if q.entity_label==u then e=q end end end
local r=e.logistic_cell.construction_radius local n=0 local max=tonumber(ARGS.kv.max or 999)
local L=e.surface.find_entities_filtered{name=ARGS.words[1]~="trees" and ARGS.words or nil,type=ARGS.words[1]=="trees" and "tree" or nil,area={{e.position.x-r,e.position.y-r},{e.position.x+r,e.position.y+r}}}
table.sort(L,function(a,b) return (a.position.x-e.position.x)^2+(a.position.y-e.position.y)^2<(b.position.x-e.position.x)^2+(b.position.y-e.position.y)^2 end)
for _,q in pairs(L) do if n<max and not q.to_be_deconstructed() and q.order_deconstruction(e.force) then n=n+1 end end
rcon.print(n.." ordered within "..r.." of "..e.position.x..","..e.position.y)
