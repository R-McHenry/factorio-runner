"""Step 67 (187h): home for a while without its spidertron. The north drill stood dry after nine hours (18,000 ore): it goes four rows on, to 58,000. The dry coal drill goes to 9,000 untouched. The beacon comes up: it took half of all the power (0.48 of 0.93 MW), and coal is the next end in sight (75,000 in the whole field).
The three dry drills of the home copper come up too. No limit raised."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *
def north():
    b = BP(); E(b, "electric-mining-drill", 18, -213, 8, w=3, h=3); belt(b, [(19, -210), (18, -210), (18, -206)]); poles(b, [(17, -210), (17, -205)], links=[((17, -210), (17, -205))]); return b
def coal():
    b = BP(); E(b, "electric-mining-drill", 44, 59, 0, w=3, h=3); poles(b, [(47, 60), (43, 57)], links=[((47, 60), (43, 57))]); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.studies = False; learn(g)
    g.lua("for _,e in pairs(S.find_entities_filtered{name='beacon'}) do e.order_deconstruction(F) end")
    print(fetch(g, {"electric-mining-drill": 2, "transport-belt": 8, "medium-electric-pole": 3}, 120))
    spid(g, "go", "-46,36"); g.run(15); A = "{{-64,16},{-30,48}}"; g.lua(f"for _,e in pairs(S.find_entities_filtered{{name='electric-mining-drill',area={A}}}) do e.order_deconstruction(F) end"); print("home copper up", g.until(f"S.count_entities_filtered{{name='electric-mining-drill',area={A}}}==0", 100, 3, ""))
    spid(g, "go", "49,50"); g.run(20); g.lua("for _,p in pairs{{'electric-mining-drill',{54.5,47.5}},{'medium-electric-pole',{46.5,60.5}}} do local e=S.find_entity(p[1],p[2]) if e then e.order_deconstruction(F) end end"); g.run(15); print(g.paste(coal())); g.run(25)
    print(g.lua("for _,e in pairs(S.find_entities_filtered{name='electric-mining-drill',area={{36,40},{62,66}}}) do rcon.print(e.position.x..','..e.position.y..' '..e.status) end"), flush=True)
    spid(g, "go", "14,4", "-3,-14", "-3,-40", "-3,-160", "-3,-187"); g.until("S.find_entities_filtered{name='spidertron'}[1].position.y<-186", 200, 3, "north"); g.lua("S.find_entity('electric-mining-drill',{18.5,-207.5}).order_deconstruction(F)")
    spid(g, "go", "-2,-191"); g.run(25); print(g.paste(north())); print(g.until("S.count_entities_filtered{name='entity-ghost'}==0", 60, 3, "north drill")); g.run(5)
    print(g.lua("for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do rcon.print(e.ghost_name..e.position.x..','..e.position.y) end for _,e in pairs(S.find_entities_filtered{name='electric-mining-drill',area={{10,-220},{30,-200}}}) do rcon.print(e.position.x..','..e.position.y..' '..e.status) end local n,y0=0,0 for c in S.get_chunks() do if S.is_chunk_generated(c) then n=n+1 y0=math.min(y0,c.y) end end rcon.print('chunks '..n..' north to '..y0..' nests '..S.count_entities_filtered{force='enemy'})"))
    spid(g, "requests", "clear", "construction-robot=10:10"); spid(g, "go", "-3,-187", "-3,-160", "-3,-40", "14,4"); g.until("S.find_entities_filtered{name='spidertron'}[1].position.y>0", 200, 3, "home"); print(g.clock())
