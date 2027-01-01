import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export {T};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
export const pop=(o,t,t0,d=.45,s=1)=>{const k=back((t-t0)/d);o.visible=t>t0;o.scale.setScalar(Math.max(.001,k*s))};
export const drop=(o,t,t0,y,h=4)=>{const x=cl((t-t0)/.38);o.visible=t>t0;const u=x<1?x*x:1;const q=t-t0-.38;o.position.y=y+h*(1-u)+(q>0?Math.abs(Math.sin(q*14))*.18*Math.exp(-q*7):0)};
const mc={};
export const M=(c,o={})=>{const k=c+JSON.stringify(o);return mc[k]||(mc[k]=new T.MeshStandardMaterial({color:c,roughness:.55,...o}))};
const me=(g,m,x=0,y=0,z=0)=>{const o=new T.Mesh(g,typeof m==='string'?M(m):m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
export const box=(w,h,d,c,x,y,z,r=.06)=>me(new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.01,h/2.01,d/2.01)),c,x,y,z);
export const cyl=(a,b,h,c,x,y,z,n=28)=>me(new T.CylinderGeometry(a,b,h,n),c,x,y,z);
export const sph=(r,c,x,y,z)=>me(new T.SphereGeometry(r,26,18),c,x,y,z);
export const cap=(r,l,c,x,y,z)=>me(new T.CapsuleGeometry(r,l,6,18),c,x,y,z);
export const tor=(r,q,c,x,y,z,a=6.2832)=>me(new T.TorusGeometry(r,q,12,32,a),c,x,y,z);
export const grp=(...a)=>{const g=new T.Group();a.forEach(o=>o&&g.add(o));return g};
export const at=(o,x=0,y=0,z=0,ry=0,s=1)=>{o.position.set(x,y,z);o.rotation.y=ry;o.scale.setScalar(s);return o};
// text on a plane; lines split by |
export function txt(s,w,h,{bg=null,fg='#16203a',size=0,pad=.08}={}){
 const S=220,c=document.createElement('canvas');c.width=w*S;c.height=h*S;const g=c.getContext('2d');
 if(bg){g.fillStyle=bg;g.fillRect(0,0,c.width,c.height)}
 const L=s.split('|');let f=size?size*S:c.height*(1-pad*2)/L.length/1.25;
 g.font=`800 ${f}px Baloo`;const mw=Math.max(...L.map(l=>g.measureText(l).width));const mx=c.width*(1-pad*2);if(mw>mx)f*=mx/mw;
 g.font=`800 ${f}px Baloo`;g.textAlign='center';g.textBaseline='middle';g.fillStyle=fg;
 L.forEach((l,i)=>g.fillText(l,c.width/2,c.height/2+(i-(L.length-1)/2)*f*1.18+f*.06));
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;
 const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t,transparent:true}));return m}
export function board(s,w,h,c='#ffffff',fg='#16203a',post=false){const g=grp(box(w,h,.16,c,0,0,0,.09));const p=txt(s,w*.95,h*.94,{fg});p.position.z=.086;g.add(p);if(post)g.add(cyl(.05,.05,1.6,'#7a5230',0,-h/2-.75,-.05));return g}
export function paper(s,c='#fffdf3',head='#d9482b'){const g=grp(box(1.3,1.75,.06,c,0,0,0,.03),box(1.3,.36,.07,head,0,.69,.005,.02));const p=txt(s,1.2,.34,{fg:'#fff'});p.position.set(0,.69,.045);g.add(p);
 for(let i=0;i<5;i++)g.add(box(i%2?.75:.98,.055,.02,'#b9bfd0',i%2?-.115:0,.32-i*.19,.035,.01));return g}
