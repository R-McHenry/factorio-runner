from hall import *; from g import *
g = main()
for b in [(-25,-4,-25,-1),(-25,1,-25,4),(-23,-2,-23,-1),(-21,-2,-21,-1),(-23,1,-23,2),(-21,1,-21,2)]: print(decon(g,*b))
run(g,.7); lay(g, line(0, n=12)); run(g,.8)
# copper: the mine south, its ore north on x=-39, line on y=12
L = line(12, n=12, ore_from_west=False)
L.path([(-39,83),(-39,10),(-38,10)], last=E); L.ents.pop(); 
L.at('underground-belt', -38, 10, d=E, type='input') if (-38,10) not in L.occ else None
print(L.clash)
