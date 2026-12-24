"""The landing pad by the silo: it asks the platform for space packs; robots take them from it to the labs (`lib/milpacks.py`)."""
from cluster import *; from g import *; import sys
g=main(); P,C=stands(g); X,Y=map(int,sys.argv[1].split(','))
L=Layout(); L.at('cargo-landing-pad',X,Y,8,8); print('on',[c for c in L.occ if c in C][:3],L.clash)
if 'go' in sys.argv: print(L.paste(g))
if 'ask' in sys.argv: print(g.lua("""local e=game.surfaces.nauvis.find_entities_filtered{name='cargo-landing-pad'}[1] if not e then rcon.print('no pad yet') return end local p=e.get_logistic_point(defines.logistic_member_index.cargo_landing_pad_requester) p=p or e.get_requester_point() local s=p.get_section(1) or p.add_section() s.set_slot(1,{value={type='item',name='space-science-pack',quality='normal',comparator='='},min=2000}) rcon.print('asked '..serpent.line(s.filters))"""))
