LIB=True; exec(open('boot34.py').read())
t=open('boot37.py').read(); exec(t[t.index('from lasers'):t.index('st.st=Study')]); exec(t[t.index('def back'):t.index('if not globals')])
t=open('boot36.py').read(); exec(t[t.index('POSTS='):t.index('def posts')])
st.st=Study(g,['planet-discovery-vulcanus','planet-discovery-fulgora','planet-discovery-gleba'],('automation','logistic','chemical','space')); st.st()
MORE=[(-66,37,1),(196,-20,1),(224,-20,1),(250,-8,1),(12,-44,1),(36,-44,1),(84,-38,1),(132,-38,1),(300,-80,2),(308,-60,1),(310,-42,1),(288,-28,1),(20,92,1),(-2,96,1),(60,-68,1),(6,-196,1)]
def free(): g.lua("for _,p in pairs(s.find_entities_filtered{type='entity-ghost',ghost_name='gun-turret'}) do p.destroy() end for _,p in pairs(s.find_entities_filtered{type='item-request-proxy',area={{0,-8},{14,6}}}) do p.destroy() end")
def bare(P): return [(x,y,k) for x,y,k in P if int(g.lua(f"rcon.print(#s.find_entities_filtered{{name='laser-turret',force=f,position={{{x},{y}}},radius=9}})"))<3*k]
if __name__=='__main__' and not globals().get('LIB4'):
    free(); old=wet(Shop(g,BENCH[:7]),WETP); old.pull=PULL; os.environ.get('W') or (guard([(142,74,2),(150,72,1),(126,66,1)]), raise_stage(g,old,'shop2',w,st,wait=400), g.save('b40w')); info('workshop')
    free(); raise_stage(g,shop,'coalplant',w,st,wait=700); g.lua("local e=s.find_entity('inserter',{27.5,-48.5}) if e then e.order_deconstruction(f) end"); g.run(60); info('coal'); g.save('b40a')
    guard(bare(POSTS)[:5]); more_robots(g,shop,60,st); patch(); info('robots'); g.save('b40b')
    while True:
        P=bare(POSTS+MORE); g.say('bare posts',len(P))
        if not P: break
        free(); a=g.stock().get('laser-turret',0); n=min(48,4*sum(k for _,_,k in P)); shop.make({'laser-turret':max(n,8),'small-electric-pole':60},idle=st,limit=1500)
        guard(P[:12]); patch(); info('posts',len(bare(POSTS+MORE))); g.save('b40c')
        if g.stock().get('laser-turret',0)==0 and a==0 and len(bare(POSTS+MORE))==len(P): break
    g.save('b40')
