// 5 shots x 4 s of generic 1940s objects; every frame is a pure function of t. ?v=1 or variable portrait is not needed: mkvideo crops.
import * as T from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
let s=7; const R=()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const W=1920,H=1080,cv=document.getElementById('c');
const r=new T.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true}); r.setSize(W,H,false);
r.shadowMap.enabled=true; r.shadowMap.type=T.PCFSoftShadowMap; r.toneMapping=T.ACESFilmicToneMapping; r.toneMappingExposure=1.05;
const env=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;
const tex=(w,h,f,rep)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;if(rep){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(...rep)}return t};
const wood=tex(2048,1024,(g,w,h)=>{g.fillStyle='#3a2114';g.fillRect(0,0,w,h);
  for(let p=0;p<4;p++){const y0=p*h/4;g.fillStyle=`rgba(${30+R()*40},${14+R()*20},6,.35)`;g.fillRect(0,y0,w,h/4);
    for(let i=0;i<150;i++){const y=y0+R()*h/4,a=R()*9,f=R()*.006+.001,ph=R()*9;g.strokeStyle=R()<.5?`rgba(15,7,3,${R()*.35})`:`rgba(150,90,50,${R()*.16})`;g.lineWidth=.6+R()*2;g.beginPath();for(let x=0;x<=w;x+=32)g.lineTo(x,Math.min(y0+h/4-2,Math.max(y0+2,y+Math.sin(x*f+ph)*a)));g.stroke()}
    g.fillStyle='rgba(5,2,1,.85)';g.fillRect(0,y0,w,4)}});
const paperF=(base,n=9000)=>(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);for(let i=0;i<n;i++){g.fillStyle=R()<.5?`rgba(70,40,10,${R()*.07})`:`rgba(255,245,220,${R()*.07})`;const q=R()*5;g.fillRect(R()*w,R()*h,q,q)}
  for(let i=0;i<14;i++){const x=R()*w,y=R()*h,q=60+R()*200,k=g.createRadialGradient(x,y,0,x,y,q);k.addColorStop(0,`rgba(110,70,25,${.05+R()*.07})`);k.addColorStop(1,'rgba(110,70,25,0)');g.fillStyle=k;g.fillRect(0,0,w,h)}
  const e=g.createLinearGradient(0,0,w,0);e.addColorStop(0,'rgba(80,45,15,.4)');e.addColorStop(.05,'rgba(80,45,15,0)');e.addColorStop(.95,'rgba(80,45,15,0)');e.addColorStop(1,'rgba(80,45,15,.4)');g.fillStyle=e;g.fillRect(0,0,w,h)};
const M=o=>new T.MeshStandardMaterial({envMap:env,envMapIntensity:.35,roughness:.6,...o});
const add=(p,g,m,x=0,y=0,z=0)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p.add(o);return o};
const brass=M({color:0xb8863b,metalness:1,roughness:.36,envMapIntensity:.8});
const sm=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
function desk(){const S=new T.Scene();S.background=new T.Color(0x080706);S.fog=new T.Fog(0x080706,9,20);
  const wt=wood.clone();wt.wrapS=wt.wrapT=T.RepeatWrapping;wt.repeat.set(2,2);add(S,new T.BoxGeometry(26,.4,18),M({map:wt,roughness:.5,envMapIntensity:.25}),0,-.2,0);
  const k=new T.SpotLight(0xffc27a,260,22,.62,.75,2);k.position.set(-4.4,5.6,1.8);k.target.position.set(.2,0,.1);k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.bias=-.0004;k.shadow.radius=7;S.add(k,k.target);
  const rim=new T.DirectionalLight(0x4f8fa8,.7);rim.position.set(5,4,-6);S.add(rim,new T.HemisphereLight(0x46606a,0x1a0f08,.35));
  // desk lamp at the back left
  const L=new T.Group();add(L,new T.LatheGeometry([[0,0],[.75,0],[.78,.08],[.5,.17],[.16,.24],[.1,.4],[.14,.5],[.06,.62],[.06,2.5],[0,2.5]].map(p=>new T.Vector2(...p)),48),brass);
  const sh=add(L,new T.CylinderGeometry(.42,.42,1.7,40,1,true,0,Math.PI),M({color:0x9a7130,metalness:1,roughness:.4,side:T.DoubleSide,envMapIntensity:.7}),.25,2.5,0);sh.rotation.set(0,0,Math.PI/2);sh.rotation.order='YXZ';sh.rotation.x=-Math.PI/2;
  const b=add(L,new T.CapsuleGeometry(.09,1,6,12),new T.MeshBasicMaterial({color:0xffd9a0}),.25,2.45,0);b.rotation.z=Math.PI/2;b.castShadow=false;sh.castShadow=false;L.position.set(-4.3,0,-2.6);S.add(L);
  const pg=new T.BufferGeometry(),n=140,a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=(R()-.5)*9;a[i*3+1]=R()*4;a[i*3+2]=(R()-.5)*7}pg.setAttribute('position',new T.BufferAttribute(a,3));
  const d=new T.Points(pg,new T.PointsMaterial({color:0xffd9a8,size:.018,transparent:true,opacity:.55,depthWrite:false}));S.add(d);S.userData={k,d};return S}