export function stamp(s='मान्य',c='#1f9d55'){const g=grp(tor(.36,.05,c));const p=txt(s,.6,.4,{fg:c});p.position.z=.02;g.add(p);g.rotation.z=.25;return g}
export function cross(s=1,c='#ef2b3d'){const a=box(.34,2,.3,c),b=box(.34,2,.3,c);a.rotation.z=.785;b.rotation.z=-.785;const g=grp(a,b);g.userData.s=s;return grp(at(g,0,0,0,0,s))}
export function tick(s=1,c='#17b26a'){const a=box(.26,.75,.24,c,-.3,-.12,0),b=box(.26,1.4,.24,c,.24,.16,0);a.rotation.z=.75;b.rotation.z=-.65;return grp(at(grp(a,b),0,0,0,0,s))}
export function glyph(s,c='#ffd21f',h=1.6){const g=grp();for(let i=0;i<7;i++){const p=txt(s,h,h,{fg:i==6?c:'#a86a00',pad:0});p.position.z=i*.03;g.add(p)}return g}
// characters
export function person(o={}){
 const {skin='#c98a5b',top='#2f7de1',leg='#33415c',hair='#1d1512',fem=false,saree=null,kurta=false,police=false,lawyer=false,glasses=false,mou=false,old=false,mood='smile',kid=false}=o;
 const g=grp(),b=grp();g.add(b);const H=old?'#a9a9b4':hair,tc=police?'#b9925a':lawyer?'#17181f':top,lc=police?'#a57f49':lawyer?'#20222c':leg;
 if(saree){b.add(cyl(.27,.47,1.0,saree,0,.52,0));b.add(cyl(.475,.48,.09,'#f4c430',0,.07,0));}
 else{for(const s of[-1,1]){b.add(cap(.125,.5,lc,s*.16,.4,0));b.add(box(.24,.14,.38,'#2a1c16',s*.16,.07,.06))}}
 b.add(cap(.31,.42,saree?'#b3204d':tc,0,1.2,0));
 if(kurta)b.add(cyl(.31,.38,.62,tc,0,.82,0));
 if(saree){const d=box(.24,1.15,.1,saree,.02,1.25,.29);d.rotation.z=-.62;b.add(d);const e=box(.3,1.1,.08,saree,-.27,1.05,-.27);b.add(e)}
 if(police){b.add(cyl(.33,.33,.1,'#5b3416',0,.93,0));b.add(box(.14,.12,.04,'#ffd34d',0,.93,.33));b.add(box(.2,.09,.03,'#ffd34d',.15,1.35,.3))}
 if(lawyer){b.add(box(.2,.34,.05,'#ffffff',0,1.36,.29));const x=box(.08,.26,.05,'#ffffff',-.05,1.14,.32),y=box(.08,.26,.05,'#ffffff',.05,1.14,.32);x.rotation.z=-.2;y.rotation.z=.2;b.add(x,y)}
 const h=grp();h.position.set(0,1.98,0);b.add(h);
 h.add(sph(.42,skin));for(const s of[-1,1]){h.add(sph(.09,skin,s*.41,-.02,0));
  h.add(sph(.092,'#ffffff',s*.15,.04,.35));h.add(sph(.052,'#15110f',s*.15,.035,.425))}
 h.add(sph(.06,skin,0,-.06,.42));
 const hh=new T.Mesh(new T.SphereGeometry(.455,28,18,0,6.283,0,1.78),M(H));hh.rotation.x=-.8;hh.position.set(0,.035,-.03);if(!police)for(let i=0;i<5;i++){const q=sph(.13,H,-.26+i*.13,.36+(i==2?.05:i%4?.03:0),.17);q.scale.set(1,.75,1);h.add(q)}hh.castShadow=true;h.add(hh);
 if(fem){h.add(sph(.2,H,0,-.05,-.42));h.add(box(.16,.75,.14,H,0,-.4,-.42));h.add(sph(.035,'#d81e3a',0,.17,.4));for(const s of[-1,1])h.add(sph(.045,'#ffd34d',s*.42,-.14,.04))}
 const br=[];for(const s of[-1,1]){const q=box(.16,.04,.04,H,s*.16,.19,.38,.015);h.add(q);br.push(q)}
 const mo=grp();h.add(mo);mo.position.set(0,-.2,.37);
 let cm=null;const setMood=m=>{if(m===cm)return;cm=m;mo.clear();const a=m==='sad'||m==='angry';if(m==='o'){const e=sph(.075,'#5a1520',0,0,0);e.scale.z=.4;mo.add(e)}else{const e=tor(.09,.022,'#5a1520',0,a?-.05:.04,0,3.1416);e.rotation.z=a?0:3.1416;mo.add(e)}
  br[0].rotation.z=m==='angry'?-.45:a||m==='o'?.35:0;br[1].rotation.z=-br[0].rotation.z;br.forEach(q=>q.position.y=m==='o'?.25:.19)};setMood(mood);
 if(mou){const m=box(.26,.07,.07,H,0,-.13,.4,.03);h.add(m)}
 if(glasses)for(const s of[-1,1])h.add(tor(.12,.018,'#222222',s*.155,.03,.41));
 if(police){h.add(cyl(.5,.42,.2,'#8d6a38',0,.37,0));h.add(cyl(.43,.43,.1,'#3a2412',0,.25,0));const v=box(.5,.05,.28,'#1c1208',0,.22,.4);v.rotation.x=.2;h.add(v);h.add(sph(.06,'#ffd34d',0,.36,.45))}
 const arm=s=>{const a=grp();a.position.set(s*.34,1.45,0);a.add(cap(.095,.36,saree?'#b3204d':tc,0,-.22,0));a.add(cap(.08,.16,skin,0,-.5,0));a.add(sph(.105,skin,0,-.66,0));a.rotation.z=s*.22;b.add(a);return a};
 g.userData={b,h,L:arm(-1),R:arm(1),mood:setMood};if(kid)g.scale.setScalar(.65);
 g.anim=(t,k={})=>{const u=g.userData;b.position.y=Math.abs(Math.sin(t*(k.walk?9:3)))*(k.walk?.1:.03);h.rotation.z=Math.sin(t*2.2)*.06;h.rotation.y=(k.look||0)+Math.sin(t*1.3)*.1+(k.no?Math.sin(t*11)*.32:0);
  u.L.rotation.set(k.lx||0,0,-(k.l??.22)-Math.sin(t*4)*.05);u.R.rotation.set(k.rx||0,0,(k.r??.22)+Math.sin(t*4+1)*.05);if(k.walk){u.L.rotation.x=Math.sin(t*9)*.6;u.R.rotation.x=-Math.sin(t*9)*.6}b.rotation.z=k.shake?Math.sin(t*38)*.025:0};
 g.anim(0);return g}
