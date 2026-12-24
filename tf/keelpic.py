from s29_keel_flight import *
def pic(x0=-13,y0=-10,x1=13,y1=18):
    r=jl(PL+f"R={{}} for _,e in pairs(s.find_entities_filtered{{}}) do local b=e.bounding_box R[#R+1]={{b.left_top.x,b.left_top.y,b.right_bottom.x,b.right_bottom.y,e.name=='entity-ghost' and 'g' or e.name=='tile-ghost' and '-' or e.name:sub(1,1)}} end")
    t=jl(PL+f"R={{}} for _,e in pairs(s.find_tiles_filtered{{name='space-platform-foundation'}}) do R[#R+1]={{e.position.x,e.position.y}} end")
    g=[[" "]*(x1-x0) for _ in range(y1-y0)]
    for x,y in t:
        if x0<=x<x1 and y0<=y<y1: g[int(y-y0)][int(x-x0)]="."
    for a,b,c,d,n in r:
        for y in range(math.floor(b+.1),math.ceil(d-.1)):
            for x in range(math.floor(a+.1),math.ceil(c-.1)):
                if x0<=x<x1 and y0<=y<y1: g[y-y0][x-x0]=n
    for i,l in enumerate(g): print(f"{i+y0:4}","".join(l))