const cam=()=>new T.PerspectiveCamera(34,W/H,.1,60), put=(c,p,l)=>{c.position.set(...p);c.lookAt(...l)};
const mix=(a,b,u)=>a.map((x,i)=>x+(b[i]-x)*u);

// 1 case file: a tied folder, the cover lifts in a draught
const file=(()=>{const S=desk(),c=cam(),G=new T.Group();S.add(G);G.rotation.y=-.22;
  const card=M({map:tex(1024,1024,paperF('#a57c47')),roughness:.85}),pp=()=>M({map:tex(1024,1024,paperF('#dcc79c')),roughness:.9});
  add(G,new RoundedBoxGeometry(4,.05,2.9,2,.02),card,0,.03,0);
  for(let i=0;i<9;i++){const p=add(G,new T.BoxGeometry(3.7,.016,2.65),pp(),(R()-.5)*.14,.07+i*.022,(R()-.5)*.1);p.rotation.y=(R()-.5)*.05}
  const hinge=new T.Group();hinge.position.set(-2,.29,0);G.add(hinge);const g=new T.PlaneGeometry(4,2.9,40,1);g.rotateX(-Math.PI/2);g.translate(2,0,0);const cover=add(hinge,g,M({map:card.map,roughness:.85,side:T.DoubleSide}));const base=g.attributes.position.array.slice();
  const st=M({color:0xe6d6b0,roughness:.9});const clip=add(G,new T.TorusGeometry(.16,.02,10,30),brass,1.6,.33,1.2);clip.scale.set(1,2.1,1);clip.rotation.x=-Math.PI/2+.1;
  const pen=add(S,new T.CylinderGeometry(.05,.05,2.3,20),M({color:0x1b1b1f,roughness:.3}),2.9,.06,.9);pen.rotation.set(Math.PI/2,0,.5);
  return t=>{const u=t/4,l=.08+.26*Math.sin(sm(u)*Math.PI*.8);const a=g.attributes.position.array;for(let i=0;i<a.length;i+=3){const x=base[i],q=x/4,th=l*q;a[i]=x*Math.cos(th*.6);a[i+1]=x*Math.sin(th)*q+.004}g.attributes.position.needsUpdate=true;g.computeVertexNormals();
    clip.visible=false;put(c,mix([.9,4.6,6.6],[.5,3.7,5.3],sm(u)),[0,.2,0]);return[S,c]}})();

