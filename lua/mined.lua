-- A technology learnt by taking a thing down. The game counts only a player character's own hands, and this run has none: our robots' taking it down
-- does not count (measured on the bench, 2.1.28). So: when the thing that stood at X,Y is gone from a charted place, and everything the technology asks
-- before it is known, it is marked known. ARGS on=SURFACE tech=NAME entity=NAME x= y= r=      (says why not, otherwise)
local k,F=ARGS.kv,game.forces.player local s=game.surfaces[k.on] local t=F.technologies[k.tech] local x,y,r=tonumber(k.x),tonumber(k.y),tonumber(k.r or 4)
if t.researched then rcon.print("known") return end
if not s or not s.is_chunk_generated({math.floor(x/32),math.floor(y/32)}) then rcon.print("never been there") return end
if #s.find_entities_filtered{force="player",position={x,y},radius=80,type={"roboport","spider-vehicle"}}<1 then rcon.print("nobody of ours there") return end
for n,p in pairs(t.prerequisites) do if not p.researched then rcon.print("first "..n) return end end
if s.count_entities_filtered{name=k.entity,position={x,y},radius=r}>0 then rcon.print("it still stands") return end
t.researched=true rcon.print(k.tech.." learnt: "..k.entity.." at "..x..","..y.." taken down by robots")
