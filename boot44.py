LIB3=True; exec(open('boot45.py').read())
s=open('boot35.py').read(); exec(s[s.index("KEYS="):s.index("patch(); info")]); exec(s[s.index("def feed"):s.index("if g.lua(f\"local n=0")])
g.lua("local e=s.find_entities_filtered{name='splitter',position={60.5,51}}[1] e.splitter_output_priority='left' rcon.print('coal first')")
g.lua("local e=s.find_entity('inserter',{27.5,-48.5}) if e then e.order_deconstruction(f) end for _,p in pairs(s.find_entities_filtered{type='item-request-proxy',area={{0,-8},{14,6}}}) do p.destroy() end"); g.run(120)
shop.fetch({'processing-unit':700,'low-density-structure':700})
st.st=Study(g,['planet-discovery-vulcanus','laser-shooting-speed-1'],('automation','logistic','chemical','space')); st.st()
LIB2=True; t=open('boot37.py').read(); exec(t[t.index('from lasers'):t.index('st.st=Study')]); exec(t[t.index('def back'):t.index('if not globals')])
POSTS=[(120,-44,1),(146,-44,1),(168,-44,1),(192,-40,1),(222,-32,1),(246,-26,1),(84,-44,1),(262,-62,1),(252,42,1),(222,48,1),(-1,-74,1),(17,-62,1),(142,74,2),(150,72,1),(126,66,1),(-3,-49,1),(170,52,1),(110,86,1),(76,92,2),(50,96,1),(-66,20,2),(-68,58,2),(-44,-14,1),(286,-80,2),(318,-54,2),(262,-62,1),(28,-92,1),(-56,82,1),(-30,98,1),(112,-38,1),(160,-38,1),(262,-38,1),(222,48,1),(252,42,1),(255,16,1),(195,38,1),(60,-42,1),(-2,-150,1),(100,96,1)]
def posts(n):
    '''the next n posts that have no lasers yet get theirs'''
    done=0
    for x,y,k_ in POSTS:
        if done>=n: break
        if int(g.lua(f"rcon.print(#s.find_entities_filtered{{name='laser-turret',force=f,position={{{x},{y}}},radius=9}})"))>=3*k_: continue
        if g.stock().get('laser-turret',0)<4: return
        guard([(x,y,k_)]); done+=1
W=ship(); o=Orbit(g,SH); k=0; g.lua("for _,e in pairs(s.find_entities_filtered{name='chemical-plant',force=f}) do local r=e.get_recipe() if r and r.name=='plastic-bar' then e.order_deconstruction(f) end end for _,e in pairs(s.find_entities_filtered{type='entity-ghost',ghost_name='laser-turret',area={{50,-270},{110,-225}}}) do e.destroy() end"); os.environ.get('MOVE') and (g.say('moved',back(-30,-82,24,-20)+back(-8,-200,20,-186)), g.run(90), shop.make({'small-electric-pole':50},idle=st,limit=200), posts(5)); patch(); g.say('island',isle_wires(g)); os.environ.get('ROB') and more_robots(g,shop,int(os.environ['ROB']),st); g.run(1)
W=ship()
while True:
    patch(); h=o.hold(); n=len(W.floor-o.floor())-h.get('space-platform-foundation',0)
    if n<=0: break
    iw=isle_wires(g)
    m=min(50,n); a=g.stock().get('space-platform-foundation',0)
    if a<m: shop.fetch({'steel-plate':(m-a)*20}); shop.make({'space-platform-foundation':m,'piercing-rounds-magazine':200,'firearm-magazine':300},idle=stoke,limit=500)
    m=min(m,g.stock().get('space-platform-foundation',0))
    if not m: g.say('no floor made',{i:g.stock().get(i,0) for i in KEYS}); g.run(300); st(); continue
    rocket({'space-platform-foundation':m}); k+=1; g.say('floor left',n-m,{i:g.stock().get(i,0) for i in KEYS})
    patch(); g.stock().get('laser-turret',0)>=4 and posts(3); info(arms()[:200])
    g.save('b44'+'abcdefghij'[k%5])
g.save('b44')
