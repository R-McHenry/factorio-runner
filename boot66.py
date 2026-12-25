# all robots on the rocket for ten minutes: two loads of plates, then the ship leaves
s_=open('boot65.py').read(); exec(s_[:s_.index("k=0\nwhile k<int(os.environ.get('TURNS','30'))")] if "k=0\nwhile k<int(os.environ.get('TURNS','30'))" in s_ else s_[:s_.index("while k<int(os")])
SV='b66'; EXTRA={'iron-plate':1700}; auto=Auto(); sent.clear(); old_=st.rounds; st.rounds=lambda *a,**k:None
g.lua("for _,e in pairs(s.find_entities_filtered{type='entity-ghost',force=f}) do e.destroy() end for _,p in pairs(s.find_entities_filtered{type='item-request-proxy'}) do p.destroy() end")
if g.stock().get('gun-turret',0)<1: shop.make({'gun-turret':1},idle=None,limit=60)
g.save('b66p'); T=g.tick/60; n=0
while g.tick/60-T<900:
    works(); 
    for _ in range(6): g.run(5); auto()
    n+=1
    if n%4==0: info(aboard(),dict(sent),need(),auto.c,si.cargo())
    if n%6==5: old_()
    if not need() and sent['iron-plate']>=1500: break
info('done',aboard(),dict(sent)); g.save('b66')
