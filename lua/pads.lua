-- every cargo pad / platform hub: what it asks for and holds (big counts)
for _,s in pairs(game.surfaces) do
 for _,e in pairs(s.find_entities_filtered{type={"cargo-landing-pad","space-platform-hub","rocket-silo"}}) do
  local t={}
  for _,p in pairs(e.get_logistic_sections() and e.get_logistic_sections().sections or {}) do
   if p.active then for _,f in pairs(p.filters) do if f.value then t[#t+1]=f.value.name.."="..(f.min or 0)..(f.import_from and "<"..f.import_from.name or "") end end end end
  local inv={}
  local m=e.type=="cargo-landing-pad" and defines.inventory.cargo_landing_pad_main or e.type=="space-platform-hub" and defines.inventory.hub_main or nil
  local v=m and e.get_inventory(m); if v then for _,c in pairs(v.get_contents()) do inv[#inv+1]=c.name.." "..c.count end end
  rcon.print(table.concat({s.name,e.name,e.position.x,e.position.y,"ASK",table.concat(t," "),"HAS",table.concat(inv,", ")}," "))
  if e.type=="rocket-silo" then rcon.print("  parts "..e.rocket_parts.." status "..e.rocket_silo_status) end
 end
end
