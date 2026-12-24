"""The kit's reactor as a 20 MW plant by the lake, and a second roboport."""
from g import *; from bp import *
def make():
    L = Layout()
    L.at('nuclear-reactor', 28, 12, 5, 5, control_behavior=dict(read_temperature=True, temperature_signal=dict(type='virtual', name='signal-T')))
    for x, y in [(28,17),(28,18),(28,19),(29,19),(30,19),(31,19),(32,17),(32,18),(32,19)]: L.at('heat-pipe', x, y)
    L.at('pipe', 30, 20)
    for x in (27, 31):
        L.at('heat-exchanger', x, 20, 3, 2, 8)
        for y in (22, 27): L.at('steam-turbine', x, y, 3, 5, 8)
    r = L.ents[0]['entity_number']
    i = L.at('inserter', 27, 14, d=W, control_behavior=dict(circuit_enabled=True, circuit_condition=dict(first_signal=dict(type='virtual', name='signal-T'), constant=650, comparator='<')))
    L.wires.append([r, 1, i['entity_number'], 1])
    L.at('requester-chest', 26, 14, request_filters=dict(sections=[dict(index=1, filters=[dict(index=1, name='uranium-fuel-cell', quality='normal', comparator='=', count=1)])]))
    L.at('offshore-pump', 58, 16, d=E)
    L.path([(57,16),(40,16),(40,20),(34,20)], 'pipe')
    for e in L.ents:
        if e['name'] == 'pipe': e.pop('direction', None)
    L.at('roboport', 6, 38, 4, 4)
    return L
if __name__ == '__main__':
    g = main(); L = make()
    new = poles(L, off=set(__import__('ground').water()), standing=[(21.5,17.5,'medium-electric-pole')])
    print(L.clash, L.unpowered, L.pole_parts, L.bill()); print(L.paste(g))
    run(g, 2); print(stock(g)); print(show(g, -20,-14,64,64,1))
