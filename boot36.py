LIB=True; exec(open('boot34.py').read())
s=open('boot35.py').read(); exec(s[s.index("KEYS="):s.index("patch(); info")]); exec(s[s.index("def feed"):s.index("if g.lua(f\"local n=0")])
shop.fetch({'processing-unit':700,'low-density-structure':700})
st.st=Study(g,['space-platform-thruster','planet-discovery-vulcanus'],('automation','logistic','chemical','space')); st.st()
o=Orbit(g,SH); k=0
while True:
    h=o.hold(); n=len(W.floor-o.floor())-h.get('space-platform-foundation',0)
    if n<=0: break
    m=min(50,n); a=g.stock().get('space-platform-foundation',0)
    if a<m: shop.fetch({'steel-plate':(m-a)*20}); shop.make({'space-platform-foundation':m},idle=st,limit=2400)
    m=min(m,g.stock().get('space-platform-foundation',0))
    if not m: g.say('no floor made',{i:g.stock().get(i,0) for i in KEYS}); g.run(300); st(); continue
    rocket({'space-platform-foundation':m}); k+=1; g.say('floor left',n-m,{i:g.stock().get(i,0) for i in KEYS})
    if k%2==0: patch(); g.save('b36'+'abcdefgh'[k//2-1])
g.save('b36')
