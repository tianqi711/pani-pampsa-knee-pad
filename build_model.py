import math, json, struct
from pathlib import Path

OUT = Path(__file__).parent
meshes = []
def radius(z):
    return 48 + 13*max(0,z)/180 + 9*math.exp(-((z+95)/65)**2) + 5*math.exp(-(z/40)**2)
def surface(x,z,offset=0):
    r=radius(z)
    return [x, math.sqrt(max(1,r*r-x*x))*.84 + 7*math.exp(-(x/30)**2-(z/32)**2)+offset,z]
def mesh(name, verts, faces, color, group):
    normals=[[0.,0.,0.] for _ in verts]
    for a,b,c in faces:
        u=[verts[b][i]-verts[a][i] for i in range(3)];v=[verts[c][i]-verts[a][i] for i in range(3)]
        n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
        for j in (a,b,c):
            for i in range(3): normals[j][i]+=n[i]
    for n in normals:
        length=math.sqrt(sum(a*a for a in n)) or 1
        for i in range(3): n[i]/=length
    meshes.append(dict(name=name,p=verts,n=normals,f=faces,color=color,group=group))
skin=[.69,.43,.29,1]; green=[.06,.25,.13,1]; white=[.88,.87,.80,1]; navy=[.025,.055,.13,1]
verts=[];faces=[];N=80;M=90
for j in range(M+1):
    z=-180+360*j/M;r=radius(z)
    for i in range(N):
        t=i*2*math.pi/N;x=r*math.sin(t);y=.84*r*math.cos(t)
        if y>0:y+=7*math.exp(-(x/30)**2-(z/32)**2)
        verts.append([x,y,z])
for j in range(M):
    for i in range(N):
        a=j*N+i;b=j*N+(i+1)%N;c=b+N;d=a+N
        faces.extend([(a,d,b),(b,d,c)])
for j in (0,M):
    center=len(verts);verts.append([0,0,-180 if j==0 else 180])
    for i in range(N):
        a=j*N+i;b=j*N+(i+1)%N
        faces.append((center,b,a) if j==M else (center,a,b))
mesh('Leg anatomical proxy',verts,faces,skin,'leg')

def ribbon(name,path,width,offset,color,group,steps=70):
    # Closed conforming strip with rounded ends and visible thickness.
    V=[]; F=[]; across=10
    for side in range(2):
        for j in range(steps+1):
            t=j/steps;x,z=path(t);e=.0001
            x1,z1=path(max(0,t-e));x2,z2=path(min(1,t+e));dx=x2-x1;dz=z2-z1;l=math.hypot(dx,dz) or 1
            cap=min(1,math.sqrt(max(.02,1-((max(0,.06-t,t-.94))/.06)**2)))
            for k in range(across+1):
                w=(k/across-.5)*width*cap
                V.append(surface(x-dz/l*w,z+dx/l*w,offset+side*.9))
    size=(steps+1)*(across+1)
    for s in range(2):
        for j in range(steps):
            for k in range(across):
                a=s*size+j*(across+1)+k;b=a+1;c=a+across+1;d=c+1
                F.extend([(a,b,c),(b,d,c)] if s else [(a,c,b),(b,c,d)])
    for j in range(steps):
        for k in (0,across):
            a=j*(across+1)+k;b=a+across+1
            F.extend([(a,b,a+size),(b,b+size,a+size)])
    for j in (0,steps):
        for k in range(across):
            a=j*(across+1)+k;b=a+1
            F.extend([(a,a+size,b),(b,a+size,b+size)])
    mesh(name,V,F,color,group)
def line(a,b):return lambda t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
for i,(a,b) in enumerate([((-32,27),(-20,39)),((20,39),(32,27)),((-34,-21),(-23,-35)),((-10,-40),(10,-40)),((23,-35),(34,-21))]):
    ribbon('PANI PAMPSA strip %d'%(i+1),line(a,b),9,1.1,green,'polymer',25)
# Dense continuous gauze pad, with subtly raised woven lines.
ribbon('Gauze pad',line((0,-49),(0,49)),82,3,white,'gauze')
for z in range(-43,46,3):
    ribbon('Gauze weave',line((-38,z),(38,z)),.32,4.05,[.75,.75,.69,1],'gauze',25)
for sign in (-1,1):
    ribbon('Curved patellar tape '+str(sign),lambda t,s=sign:(s*(29+11*math.sin(math.pi*t)),47-94*t),15,5,navy,'tape')
