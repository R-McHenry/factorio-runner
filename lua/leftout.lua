-- Goods of an OLD recipe left in a wheel machine's output block it (its hand carries only what the next machine wants): moved into the landing pad, nothing made. ARGS on=SURFACE
local k=ARGS.kv local s=game.surfaces[k.on] local pad=s.find_entities_filtered{type="cargo-landing-pad"}[1]
for _,m in pairs(s.find_entities_filtered{type="assembling-machine"}) do local r=m.get_recipe() local o=m.get_output_inventory() if r and o then local mine={} for _,p in pairs(r.products) do mine[p.name]=true end
for _,c in pairs(o.get_contents()) do if not mine[c.name] then local n=pad.insert(c) if n>0 then o.remove{name=c.name,quality=c.quality,count=n} rcon.print(m.position.x..","..m.position.y.." "..n.." "..c.name.."@"..c.quality) end end end end end