// 2 telephone, the dial turns back to rest
const phone=(()=>{const S=desk(),c=cam(),G=new T.Group();S.add(G);G.rotation.y=.42;const bk=M({color:0x0b0b0d,roughness:.24,envMapIntensity:.75});
  const sh=new T.Shape();sh.moveTo(-1.25,0);sh.lineTo(1.25,0);sh.quadraticCurveTo(1.32,.1,1.2,.35);sh.quadraticCurveTo(.95,1.1,.62,1.45);sh.lineTo(-.62,1.45);sh.quadraticCurveTo(-.95,1.1,-1.2,.35);sh.quadraticCurveTo(-1.32,.1,-1.25,0);
  const eg=new T.ExtrudeGeometry(sh,{depth:1.7,bevelEnabled:true,bevelSize:.1,bevelThickness:.1,bevelSegments:8,curveSegments:24});eg.translate(0,.1,-.95);
  const p=eg.attributes.position;for(let i=0;i<p.count;i++)if(p.getZ(i)>0)p.setZ(i,p.getZ(i)-p.getY(i)*.55);eg.computeVertexNormals();add(G,eg,bk);
  const D=new T.Group();D.position.set(0,.78,.5);D.rotation.x=-.5;G.add(D);add(D,new T.CylinderGeometry(.66,.7,.1,64),brass).rotation.x=Math.PI/2;
  add(D,new T.CylinderGeometry(.6,.6,.03,64),M({color:0xe9dfc6,roughness:.5}),0,0,.05).rotation.x=Math.PI/2;
  const ds=new T.Shape();ds.absarc(0,0,.59,0,Math.PI*2);for(let i=0;i<10;i++){const a=-.55+i*.52,h=new T.Path();h.absarc(Math.cos(a)*.43,Math.sin(a)*.43,.088,0,Math.PI*2,true);ds.holes.push(h)}
  const dial=new T.Group();dial.position.z=.085;D.add(dial);add(dial,new T.ExtrudeGeometry(ds,{depth:.025,bevelSize:.008,bevelThickness:.008,bevelSegments:3,curveSegments:40}),M({color:0x101013,roughness:.28,envMapIntensity:.9}));add(dial,new T.CylinderGeometry(.24,.24,.03,48),brass,0,0,.04).rotation.x=Math.PI/2;
  const stop=add(D,new T.BoxGeometry(.05,.2,.03),brass,.44,-.42,.13);stop.rotation.z=.75;
  const Hs=new T.Group();Hs.position.set(0,1.86,-.45);G.add(Hs);const cu=new T.QuadraticBezierCurve3(new T.Vector3(-1.3,0,0),new T.Vector3(0,.42,0),new T.Vector3(1.3,0,0));add(Hs,new T.TubeGeometry(cu,40,.15,24),bk);
  for(const q of[-1,1]){const e=add(Hs,new T.LatheGeometry([[0,-.3],[.34,-.3],[.38,-.24],[.34,-.06],[.18,.1],[0,.16]].map(a=>new T.Vector2(...a)),40),bk,q*1.34,-.02,0);e.rotation.z=q*.2;add(G,new T.CylinderGeometry(.06,.09,.42,20),brass,q*.5,1.66,-.45)}
  const cord=[];for(let i=0;i<=220;i++){const u=i/220,a=i*.95;cord.push(new T.Vector3(-1.5-u*1.9+Math.cos(a)*.07,1.55*(1-u)**2+.1+Math.sin(a)*.07*(1),-.45+Math.sin(u*5)*.7))}add(G,new T.TubeGeometry(new T.CatmullRomCurve3(cord),1100,.026,8),bk);
  return t=>{const u=t/4;dial.rotation.z=-4.3*(1-sm((t-.25)/2.5));put(c,mix([1.1,2.7,7.6],[.5,2.3,6.3],sm(u)),[-.1,1,0]);return[S,c]}})();

