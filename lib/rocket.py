"""The silo at the seed: robots bring its ingredients into its own slots, 10 parts' worth at a time (there is no requester chest to spare).  rocket.py [N]"""
from cluster import *; from g import *; import sys, json
def feed_silo(g, n=10):
    t=json.loads(g.lua("""local s=game.surfaces.nauvis local e=s.find_entities_filtered{name='rocket-silo'}[1] if not e then rcon.print('{}') return end
 local T={} for _,q in pairs{'processing-unit','low-density-structure','rocket-fuel'} do local h=0 for _,w in pairs(game.forces.player.logistic_networks.nauvis) do h=h+w.get_item_count(q) end T[q]={e.get_inventory(defines.inventory.crafter_input).get_item_count(q),h} end
 local k=0 for _,w in pairs(game.forces.player.logistic_networks.nauvis) do k=k+w.get_item_count('crusher')+w.get_item_count('asteroid-collector') end
 rcon.print(helpers.table_to_json{T=T,keep=k>=5 and 0 or 62,x=e.position.x,y=e.position.y,parts=e.rocket_parts,done=e.products_finished,p=e.item_request_proxy~=nil,st=e.status,i=defines.inventory.crafter_input,rs=e.rocket_silo_status})"""))
    if not t: return 'no silo'
    if not t['p']:
        it=[]
        for k,q in enumerate(('processing-unit','low-density-structure','rocket-fuel')):
            a,h=t['T'][q]; h=max(0,h-(t['keep'] if q[0]=='l' else 0)); w=min(n-a,h)
            if w>0: it.append(dict(id=dict(name=q),items=dict(in_inventory=[dict(inventory=t['i'],stack=k,count=w)])))
        if it: L=Layout(); L.add('rocket-silo',t['x'],t['y'],0,9,9,recipe='rocket-part',items=it); L.paste(g)
    return f"silo: parts {t['parts']} status {t['rs']}/{t['st']} waiting {t['p']} has/stock {t['T']}"
if __name__=='__main__': print(feed_silo(main(), int(sys.argv[1]) if len(sys.argv)>1 else 20))
