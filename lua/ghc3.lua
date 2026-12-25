-- the three collectors as ghosts out of a blueprint of their own, the middle one metal only (the toolkit's paste orders floor into their mouths and then cannot set them). ARGS x name=PLATFORM
for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.name then local s=p.surface for _,x in pairs{-22.5,-15.5,-8.5} do
 local st=game.create_inventory(1) st.insert("blueprint") local b=st[1] b.set_blueprint_entities{{entity_number=1,name="asteroid-collector",position={0.5,0.5},direction=0,["chunk-filter"]=x==-15.5 and {{index=1,name="metallic-asteroid-chunk"}} or nil}}
 local g=b.build_blueprint{surface=s,force="player",position={x,-8.5},build_mode=defines.build_mode.forced} rcon.print(x.." ghosts "..#g) st.destroy() end end end
