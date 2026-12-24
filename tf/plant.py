"""Is the power plant joined to the base? nets() names the networks, their engines and extent."""
from bp import *
def nets_state():
    return jl("local t={} for _,e in pairs(S.find_entities_filtered{type='electric-pole',force=F}) do local k=tostring(e.electric_network_id) local q=t[k] or {n=0,x0=1e9,y0=1e9,x1=-1e9,y1=-1e9,st={}} q.n=q.n+1 q.x0=math.min(q.x0,e.position.x) q.y0=math.min(q.y0,e.position.y) q.x1=math.max(q.x1,e.position.x) q.y1=math.max(q.y1,e.position.y) t[k]=q end for _,e in pairs(S.find_entities_filtered{name='steam-engine'}) do local q=t[tostring(e.electric_network_id)] if q then local s=tostring(e.status) q.st[s]=(q.st[s] or 0)+1 end end R={} for k,q in pairs(t) do if q.n>8 or next(q.st) then R[k]=q end end")
def power_ok():
    """the home roboport has power"""
    return lua("local e=S.find_entities_filtered{name='roboport',position={134,30},radius=4}[1] or S.find_entities_filtered{name='roboport'}[1] P(e.status~=60 and e.energy>1e6)") == "true"
def line_ghosts():
    return jl("R={} for _,e in pairs(S.find_entities_filtered{name='entity-ghost',ghost_type='electric-pole'}) do R[#R+1]={e.ghost_name,e.position.x,e.position.y} end")
