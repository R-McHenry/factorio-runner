"""Step 73 (204h): 48 solar panels north of the works. **Raised:** solar panels 2 -> 50 after the blackout of 203h53 (a real stall): 23,000 coal is all that is left within reach, twelve hours at full work. By day (3 MW) the coal rests.
The two dry drills of the western iron go nine tiles on."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *
def field():
    b = BP(); p = [(3+7*i, y) for y in (-30, -37) for i in range(6)]
    poles(b, p, links=[(p[i], p[i+1]) for i in range(5)]+[(p[i], p[i+6]) for i in range(6)])
    for x, y in p:
        for dx in (-3, 1):
            for dy in (-3, 1): E(b, "solar-panel", x+dx, y+dy, w=3, h=3)
    return b
def west():
    b = BP(); belt(b, [(-155, 80), (-147, 80)]); b.ents.pop(); poles(b, [(-152, 76), (-151, 81)])
    for x, y, d in ((-151, 77, 8), (-154, 81, 0)): E(b, "electric-mining-drill", x, y, d, w=3, h=3)
    return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.studies = False; learn(g); print("field", g.paste(field()))
    g.lua("local a=S.find_entity('medium-electric-pole',{-3.5,-30.5}) rcon.print(tostring(a~=nil))")
    spid(g, "go", "36,48", "30,30", "14,8"); g.run(15); print(fetch(g, {"electric-mining-drill": 2, "transport-belt": 10, "medium-electric-pole": 3}, 200)); spid(g, "go", "20,60", "-60,88", "-138,86"); g.until("S.find_entities_filtered{name='spidertron'}[1].position.x<-137", 200, 5, "west"); print(g.paste(west())); g.run(40)
    print(g.clock(), g.lua("for _,e in pairs(S.find_entities_filtered{name={'electric-mining-drill','entity-ghost','medium-electric-pole'},area={{-170,60},{-130,100}}}) do rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..tostring(e.status)) end"))
    g.lua("for _,p in pairs{{-149.5,82.5},{-146.5,78.5}} do local e=S.find_entity('electric-mining-drill',p) if e and e.status==21 then e.order_deconstruction(F) end end"); g.run(12); spid(g, "requests", "clear", "construction-robot=10:10"); spid(g, "go", "-60,88", "14,14"); g.run(30)
