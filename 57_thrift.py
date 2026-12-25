"""Step 57 (151h): copper is the end of the home ground: 29,000 ore left and the next field lies behind nests (see failed_north.py). Productivity modules in assemblers 2 and 3 (16 and 8 %) in place of speed; science only as far as the landing needs it."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *
def swap(g, name, x, y, new, n, old, inv=4):
    plan = lambda m: f"{{id={{name='{m}'}},items={{in_inventory={{{','.join(f'{{inventory={inv},stack={k}}}' for k in range(n))}}}}}}}"
    return g.lua(f"local e=S.find_entity('{name}',{{{x},{y}}}) S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{plan(new)}}},removal_plan={{{plan(old)}}}}}")
if __name__ == "__main__":
    g = Game(sys.argv[1]); swap(g, "assembling-machine-3", -9.5, 15.5, "productivity-module", 4, "speed-module"); swap(g, "assembling-machine-2", -9.5, 10.5, "productivity-module", 2, "speed-module"); g.run(30)
    print(g.lua("for _,p in pairs{{'assembling-machine-3',-9.5,15.5},{'assembling-machine-2',-9.5,10.5}} do local e=S.find_entity(p[1],{p[2],p[3]}) rcon.print(serpent.line(e.get_module_inventory().get_contents())..e.crafting_speed) end"))
