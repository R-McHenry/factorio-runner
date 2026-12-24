"""Circuits by belt: a row of cable machines handing to circuit machines, on the third iron line and the copper line's end."""
from cluster import *; from g import *
g=main()
print(recipe(g,-5,50,'copper-cable',150), recipe(g,-2,31,'copper-cable',150))
def row(n=6):
    L=Layout()
    L.path([(-1,18),(-1,-34),(-4-3*n,-34)]); L.path([(-2,-12),(-2,-24),(-4-3*n,-24)])
    for i in range(n):
        x=-4-3*i-2
        L.at('assembling-machine-2',x,-32,3,3,recipe='copper-cable'); L.at('assembling-machine-2',x,-28,3,3,recipe='electronic-circuit')
        L.at('fast-inserter',x,-33,d=N); 
        for q in (0,1): L.at('fast-inserter',x+q,-29,d=N)
        L.at('fast-inserter',x,-25,d=S); L.at('long-handed-inserter',x+1,-25,d=N)
    L.belt(-3-3*n,-23,E,3*n)
    for x in (-10,-7,-4): L.at('fast-inserter',x,-22,d=N); L.at('passive-provider-chest',x,-21)
    return L
if __name__=='__main__':
    L=row(); print(L.clash)
    print(decon(g,-1,-12,-1,-4), decon(g,-2,-12,-2,-12), decon(g,-6,-4,-2,-3)); run(g,.4)
    print(evict(g,L)); lay(g,L); print(recipe(g,1,50,'fast-inserter',60)); ask(g,-2,50,iron_plate=30,iron_gear_wheel=10,electronic_circuit=20,copper_plate=20,copper_cable=10,inserter=10)
    for i in range(3): run(g,2); print(bridge(g),light(g),stock(g))
