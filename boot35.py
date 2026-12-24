LIB=True; exec(open('boot34.py').read())
st.st=Study(g,['space-platform-thruster','planet-discovery-vulcanus'],('automation','logistic','chemical','space')); st.st()
KEYS=('steel-plate','rocket-fuel','processing-unit','low-density-structure','electric-engine-unit','space-platform-foundation','uranium-fuel-cell')
patch(); info(g.queue(),{k:g.stock().get(k,0) for k in KEYS}); g.save('b35a')
def feed():
    """parts by hand into the silo's own store, where the works are slow"""
    a=si.lua("local v=si.get_inventory(defines.inventory.crafter_input) rcon.print(v.get_item_count('low-density-structure')..' '..v.get_item_count('processing-unit')..' '..v.get_item_count('rocket-fuel')..' '..si.rocket_parts..' '..#s.find_entities_filtered{type='item-request-proxy',position=si.position})").split(); return a
def stoke():
    st(); a=list(map(int,si.lua("local v=si.get_inventory(defines.inventory.crafter_input) rcon.print(v.get_item_count('low-density-structure')..' '..v.get_item_count('processing-unit')..' '..v.get_item_count('rocket-fuel')..' '..#s.find_entities_filtered{type='item-request-proxy',position=si.position})").split()))
    if a[3]: return
    S=g.stock()
    for i,n in zip(('low-density-structure','processing-unit','rocket-fuel'),a):
        if n<12 and S.get(i,0)>=20: g.carry(i,min(25,S[i]),si.x,si.y,inv='crafter_input',name='rocket-silo')
SH='Magpie'; W=ship(); 
def rocket(items,tiles=True):
    si.wait(stoke,1800) and si.fill(items,st) and si.send(SH); info(feed())
    if tiles: o.tiles(W)
if g.lua(f"local n=0 for _,p in pairs(f.platforms) do if p.name=='{SH}' then n=n+1 end end rcon.print(n)")=='0':
    shop.fetch({'steel-plate':1300,'processing-unit':30}); big('space-platform-starter-pack',{'space-platform-foundation':60,'steel-plate':20,'processing-unit':20})
    si.wait(st); si.fill({'space-platform-starter-pack':1},st); si.found(SH); g.save('b35')
o=Orbit(g,SH); info('ship',o.hold(),g.queue())
