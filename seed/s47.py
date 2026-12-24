"""Water for the acid plant of block (0,-1): a pump on the lake north-west of the steam plant, a pipe to the block's inlet at local (5,15)."""
from s42 import *
from grid import vx, hy
if __name__=='__main__':
    g=main(); P,C=stands(g); L=Layout(); s=Line(L,C)
    bx,by=vx(0)+4,hy(-1)+15                       # the cell west of the block's own first pipe
    w=json.loads(g.lua("""local s=game.surfaces.nauvis local o={} for x=50,130 do for y=-60,-5 do local t=s.get_tile(x,y) if t.name:find('water') and not s.get_tile(x,y-1).name:find('water') and not s.get_tile(x-1,y-1).name:find('water') and not s.get_tile(x+1,y-1).name:find('water') and s.get_tile(x-1,y).name:find('water') and s.get_tile(x+1,y).name:find('water') and s.get_tile(x,y+1).name:find('water') then if s.can_place_entity{name='offshore-pump',position={x+.5,y-.5},direction=0,force='player'} then o[#o+1]={x,y,0} end end end end rcon.print(#o>0 and helpers.table_to_json(o) or '[]')"""))
    print('shores',w[:12])
    if 'go' not in sys.argv and len(sys.argv)<2: sys.exit()
