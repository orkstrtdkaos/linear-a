# STALE since 2026-12-08: index.html has been edited directly (sim direction/launch fixes, Kupanu chapters).
# Don't run this build until app.js and blocks.json are brought up to date from index.html, or it will undo those edits.
# Rebuild index.html from template.html + app.js + the data blocks (blocks.json, extracted from the v1 page).
import json,os
d=os.path.dirname(os.path.abspath(__file__))
b=json.load(open(os.path.join(d,'blocks.json')));t=open(os.path.join(d,'template.html')).read();a=open(os.path.join(d,'app.js')).read()
a="const FOOT="+json.dumps(b['FOOT'])+";\n"+a
for k in ['IMG','DATA','RINGS','DIGS','LR','NB','SIM']: t=t.replace('/*@@'+k+'@@*/',b[k])
open(os.path.join(d,'..','index.html'),'w').write(t.replace('/*@@APP@@*/',a))
