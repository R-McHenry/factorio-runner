-- request chests switched on or off (the switch on each section of their own window). ARGS on|off X,Y ... (a cell) or X0,Y0,X1,Y1 (a box)
local s=game.surfaces.nauvis local on=ARGS.words[1]=='on' local n=0
for i=2,#ARGS.words do local c={} for v in ARGS.words[i]:gmatch('-?%d+') do c[#c+1]=tonumber(v) end local a={{c[1]+.1,c[2]+.1},{(c[3] or c[1])+.9,(c[4] or c[2])+.9}}
 for _,e in pairs(s.find_entities_filtered{name='requester-chest',area=a}) do for _,q in pairs(e.get_logistic_sections().sections) do q.active=on end n=n+1 end end rcon.print(n..' chests '..(on and 'ask again' or 'ask for nothing'))