ribbon('Diagonal tape A',line((-31,-37),(31,37)),25,6.5,navy,'tape')
ribbon('Diagonal tape B',line((-31,37),(31,-37)),25,8,navy,'tape')

# Export standard GLB, meters, Y up; source model uses millimeters and Z up.
blob=bytearray();views=[];access=[];gmeshes=[];materials=[];nodes=[]
def arr(data,fmt,typ,component,count,mins=None,maxs=None):
    while len(blob)%4:blob.append(0)
    start=len(blob);blob.extend(struct.pack('<'+fmt*len(data),*data));vi=len(views)
    views.append(dict(buffer=0,byteOffset=start,byteLength=len(blob)-start))
    a=dict(bufferView=vi,componentType=component,count=count,type=typ)
    if mins is not None:a.update(min=mins,max=maxs)
    access.append(a);return len(access)-1
for m in meshes:
    p=[[x/1000,z/1000,-y/1000] for x,y,z in m['p']];n=[[x,z,-y] for x,y,z in m['n']]
    pa=arr([v for q in p for v in q],'f','VEC3',5126,len(p),[min(q[i] for q in p) for i in range(3)],[max(q[i] for q in p) for i in range(3)])
    na=arr([v for q in n for v in q],'f','VEC3',5126,len(n));ia=arr([v for q in m['f'] for v in q],'I','SCALAR',5125,len(m['f'])*3)
    materials.append(dict(name=m['group'],doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=m['color'],metallicFactor=0,roughnessFactor=.85)))
    gmeshes.append(dict(name=m['name'],primitives=[dict(attributes=dict(POSITION=pa,NORMAL=na),indices=ia,material=len(materials)-1)]))
    nodes.append(dict(name=m['name'],mesh=len(gmeshes)-1,extras=dict(layer=m['group'])))
