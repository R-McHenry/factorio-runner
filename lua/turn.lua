-- turn: what the labs study is gated by the packs on their own loop: of the black and the purple branch, the one whose pack is there in greater number goes first (a pack that waits shuts its makers)
local s=game.surfaces.nauvis local f=game.forces.player local b=s.find_entities_filtered{type="transport-belt",position={54.5,46.5},radius=.5}[1] local n=b.get_circuit_network(defines.wire_connector_id.circuit_red) or b.get_circuit_network(defines.wire_connector_id.circuit_green)
local function on(i) return n and n.get_signal({type="item",name=i}) or 0 end local m,p,u=on("military-science-pack"),on("production-science-pack"),on("utility-science-pack")
local B={"refined-flammables-2","laser-weapons-damage-2","tank","distractor","follower-robot-count-2","discharge-defense-equipment","personal-laser-defense-equipment","laser-shooting-speed-3","stronger-explosives-3","laser-weapons-damage-3","refined-flammables-3","laser-shooting-speed-4","follower-robot-count-3","power-armor-mk2","destroyer","flamethrower-turret","rocketry"}
local P={"elevated-rail","inserter-capacity-bonus-4","logistics-3","worker-robots-storage-3","research-speed-5","automation-3"}
local function pick(T) for _,t in ipairs(T) do local x=f.technologies[t] if x and not x.researched and x.enabled then local ok=true for _,r in pairs(x.prerequisites) do if not r.researched then ok=false end end if ok then return t end end end end
local cur=f.current_research and f.current_research.name local isP=false for _,t in pairs(P) do if t==cur then isP=true end end
local isB=false for _,t in pairs(B) do if t==cur then isB=true end end if not isP and not isB then cur=nil end
local go if isP then go=(p<4 and m>p+6) and pick(B) or cur elseif cur then go=(m<4 and p>m+6) and pick(P) or cur end go=go or (m>p and pick(B) or pick(P)) or pick(B)
if go and go~=cur then f.research_queue=nil f.add_research(go) for _,T in pairs{B,P} do local t=pick(T) if t and t~=go then f.add_research(t) end end end
rcon.print("black "..m.." purple "..p.." yellow "..u.." studying "..tostring(f.current_research and f.current_research.name).." "..string.format("%.2f",f.research_progress))
