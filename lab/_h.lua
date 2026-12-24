local S=game.surfaces.nauvis local o={} local g={} 
for _,e in pairs(S.find_entities_filtered{force='player',area={{-1,-47},{28,-12}},type={'pipe','pipe-to-ground'}}) do local f=e.get_fluid(1) g[math.floor(e.position.x)..','..math.floor(e.position.y)]=(f and ({['heavy-oil']='H',['light-oil']='L',['petroleum-gas']='G',water='W',['crude-oil']='C',lubricant='B',steam='S'})[f.name] or '0')..((e.type=='pipe-to-ground') and ({[0]='^',[4]='>',[8]='v',[12]='<'})[e.direction] or ' ') end
for y=-47,-12 do local l={} for x=-1,28 do local k=g[x..','..y] if not k then local n=S.count_entities_filtered{force='player',position={x+.5,y+.5}} k=n>0 and '##' or '. ' end l[#l+1]=k end o[#o+1]=string.format('%4d ',y)..table.concat(l) end
rcon.print(table.concat(o,'\n'))
