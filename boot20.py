"""The station: its pack, its floor, its machines, six rockets loaded by construction robots."""
import base; from base import *; from bench import *; from launch import *; from repair import mend
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st()
si=Silo(g,SILO[0]+4,SILO[1]+4)
shop.fetch({'steel-plate':1700,'processing-unit':80,'low-density-structure':140})
shop.make({'space-platform-foundation':60},idle=st,limit=3600)
x,y=BIG[0]; g.recipe(x+1,y+1,'space-platform-starter-pack'); load(g,x-2,y+1,{'space-platform-foundation':60,'steel-plate':20,'processing-unit':20},st)
for _ in range(60):
    g.run(5)
    if g.stock().get('space-platform-starter-pack'): break
g.say('pack',g.stock().get('space-platform-starter-pack'))
si.wait(st); si.fill({'space-platform-starter-pack':1},st); si.found('Alder'); g.save('b20')
o=Orbit(g,'Alder'); W=station(); B=bill(W,o.floor()); B['space-platform-foundation']-=o.hold().get('space-platform-foundation',0); g.say('station wants',dict(B))
n=B['space-platform-foundation']; k=0
while n>0:
    m=min(50,n); n-=m; shop.fetch({'steel-plate':m*20}); shop.make({'space-platform-foundation':m},idle=st,limit=3600); si.wait(st); si.fill({'space-platform-foundation':m},st); si.send('Alder'); k+=1
    if k==1: o.tiles(W)
o.tiles(W)
P=[{i:B[i] for i in ('solar-panel','medium-electric-pole','inserter','electric-furnace','assembling-machine-2')},{i:B[i] for i in ('asteroid-collector','crusher')}]
for p in P:
    shop.fetch({'steel-plate':300,'processing-unit':30,'low-density-structure':140,'engine-unit':60,'advanced-circuit':20}); shop.make(p,idle=st,limit=3600); si.wait(st); si.fill(p,st); si.send('Alder')
    o.tiles(W); g.say('ghosts refused',o.build(W),'wired',o.wire(W))
for _ in range(20):
    g.run(30); st()
    if not g.ghosts(o.surf): break
o.wire(W); g.say('station',g.ghosts(o.surf),o.hold(),g.status(surface=o.surf)); g.save('b21')
