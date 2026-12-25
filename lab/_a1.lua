local s=game.surfaces.nauvis local o={} local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
local function st(t,a,l) local c={} for _,e in pairs(s.find_entities_filtered{type=t,area=a,force='player'}) do local k=e.name..':'..N[e.status] c[k]=(c[k] or 0)+1 end o[#o+1]=l..' '..serpent.line(c) end
st('mining-drill',{{-60,45},{40,110}},'home drills') st('furnace',{{-60,-60},{60,110}},'home furn') st('furnace',{{100,-60},{230,100}},'smelter E')
st('furnace',{{100,-60},{154,100}},'smelter mid') st('assembling-machine',{{60,-40},{230,40}},'asm') st('lab',{{100,-100},{230,100}},'lab') st('mining-drill',{{225,-80},{345,-30}},'iron E')
local c=0 for _,e in pairs(s.find_entities_filtered{name='transport-belt',area={{-40,60},{10,90}}}) do c=c+1 end o[#o+1]='belts home '..c
rcon.print(table.concat(o,'\n'))
