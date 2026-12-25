"""Second game, step 37 (68h): plastic at 1. The refinery stood still 95 % of the time: its own box was all the buffer there was, and the one plant comes round to gas for 20 s in 100. One tank is the limit (it holds acid),
but pipes hold 100 units each and are free: a field of pipes on each of the three oil lines."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
box = lambda x0, y0, x1, y1: [(x, y) for x in range(x0, x1+1) for y in range(y0, y1+1)]
GAS = [(6, -13), (6, -12), (6, -11)]+box(-4, -18, 1, -11); LIGHT = box(13, -6, 18, -4); HEAVY = box(12, -18, 15, -14)
def fields():
    b = BP()
    for p in GAS+LIGHT+HEAVY: E(b, "pipe", *p)
    E(b, "pipe-to-ground", 5, -11, 4); E(b, "pipe-to-ground", 2, -11, 12); return b
def touching(g):
    """what the new pipes would join: each field must meet one fluid only"""
    for n, f in (("gas", GAS), ("light", LIGHT), ("heavy", HEAVY)):
        t = ",".join(f"{{{x+.5},{y+.5}}}" for x, y in f)
        print(n, len(f), g.lua(f"""local o={{}} for _,p in pairs{{{t}}} do if #S.find_entities_filtered{{position=p,force=F}}>0 then for _,e in pairs(S.find_entities_filtered{{position=p,force=F}}) do o['ON '..e.name]=1 end end for _,d in pairs{{{{1,0}},{{-1,0}},{{0,1}},{{0,-1}}}} do for _,e in pairs(S.find_entities_filtered{{position={{p[1]+d[1],p[2]+d[2]}},force=F}}) do if e.type=='pipe' or e.type=='pipe-to-ground' or e.type=='pump' then for k in pairs(e.get_fluid_contents()) do o[e.name..' '..k..' '..e.position.x..','..e.position.y]=1 end end end end end local s='' for k in pairs(o) do s=s..k..'; ' end rcon.print(s)"""))
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); touching(g)
    if len(sys.argv) > 2:
        b = fields(); targets(g, 5, pipe=110); g.paste(b); g.until("S.count_entities_filtered{name='entity-ghost',ghost_name={'pipe','pipe-to-ground'}}==0", 7200, 20, "fields"); targets(g, 5, pipe=20)
        print("fields", g.clock(), S.stock() if 0 else ""); g.run(1200); print(g.lua("local t={} for _,e in pairs(S.find_entities_filtered{name='pipe',area={{-5,-19},{20,-3}}}) do for k,v in pairs(e.get_fluid_contents()) do t[k]=(t[k] or 0)+math.floor(v) end end rcon.print(serpent.line(t))"))
