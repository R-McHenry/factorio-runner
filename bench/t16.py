"""bench (free): the plant's shared pipe, tick by tick, from clean pipes; prints the sums at each change of recipe and the worst fill"""
import sys; sys.path.insert(0,'challenge/lib'); sys.path.insert(0,'challenge')
import importlib; s=importlib.import_module('12_relief'); from brain import *
g=Game('b2'); learn(g); b=s.s11.s9.whole(); g.paste(b,free=True); tidy(g,b); targets(g,0,solid_fuel=40000); g.run(5)
# clean: the pipe, the door and the valve pumps anew, with everything wired
g.lua("for _,e in pairs(S.find_entities_filtered{name={'pipe','pump'},area={{1.1,-8.9},{1.9,-2.1}}}) do e.clear_fluid_inside() end")
snap="""local e=S.find_entity('chemical-plant',{.5,-.5}) local r=e.get_recipe() local d=S.find_entity('pump',{1.5,-3}) local p=S.find_entity('pipe',{1.5,-4.5}) local f=function(t) local s='' for k,v in pairs(t) do s=s..k:sub(1,5)..math.floor(v+.5)..' ' end return s end local v='' for _,y in pairs{-4.5,-6.5,-8.5} do local q=S.find_entity('pump',{3,y}) v=v..f(q.get_fluid_contents())..(q.status==1 and 'OPEN ' or '') end
rcon.print((r and r.name:gsub('solid%-fuel%-from','sf') or 'nil')..' m:'..f(e.get_fluid_contents())..'| door:'..f(d.get_fluid_contents())..'| pipe:'..f(p.get_fluid_contents())..'| valves '..v)"""
last=None; o=[]
for i in range(int(sys.argv[1])):
    g.lua("game.tick_paused=true game.speed=1000 game.ticks_to_run=1")
    while int(g.lua("rcon.print(game.ticks_to_run)")): pass
    r=g.lua(snap)
    if r!=last: o.append(f"{i} {r}"); last=r
open('/tmp/t16.txt','w').write("\n".join(o)); print(len(o))
