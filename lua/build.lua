-- BENCH ONLY (free): every ghost of a surface built at once, what lies in the way gone. ARGS surface
local s=game.surfaces[ARGS.words[1]] local n,b=0,0
for _,e in pairs(s.find_entities_filtered{to_be_deconstructed=true}) do e.destroy() end
for i=1,4 do for _,g in pairs(s.find_entities_filtered{type='entity-ghost'}) do local ok,x=g.silent_revive{raise_revive=true} if x then n=n+1 end end end
for _,g in pairs(s.find_entities_filtered{type='entity-ghost'}) do b=b+1 if b<9 then rcon.print('left '..g.ghost_name..' '..g.position.x..','..g.position.y) end end rcon.print(n..' built '..b..' left')