// 3 fingerprint card with a magnifying glass passing over it
const finger=(()=>{const S=desk(),c=cam(),G=new T.Group();S.add(G);G.rotation.y=.12;
  const print=(g,cx,cy,q,sd)=>{g.save();g.translate(cx,cy);g.beginPath();g.ellipse(0,0,q*.72,q,0,0,7);g.clip();g.lineCap='round';
    for(let i=1;i<34;i++){const a=i*q/17;for(let k=0;k<110;k++){const th=k/110*Math.PI*2,n=Math.sin(th*3+sd+i*.1)*2.2+Math.sin(th*7+sd*2)*1.1,sq=th>0&&th<Math.PI?1.25:1;if(R()<.085)continue;const f=x=>[Math.cos(x)*(a*.62+n),Math.sin(x)*(a*.8+n)*sq+q*.12];const[x0,y0]=f(th),[x1,y1]=f(th+.066);g.strokeStyle=`rgba(22,20,30,${.55+R()*.4})`;g.lineWidth=q/40+R()*1.3;g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke()}}g.restore()};
  const map=tex(2048,1400,(g,w,h)=>{paperF('#e2d1a8',14000)(g,w,h);g.strokeStyle='rgba(60,40,20,.55)';g.lineWidth=4;for(let j=0;j<2;j++)for(let i=0;i<5;i++){const x=90+i*375,y=150+j*590;g.strokeRect(x,y,368,570);print(g,x+184,y+290,205,i*1.7+j)}});
  add(G,new T.BoxGeometry(5.2,.03,3.55),[0,1,2,3,4,5].map(i=>i==2?M({map,roughness:.85}):M({color:0xcbb98f})),0,.03,0);
  const L=new T.Group();S.add(L);add(L,new T.TorusGeometry(.78,.075,20,80),brass).rotation.x=Math.PI/2;const hd=add(L,new T.CylinderGeometry(.09,.13,1.9,24),M({color:0x2a1208,roughness:.35}),1.28,.0,1.28);hd.rotation.set(Math.PI/2,0,-Math.PI/4);
  const gl=add(L,new T.CylinderGeometry(.76,.76,.03,64),new T.MeshPhysicalMaterial({color:0xffffff,transparent:true,opacity:.13,roughness:.03,envMap:env,envMapIntensity:1.6}));gl.castShadow=false;
  // enlarged print under the glass: same map, zoomed around the lens centre
  const zm=map.clone();zm.needsUpdate=true;const z=add(L,new T.CircleGeometry(.76,64),M({map:zm,roughness:.8}),0,-.03,0);z.rotation.x=-Math.PI/2;z.castShadow=false;const uv=z.geometry.attributes.uv,uv0=uv.array.slice();
  return t=>{const u=sm(t/4),x=-1.5+2.5*u,zz=-.55+.15*Math.sin(u*3);L.position.set(x,.34,zz);const v=new T.Vector3(x,0,zz).applyAxisAngle(new T.Vector3(0,1,0),-.12),q=.6;
    for(let i=0;i<uv.count;i++){uv.array[i*2]=(v.x+(uv0[i*2]-.5)*1.52*q)/5.2+.5;uv.array[i*2+1]=.5-(v.z-(uv0[i*2+1]-.5)*1.52*q)/3.55}uv.needsUpdate=true;
    put(c,mix([-.4,4.9,4.4],[.5,4.1,3.7],u),[mix([-.5],[.35],u)[0],0,-.25]);return[S,c]}})();

// 4 DNA helix in cool laboratory light
const dna=(()=>{const S=new T.Scene(),c=cam(),G=new T.Group();S.add(G);S.background=new T.Color(0x03080e);S.fog=new T.Fog(0x03080e,7,17);
  const a=M({color:0x2f8fd0,roughness:.3,envMapIntensity:.9,emissive:0x0a3c66,emissiveIntensity:.8}),b=M({color:0xe0b25c,roughness:.3,envMapIntensity:.9,emissive:0x4a2c06,emissiveIntensity:.7}),rod=[M({color:0xbfe3f5,roughness:.35}),M({color:0x5aa9c8,roughness:.35})];
  const N=58,P=[[],[]];for(let i=0;i<N;i++){const y=(i-N/2)*.23,th=i*.36;for(const k of[0,1]){const v=new T.Vector3(Math.cos(th+k*2.5)*1.05,y,Math.sin(th+k*2.5)*1.05);P[k].push(v);add(G,new T.SphereGeometry(.135,20,16),k?b:a,v.x,v.y,v.z)}
    const p=P[0][i],q=P[1][i],m=p.clone().add(q).multiplyScalar(.5);for(const k of[0,1]){const e=k?q:p,h=add(G,new T.CylinderGeometry(.045,.045,e.distanceTo(m),10),rod[(k+i)%2]);h.position.copy(e.clone().add(m).multiplyScalar(.5));h.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),m.clone().sub(e).normalize())}}
  for(const k of[0,1])add(G,new T.TubeGeometry(new T.CatmullRomCurve3(P[k]),360,.06,10),k?b:a);G.rotation.z=1.15;
  const k1=new T.DirectionalLight(0xbfe6ff,2.6);k1.position.set(-3,5,5);const k2=new T.DirectionalLight(0xffb866,1.6);k2.position.set(5,-2,-3);S.add(k1,k2,new T.AmbientLight(0x20405a,.8));
  const n=260,ar=new Float32Array(n*3);for(let i=0;i<n;i++){ar[i*3]=(R()-.5)*18;ar[i*3+1]=(R()-.5)*10;ar[i*3+2]=-R()*9+2}const pg=new T.BufferGeometry();pg.setAttribute('position',new T.BufferAttribute(ar,3));const d=new T.Points(pg,new T.PointsMaterial({color:0x7cc7ee,size:.035,transparent:true,opacity:.6}));S.add(d);
  const I=new T.Group();I.rotation.z=1.15;S.remove(G);I.add(G);G.rotation.z=0;S.add(I);
  return t=>{G.rotation.y=t*.75;d.position.x=t*.08;put(c,mix([0,.4,9.4],[.3,0,7],sm(t/4)),[0,0,0]);return[S,c]}})();

