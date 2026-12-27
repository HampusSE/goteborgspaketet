'use strict';
const data=__META__,media=__MEDIA__,maps=__MAPS__,[roomVSF,vertex,fragment,sV,sF,sunV]=__SHADERS__
let ground,mask,soft,sun,sunfb,lightDepth
const $=q=>document.querySelector(q),all=q=>[...document.querySelectorAll(q)],cv=$('#scene'),root=document.documentElement,lib=$('#library')
const clamp=(x,a,b)=>Math.max(a,Math.min(x,b)),wrap=i=>(i%data.length+data.length)%data.length,num=i=>String(i+1).padStart(2,'0'),f=n=>n.toLocaleString('sv-SE')
const icon=k=>'<svg aria-hidden="true"><use href="#'+k+'"/></svg>',picture=i=>'data:image/webp;base64,'+media[wrap(i)].preview
const prefers=matchMedia('(prefers-reduced-motion: reduce)'),arr=s=>Uint8Array.from(atob(s),x=>x.charCodeAt(0)),colors=h=>h.slice(1).match(/../g).map(s=>parseInt(s,16)/255)
const fileCache=new Map(),assets=new Map()
let gl,room,shader,model,box,raf,lastFrame=0,time=0,level=0,index=0,target=0,playing=false,elapsed=0,spinPhase=0,rotation=0,pan=[0,0],zoom=1,angle=[.91,.236],transition=null,drag=null,mode='',ver=0,dirty=true,lastTint,info=false
let ctx=cv.getContext('webgl2',{alpha:false,antialias:true,preserveDrawingBuffer:false})
function compile(vs,fs){
 const p=gl.createProgram()
 for(let [type,raw] of [[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]]){
  const s=gl.createShader(type)
  gl.shaderSource(s,'#version 300 es\nprecision highp float;\n'+raw)
  gl.compileShader(s)
  if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s))
  gl.attachShader(p,s);gl.deleteShader(s)
 }
 gl.linkProgram(p)
 if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p))
 let u={};for(let k=0;k<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);k++){let n=gl.getActiveUniform(p,k).name;u[n]=gl.getUniformLocation(p,n)}
 return {p,u}
}
function startGL(){
 if(!ctx)return
 gl=ctx
 room=compile('out vec2 coord;void main(){coord=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.);gl_Position=vec4(coord*2.-1.,0.,1.);}',roomVSF)
 shader=compile(vertex,fragment);ground=compile(sV,sF)
 gl.useProgram(room.p)
 gl.uniform1i(room.u.quay,2);gl.uniform1i(room.u.shade,3)
 let img=new Image(),qt=gl.createTexture()
 gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,qt)
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE)
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE)
 gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([233,235,226,255]))
 img.onload=()=>{if(!gl)return;gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,qt);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img);gl.generateMipmap(gl.TEXTURE_2D);dirty=true}
 img.src='data:image/png;base64,__SUMMER__'
 soft=gl.createTexture();mask=gl.createFramebuffer()
 gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,soft)
 gl.texStorage2D(gl.TEXTURE_2D,7,gl.RGBA8,1536,1024)
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE)
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE)
 gl.bindFramebuffer(gl.FRAMEBUFFER,mask)
 gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,soft,0)
 gl.bindFramebuffer(gl.FRAMEBUFFER,null)
 sun=compile(sunV,'void main(){}')
 lightDepth=gl.createTexture();sunfb=gl.createFramebuffer()
 gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,lightDepth)
 gl.texStorage2D(gl.TEXTURE_2D,1,gl.DEPTH_COMPONENT24,2048,2048)
 for(let p of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,p,gl.LINEAR)
 for(let p of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,p,gl.CLAMP_TO_EDGE)
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE)
 gl.bindFramebuffer(gl.FRAMEBUFFER,sunfb)
 gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,lightDepth,0)
 gl.drawBuffers([gl.NONE]);gl.readBuffer(gl.NONE)
 gl.bindFramebuffer(gl.FRAMEBUFFER,null)
 gl.useProgram(shader.p);gl.uniform1i(shader.u.direct,4)
 maps.forEach((s,i)=>{
  let im=new Image(),t=gl.createTexture(),bind=()=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t)}
  bind();gl.uniform1i(shader.u[i?'rm':'bump'],i)
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(i?[255,150,0,255]:[128,128,255,255]))
  im.onload=()=>{if(!gl)return;bind();gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAX_LEVEL,3);dirty=true}
  im.src='data:image/png;base64,'+s
 })
}
async function rawFile(i,l){
 let key=i+'-'+l
 if(fileCache.has(key))return fileCache.get(key)
 let stream=new Blob([arr(media[i].mesh[l])]).stream().pipeThrough(new DecompressionStream('gzip'))
 let bytes=await new Response(stream).arrayBuffer()
 let n=new DataView(bytes).getUint32(12,true),j=JSON.parse(new TextDecoder().decode(new Uint8Array(bytes,20,n)))
 let item={j,bytes,off:28+n}
 fileCache.set(key,item);if(fileCache.size>5)fileCache.delete(fileCache.keys().next().value)
 return item
}
async function original(i,l){
 const {bytes,j,off}=await rawFile(i,l)
 let out=new Uint8Array(new DataView(bytes).getUint32(8,true)),v=j.bufferViews
 out.set(new Uint8Array(bytes,0,off+v[6].byteOffset))
 j.images.forEach((im,k)=>out.set(arr(maps[k]),off+v[im.bufferView].byteOffset))
 return out
}
async function create(i,l){
 if(!gl)return null
 let key=i+'-'+l
 if(assets.has(key))return assets.get(key)
 let {j,bytes,off}=await rawFile(i,l),v=j.bufferViews,a=j.accessors
 if(assets.has(key))return assets.get(key)
 let vao=gl.createVertexArray(),buffers=[]
 gl.bindVertexArray(vao)
 function upload(loc,view,n,typ,norm=false){
  let b=gl.createBuffer(),target=loc<0?gl.ELEMENT_ARRAY_BUFFER:gl.ARRAY_BUFFER
  buffers.push(b);gl.bindBuffer(target,b);gl.bufferData(target,view,gl.STATIC_DRAW)
  if(loc>=0){gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,n,typ,norm,0,0)}
  return b
 }
 function view(k){return new Uint8Array(bytes,off+(v[k].byteOffset||0),v[k].byteLength)}
 for(let k=0;k<5;k++)upload(k,view(k),Number(a[k].type.slice(-1)),a[k].componentType)
 upload(5,new Uint8Array(bytes,off+v[6].byteOffset,a[0].count),1,gl.UNSIGNED_BYTE,true)
 let ix=upload(-1,view(5))
 gl.bindVertexArray(null)
 let pos=new Float32Array(bytes,off,a[0].count*3),center=a[0].min.map((x,k)=>(x+a[0].max[k])/2)
 let diagonal=Math.hypot(...a[0].min.map((x,k)=>a[0].max[k]-x))
 let o={vao,ix,buffers,key,i,l,diagonal,center,pos,n:a[5].count,typ:a[5].componentType,iv:view(5)}
 assets.set(key,o)
 if(assets.size>6)for(let [s,obj] of assets){
  if(obj===model||obj===o||obj===transition?.prev)continue
  assets.delete(s);gl.deleteVertexArray(obj.vao);obj.buffers.forEach(b=>gl.deleteBuffer(b));break
 }
 return o
}
function frame(o,a,b){
 if(o.last?.a===a&&o.last.b===b&&o.last.box===box)return o.last
 let s=Math.sin(a),c=Math.cos(a),u=Math.sin(b),v=Math.cos(b),xi=1e8,xa=-1e8,yi=1e8,ya=-1e8
 const [x0,y0,z0]=o.center,p=o.pos
 for(let k=0;k<p.length;k+=3){
  let x=p[k]-x0,y=p[k+1]-y0,z=p[k+2]-z0
  let X=x*c-z*s,Y=y*v-u*(x*s+z*c)
  if(X<xi)xi=X;if(X>xa)xa=X;if(Y<yi)yi=Y;if(Y>ya)ya=Y
 }
 let unit=Math.min(box.w/(xa-xi),box.h/(ya-yi))
 return o.last={a,b,box,cx:(xi+xa)/2,cy:(yi+ya)/2,unit,low:-.5*(ya-yi)*unit}
}
function resize(){
 let r=$('#frame').getBoundingClientRect(),c=cv.getBoundingClientRect()
 let d=Math.min(2,Math.max(1.45,devicePixelRatio),Math.sqrt(3500000/(c.width*c.height)))
 cv.width=Math.round(c.width*d);cv.height=Math.round(c.height*d)
 box={x:(r.x-c.x+r.width/2)/c.width,y:1-(r.y-c.y+r.height/2)/c.height,w:r.width/c.width,h:r.height/c.height,ratio:c.width/c.height}
 box.w*=box.ratio;dirty=true
}
function cast(o,fit,factor,shift,z,pan){
 const u=ground.u,scale=fit.unit*factor*z
 gl.uniform3fv(u.center,o.center);gl.uniform3f(u.fit,scale*2/box.ratio,scale*2,1.9/o.diagonal)
 gl.uniform2f(u.offset,2*(box.x+pan[0]+shift-fit.cx*scale/box.ratio)-1,2*(box.y+pan[1]-fit.cy*scale)-1)
 gl.uniform2f(u.angle,fit.a,fit.b)
 gl.bindVertexArray(o.vao);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,o.ix);gl.drawElements(gl.TRIANGLES,o.n,o.typ,0);gl.bindVertexArray(null)
}
function drawMesh(o,fit,factor,shift,z,pan,L,R){
 const u=shader.u,scale=fit.unit*factor*z
 gl.useProgram(sun.p);gl.enable(gl.DEPTH_TEST)
 gl.bindFramebuffer(gl.FRAMEBUFFER,sunfb);gl.viewport(0,0,2048,2048);gl.clear(gl.DEPTH_BUFFER_BIT)
 gl.uniform3fv(sun.u.center,o.center);gl.uniform1f(sun.u.scale,1.9/o.diagonal);gl.uniform1f(sun.u.angle,fit.a)
 gl.bindVertexArray(o.vao);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,o.ix);gl.drawElements(gl.TRIANGLES,o.n,o.typ,0)
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,cv.width,cv.height)
 gl.useProgram(shader.p)

 gl.uniform3fv(u.center,o.center);gl.uniform3f(u.fit,scale*2/box.ratio,scale*2,1.9/o.diagonal)
 gl.uniform2f(u.offset,2*(box.x+pan[0]+shift-fit.cx*scale/box.ratio)-1,2*(box.y+pan[1]-fit.cy*scale)-1)
 gl.uniform2f(u.angle,fit.a,fit.b)
 gl.uniform1f(u.wire,0)
 gl.bindVertexArray(o.vao)
 gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,o.ix)
 const wire=$('#edges').checked
 if(wire){gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(1,1)}
 gl.drawElements(gl.TRIANGLES,o.n,o.typ,0)
 if(wire){
  gl.disable(gl.POLYGON_OFFSET_FILL)
  if(!o.lines){
   const A=o.typ===gl.UNSIGNED_SHORT?Uint16Array:Uint32Array,ix=new A(o.iv.buffer,o.iv.byteOffset,o.n)
   let lines=new A(o.n*2)
   for(let k=0;k<o.n;k+=3){let [a,b,c]=[ix[k],ix[k+1],ix[k+2]];lines.set([a,b,b,c,c,a],k*2)}
   o.lines=gl.createBuffer();o.buffers.push(o.lines);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,o.lines);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,lines,gl.STATIC_DRAW)
  }else gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,o.lines)
  gl.uniform1f(u.wire,1);gl.drawElements(gl.LINES,o.n*2,o.typ,0)
 }
 gl.bindVertexArray(null)
}
function render(){
 $('#stage').classList.toggle('zoomed',zoom>1.17||Math.abs(pan[1])>.075||Math.abs(pan[0])>.15)
 if(!gl||!model||!box)return
 let u=room.u,p=transition?clamp((time-transition.start)/.68,0,1):1
 let e=p*p*p*(p*(p*6-15)+10),dir=transition?.dir||0
 let [L,R]=data[index].tint.map((c,m)=>colors(c).map((v,k)=>lastTint[m][k]*(1-e)+v*e))
 let fit=frame(model,angle[0]+rotation+spinPhase+.28*dir*(1-e),angle[1])
 gl.disable(gl.DEPTH_TEST)
 gl.useProgram(ground.p);gl.bindFramebuffer(gl.FRAMEBUFFER,mask);gl.viewport(0,0,1536,1024)
 gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT)
 if(transition&&e<.995){let o=transition.prev;cast(o,frame(o,transition.angle[0]-.24*dir*e,transition.angle[1]),1-.83*e,-.66*dir*e,1,[0,0])}
 cast(model,fit,.17+.83*e,.66*dir*(1-e),zoom,pan)
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,soft);gl.generateMipmap(gl.TEXTURE_2D)
 gl.viewport(0,0,cv.width,cv.height)
 gl.clear(gl.DEPTH_BUFFER_BIT);gl.useProgram(room.p)
 gl.uniform1f(u.ratio,box.ratio);gl.uniform1f(u.neutral,$('#plain').checked?1:Math.max(clamp(-angle[1]*3,0,1),clamp((angle[1]-.65)*1.64,0,1)))

 gl.drawArrays(gl.TRIANGLES,0,3)
 if(transition&&e<.995){
  let o=transition.prev
  drawMesh(o,frame(o,transition.angle[0]-.24*dir*e,transition.angle[1]),1-.83*e,-.66*dir*e,1,[0,0],L,R)
  gl.clear(gl.DEPTH_BUFFER_BIT)
 }
 drawMesh(model,fit,.17+.83*e,.66*dir*(1-e),zoom,pan,L,R)
 if(p>=1)transition=null
}
function loop(t){
 let delta=(t-lastFrame)/1000
 if(delta>.015){
  delta=Math.min(delta,.075);lastFrame=t
  if(!lib.open&&!document.hidden){
   if(!prefers.matches||transition||playing||$('#spin').checked)time+=delta
   if(playing){
    elapsed+=delta;spinPhase=prefers.matches?0:.28*Math.sin((elapsed/4.5-.16)*Math.PI)
    if(elapsed>4.5){elapsed=0;select(index+1,1)}
   }
   if($('#spin').checked&&!drag)rotation+=delta*.38
   if(dirty||transition||playing||$('#spin').checked){render();dirty=false;raf=t}
  }
 }
 requestAnimationFrame(loop)
}

