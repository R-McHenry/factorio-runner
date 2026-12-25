"""Step 16: the burner drill on coal moves two tiles east, from its last 1,100 coal to 8,700."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
def coal():
    b = BP(); E(b, "burner-mining-drill", 48, 51, w=2, h=2); belt(b, [(48, 50), (48, 49), (49, 49), (49, 48), (47, 48), (47, 47)])
    E(b, "inserter", 49, 50, 0); poles(b, [(45, 48), (50, 50)], links=[((45, 48), (50, 50))]); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.lua("for _,e in pairs(S.find_entities_filtered{area={{46,48.1},{48.9,53}},force=F}) do if e.type~='electric-pole' then e.order_deconstruction(F) end end")
    g.until("S.count_entities_filtered{name='burner-mining-drill'}==0", 300, 5); g.run(10); g.paste(coal()); built(g, 600, "coal drill"); g.run(60)
    g.fk("carry", "solid-fuel", "5", "in", "@48,51", "--sim"); g.run(60)      # its first fuel; from then on its own hand feeds it (without, coal ran out unseen eight hours later)
    print(g.lua("local e=S.find_entities_filtered{name='burner-mining-drill'}[1] rcon.print(e.position.x..' '..e.status..' '..e.get_fuel_inventory().get_item_count())"))
