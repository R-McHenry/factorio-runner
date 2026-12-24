-- what the machines would draw with power for all, MW by kind; and how many separate power nets hold them
local s=game.surfaces.nauvis local t={} local nets={}
for _,e in pairs(s.find_entities_filtered{force="player"}) do local ep=e.prototype.electric_energy_source_prototype if ep and e.type~="accumulator" and e.type~="generator" then local m=e.prototype.get_max_energy_usage() or 0 local r=(e.type=="roboport") and 0 or m*60/1e6 t[e.name]=t[e.name] or {0,0} t[e.name][1]=t[e.name][1]+1 t[e.name][2]=t[e.name][2]+r local id=e.electric_network_id or -1 nets[id]=(nets[id] or 0)+1 end end
local o,sum={},0 for n,v in pairs(t) do sum=sum+v[2] o[#o+1]={n,v[1],v[2]} end table.sort(o,function(a,b) return a[3]>b[3] end)
local l={} for i=1,math.min(18,#o) do l[i]=string.format("%s x%d %.2f",o[i][1],o[i][2],o[i][3]) end rcon.print(string.format("%.1f MW: ",sum)..table.concat(l,", ").." nets "..serpent.line(nets))
