local s=game.surfaces.nauvis local o={} local X0,Y0,X1,Y1=-75,50,130,110
local rows={} for y=Y0,Y1,2 do local t={} for x=X0,X1,2 do local a={{x,y},{x+2,y+2}} local c='.' if s.count_entities_filtered{name='iron-ore',area=a}>0 then c='i' elseif s.count_entities_filtered{type='resource',area=a}>0 then c='o' end
 if s.count_tiles_filtered{name={'water','deepwater'},area=a}>0 then c='~' end if s.count_entities_filtered{type='cliff',area=a}>0 then c='^' end
 local e=s.find_entities_filtered{force='player',area=a} for _,q in pairs(e) do if q.type:find('rail') and not q.type:find('signal') then c='#' break elseif q.type=='electric-pole' then c='p' elseif q.type=='roboport' then c='R' elseif q.type~='entity-ghost' and c~='p' then c='x' end end t[#t+1]=c end rows[#rows+1]=string.format('%4d ',y)..table.concat(t) end
local n=0 local m={} for _,e in pairs(s.find_entities_filtered{name='iron-ore',area={{-75,50},{130,140}}}) do n=n+e.amount end rows[#rows+1]='ore '..n
rcon.print(table.concat(rows,'\n'))
