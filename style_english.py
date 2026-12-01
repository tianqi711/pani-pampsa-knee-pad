import json,re,struct,zipfile
from collections import Counter
from pathlib import Path
p=Path(__file__).parent
colors={'horizontal':[.08,.65,.72,1],'xshape':[.93,.38,.16,1],'patellar':[.52,.33,.79,1]}
def category(name):
 if name.startswith('Horizontal'):return 'horizontal'
 if name.startswith('Curved patellar'):return 'patellar'
 if name.startswith(('Diagonal','X wrap')):return 'xshape'
data=json.loads((p/'presentation_meshes.json').read_text())
for m in data:
 g=category(m['name'])
 if g:m['group']=g;m['color']=colors[g]
 for f in ('p','n'):m[f]=[[round(v,5) for v in q] for q in m[f]]
s=(p/'knee_presentation.html').read_text()
s=re.sub(r'const data=.*?,c=document',lambda _: 'const data='+json.dumps(data,separators=(',',':'))+',c=document',s,count=1,flags=re.S)
ui='''<div id="ui"><h2>PANI–PAMPSA</h2><div>Knee wrap concept</div><p><small>Drag to rotate · Scroll to zoom<br>Illustrative geometry · Not a clinical specification</small></p><label><input type="checkbox" data-g="leg" checked> Leg</label><label><input type="checkbox" data-g="polymer" checked> Polymer strips</label><label><input type="checkbox" data-g="gauze" checked> Gauze pad</label><hr><label><input type="checkbox" data-g="horizontal" checked> <i style="background:#14a6b8"></i> Horizontal wrap</label><label><input type="checkbox" data-g="xshape" checked> <i style="background:#ed6129"></i> X-shaped wrap</label><label><input type="checkbox" data-g="patellar" checked> <i style="background:#8554c9"></i> Patellar taping</label><label>Exploded view <input id="explode" type="range" min="0" max="65" value="0"></label><button id="reset">Front</button> <button id="back">Back</button> <button id="spin">Auto-rotate</button><p><small>Hide the horizontal wrap to reveal the X-shaped and patellar tapes.</small></p></div><script>'''
s=re.sub(r'<div id="ui">.*?</div><script>',lambda _:ui,s,count=1,flags=re.S)
s=s.replace('leg:true,polymer:true,gauze:true,tape:true,horizontal:true','leg:true,polymer:true,gauze:true,xshape:true,patellar:true,horizontal:true')
s=s.replace('leg:0,polymer:1,gauze:2,tape:3,horizontal:4','leg:0,polymer:1,gauze:2,patellar:3,xshape:4,horizontal:5')
s=s.replace('</style>','i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:5px;vertical-align:middle}hr{border:0;border-top:1px solid #dde3eb;margin:14px 0}</style>')
assert not re.search(r'[\u4e00-\u9fff]',s)
(p/'knee_presentation.html').write_text(s);(p/'knee_english.html').write_text(s)
# Recolor the actual portable GLB, preserving the exported geometry.
b=(p/'knee_presentation.glb').read_bytes();n=struct.unpack_from('<I',b,12)[0];doc=json.loads(b[20:20+n]);tail=b[20+n:]
indices={}
for g,color in colors.items():
 indices[g]=len(doc['materials']);doc['materials'].append({'name':g,'doubleSided':True,'pbrMetallicRoughness':{'baseColorFactor':color,'metallicFactor':0,'roughnessFactor':.8}})
for node in doc['nodes']:
 g=category(node.get('name',''))
 if g and 'mesh' in node:
  for prim in doc['meshes'][node['mesh']]['primitives']:prim['material']=indices[g]
j=json.dumps(doc,separators=(',',':')).encode();j+=b' '*((-len(j))%4)
out=struct.pack('<4sII',b'glTF',2,20+len(j)+len(tail))+struct.pack('<I4s',len(j),b'JSON')+j+tail
(p/'knee_english.glb').write_bytes(out)
with zipfile.ZipFile(p/'knee_english.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name in ('knee_english.html','knee_english.glb'):z.write(p/name,name)
print(Counter(m['group'] for m in data));print('English viewer and color-coded GLB ready.')
