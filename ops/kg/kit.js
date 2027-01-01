// Shared parts of the long Shorts (three.js, drawn frame by frame by kg.js)
import * as T from 'three'; import {RoomEnvironment} from 'a/environments/RoomEnvironment.js'; import {RoundedBoxGeometry} from 'a/geometries/RoundedBoxGeometry.js'; import {EffectComposer} from 'a/postprocessing/EffectComposer.js'; import {RenderPass} from 'a/postprocessing/RenderPass.js'; import {UnrealBloomPass} from 'a/postprocessing/UnrealBloomPass.js'; import {OutputPass} from 'a/postprocessing/OutputPass.js';
export {T,RoundedBoxGeometry}; const W=1080,H=1920;
export const sm=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)},mix=(a,b,u)=>a+(b-a)*u,hsl=(h,s=.9,l=.5)=>new T.Color().setHSL(((h%1)+1)%1,s,l),rnd=i=>{const x=Math.sin(i*127.1+3.3)*43758.5453;return x-Math.floor(x)},last=(a,t)=>{let l=0,h=a.length;while(l<h){const m=l+h>>1;a[m]<=t?l=m+1:h=m}return l-1};
export function stage(fov=50){
  const r=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true}); r.setSize(W,H); r.shadowMap.enabled=true; r.shadowMap.type=T.PCFShadowMap; r.toneMapping=T.NoToneMapping;
  const s=new T.Scene(),c=new T.PerspectiveCamera(fov,W/H,.1,160); s.environment=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture; s.environmentIntensity=.35;
  const e=new EffectComposer(r,new T.WebGLRenderTarget(W,H,{samples:4,type:T.HalfFloatType})); e.addPass(new RenderPass(s,c)); const bl=new UnrealBloomPass(new T.Vector2(W/2,H/2),.42,.5,.95); e.addPass(bl); e.addPass(new OutputPass());
  const o=document.createElement('canvas'); o.width=W; o.height=H; const x=o.getContext('2d'); document.body.append(o);
  return {r,s,c,e,bl,shot(words=[]){ e.render(); x.globalAlpha=1; x.drawImage(r.domElement,0,0); x.textAlign='center'; x.lineJoin='round'; for(const [t,y,z,col,al=1,k=1] of words){ if(al<=0)continue; x.globalAlpha=al; x.font=`800 ${z*k}px KG`; const fit=Math.min(1,980/x.measureText(t).width); x.font=`800 ${z*k*fit}px KG`; x.lineWidth=z*k*.17; x.strokeStyle='#0c0a1c'; x.strokeText(t,W/2,y); x.fillStyle=col; x.fillText(t,W/2,y)} return o.toDataURL('image/jpeg',.94) }}}
export const phys=(col,o={})=>new T.MeshPhysicalMaterial({color:col,roughness:.25,clearcoat:.8,clearcoatRoughness:.15,emissive:col,emissiveIntensity:.05,...o});
const f=new FontFace('KG','url(/Poppins-ExtraBold.ttf)'); document.fonts.add(await f.load());
