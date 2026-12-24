"""A steel line east of the hall: the plates line 0 has left over, coal of its own from the coal field's north edge."""
from hall import *; from g import *
def mirror(L, M):
    for e in L.ents:
        e['position']['x'] = M - e['position']['x']; d = e.get('direction', 0)
        if d in (4, 12): e['direction'] = 16 - d
    L.occ = {(int(M)-1-x, y): n for (x, y), n in L.occ.items()}; return L
def make():
    L = mirror(line(-1, split=False, ore_from_west=False), 2)
    L.path([(35,-3),(35,-2)], last=S)
    L.at('underground-belt', -2, 0, d=E, type='input'); L.at('underground-belt', 0, 0, d=E, type='output')
    L.path([(1,0),(1,-7),(35,-7),(35,-4)], last=S)
    L.path([(37,53),(37,23)], last=N); L.at('underground-belt',37,22,d=N,type='input'); L.at('underground-belt',37,18,d=N,type='output'); L.path([(37,17),(37,2)], last=N)
    L.at('electric-mining-drill',34,51,3,3,E); L.at('electric-mining-drill',38,51,3,3,W)
    return L
if __name__ == '__main__':
    g = main(); L = make(); print(L.clash[:5]); 
    print(decon(g,-2,0,-2,0)); run(g,.3); print(evict(g,L)); lay(g,L)
    for i in range(3): run(g,2); print(bridge(g),light(g),ghosts(g))
    print(stock(g))
