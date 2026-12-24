import base; from base import *; from bench import *; from repair import mend
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=Shop(g,BENCH[:7]); shop.pull=PULL; st=Study(g,BLUE+PATH,('automation','logistic','chemical'))
print(g.lua("rcon.print(serpent.line(f.get_kill_count_statistics('nauvis').output_counts))"))
raise_stage(g,shop,'port9b',w,st,parts=[e for e in w.stages['ports9'] if e['t']==(170,12) or e['x']>160]); g.run(20)
for _ in range(3): 
    if not mend(g,shop): break
ammo(g,shop,GUNS); g.run(60); ammo(g,shop,GUNS); g.say(g.robots(),g.check(w.ents,real=True)[:20],'lost',losses(g),g.queue())
g.save('b11')
