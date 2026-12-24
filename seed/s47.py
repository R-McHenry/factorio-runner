"""Water for the acid plant of block (0,-1): a pump on the lake north-west of the steam plant, a pipe to the block's inlet at local (5,15)."""
from s42 import *
from grid import vx, hy
if __name__=='__main__':
    g=main(); P,C=stands(g); L=Layout(); s=Line(L,C)
    bx,by=vx(0)+4,hy(-1)+15                       # the cell west of the block's own first pipe
    w=json.loads(g.lua("""local s=game.surfaces.nauvis local o={} for _,p in pairs{{75,-32},{76,-32},{82,-26},{83,-26},{69,-25},{70,-25}} do for k=-2,1 do if s.can_place_entity{name='offshore-pump',position={p[1]+.5,p[2]+k+.5},direction=8,force='player'} then o[#o+1]={p[1],p[2]+k} end end end rcon.print(#o>0 and helpers.table_to_json(o) or '[]')"""))
    print('shores',w); x,y=w[1]; L.at('offshore-pump',x,y,d=S)
    Q=[(x,y-1),(x,by),(bx,by)]
    for q in Q: L.at('pipe',*q)
    s.run(Q[0],Q[1]); s.run(Q[1],Q[2])
    print('bad',s.bad,'on',[c for c in L.occ if c in C],L.clash[:3],L.bill())
    if 'go' in sys.argv: print(L.paste(g))