// props
export function lock(s=1){const g=grp(box(1,.85,.42,'#f5b301',0,0,0,.12),tor(.33,.09,'#c4cad6',0,.42,0,3.1416),cyl(.1,.1,.03,'#5a3b00',0,.05,.215),box(.08,.24,.03,'#5a3b00',0,-.09,.22,.01));g.children[2].rotation.x=1.571;return grp(at(g,0,0,0,0,s))}
export function door(c='#8a4b2a'){const g=grp(box(1.75,3,.2,'#f3e4c9',0,1.5,-.06),box(1.42,2.78,.2,c,0,1.39,.03));for(const y of[.8,2])for(const x of[-.34,.34])g.add(box(.48,.92,.06,'#a5613a',x,y,.13));g.add(sph(.08,'#ffd34d',.56,1.35,.2));
 for(let i=0;i<9;i++)g.add(sph(.085,i%2?'#ff9a1f':'#ffd21f',-.8+i*.2,2.93-Math.sin(i/8*3.14)*.16,.2));return g}
export function wall(c='#e98f6b',w=4.4){return grp(box(w,3.5,.3,c,0,1.75,-.28,.08))}
export function house(c='#ffd9a0',r='#d8452e'){const g=grp(box(2.4,1.7,1.9,c,0,.85,0));const f=me(new T.ConeGeometry(2.05,1.15,4),r,0,2.26,0);f.rotation.y=.785;g.add(f,box(.62,1.1,.1,'#7a3f21',0,.56,.96),box(2.7,.12,2.2,'#b9b2a5',0,.06,0));for(const s of[-1,1]){g.add(box(.5,.5,.08,'#6fc7f2',s*.78,1.02,.95),box(.6,.07,.14,'#fff',s*.78,.73,.97))}g.add(sph(.05,'#ffd34d',.2,.56,1.03),box(.3,.7,.3,'#b5563d',.7,2.5,-.3));return g}
export function court(label='SUPREME COURT'){const g=grp();for(let i=0;i<3;i++)g.add(box(4.3-i*.3,.16,2.1-i*.25,'#e8d6b8',0,.08+i*.16,0,.03));g.add(box(3.4,1.5,1.1,'#c96f4a',0,1.2,-.2));for(let i=0;i<6;i++)g.add(cyl(.12,.14,1.42,'#fff4dd',-1.45+i*.58,1.17,.55));g.add(box(3.7,.36,1.6,'#fff4dd',0,2.05,.05));
 const p=txt(label,3.4,.32,{fg:'#7a2d12'});p.position.set(0,2.05,.87);g.add(p,cyl(.75,.8,.3,'#fff4dd',0,2.35,0));const d=new T.Mesh(new T.SphereGeometry(.72,28,16,0,6.283,0,1.571),M('#f0b27a'));d.position.y=2.5;d.castShadow=true;g.add(d,cyl(.02,.02,.75,'#888',0,3.5,0));
 ['#ff9933','#ffffff','#138808'].forEach((c,i)=>g.add(box(.5,.11,.02,c,.27,3.78-i*.11,0,.005)));return g}
