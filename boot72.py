# from b70: seven turrets of the given-up northern field go up to the ship, nothing else moves meanwhile
LIB3=True; s_=open('boot65.py').read(); exec(s_[:s_.index("g.lua(\"for _,e in pairs(s.find_entities_filtered{name='assembling-machine-1'")])
st.rounds=lambda *a,**k:None; EXTRA={}
g.lua("for _,e in pairs(s.find_entities_filtered{type='entity-ghost',force=f}) do e.destroy() end for _,p in pairs(s.find_entities_filtered{type='item-request-proxy'}) do p.destroy() end")
g.say('guns down',g.lua("local n=0 for _,e in pairs(s.find_entities_filtered{name='gun-turret',force=f,area={{-40,-270},{110,-160}}}) do e.order_deconstruction(f) n=n+1 end rcon.print(n)"))
for _ in range(40):
    g.run(10)
    if g.stock().get('gun-turret',0)>=7: break
g.say('in store',g.stock().get('gun-turret'),si.ready(),need()); n=need(); si.wait(stoke,900); si.fill(n,None,400) and si.send(SH); o.build(W); o.wire(W)
for _ in range(20):
    g.run(10); st()
    if not need() and not g.ghosts(o.surf): break
g.say(need(),g.ghosts(o.surf),aboard()); g.save('b72')
