"""The unresearched technologies that lead to a goal, in an order that can be queued, with their cost"""
from bp import *
def path(*goals):
    T = jl("R={} for n,t in pairs(F.technologies) do local p={} for k in pairs(t.prerequisites) do p[#p+1]=k end local i={} for _,q in pairs(t.research_unit_ingredients) do i[#i+1]=q.name end R[n]={t.researched,p,t.research_unit_count,t.research_unit_energy/60,i,t.prototype.research_trigger and t.prototype.research_trigger.type or ''} end")
    out = []
    def go(n):
        if T[n][0] or n in out: return
        for p in (T[n][1] or []): go(p)
        out.append(n)
    for g in goals: go(g)
    return [(n, T[n][2], T[n][3], [i.split("-")[0] for i in (T[n][4] or [])], T[n][5]) for n in out]
if __name__ == "__main__":
    import sys
    for r in path(*sys.argv[1:]): print(r)
