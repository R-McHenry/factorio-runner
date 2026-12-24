-- around X Y [R]: machines, hands and chests about a point: what each holds, its gate and state; r: the belt items near
local w=ARGS.words local x,y,r=tonumber(w[1]),tonumber(w[2]),tonumber(w[3] or 4) local s=game.surfaces[w[4] or "nauvis"]
local function st(m) for n,v in pairs(defines.entity_status) do if v==m.status then return n end end return "-" end
local bt={}
for _,e in pairs(s.find_entities_filtered{position={x,y},radius=r}) do
 if e.type=="transport-belt" or e.type=="splitter" or e.type=="underground-belt" then for i=1,e.get_max_transport_line_index() do for _,c in pairs(e.get_transport_line(i).get_contents()) do bt[c.name]=(bt[c.name] or 0)+c.count end end
 elseif e.type~="resource" and e.type~="electric-pole" and e.type~="simple-entity" then local t={} for i=1,8 do local ok,iv=pcall(function() return e.get_inventory(i) end) if ok and iv then for _,c in pairs(iv.get_contents()) do t[#t+1]=c.name.."="..c.count end end end
  local g="" pcall(function() local b=e.get_control_behavior() for _,k in ipairs{"circuit_condition","logistic_condition"} do local c=b[k] if c and c.first_signal then g=g.." "..c.first_signal.name..c.comparator..(c.second_signal and c.second_signal.name or tostring(c.constant))..(c.fulfilled and "+" or "-") end end end)
  local rc="" pcall(function() local q=e.get_recipe() rc=q and q.name or "" end) local fl="" pcall(function() fl=serpent.line(e.get_fluid_contents()) end)
  local hh="" pcall(function() if e.type=="inserter" then hh="d"..e.direction..(e.held_stack.valid_for_read and " holds "..e.held_stack.name or "") end end)
  rcon.print(e.name.." "..e.position.x..","..e.position.y.." "..rc.." "..st(e).." "..hh.." ["..table.concat(t," ").."]"..(fl~="{}" and fl or "").." gate"..g) end end
rcon.print("belts "..serpent.line(bt))