function rail(){
 let el=$('#rail'),gap=innerWidth<=740?7:8,tile=parseFloat(getComputedStyle($('#rail .tile')||$('#home')).width)
 let available=innerWidth-(innerWidth<=740?114:240)-(info&&innerWidth>=1050?460:0)
 if(!el.children.length){let b=document.createElement('button');b.className='tile';el.append(b);return rail()}
 let r=clamp(Math.floor((available/(tile+gap)-1)/2),1,4)
 let buttons=[]
 for(let k=-r;k<=r;k++){
  let i=wrap(index+k),m=data[i],b=document.createElement('button')
  b.className='tile';if(m.halo>.8)b.classList.add('thin');b.title=m.name;b.setAttribute('aria-label',m.name);b.setAttribute('aria-current',k===0)
  b.style.setProperty('--a',m.tint[0]);b.innerHTML='<img alt="" draggable="false" src="'+picture(i)+'">'
  b.onclick=e=>{stop();if(!k){reset();return}select(i,Math.sign(k)).then(()=>{if(!e.detail)$('#rail [aria-current=true]').focus()})}
  buttons.push(b)
 }
 el.replaceChildren(...buttons)
}
function updateInfo(){
 let m=data[index]
 $('#label').textContent=m.name
 $('#tri').textContent=f(m.triangles[level]);$('#size').textContent=m.meters.map(f).join(' × ')
 $('#mat').textContent=m.surfaces
 $('#colors').innerHTML=m.colors.map(c=>'<span title="'+c+'" style="background:'+c+'"></span>').join('')
 $('#high').setAttribute('aria-pressed',!level);$('#low').setAttribute('aria-pressed',!!level)
 $('#saveFile span').textContent='Spara GLB · LOD '+level
}
function refresh(dir){
 let m=data[index],tints=m.tint
 root.style.setProperty('--left',tints[0]);root.style.setProperty('--right',tints[1])
 root.style.setProperty('--accent','#005c93')
 $('#cat').textContent=m.category;$('#index').textContent=num(index)+' / '+data.length
 $('h1').textContent=m.name;$('#fallback').src=picture(index)
 document.title=m.name+' · Göteborgspaketet 0.4'
 if(location.hash!=='#'+m.id)try{history.replaceState(null,'','#'+m.id)}catch{}
 all('#wings img').forEach((el,k)=>el.src=picture(index+(k?1:-1)))
 rail();updateInfo()
 if(dir&&!prefers.matches){
  $('#title').animate([{opacity:0,translate:'0 10px'},{opacity:1,translate:'0 0'}],{duration:480,delay:125,fill:'backwards',easing:'ease-out'})
  $('#rail').animate([{opacity:.42,translate:dir*16+'px 0'},{opacity:1,translate:'0 0'}],{duration:520,easing:'ease-out'})
  $('#wings').animate([{opacity:0},{opacity:0,offset:.55},{opacity:1}],{duration:790,easing:'ease-out'})
 }
}
async function select(i,dir=0,l=level){
 i=target=wrap(i);let own=++ver,old=model,o
 try{o=await create(i,l)}catch(e){console.error(e);o=null}
 if(own!==ver)return
 let diff=index!==i
 transition=(o&&old&&diff&&dir&&!prefers.matches)?{prev:old,angle:[angle[0]+rotation+spinPhase,angle[1]],dir,start:time}:null
 lastTint=data[index].tint.map(colors);model=o;index=i;level=l
 if(diff){angle=data[i].angle.slice();rotation=spinPhase=0;pan=[0,0];zoom=1}
 elapsed=0;dirty=true
 cv.style.opacity=o?1:0;$('#fallback').hidden=!!o
 if(!o){$('#help').textContent='Stillbild av LOD 0. Öppna i en webbläsare med WebGL 2 för att rotera modellen.';$('#checks').hidden=true}
 refresh(dir);render()
}
function reset(){transition=null;angle=data[index].angle.slice();pan=[0,0];zoom=1;rotation=spinPhase=0;$('#spin').checked=false;dirty=true}
function stop(){if(playing)togglePlay(false)}
function togglePlay(on){
 playing=on;elapsed=0
 if(on){reset();panel(false)}
 else{angle[0]+=spinPhase;spinPhase=0}
 let b=$('#auto');b.innerHTML=icon(on?'pause':'play');b.title=(on?'Pausa bildspel':'Starta bildspel')+' (mellanslag)';b.setAttribute('aria-label',b.title.split(' (')[0])
}
function panel(on){
 info=on;$('#panel').hidden=!on;$('#details').setAttribute('aria-expanded',on)
 $('#stage').classList.toggle("info",on);resize();rail();if(on){stop();$('#dismiss').focus()}
}
let query=$('#filter input')
function filter(){
 let norm=x=>x.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]/g,'')
 let keys=query.value.trim().split(/\s+/).map(norm),arr=data.filter(m=>(!mode||mode===m.category)&&keys.every(k=>norm([m.name,m.id,m.category,m.original,m.name.match(/· (\d+)/)?'linje '+m.name.match(/· (\d+)/)[1]:''].join(' ')).includes(k)))
 $('dialog small').textContent=arr.length+' / '+data.length
 let results=$('#results')
 results.replaceChildren()
 for(let m of arr){
  let b=document.createElement('button');if(m.halo>.8)b.classList.add('thin');b.style.setProperty('--a',m.tint[0]);b.setAttribute('aria-current',m.no===index)
  b.innerHTML='<img alt="" loading="lazy" src="'+picture(m.no)+'"><small>'+num(m.no)+' · '+m.category+'</small><span>'+m.name+'</span>'
  b.onclick=()=>{lib.close();select(m.no,Math.sign(m.no-index))}
  results.append(b)
 }
 if(!arr.length)results.innerHTML='<p>Inga modeller matchar sökningen. Prova en annan plats, linje eller kategori.</p>'
 results.scrollTop=0
 all('#tabs button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cat===mode))
}
function library(){panel(false);stop();lib.showModal();mode='';query.value='';filter();query.focus()}
for(let cat of ['',...new Set(data.map(m=>m.category))]){
 let b=document.createElement('button');b.dataset.cat=cat;b.textContent=cat||'Alla';b.onclick=()=>{mode=cat;filter()};$('#tabs').append(b)
}
query.oninput=filter
$('#browse').onclick=library
$('#dismissGrid').onclick=()=>lib.close()
lib.onclick=e=>{if(e.target===lib){let r=lib.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)lib.close()}}
$('#details').onclick=()=>panel(!info)
$('#dismiss').onclick=()=>{panel(false);$('#details').focus()}
$('#full').hidden=!document.fullscreenEnabled
$('#full').onclick=()=>document.fullscreenElement?document.exitFullscreen():root.requestFullscreen()
document.onfullscreenchange=()=>{let b=$('#full'),on=!!document.fullscreenElement;b.innerHTML=icon(on?'shrink':'expand');b.title=on?'Avsluta helskärm':'Helskärm';b.setAttribute('aria-label',b.title)}
function step(d){stop();select(target+d,d)}
all('#wings img').forEach((el,k)=>el.onclick=()=>step(k?1:-1));$('#back').onclick=()=>step(-1);$('#forward').onclick=()=>step(1)
$('#auto').onclick=()=>togglePlay(!playing)
$('#home').onclick=()=>{stop();reset()}
$('#edges').onchange=()=>dirty=true;$('#spin').onchange=()=>{stop();dirty=true}
$('#high').onclick=()=>select(index,0,0);$('#low').onclick=()=>select(index,0,1)
$('#saveFile').onclick=async()=>{
 let i=index,l=level,bytes=await original(i,l)
 let a=document.createElement('a');a.download=data[i].id+'-LOD'+l+'.glb';a.href=URL.createObjectURL(new Blob([bytes],{type:'model/gltf-binary'}));a.click();setTimeout(()=>URL.revokeObjectURL(a.href),60000)
}
const pts=new Map()
function pair(){let [a,b]=[...pts.values()];return [Math.hypot(a.x-b.x,a.y-b.y),(a.x+b.x)/2,(a.y+b.y)/2]}
cv.onpointerdown=e=>{
 if(info&&innerWidth<1050)panel(false);stop();$('#spin').checked=false;cv.setPointerCapture(e.pointerId)
 pts.set(e.pointerId,{x:e.clientX,y:e.clientY});drag=true
}
cv.onpointermove=e=>{
 let p=pts.get(e.pointerId);if(!p)return
 let dx=e.clientX-p.x,dy=e.clientY-p.y,old=pts.size===2?pair():null
 p.x=e.clientX;p.y=e.clientY
 if(old){
  let now=pair();zoom=clamp(zoom*now[0]/Math.max(1,old[0]),.3,9);dx=now[1]-old[1];dy=now[2]-old[2]
 }
 if(old||e.shiftKey||e.buttons===2){pan[0]+=dx/cv.clientWidth;pan[1]-=dy/cv.clientHeight}
 else{angle[0]-=dx*.008;angle[1]=clamp(angle[1]+dy*.007,-1.55,1.56)}
 dirty=true
}
cv.oncontextmenu=e=>e.preventDefault()
cv.onlostpointercapture=cv.onpointerup=cv.onpointercancel=e=>{pts.delete(e.pointerId);drag=pts.size>0}
cv.ondblclick=reset
cv.onwheel=e=>{e.preventDefault();stop();zoom=clamp(zoom*Math.exp(-e.deltaY*.0012),.3,9);dirty=true}
window.onkeydown=e=>{
 if(lib.open||e.altKey||e.metaKey||e.ctrlKey)return
 let key=e.key.toLowerCase()
 if(key===' '&&e.target.matches('button,input'))return
 let action=({arrowright:()=>step(1),arrowleft:()=>step(-1),' ':()=>togglePlay(!playing),s:library,'/':library,f:()=>$('#full').click(),i:()=>panel(!info),u:()=>viewpoint("base"),b:()=>viewpoint("rear"),n:()=>{$('#plain').click()},r:()=>{stop();reset()},escape:()=>{if(info)panel(false);else{stop();reset()}},'+':()=>{zoom=Math.min(9,zoom*1.25);dirty=true},'-':()=>{zoom=Math.max(.3,zoom/1.25);dirty=true},arrowup:()=>{angle[1]=Math.min(1.55,angle[1]+.1);dirty=true},arrowdown:()=>{angle[1]=Math.max(-1.55,angle[1]-.1);dirty=true}})[key]
 if(action){e.preventDefault();action()}
}
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();gl=null;$('#fallback').hidden=false;cv.style.opacity=0})
cv.addEventListener('webglcontextrestored',()=>{assets.clear();model=null;startGL();select(index,0,level)})
window.onresize=()=>{resize();rail()}
try{startGL()}catch(err){gl=null;console.error(err)}
function fromURL(){return Math.max(0,data.findIndex(m=>m.id===location.hash.slice(1)))}
window.onhashchange=()=>{stop();select(fromURL())}
function viewpoint(dir){
 stop();reset()
 if(dir==='base')angle=[0,-Math.PI/2]
 let front=data[index].category==='Trafik'?Math.PI/2:0
 if(dir==='front')angle=[front,0]
 if(dir==='rear')angle=[front+Math.PI,.045]
 if(dir==='left')angle=[front-Math.PI/2,0]
 if(dir==='right')angle=[front+Math.PI/2,0]
 if(dir==='top')angle=[0,Math.PI/2]
 dirty=true
}
$('#plain').onchange=()=>{dirty=true}
all('[data-view]').forEach(b=>b.onclick=()=>{viewpoint(b.dataset.view);if(innerWidth<1050)panel(false)})
resize();select(fromURL());requestAnimationFrame(loop)