doc=dict(asset=dict(version='2.0',generator='PANI knee concept model'),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=gmeshes,materials=materials,buffers=[dict(byteLength=len(blob))],bufferViews=views,accessors=access)
js=json.dumps(doc,separators=(',',':')).encode();js+=b' '*((-len(js))%4);blob+=b'\0'*((-len(blob))%4)
(OUT/'pani_knee.glb').write_bytes(struct.pack('<4sII',b'glTF',2,12+8+len(js)+8+len(blob))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(blob),b'BIN\0')+blob)
# Offline WebGL viewer, no CDN/network dependencies.
template='''<!doctype html><meta charset="utf-8"><title>PANI–PAMPSA knee 3D</title><style>body{margin:0;background:#edf0f4;font:15px system-ui;color:#17243a}canvas{width:100vw;height:100vh;display:block}#ui{position:absolute;top:24px;left:24px;background:#ffffffed;padding:22px;border-radius:12px;max-width:300px}h2{margin:0 0 8px}label{display:block;margin:12px 0}small{color:#637087}button{padding:8px 12px;border:1px solid #bbc4d0;border-radius:6px;background:white}</style><canvas id="c"></canvas><div id="ui"><h2>PANI–PAMPSA</h2><div>Knee concept · 分层概念模型</div><p><small>拖动旋转 · 滚轮缩放<br>示意尺寸，非生产或临床规格</small></p><label><input type="checkbox" data-g="leg" checked> 膝部 / Leg</label><label><input type="checkbox" data-g="polymer" checked> PANI–PAMPSA strips</label><label><input type="checkbox" data-g="gauze" checked> 纱布 / Gauze</label><label><input type="checkbox" data-g="tape" checked> 肌贴 / Kinesiology tape</label><label>分层展开 <input id="explode" type="range" min="0" max="65" value="0"></label><button id="reset">重置视角</button></div><script>
const data=DATA,c=document.getElementById('c'),gl=c.getContext('webgl');
const vs=`attribute vec3 p,n;uniform mat4 mat;uniform float off;uniform mat3 rot;varying vec3 normal;void main(){vec3 q=p;q.y+=off;gl_Position=mat*vec4(q,1.);normal=rot*n;}`;
const fs=`precision mediump float;varying vec3 normal;uniform vec3 color;void main(){vec3 n=normalize(normal);float l=.45+.40*abs(dot(n,normalize(vec3(-.4,.7,1.))))+.15*abs(dot(n,vec3(1.,0.,0.)));gl_FragColor=vec4(color*l,1.);}`;
function shader(t,s){let q=gl.createShader(t);gl.shaderSource(q,s);gl.compileShader(q);if(!gl.getShaderParameter(q,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(q);return q}let prog=gl.createProgram();gl.attachShader(prog,shader(gl.VERTEX_SHADER,vs));gl.attachShader(prog,shader(gl.FRAGMENT_SHADER,fs));gl.linkProgram(prog);gl.useProgram(prog);
let pos=gl.getAttribLocation(prog,'p'),nor=gl.getAttribLocation(prog,'n');function buf(a){let b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(a),gl.STATIC_DRAW);return b}
let objects=data.map(m=>{let p=[],n=[];for(let f of m.f)for(let i of f){p.push(...m.p[i]);n.push(...m.n[i])}return {...m,pb:buf(p),nb:buf(n),count:p.length/3}});let yaw=.23,pitch=0,scale=2.25,drag=false,last;let visible={leg:true,polymer:true,gauze:true,tape:true};document.querySelectorAll('[data-g]').forEach(el=>el.onchange=()=>visible[el.dataset.g]=el.checked);c.onpointerdown=e=>{drag=true;last=[e.clientX,e.clientY];c.setPointerCapture(e.pointerId)};c.onpointerup=()=>drag=false;c.onpointermove=e=>{if(drag){yaw+=(e.clientX-last[0])*.009;pitch+=(e.clientY-last[1])*.009;last=[e.clientX,e.clientY]}};c.onwheel=e=>{e.preventDefault();scale=Math.max(.8,Math.min(6,scale*Math.exp(-e.deltaY*.001)))};document.getElementById('reset').onclick=()=>{yaw=.23;pitch=0;scale=2.25};
function draw(){c.width=innerWidth*devicePixelRatio;c.height=innerHeight*devicePixelRatio;gl.viewport(0,0,c.width,c.height);gl.clearColor(.93,.945,.96,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.enable(gl.DEPTH_TEST);let a=Math.cos(yaw),b=Math.sin(yaw),d=Math.cos(pitch),e=Math.sin(pitch);let r=[a,-e*b,-d*b,b,e*a,d*a,0,d,-e];let sx=scale/Math.min(c.width,c.height)*2,sy=sx*c.width/c.height;let unit=1/450;let mat=[r[0]*sx,r[1]*sy,-r[2]*unit,0,r[3]*sx,r[4]*sy,-r[5]*unit,0,r[6]*sx,r[7]*sy,-r[8]*unit,0,.20,0,0,1];gl.uniformMatrix4fv(gl.getUniformLocation(prog,'mat'),false,mat);gl.uniformMatrix3fv(gl.getUniformLocation(prog,'rot'),false,r);for(let m of objects){if(!visible[m.group])continue;gl.uniform1f(gl.getUniformLocation(prog,'off'),document.getElementById('explode').value*({leg:0,polymer:1,gauze:2,tape:3}[m.group]));gl.uniform3fv(gl.getUniformLocation(prog,'color'),m.color.slice(0,3));gl.bindBuffer(gl.ARRAY_BUFFER,m.pb);gl.enableVertexAttribArray(pos);gl.vertexAttribPointer(pos,3,gl.FLOAT,false,0,0);gl.bindBuffer(gl.ARRAY_BUFFER,m.nb);gl.enableVertexAttribArray(nor);gl.vertexAttribPointer(nor,3,gl.FLOAT,false,0,0);gl.drawArrays(gl.TRIANGLES,0,m.count)}requestAnimationFrame(draw)}draw();</script>'''
(OUT/'viewer.html').write_text(template.replace('DATA',json.dumps(meshes,separators=(',',':'))))
(OUT/'README.txt').write_text('PANI–PAMPSA knee concept\n\nOpen viewer.html in a browser for offline rotation, zoom, layer visibility and exploded view.\npani_knee.glb: standard glTF 2.0 binary, meters, Y-up. Named component meshes.\nbuild_model.py: editable procedural model generator using Python standard library only.\n\nApproximate dimensions: leg proxy 360 mm long; gauze 82 x 98 mm; diagonal tape width 25 mm; side tape width 15 mm; polymer strip width 9 mm. These are illustrative design dimensions, not validated manufacturing, fitting, safety or clinical specifications. Layers show the proposed arrangement, not an approved skin-contact assembly. No material mechanics are simulated.\n')
print(json.dumps({'meshes':len(meshes),'triangles':sum(len(m['f']) for m in meshes),'files':[str(p) for p in OUT.iterdir()]}))
