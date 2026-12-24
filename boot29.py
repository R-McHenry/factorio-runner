import re; s=open('boot28.py').read()
s=s[:s.index("calm();")]+'''calm()
def two(): st(); g.lua("for _,e in pairs(s.find_entities_filtered{type='item-request-proxy',area={{-60,-260},{120,-160}}}) do e.destroy() end")
def push(turns,n=26,step=11):
    if int(g.lua("local e=s.find_entity('roboport',{14,-131}) rcon.print(e.logistic_network.all_construction_robots)"))<30: N_.settle(45)
    info('ready'); raid(g,B,(30,-126),n=n,idle=two,turns=turns,camp=False,keep=2,store=N_.stock,step=step); info('foes',len(foes(g,B)))
B=(28,-180,76,-125)
g.run(60); push(5); g.save('b29a')
'''
exec(compile(s,'boot29','exec'))
