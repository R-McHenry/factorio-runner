"""Second game, step 49 (114h), once an hour: a machine's provider chest that is nearly full is taken up and set down again; robots carry what was in it to storage. Assembler 2 stood for hours with a full one
(rests of recipe changes: 1,400 solid fuel): its hand could not take a leftover out, and a machine with a leftover takes no new recipe."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
def chests(g):
    r = g.lua("for _,e in pairs(S.find_entities_filtered{name='passive-provider-chest',area={{-9,-4},{-4,33}}}) do if e.get_inventory(1).count_empty_stacks()<10 then rcon.print(e.position.x..' '..e.position.y) end end")
    for l in [l for l in r.split("\n") if l]:
        x, y = map(float, l.split()); g.lua(f"S.find_entity('passive-provider-chest',{{{x},{y}}}).order_deconstruction(F)"); ok = g.until(f"not S.find_entity('passive-provider-chest',{{{x},{y}}})", 1200, 5, "chest emptied")
        b = BP(); b.add("passive-provider-chest", x, y); g.paste(b); print("chest", x, y, ok, g.until(f"S.find_entity('passive-provider-chest',{{{x},{y}}})", 600, 5, "chest set"), g.clock(), flush=True)
if __name__ == "__main__": chests(Game(sys.argv[1]))
