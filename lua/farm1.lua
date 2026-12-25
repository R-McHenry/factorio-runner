-- the spidertron goes to the soil and lays ghosts of trees there: ARGS go=x,y | lay=x,y n=N kind=
local kv=ARGS.kv local s=game.surfaces.gleba local e=s.find_entities_filtered{name='spidertron'}[1] storage.ghold=true
if kv.go then local x,y=kv.go:match('([^,]+),([^,]+)') e.autopilot_destination={x+0,y+0} end
if kv.free then storage.ghold=nil end
if kv.lay then local x,y=kv.lay:match('([^,]+),([^,]+)') x=x+0 y=y+0 local n=0 for dx=-15,15,3 do for dy=-15,15,3 do if n<tonumber(kv.n) then local q={x+dx,y+dy} if s.can_place_entity{name=kv.kind,position=q,force='player'} then local ok,g=pcall(s.create_entity,{name='entity-ghost',inner_name=kv.kind,position=q,force='player'}) if ok and g then n=n+1 elseif n==0 then rcon.print(tostring(g)) return end end end end end rcon.print('laid '..n) end
rcon.print(serpent.line(e.position)..' seeds '..e.get_item_count('yumako-seed')..'/'..e.get_item_count('jellynut-seed')..' trees '..s.count_entities_filtered{name={'yumako-tree','jellystem'},position=e.position,radius=30}..' ghosts '..s.count_entities_filtered{name='entity-ghost',position=e.position,radius=30})
