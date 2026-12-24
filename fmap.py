from lib import *
G={}
for l in open('ground-fulgora.txt'):
    y=int(l[:4])
    for i,c in enumerate(l[5:].rstrip('\n')): G[-216+i,y]=c
N=["f_rods","f_yard","f_works","f_scrap","f_scrap2","f_makers","f_steam"]
for k,n in enumerate(N):
    l=read_layout('out/%s.fkp'%n)
    for e in l.entities.values():
        for c in l.cells(CAT,e): G[tuple(c)]= 'P' if 'pole' in e.name else 'rywsSmt'[k]
ys=[c[1] for c in G]; xs=[c[0] for c in G]
print(min(xs),max(xs))
for y in range(min(ys),max(ys)+1): print('%4d %s'%(y,''.join(G.get((x,y),' ') for x in range(-216,-110))))
