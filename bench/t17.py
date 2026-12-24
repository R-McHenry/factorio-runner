"""bench (free pastes, real stocks): GAME SAVE LIBDIR SECONDS: relay the blocks of LIBDIR's brain on a copy of the base, run, count what was made"""
import sys, time; lib=sys.argv[2]; sys.path.insert(0,'challenge/lib'); sys.path.insert(0,'challenge'); sys.path.insert(0,lib); import brain
import importlib; s=importlib.import_module('13_production'); from brain import *; import brain; print(brain.__file__)
g=Game(sys.argv[1]); h=Hand(g); learn(g); b=s.s9.whole(); o=sys.argv[4:] 
keep={c:{} for c in (0,5,10,20,25)}
import brain as B
real=g.paste; g.paste=lambda x,free=True: real(x,free=True); relay(g,b,everything=True); purge(g)
targets(g,10,rail=240,electric_furnace=6,productivity_module=6,production_science_pack=8); targets(g,25,steel_plate=150)
items='automation logistic chemical production'.split(); m0=[h.made(i+'-science-pack') for i in items]; t0=g.tick(); r0=g.lua("rcon.print(F.current_research.name..F.research_progress)")
work={}
for i in range(int(sys.argv[3])//5):
    g.run(5); r=g.lua("for _,n in pairs{{'assembling-machine-1',{-9.5,5.5}},{'assembling-machine-2',{-9.5,10.5}},{'lab',{2.5,27.5}}} do local e=S.find_entity(n[1],n[2]) rcon.print(e.name..' '..e.status) end")
    for l in r.split("\n"): n,x=l.split(); work[n]=work.get(n,0)+(x=='1')
print(sys.argv[2],{i:h.made(i+'-science-pack')-m for i,m in zip(items,m0)},"in",(g.tick()-t0)/3600,"min; working",{k:round(v/(i+1),2) for k,v in work.items()} if 0 else {k:round(v/(int(sys.argv[3])//5),2) for k,v in work.items()},r0,'->',g.lua("rcon.print(F.current_research.name..F.research_progress)"),'foul:',foul(g))
