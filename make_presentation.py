import json,re,struct,zipfile
from pathlib import Path
p=Path(__file__).parent
s=(p/'viewer.html').read_text();data=json.loads((p/'presentation_meshes.json').read_text())
# Round coordinates to keep the stand-alone viewer compact.
for m in data:
 for field in ('p','n'):m[field]=[[round(v,5) for v in q] for q in m[field]]
s=re.sub(r'const data=.*?,c=document',lambda _: 'const data='+json.dumps(data,separators=(',',':'))+',c=document',s,count=1,flags=re.S)
s=s.replace('Knee concept · 分层概念模型','Knee wrap · 交互展示版')
s=s.replace('<label>分层展开', '<label><input type="checkbox" data-g="horizontal" checked> 横向包裹 / Horizontal wrap</label><label>分层展开')
s=s.replace('leg:true,polymer:true,gauze:true,tape:true','leg:true,polymer:true,gauze:true,tape:true,horizontal:true')
s=s.replace('leg:0,polymer:1,gauze:2,tape:3','leg:0,polymer:1,gauze:2,tape:3,horizontal:4')
s=s.replace('let sx=scale/Math.min(c.width,c.height)*2,sy=sx*c.width/c.height','let sx=scale/c.width*2*devicePixelRatio,sy=scale/c.height*2*devicePixelRatio')
s=s.replace('c.width=innerWidth*devicePixelRatio;c.height=innerHeight*devicePixelRatio;', 'if(c.width!==Math.round(innerWidth*devicePixelRatio)||c.height!==Math.round(innerHeight*devicePixelRatio)){c.width=innerWidth*devicePixelRatio;c.height=innerHeight*devicePixelRatio;}')
s=s.replace('<button id="reset">重置视角</button>','<button id="reset">正面</button> <button id="back">背面</button> <button id="spin">自动旋转</button><p><small>取消勾选横向包裹，可展示内部 X 形结构。</small></p>')
s=s.replace('function draw(){','let spinning=false;document.getElementById("spin").onclick=()=>spinning=!spinning;document.getElementById("back").onclick=()=>{yaw=Math.PI;pitch=0};function draw(){if(spinning)yaw+=.006;')
s=s.replace('padding:22px;', 'padding:22px;box-shadow:0 8px 32px #18294414;')
s=s.replace('</style>','@media(max-width:700px){#ui{top:8px;left:8px;padding:12px;font-size:12px;max-width:180px}h2{font-size:17px}label{margin:7px 0}}</style>')
(p/'knee_presentation.html').write_text(s)
b=(p/'knee_presentation.glb').read_bytes();assert struct.unpack_from('<4sII',b)==(b'glTF',2,len(b))
assert len(data)==48, len(data)
with zipfile.ZipFile(p/'knee_presentation.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name in ['knee_presentation.html','knee_presentation.glb']:z.write(p/name,name)
print('Validated GLB header. Viewer includes',len(data),'components. Created HTML and ZIP.')
