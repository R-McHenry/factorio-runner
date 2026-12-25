local s=game.surfaces.nauvis local o={}
local G={} for y=14,58 do G[y]={} for x=-66,-6 do local r=s.find_entities_filtered{name='copper-ore',area={{x+.1,y+.1},{x+.9,y+.9}}}[1] G[y][x]=r and ((r.amount>400) and 'I' or 'i') or '.' end end
for _,e in pairs(s.find_entities_filtered{force='player',area={{-66,14},{-5,59}}}) do if e.type~='entity-ghost' and not e.type:find('robot') then local b=e.bounding_box local c=({['transport-belt']='B',['underground-belt']='U',['splitter']='Y',['mining-drill']='D',['furnace']='F',['inserter']='h',['electric-pole']='p',['pipe']='=',['pipe-to-ground']='u',['fluid-turret']='T',['roboport']='R'})[e.type] or 'x'
 if c=='B' then c=({[0]='^',[4]='>',[8]='v',[12]='<'})[e.direction] end
 for x=math.floor(b.left_top.x+.2),math.floor(b.right_bottom.x-.2) do for y=math.floor(b.left_top.y+.2),math.floor(b.right_bottom.y-.2) do if G[y] and G[y][x] then G[y][x]=c end end end end end
for y=14,58 do local t={} for x=-66,-6 do t[#t+1]=G[y][x] end o[#o+1]=string.format('%3d ',y)..table.concat(t) end rcon.print(table.concat(o,'\n'))
