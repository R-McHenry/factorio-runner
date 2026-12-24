local s=game.planets[ARGS.words[1]].surface local x0,y0,x1,y1,c=tonumber(ARGS.words[2]),tonumber(ARGS.words[3]),tonumber(ARGS.words[4]),tonumber(ARGS.words[5]),tonumber(ARGS.words[6] or 4)
local R={['tungsten-ore']='t',calcite='c',coal='k',['sulfuric-acid-geyser']='S'}
for y=y0,y1,c do local r='' for x=x0,x1,c do local a={{x,y},{x+c,y+c}} local ch='.' local n=s.count_tiles_filtered{area=a,collision_mask='water_tile'} if n==0 then n=s.count_tiles_filtered{area=a,name={'lava','lava-hot'}} end if n>c*c/2 then ch='~' elseif n>0 then ch='-' end
 local e=s.find_entities_filtered{area=a,type='resource',limit=1}[1] if e then ch=R[e.name] elseif ch=='.' and s.count_entities_filtered{area=a,type='cliff'}>0 then ch='%' end r=r..ch end rcon.print(string.format('%5d ',y)..r) end
