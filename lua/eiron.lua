-- the eastern iron: furnaces, chests and what stands around them. x0,y0,x1,y1 area
local s=game.surfaces.nauvis local A=ARGS.kv local a={{tonumber(A.x0),tonumber(A.y0)},{tonumber(A.x1),tonumber(A.y1)}}
local n={} for k,v in pairs(defines.entity_status) do n[v]=k end
for _,e in pairs(s.find_entities_filtered{area=a,force='player'}) do
 local t=e.name=='entity-ghost' and 'GHOST '..e.ghost_name or e.name
 if not e.name:find('belt') and not e.name:find('pole') and not e.name:find('robot') then
 local c={} for i=1,3 do local v=e.get_inventory(i) if v and e.name~='roboport' then for _,x in pairs(v.get_contents()) do c[#c+1]=x.name..'='..x.count end end end
 rcon.print(t..' '..e.position.x..','..e.position.y..' '..(n[e.status] or '')..' '..table.concat(c,' ')) end end
