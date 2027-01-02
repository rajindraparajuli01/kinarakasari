// poster pictures of the yeti story (thumbnail, cover)
import {T,TALL,S,c,bloom,reset,hooks,shoot,look,fbm,air,snowfall,land,range,yeti} from './world.js';
window.setShot=()=>{reset();air('night',{sun:[7,15,-60],dens:.012,hi:.8,si:1.6});land((x,z)=>.5*fbm(x*.16,z*.16,2,4),-30,30,-40,10,160,160);range({z:-130,d:110,w:420,h:58});snowfall(2200,[-3,-2,1],[22,12,22],.05);const Y=yeti([0,0,-4],{frost:.35,eye:0xffc46a,open:1,col:0x6a5a4e,n:1.6});Y.A[0].rotation.x=Y.A[1].rotation.x=-.5;Y.A[1].rotation.z=.5;Y.A[0].rotation.z=-.5;Y.B.rotation.x=.16;Y.h.rotation.x=-.06;
const l=new T.SpotLight(0xffe2b0,60,20,.5,.9,1.5);l.position.set(-2.2,2.0,1.5);l.target.position.set(0,2.6,-4);S.add(l,l.target);const r=new T.DirectionalLight(0x8fb8ff,3);r.position.set(5,7,-16);S.add(r,r.target);bloom.strength=.3};
window.draw=()=>{if(TALL)look([.3,1.9,1.2],[.05,2.15,-4],32,1.1);else look([.1,1.9,.6],[-1.35,2.35,-4],38);hooks.forEach(h=>h(3.1));return shoot()};
