"""Bench only: asks the game for every rail piece that can follow a rail end of each of the 16 headings, and where its
signals stand; writes railtable.json, which rail.py uses."""
import os; os.environ['TF_FOLDER'] = os.environ.get('TF_FOLDER', '.game/survey')
from rc import *
print(lua("for _,e in pairs(S.find_entities_filtered{area={{100,-10},{240,130}}}) do e.destroy() end"))
R = jl("""
R={} local seen={} local q={}
local r=S.create_entity{name='straight-rail',position={171,61},direction=4,force=F}
local function off(l,o) return l and {l.position.x-o.x,l.position.y-o.y,l.direction} end
local function ask(e)
  local l=e.location local k='d'..l.direction if seen[k] then return end seen[k]=true
  local t={m={},sig_out=off(e.out_signal_location,l.position),sig_in=off(e.in_signal_location,l.position),alt_out=off(e.alternative_out_signal_location,l.position),alt_in=off(e.alternative_in_signal_location,l.position),px=l.position.x%2,py=l.position.y%2}
  local ex=e.get_rail_extensions('rail')
  for _,x in pairs(ex) do if x.name~='rail-ramp' then t.m[#t.m+1]={n=x.name,dx=x.position.x-l.position.x,dy=x.position.y-l.position.y,d=x.direction,gx=x.goal.position.x-l.position.x,gy=x.goal.position.y-l.position.y,gd=x.goal.direction} end end
  R[k]=t
  for _,x in pairs(ex) do if x.name~='rail-ramp' and not seen['d'..x.goal.direction] then
    local n=S.create_entity{name=x.name,position=x.position,direction=x.direction,force=F}
    if n then for _,d in pairs{0,1} do local e2=n.get_rail_end(d) if e2.location.direction==x.goal.direction then ask(e2) end end end end end
end
ask(r.get_rail_end(0)) ask(r.get_rail_end(1))
""")
for k in sorted(R, key=lambda k: int(k[1:])): print(k, R[k])
json.dump(R, open(os.path.join(HERE, "railtable.json"), "w"))
