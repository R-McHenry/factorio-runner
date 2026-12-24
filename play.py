"""play.py GAME HOURS: let time run, keep the research queue filled from RESEARCH, a line every half hour of game time, a save every five hours.
Stops early when /tmp/stop_GAME exists (so a next step can be laid in)."""
import sys, os; sys.path.insert(0, 'challenge/lib')
from brain import *
RESEARCH = """bulk-inserter logistic-robotics low-density-structure rocket-fuel battery rocket-silo inserter-capacity-bonus-1 inserter-capacity-bonus-2 mining-productivity-1 research-speed-3
research-speed-4 mining-productivity-2 speed-module-2 productivity-module-2 utility-science-pack electric-energy-accumulators electric-energy-distribution-1 landfill""".split()
KEYS = "iron-ore copper-ore coal stone iron-plate copper-plate steel-plate electronic-circuit advanced-circuit engine-unit plastic-bar sulfur pipe solid-fuel automation-science-pack logistic-science-pack chemical-science-pack production-science-pack".split()
def fill(g, names):
    g.lua("if #F.research_queue<5 then for _,n in pairs{" + ",".join(f"'{n}'" for n in names if not n.startswith("space")) + "} do local t=F.technologies[n] if t and not t.researched and #F.research_queue<7 then local q=false for _,k in pairs(F.research_queue) do if k.name==n then q=true end end if not q then F.add_research(n) end end end end")
def play(g, hours, names=RESEARCH, step=1800, keys=KEYS):
    h = Hand(g); stop = f"/tmp/stop_{g.name}"; n = 0; was, flushed = '', 0
    if os.path.exists(stop): os.remove(stop)
    while n < hours*3600:
        fill(g, names); g.run(600); n += 600; f = foul(g)
        if f and was: purge(g); flushed += 1; print('FLUSHED', flushed, g.clock(), f[:120], flush=True); f = ''
        was = f
        if n % step == 0:
            st = h.stock(); print(g.clock(), ' '.join(f"{k.replace('-science-pack','').replace('electronic-circuit','ec')}={st.get(k,0)}" for k in keys), g.lua("rcon.print(F.current_research and F.current_research.name..' '..string.format('%.2f',F.research_progress) or 'NO RESEARCH')"), flush=True)
        if n % 18000 == 0: g.save("auto")
        if os.path.exists(stop): os.remove(stop); break
    g.save("auto"); print("ended", g.clock(), flush=True)
if __name__ == "__main__":
    g = Game(sys.argv[1]); h = Hand(g); h.request(-1, 27, {f"{k}-science-pack": 6 for k in ("automation", "logistic", "chemical", "production")}); play(g, float(sys.argv[2]))
