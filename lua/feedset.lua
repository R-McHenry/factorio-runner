-- feedset ITEM N: ring 1's feeder board asks N of ITEM (0 takes the line out)
local s=game.surfaces.nauvis local it,n=ARGS.words[1],tonumber(ARGS.words[2]) local k=s.find_entities_filtered{name="constant-combinator",position={11.5,22.5},radius=.6}[1] local x=k.get_control_behavior().sections[1] local free
for i=1,30 do local f=x.get_slot(i) if f and f.value and f.value.name==it then free=i break elseif not (f and f.value) then free=free or i end end
if n==0 then x.clear_slot(free) else x.set_slot(free,{value={type="item",name=it,quality="normal",comparator="="},min=n}) end rcon.print("slot "..free)
