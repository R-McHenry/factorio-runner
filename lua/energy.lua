-- energy: who drew how much, what made it, and what could make it
local f=game.forces.player local s=game.surfaces.nauvis
local pole for _,p in pairs(s.find_entities_filtered{type="electric-pole",force="player"}) do local id=p.electric_network_id
 pole=pole or {} pole[id]=pole[id] or p end
for id,p in pairs(pole) do local st=p.electric_network_statistics local function top(c,cat) local t={} local sum=0 for n in pairs(c) do local v=st.get_flow_count{name=n,category=cat,precision_index=defines.flow_precision_index.fifty_hours} sum=sum+v*60 t[#t+1]={n,v*60} end table.sort(t,function(a,b) return a[2]>b[2] end) local o={} for i=1,math.min(9,#t) do o[i]=t[i][1].."="..math.floor(t[i][2]/1e5)/10 end return math.floor(sum/1e5)/10 .."MW: "..table.concat(o," ") end
 local a=top(st.input_counts,"input") local b=top(st.output_counts,"output")
 if #a>12 then rcon.print("net "..id.." @"..p.position.x..","..p.position.y.." INPUT "..a) rcon.print("   OUTPUT "..b) end end
for _,n in pairs{"nuclear-reactor","heat-exchanger","steam-turbine","boiler","steam-engine","centrifuge","solar-panel","heat-pipe"} do local l=s.find_entities_filtered{name=n,force="player"} rcon.print(n.." "..#l..(l[1] and (" @"..l[1].position.x..","..l[1].position.y) or "")) end
for _,n in pairs{"uranium-processing","nuclear-power","kovarex-enrichment-process","solar-energy","electric-energy-accumulators","railway"} do local t=f.technologies[n] rcon.print(n.." "..(t and tostring(t.researched) or "-")) end
