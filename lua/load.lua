-- load.lua: what draws the power, the last minute
local s=game.surfaces.nauvis local st=s.find_entities_filtered{type="electric-pole",position={8,11},radius=6}[1].electric_network_statistics local o={}
for n in pairs(st.input_counts) do local f=st.get_flow_count{name=n,category="input",precision_index=defines.flow_precision_index.one_minute} o[#o+1]={n,f*60/1e6} end table.sort(o,function(a,b) return a[2]>b[2] end) local t={} for i=1,math.min(#o,12) do t[i]=string.format("%s %.1f",o[i][1],o[i][2]) end rcon.print(table.concat(t,", "))
