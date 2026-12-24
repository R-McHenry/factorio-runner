-- the ship's magazine maker: step=1 a hand from the hub into it; step=2 make piercing rounds out of the hold; step=3 back to plain magazines
local s,h for _,p in pairs(game.forces.player.platforms) do if p.name=='ship' then s=p.surface h=p.hub end end
local a=s.find_entities_filtered{name='assembling-machine-2',area={{5,0},{8,3}}}[1] local st=ARGS.kv.step
if st=='1' then local f={} for i,n in pairs{'copper-plate','steel-plate','firearm-magazine'} do f[i]={index=i,name=n,quality='normal',comparator='='} end s.create_entity{name='entity-ghost',inner_name='inserter',position={4.5,2.5},direction=12,force='player',use_filters=true,filters=f} rcon.print('hand asked for')
else local i=s.find_entities_filtered{name='inserter',position={4.5,1.5},radius=.4}[1] local l=a.set_recipe(st=='2' and 'piercing-rounds-magazine' or 'firearm-magazine') local c=i.get_or_create_control_behavior()
 if st=='2' then c.circuit_condition={first_signal={type='item',name='piercing-rounds-magazine'},comparator='<',constant=2000} else c.circuit_condition={first_signal={type='item',name='firearm-magazine'},comparator='<',constant=2400} end
 for _,x in pairs(l or {}) do h.insert{name=x.name,count=x.count} end rcon.print('maker now '..a.get_recipe().name..' given back '..#(l or {})) end
