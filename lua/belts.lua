-- a picture of belts with what each lane carries (first letter of the item; capital for lane 1). ARGS: x0 y0 x1 y1
local s=game.surfaces.nauvis local w=ARGS.words local d={[0]='^',[4]='>',[8]='v',[12]='<'}
for y=tonumber(w[2]),tonumber(w[4]) do local r={} for x=tonumber(w[1]),tonumber(w[3]) do local e=s.find_entities_filtered{type={'transport-belt','underground-belt','splitter'},position={x+0.5,y+0.5}}[1]
 if e then local function l(i) local c=e.get_transport_line(i).get_contents()[1] return c and (c.name:match('^(%a%a)') or '?') or '--' end r[#r+1]=d[e.direction]..l(1)..l(2)..' ' else local o=s.find_entities_filtered{position={x+0.5,y+0.5},force='player'}[1] r[#r+1]=o and (' '..o.name:sub(1,3)..'  ') or '  .   ' end end rcon.print(string.format('%4d ',y)..table.concat(r)) end