// 5 family tree: lines light up from the outer boxes to one in the middle
const tree=(()=>{const S=desk(),c=cam(),G=new T.Group();S.add(G);G.rotation.y=-.1;const w=2048,h=1400;
  add(G,new T.BoxGeometry(5.6,.02,3.83),[0,1,2,3,4,5].map(i=>i==2?M({map:tex(w,h,(g)=>{paperF('#c9b183',14000)(g,w,h);g.strokeStyle='rgba(70,42,18,.35)';g.lineWidth=3;for(const x of[w/3,2*w/3]){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}}),roughness:.9}):M({color:0xcbb98f})),0,.02,0);
  const X=(x,y)=>[(x/w-.5)*5.6,(y/h-.5)*3.83],lv=[[1200,1],[860,2],[520,4],[190,8]],nodes=lv.map(([y,n],l)=>[...Array(n)].map((_,i)=>({x:w*(i+.5)/n,y,l,w:l==0?300:l==3?170:230,h:l==0?150:110})));
  const seg=[];const ink=()=>new T.MeshStandardMaterial({color:0x4a2d14,roughness:.8,emissive:0xff3a08,emissiveIntensity:0});
  const bar=(x0,y0,x1,y1,m,q=7)=>{const[a,b]=X(x0,y0),[e,f]=X(x1,y1);add(G,new T.BoxGeometry(Math.abs(e-a)+q*.0027,.008,Math.abs(f-b)+q*.0027),m,(a+e)/2,.036,(b+f)/2)};
  nodes.forEach((row,l)=>row.forEach((n,i)=>{const m=ink();const q=l==0?14:7;bar(n.x-n.w/2,n.y-n.h/2,n.x+n.w/2,n.y-n.h/2,m,q);bar(n.x-n.w/2,n.y+n.h/2,n.x+n.w/2,n.y+n.h/2,m,q);bar(n.x-n.w/2,n.y-n.h/2,n.x-n.w/2,n.y+n.h/2,m,q);bar(n.x+n.w/2,n.y-n.h/2,n.x+n.w/2,n.y+n.h/2,m,q);seg.push({m,l,i,on:0});
    if(l){const p=nodes[l-1][i>>1],my=(n.y+p.y)/2,k=ink();bar(n.x,n.y+n.h/2,n.x,my,k);bar(n.x,my,p.x,my,k);if(i%2==0)bar(p.x,my,p.x,p.y-p.h/2,k);seg.push({m:k,l:l-.5,i,on:1})}}));
  const gl=new T.PointLight(0xff9a3c,0,3,2);{const[a,b]=X(w/2,1200);gl.position.set(a,.5,b)}G.add(gl);
  const path=(l,i)=>i==(5>>(3-Math.ceil(l)));
  return t=>{for(const q of seg){const st=.2+(3-q.l)*.85+(path(q.l,q.i)?0:R0(q));const on=sm((t-st)/.45);q.m.emissiveIntensity=path(q.l,q.i)?on*.95:on*.35*(1-sm((t-st-.9)/.8))}gl.intensity=2.5*sm((t-2.9)/.7);put(c,mix([-.3,5.6,4.6],[0,4.2,4.3],sm(t/4)),[0,0,mix([.1],[.55],sm(t/4))[0]]);return[S,c]}})();
function R0(q){return((q.i*37%11)/11)*.5}

const shots=[file,phone,finger,dna,tree];
function draw(t){const i=Math.min(4,Math.max(0,Math.floor(t/4+1e-6))),u=Math.min(4,Math.max(0,t-i*4)),[S,c]=shots[i](u);if(S.userData.d){S.userData.d.position.set(u*.06,-u*.05,0);S.userData.k.intensity=260*(1+.025*Math.sin(t*5.1)+.02*Math.sin(t*8.7))}r.render(S,c)}
window.addEventListener('hf-seek',e=>draw(e.detail.time));window.__draw=draw;draw(0);
