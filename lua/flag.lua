-- The plan's own conditions see the home surface only. So: once NAME stands (or lies in a logistic network) N times on another surface, the spidertron labelled
-- `from` is renamed `label`, and the plan waits with `when arrived LABEL`. ARGS on=SURFACE need=NAME:N[,NAME:N] from=LABEL label=LABEL
local k=ARGS.kv local s=game.surfaces[k.on] if not s then rcon.print("no surface") return end
for n,c in k.need:gmatch("([%w-]+):(%d+)") do local a=prototypes.entity[n] and s.count_entities_filtered{name=n,force="player"} or 0
 for _,w in pairs(game.forces.player.logistic_networks[k.on] or {}) do a=a+w.get_item_count(n) end if a<tonumber(c) then rcon.print(n.." "..a.." of "..c) return end end
for _,q in pairs(game.surfaces) do for _,e in pairs(q.find_entities_filtered{name="spidertron"}) do if e.entity_label==k.from then e.entity_label=k.label rcon.print(k.label) return end end end rcon.print("met; no spider "..k.from)
