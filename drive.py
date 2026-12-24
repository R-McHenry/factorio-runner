"""Runs a game on and keeps the research queue full from challenge/research.txt (one technology a line, in order; # ends it).
python challenge/drive.py FOLDER HOURS [STEP=5m] [until=ITEM:N|tech:NAME ...]   prints a line a step"""
import subprocess, sys, time, json
fo, hours = sys.argv[1], float(sys.argv[2]); step = next((a for a in sys.argv[3:] if a[-1] == "m"), "10m"); until = [a[6:] for a in sys.argv[3:] if a.startswith("until=")]; LIST = next((a[9:] for a in sys.argv[3:] if a.startswith("research=")), "challenge/research.txt")
D = ".game/" + fo; WATCH = "iron-plate copper-plate steel-plate electronic-circuit advanced-circuit plastic-bar coal stone stone-brick space-platform-foundation".split()
def lua(t):
    open(f"/tmp/d_{fo}.lua", "w").write(t)
    return subprocess.run(["python", "-m", "fk", "game", "--sim", "--folder", D, "--file", f"/tmp/d_{fo}.lua"], capture_output=True, text=True).stdout.strip()
def Q():
    order = [l.split("#")[0].strip() for l in open(LIST)]; order = [l for l in order if l]
    # a pack that comes slowly (military, purple, yellow): its technologies wait until the hold has a batch, and give way when it is used up
    return """local F=game.forces.player local hub for _,p in pairs(F.platforms) do hub=hub or p.hub end local cur=F.current_research
 local st=F.get_item_production_statistics(hub.surface) local function uses(t,k) for _,i in pairs(t.research_unit_ingredients) do if i.name==k then return true end end end
 local function waits(t) for _,k in pairs{"military-science-pack","production-science-pack","utility-science-pack"} do if uses(t,k) then local left=(1-(t==cur and F.research_progress or t.saved_progress))*t.research_unit_count/1.12
  local all=st.get_input_count(k)-st.get_output_count(k) if t==cur then if all<9 then return true end elseif all<math.min(60,left+4) then return true end end end end
 local new={} local ok={} for w in ("%s"):gmatch("%%S+") do local t=F.technologies[w] if not t then rcon.print("NO TECH "..w) elseif #new<7 and not t.researched and not t.prototype.research_trigger and not waits(t) then
 local r=true for n,q in pairs(t.prerequisites) do if not q.researched and not ok[n] then r=false end end if r then new[#new+1]=w ok[w]=true end end end
 local same=#new==#F.research_queue for i,t in pairs(F.research_queue) do if t.name~=new[i] then same=false end end if not same then F.research_queue=new end """ % " ".join(order)
P = """local h for _,p in pairs(F.platforms) do h=h or p.hub end local i=h.get_inventory(defines.inventory.hub_main) local r=F.current_research local c=0 for _,t in pairs(F.technologies) do if t.researched then c=c+1 end end
local st={} for w in ("%s"):gmatch("%%S+") do st[#st+1]=w:gsub("(%%a)%%a*%%-?","%%1").."="..i.get_item_count(w) end
local pk={} for _,k in pairs{"automation","logistic","chemical","space","military","production","utility"} do pk[#pk+1]=k:sub(1,3).." "..F.get_item_production_statistics(h.surface).get_input_count(k.."-science-pack") end
rcon.print(string.format("h%%.1f techs %%d %%s %%d%%%% | free %%d |",game.tick/216000,c,r and r.name or "NONE",F.research_progress*100,i.count_empty_stacks()).." "..table.concat(st," ").." | made "..table.concat(pk," "))""" % " ".join(WATCH)
def done(u):
    k, v = u.split(":")
    if k == "none": return int(lua(f'for _,p in pairs(game.forces.player.platforms) do rcon.print(#p.surface.find_entities_filtered{{ghost_name="{v}"}}) return end') or 0) == 0      # no ghost of it waits any more
    if k == "tech": return lua(f'rcon.print(tostring(game.forces.player.technologies["{v}"].researched))').endswith("true")
    return int(lua(f'for _,p in pairs(game.forces.player.platforms) do rcon.print(p.hub.get_inventory(defines.inventory.hub_main).get_item_count("{k}")) return end') or 0) >= int(v)
print(lua(Q() + P)); t = 0; m = int(step[:-1]); t0 = time.time(); i = 0
while t < hours * 60:
    subprocess.run(["python", "-m", "fk", "sim", "run", step, "--folder", D], capture_output=True); t += m; i += 1
    o = lua(Q() + P)
    if i % max(1, int(hours * 60 / m / 12)) == 0: print(o, flush=True)
    if until and all(done(u) for u in until): print("REACHED", until); print(o); break
print(f"{time.time()-t0:.0f} s for {t} game minutes")
