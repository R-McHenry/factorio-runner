-- pipes of a surface that touch nothing on some side, and what each fluid reaches. ARGS SURFACE FLUID
local s=game.surfaces[ARGS.words[1]] local w=ARGS.words[2]
local has,not_={}, {}
for _,e in pairs(s.find_entities_filtered{type={"pipe","pipe-to-ground"},force="player"}) do local c=e.get_fluid_contents() local f=next(c) local k=e.position.x..","..e.position.y local nb=0 for _,q in pairs(e.neighbours) do if type(q)=="table" then nb=nb+#q end end local l=(f or "empty") has[l]=has[l] or {} table.insert(has[l],k.."("..nb..(e.type=="pipe-to-ground" and "u" or "")..")") end
for f,t in pairs(has) do rcon.print(f.." "..#t..": "..table.concat(t," ")) end
