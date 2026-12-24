"""look at the wires: every combinator in an area with what comes in and goes out. probe.py GAME x0 y0 x1 y1"""
import sys; sys.path.insert(0,'challenge/lib')
from fac import *
def probe(g, x0, y0, x1, y1):
    return g.lua("""for _,e in pairs(S.find_entities_filtered{area={{%s,%s},{%s,%s}},type={'decider-combinator','arithmetic-combinator','constant-combinator','roboport','electric-pole','assembling-machine','furnace','inserter'}}) do local s=e.name:sub(1,12)..' '..e.position.x..','..e.position.y..' st='..tostring(e.status) for id=1,4 do local ok,n=pcall(function() return e.get_circuit_network(id) end) if ok and n then s=s..' ['..id..' #'..n.network_id..':' local c=0 for _,z in pairs(n.signals or {}) do c=c+1 if c<7 then s=s..z.signal.name..'='..z.count..' ' end end s=s..']' end end rcon.print(s) end"""%(x0,y0,x1,y1))
if __name__=="__main__": print(probe(Game(sys.argv[1]),*sys.argv[2:6]))
