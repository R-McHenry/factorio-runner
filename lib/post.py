"""python challenge/lib/post.py X,Y,N ... : groups of N turrets near those places, magazines with them"""
from g import *; from cluster import *; import ammo, sys
def posts(g, P, mags=12):
    n=have(g,'piercing-rounds-magazine','firearm-magazine','gun-turret'); ammo.AMMO[0]='piercing-rounds-magazine' if n[0]>400 else 'firearm-magazine'
    S=stands(g); L=Layout()
    for x,y,k in P: L.merge(ammo.group(g,x,y,k,mags,S)); S=(S[0],S[1]|set(L.occ))
    return n,L.clash[:3],L.paste(g)
if __name__=='__main__': print(posts(main(),[tuple(map(int,a.split(','))) for a in sys.argv[1:]]))
