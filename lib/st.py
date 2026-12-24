"""st.py GAME: clock, stock, what is wrong, research"""
import sys; sys.path.insert(0,'challenge/lib')
from base import *
g=Game(sys.argv[1]); h=Hand(g); s=h.stock(); print(g.clock(), ' '.join(f"{k}={v}" for k,v in sorted(s.items()))); print(h.status()[:1800])
print(g.lua("rcon.print(F.current_research and F.current_research.name..' '..F.research_progress or 'no research') local n={} for k,t in pairs(F.technologies) do if t.researched then n[#n+1]=k end end rcon.print(#n..' known')"))
print(g.lua("""local st={} for k,v in pairs(defines.entity_status) do st[v]=k end for _,e in pairs(S.find_entities_filtered{type={'assembling-machine','furnace'},force=F}) do rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..tostring(e.get_recipe() and e.get_recipe().name)..' '..st[e.status]..' done='..e.products_finished) end"""))
