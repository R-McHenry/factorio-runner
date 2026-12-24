LIB=True; exec(open('boot34.py').read())
st.st=Study(g,['planet-discovery-vulcanus','planet-discovery-fulgora','planet-discovery-gleba'],('automation','logistic','chemical','space'))
raise_stage(g,shop,'coalplant',w,st,wait=900); g.run(120); info(g.status((98,36,128,66))); g.save('b38')