export function gavel(){const h=cyl(.3,.3,.85,'#8b4a22');h.rotation.z=1.571;const g=grp(h);for(const s of[-1,1]){const r=cyl(.33,.33,.1,'#ffcf4a',s*.3,0,0);r.rotation.z=1.571;g.add(r)}const k=cyl(.075,.095,1.7,'#a5602f',0,0,.95);k.rotation.x=1.571;g.add(k);const p=grp(g);g.position.z=-1.8;g.position.y=.1;p.userData.hit=(t,t0)=>{const u=(t-t0);p.rotation.x=u<0?.75+Math.sin(t*3)*.05:u<.12?.75*(1-u/.12):.28*Math.exp(-u*6)*Math.abs(Math.sin(u*16))};return p}
export const block=()=>grp(cyl(.6,.68,.2,'#6d3817',0,.1,0),cyl(.5,.5,.08,'#a5602f',0,.23,0));
export function phone(scr,c='#1b2233'){const g=grp(box(1.75,3.2,.2,c,0,0,0,.18),box(1.58,2.95,.03,'#0f3d6b',0,0,.1,.12));if(scr){scr.position.z+=.12;g.add(scr)}g.add(box(.4,.07,.03,'#000',0,1.36,.12,.03));return g}
export const btn=(c='#ef2b3d')=>{const g=grp(cyl(.27,.27,.1,c));g.children[0].rotation.x=1.571;const h=box(.32,.11,.06,'#fff',0,0,.07,.05);g.add(h);return g};
export function book(s,c='#143c8c'){const g=grp(box(2,2.6,.5,'#fff6dd',.04,0,0,.04),box(2.12,2.75,.1,c,0,0,.27),box(2.12,2.75,.1,c,0,0,-.27),box(.14,2.75,.62,c,-1.03,0,0));const p=txt(s,1.85,1.7,{fg:'#ffd34d'});p.position.set(.02,0,.326);g.add(p);return g}
export const coin=()=>{const g=grp(cyl(.3,.3,.08,'#ffc42e'));g.children[0].rotation.x=1.571;const p=txt('₹',.44,.44,{fg:'#8a5a00',pad:0});p.position.z=.045;g.add(p);return g};
export const note=()=>{const g=grp(box(.9,.44,.03,'#7ed09a',0,0,0,.01));const p=txt('₹500',.7,.36,{fg:'#0d5a34'});p.position.z=.02;g.add(p);return g};
export const carton=(s='',c='#c99255')=>{const g=grp(box(1,.8,.85,c,0,.4,0,.03),box(.2,.81,.86,'#e8c48f',0,.4,0,.01));if(s){const p=txt(s,.95,.4,{fg:'#c3132a'});p.position.set(0,.42,.44);g.add(p)}return g};
export const bag=()=>grp(box(.75,.95,.36,'#e0457b',0,.55,0,.12),box(.36,.07,.07,'#333',0,1.2,0),box(.05,.24,.05,'#333',-.15,1.1,0,.02),box(.05,.24,.05,'#333',.15,1.1,0,.02),box(.77,.08,.37,'#fff',0,.55,0,.02));
export function bars(w=2.6,h=3){const g=grp(box(w,.16,.2,'#3b4254',0,h,0),box(w,.16,.2,'#3b4254',0,.08,0));for(let i=0;i<7;i++)g.add(cyl(.055,.055,h,'#6b7489',-w/2+.12+i*(w-.24)/6,h/2,0,12));return g}
export function clock(){const f=cyl(1.1,1.1,.22,'#ffffff');f.rotation.x=1.571;const g=grp(f,tor(1.1,.12,'#d8452e'));for(let i=0;i<12;i++){const a=i*.5236;g.add(box(.07,.2,.04,'#222',Math.sin(a)*.86,Math.cos(a)*.86,.12,.01));g.children.at(-1).rotation.z=-a}const hand=(l,w)=>{const p=grp(box(w,l,.05,'#16203a',0,l/2,.16,.02));g.add(p);return p};const H=hand(.52,.11),m=hand(.8,.07);g.userData={H,m};return g}
export function calendar(a,b){const g=grp(box(1.9,2,.2,'#ffffff',0,0,0,.08),box(1.9,.5,.23,'#e0342c',0,.76,.005,.06));const p=txt(a,1.7,.46,{fg:'#fff'});p.position.set(0,.75,.125);const q=txt(b,1.7,1.35,{fg:'#16203a'});q.position.set(0,-.22,.105);g.add(p,q);for(const s of[-1,1])g.add(tor(.11,.03,'#555',s*.5,1.03,0));return g}
export function scales(){const g=grp(cyl(.55,.65,.15,'#c98a1b',0,.08,0),cyl(.07,.1,2.5,'#e8a92c',0,1.35,0),sph(.14,'#ffcf4a',0,2.65,0));const b=grp(box(2.6,.1,.1,'#e8a92c'));b.position.y=2.5;g.add(b);const P=[-1,1].map(s=>{const p=grp(cyl(.5,.3,.14,'#ffcf4a',0,-1.05,0));for(const q of[-.4,.4]){const l=cyl(.012,.012,1.08,'#9a6a10',q/2,-.5,0,6);l.rotation.z=q>0?.38:-.38;p.add(l)}g.add(p);return p});
 g.userData.tilt=a=>{b.rotation.z=a;[-1,1].forEach((s,i)=>P[i].position.set(s*1.25*Math.cos(a),2.5+s*1.25*Math.sin(a),0))};g.userData.tilt(0);return g}
export function wheelchair(){const g=grp(box(.7,.1,.6,'#2457c5',0,.55,0),box(.7,.75,.1,'#2457c5',0,.95,-.3));for(const s of[-1,1]){const w=tor(.4,.05,'#222',s*.42,.42,-.05);w.rotation.y=1.571;const v=tor(.13,.04,'#222',s*.33,.15,.42);v.rotation.y=1.571;g.add(w,v)}return g}
export function glass(){const l=cyl(.55,.55,.04,new T.MeshStandardMaterial({color:'#bfe8ff',transparent:true,opacity:.45}));l.rotation.x=1.571;l.castShadow=false;const h=box(.16,.95,.16,'#7a3f21',0,-1.08,0);return grp(tor(.55,.08,'#ffcf4a'),l,h)}
export function cuffs(){const g=grp(tor(.28,.06,'#cfd5e2',-.4,0,0),tor(.28,.06,'#cfd5e2',.4,0,0),box(.26,.07,.07,'#9aa3b5'));return g}
export const tree=()=>grp(cyl(.09,.12,.7,'#7a5230',0,.35,0),sph(.45,'#3fae5a',0,1,0),sph(.32,'#57c46f',.24,1.28,.1));
