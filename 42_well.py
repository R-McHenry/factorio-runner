"""Second game, step 42 (81h): the one well gave 2 crude a second (a fifth of a fresh one) and basic oil drank it dry. The one pumpjack moves five tiles west onto a fresh well: 10 a second. No limit raised."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); g.lua("for _,e in pairs(S.find_entities_filtered{name='pumpjack',force=F}) do e.order_deconstruction(F) end"); g.until("S.count_entities_filtered{name='pumpjack',force=F}==0", 600, 5, "up")
    b = BP(); E(b, "pumpjack", 10, -11, w=3, h=3); print(g.paste(b), g.until("S.count_entities_filtered{name='pumpjack',force=F}==1", 1200, 5, "pumpjack")); g.run(60)
    print(g.clock(), g.lua("local e=S.find_entities_filtered{name='pumpjack'}[1] local r=S.find_entities_filtered{name='oil-refinery'}[1] rcon.print(e.status..' '..e.position.x..','..e.position.y..' refinery '..r.status..' '..serpent.line(r.get_fluid_contents()))"))
