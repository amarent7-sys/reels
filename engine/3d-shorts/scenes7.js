// Devotional look (Simply Devotional India): New Year 2027 long video (FMT=wide) + reel (vertical).
// Scenes are lists of [object, [x,y,z,turn,size], time or spoken word, motion] through sc(), as in scenes6.js.
// Props here: diya, diyas, kalash, lotus, om, bell, temple, sun, moon, tulsi, thali, shankh, flute, trishul, bow, gada,
// modak, kite, laddu, gulal, rakhi, mala, rangoli, petals, sparks, gudi, lingam, matki, wheel, soop, cane. No deity figures.
import * as K from './kit.js';
import {pops} from './scenes3.js';
import {A} from './scenes6.js';
const {T,M,at,ss,cl,person,board,glyph,calendar,book,coin,clock,carton,grp,box,cyl,txt,sph,tor,cap,tick,tree,cross}=K;
const S=Math.sin,C=Math.cos,PI=Math.PI,WD=new URLSearchParams(location.search).get('fmt')==='wide';
const bob=(o,t,k,b)=>{o.position.y=b[1]+S(t*2+b[0])*.07},spin=(o,t)=>{o.rotation.y=t*.9},sway=(o,t,k,b)=>{o.rotation.y=b[3]+S(t*1.8+b[0])*.16},rock=(o,t,k,b)=>{o.rotation.z=S(t*3+b[0])*.08},slow=(o,t)=>{o.rotation.y=t*.35};
const sc=f=>(G,w)=>{const I=f(w).map(([o,p,k=-1,m])=>{const b=[p[0],p[1],p[2]??0,p[3]??0,p[4]??1];at(o,...b);G.add(o);return{o,b,k:typeof k==='string'?w(k)-.08:k,m}});
 return t=>I.forEach(({o,b,k,m})=>{if(k<0){o.visible=true;o.scale.setScalar(b[4])}else pops(o,t,k,b[4]);if(m){for(const q of Array.isArray(m)?m:[m])typeof q==='function'?q(o,t,k,b):o.anim(t,q)}o.traverse(c=>c.userData.tick&&c.userData.tick(t))})};
const E=(c,i=1.4)=>M(c,{emissive:c,emissiveIntensity:i});
const B=(s,w=2.6,h=.72,c='#ffd21f',f='#5a1a00')=>board(s,w,h,c,f);
const SF='#ff7a1f',GD='#e8a92c',CU='#c8692a',RD='#d81e3a',GN='#3fae5a',W_='#fff';
// people (fictional)
const RAM={top:'#2f7de1',kurta:true,mou:true},MAA={fem:true,saree:'#d6336c'},DID={fem:true,saree:'#f4a300'},BAB={old:true,kurta:true,top:'#f5efe0',mou:true,glasses:true},DAD={old:true,fem:true,saree:'#8d2fb5'},KID={kid:true,top:'#ff7a45'},GIRL={kid:true,fem:true,top:'#e0457b'};
const PRAY={l:-.32,r:-.32,lx:-1.15,rx:-1.15},JOY={l:2.4,r:2.4},WAVE={r:2.3},HI={r:1.3},SHOW={l:1.3};
// props
function flame(s=1){const a=sph(.1,E('#ff9a1f',2)),b=sph(.055,E('#fff3b0',2.4),0,-.02,.02);a.scale.set(1,1.8,1);b.scale.set(1,1.6,1);a.castShadow=false;b.castShadow=false;const g=grp(a,b);const ph=Math.random()*6;g.userData.tick=t=>{g.scale.set(s*(1+.06*S(t*11+ph)),s*(1+.16*S(t*13+ph)+.06*S(t*29)),s)};return g}
function diya(){const g=grp(cyl(.3,.15,.16,'#b9481f',0,.08,0),tor(.27,.035,'#d8652f',0,.16,0),cyl(.02,.02,.08,'#fff1c8',.12,.2,0,6));g.children[1].rotation.x=1.571;const f=flame();f.position.set(.12,.33,0);g.add(f);return g}
const diyas=(n=5,r=1.6,z=0)=>{const g=grp();for(let i=0;i<n;i++){const x=n>1?-r+2*r*i/(n-1):0,d=diya();d.position.set(x,0,z+Math.abs(x)*-.2);g.add(d)}return g};
function kalash(sprout=false){const b=sph(.45,CU,0,.45,0);b.scale.y=.9;const g=grp(b,cyl(.17,.24,.22,CU,0,.9,0),tor(.22,.045,GD,0,1.02,0),tor(.44,.03,RD,0,.55,0));g.children[2].rotation.x=g.children[3].rotation.x=1.571;
 if(sprout){for(let i=0;i<16;i++){const a=i*2.4,q=cyl(.015,.015,.45,GN,S(a)*.13,1.2,C(a)*.13,5);q.rotation.set(C(a)*.25,0,S(a)*.25);g.add(q)}}
 else{for(let i=0;i<6;i++){const a=i*1.047,l=box(.12,.45,.03,'#2f9e5a',S(a)*.18,1.15,C(a)*.18,.02);l.rotation.set(C(a)*.6,a,S(a)*-.6);g.add(l)}g.add(sph(.2,'#8a5a2b',0,1.22,0))}
 return g}
function lotus(c='#ff7eb6',c2='#ffc1dc'){const g=grp(cyl(.75,.75,.04,'#2f9e5a',0,0,0,32),sph(.15,'#ffd21f',0,.2,0));for(const [n,r,col,tilt,y] of [[9,.34,c,.9,.16],[7,.2,c2,.45,.2]])for(let i=0;i<n;i++){const a=i/n*6.283,p=sph(.2,col,0,0,0);p.scale.set(.42,1,.16);const h=grp(p);p.position.y=.18;h.rotation.set(0,a,0);p.rotation.x=tilt;p.position.z=r*.6;h.position.y=y;g.add(h)}return g}
const om=(c='#ffd21f',h=1.5)=>glyph('ॐ',c,h);
function bell(){const g=grp(cyl(.12,.42,.55,GD,0,-.28,0),sph(.13,GD,0,0,0),tor(.42,.04,'#c98a1b',0,-.55,0),sph(.08,'#9a6a10',0,-.6,0),cyl(.025,.025,.6,'#8a5a2b',0,.35,0,6));g.children[2].rotation.x=1.571;return grp(g)}
function temple(){const g=grp();for(let i=0;i<3;i++)g.add(box(3-i*.3,.16,2-i*.2,'#e8d6b8',0,.08+i*.16,0,.03));g.add(box(1.9,1.5,1.3,'#fff1d6',0,1.2,-.1),box(.6,.95,.06,'#b3361a',0,.95,.56,.05));
 for(const x of[-.75,.75])g.add(cyl(.09,.11,1.5,'#f7d9a0',x,1.2,.62));g.add(box(2.1,.2,1.5,'#f08a3c',0,2.02,-.1,.04));
 for(let i=0;i<4;i++)g.add(cyl(.95-i*.2,1.05-i*.2,.42,i%2?'#f5a142':'#f08a3c',0,2.32+i*.4,-.1,8));g.add(sph(.18,GD,0,3.95,-.1),cyl(.02,.02,.9,'#7a5230',0,4.35,-.1,6));
 const fl=box(.5,.3,.02,SF,.25,4.62,-.1,.01);fl.userData.tick=t=>{fl.rotation.y=S(t*4)*.3};g.add(fl);for(let i=0;i<7;i++)g.add(sph(.07,i%2?'#ff9a1f':'#ffd21f',-.6+i*.2,1.9-S(i/6*PI)*.15,.58));return g}
function sun(){const g=grp(sph(.62,E('#ffb020',1.1)));const r=grp();for(let i=0;i<12;i++){const q=box(.13,.42,.06,E('#ffd21f',1.2),0,0,0,.03);const a=i/12*6.283;q.position.set(S(a)*.88,C(a)*.88,0);q.rotation.z=-a;r.add(q)}g.add(r);r.userData.tick=t=>{r.rotation.z=t*.4};return g}
const moon=()=>grp(sph(.5,E('#fff2c4',.55)));
function tulsi(){const g=grp(box(.9,.75,.9,'#c4562a',0,.38,0,.08),box(1,.1,1,'#e07a45',0,.78,0,.03),cyl(.03,.04,.8,'#5b3a1a',0,1.15,0,6));for(let i=0;i<22;i++){const a=i*2.4,r=.08+(i%5)*.06,y=1.0+(i/22)*.75;g.add(sph(.09,i%3?GN:'#2f8a48',S(a)*r,y,C(a)*r))}return g}
function thali(){const g=grp(cyl(.8,.75,.06,GD,0,.03,0,36),tor(.78,.04,'#c98a1b',0,.07,0));g.children[1].rotation.x=1.571;const d=diya();d.scale.setScalar(.8);g.add(d);
 [[RD,.45,.2],['#fff4d0',-.45,.15],['#ff9a1f',.1,-.5]].forEach(([c,x,z])=>{g.add(cyl(.15,.12,.08,'#c98a1b',x,.1,z),sph(.1,c,x,.16,z))});for(let i=0;i<6;i++)g.add(sph(.07,'#ff8c1a',-.5+i*.08,.1,.45-i*.05));return g}
function shankh(){const a=cyl(.03,.3,.9,'#fff6e8',0,0,0,20);a.rotation.z=1.571;const g=grp(a,sph(.3,'#fff6e8',.45,0,0),sph(.16,'#ffb3c1',.62,0,.12));for(let i=0;i<3;i++){const r=tor(.2-i*.05,.03,'#f1e4cf',.35,0,0);r.rotation.y=1.571;r.position.x=.3-i*.2;g.add(r)}return grp(g)}
function feather(){const s=sph(.2,'#2f9e5a',0,0,0);s.scale.set(.6,1.3,.12);const e=sph(.08,'#1f4fd1',0,.08,.03);e.scale.z=.2;const f=sph(.045,GD,0,.08,.045);f.scale.z=.2;return grp(s,e,f,cyl(.012,.012,.6,'#d9c89a',0,-.45,0,5))}
function flute(){const f=cyl(.05,.05,2,'#a0662a',0,0,0,12);f.rotation.z=1.571;const g=grp(f);for(let i=0;i<6;i++)g.add(sph(.025,'#3a2410',-.5+i*.18,.045,0));g.add(tor(.055,.02,GD,.85,0,0),tor(.055,.02,GD,-.85,0,0));g.children.at(-1).rotation.y=g.children.at(-2).rotation.y=1.571;const p=feather();p.position.set(-.95,.35,0);p.rotation.z=.5;g.add(p);return g}
function trishul(){const g=grp(cyl(.04,.04,2.6,'#b0b7c6',0,1.3,0,8),box(.9,.08,.08,'#b0b7c6',0,2.55,0,.02));for(const x of[-.42,0,.42]){g.add(box(.08,x?.55:.75,.08,'#c9d0de',x,2.55+(x?.3:.4),0,.02));const c=new T.Mesh(new T.ConeGeometry(.08,.2,8),M('#c9d0de'));c.position.set(x,2.55+(x?.67:.87),0);g.add(c)}
 g.add(cyl(.16,.03,.2,'#c8692a',0,2.0,0,14),cyl(.03,.16,.2,'#c8692a',0,1.8,0,14),tor(.06,.015,RD,0,1.9,0));g.children.at(-1).rotation.x=1.571;return g}
function bow(){const a=tor(1,.05,'#8a4b2a',0,0,0,PI);a.rotation.z=-PI/2;const s=cyl(.01,.01,2,'#f3e4c9',0,0,0,4);const r=cyl(.025,.025,2.3,'#c98a1b',-.35,0,0,6);r.rotation.z=1.571;const tp=new T.Mesh(new T.ConeGeometry(.07,.25,8),M('#c9d0de'));tp.rotation.z=-1.571;tp.position.set(.9,0,0);const g=grp(a,s,r,tp);for(const y of[-.1,.1]){const q=box(.2,.06,.02,RD,-1.45,y,0,.01);q.rotation.z=y*4;g.add(q)}return grp(g)}
function flag(c=SF){const g=grp(cyl(.03,.03,2.4,'#7a5230',0,1.2,0,6));const f=box(.8,.5,.02,c,.42,2.15,0,.01);f.userData.tick=t=>{f.rotation.y=S(t*3.5)*.25};g.add(f,sph(.06,GD,0,2.42,0));return g}
const gada=()=>grp(cyl(.06,.07,1.4,'#c98a1b',0,.7,0,10),sph(.4,GD,0,1.65,0),tor(.4,.05,'#c98a1b',0,1.65,0),sph(.09,GD,0,2.1,0),sph(.1,'#c98a1b',0,0,0));
function modak(){const b=sph(.2,'#fff0c8',0,.16,0);b.scale.y=.85;const c=new T.Mesh(new T.ConeGeometry(.09,.18,12),M('#fff0c8'));c.position.y=.38;return grp(b,c)}
const plate=(mk,n=5,c=GD)=>{const g=grp(cyl(.7,.62,.06,c,0,.03,0,32));for(let i=0;i<n;i++){const a=i/n*6.283,o=mk();o.position.set(i?S(a)*.38:0,.06+(i?0:.2),i?C(a)*.38:0);if(!i)o.scale.setScalar(1.1);g.add(o)}return g};
const laddu=()=>grp(sph(.17,'#d9912e',0,.16,0),sph(.03,'#fff4d0',.1,.26,.1),sph(.03,'#fff4d0',-.08,.28,.08));
function kite(c='#ff4d5e',c2='#ffd21f'){const d=box(.9,.9,.03,c,0,0,0,.02);d.rotation.z=.785;const e=box(.32,.32,.035,c2,0,.32,.01,.01);e.rotation.z=.785;const g=grp(d,e,cyl(.012,.012,1.25,'#5b3a1a',0,0,.03,4));for(let i=0;i<4;i++){const q=box(.12,.08,.02,i%2?c2:c,S(i)*.1,-.75-i*.2,0,.01);q.rotation.z=.6;g.add(q)}return g}
function gulal(){const g=grp();[['#ff3d8b',-.55],['#2fd07a',0],['#ffd21f',.55]].forEach(([c,x],i)=>{g.add(cyl(.3,.22,.2,'#c8692a',x,.1,i==1?.25:0),sph(.26,c,x,.22,i==1?.25:0))});return g}
function puff(c){const g=grp();for(let i=0;i<14;i++){const p=sph(.07+.05*(i%3),c,0,0,0);p.castShadow=false;const a=i*2.4,ph=i*.37;p.userData.tick=t=>{const u=((t*.5+ph)%1);p.position.set(S(a)*u*1.4,u*1.6,C(a)*u*.8);p.scale.setScalar(1.4*(1-u)+.2)};g.add(p)}return g}
function rakhi(){const g=grp(tor(.5,.025,'#ff3d6e'));const c=cyl(.22,.22,.08,GD);c.rotation.x=1.571;g.add(c);for(let i=0;i<8;i++){const a=i/8*6.283;g.add(sph(.09,i%2?'#ff3d6e':'#ffd21f',S(a)*.28,C(a)*.28,.02))}g.add(sph(.09,RD,0,0,.06));return g}
function mala(n=30){const g=grp();for(let i=0;i<n;i++){const a=i/n*6.283;g.add(sph(.075,'#8a3b12',S(a)*.62,C(a)*.62,0))}g.add(sph(.11,'#8a3b12',0,-.75,0),cyl(.06,.02,.3,RD,0,-.98,0,8));return g}
function rangoli(R=1.5){const g=grp();const cs=['#ff3d8b','#ffd21f','#2fd07a','#2f7de1','#ff7a1f','#fff'];for(let i=0;i<5;i++){const r=tor(R*(1-i*.18),.06,cs[i],0,0,0);r.rotation.x=1.571;r.castShadow=false;g.add(r)}for(let i=0;i<12;i++){const a=i/12*6.283,p=sph(.11,cs[i%5],S(a)*R*.66,0,C(a)*R*.66);p.scale.y=.3;g.add(p)}g.add(sph(.18,'#ffd21f',0,0,0));return g}
function petals(n=24,wd=4,h=4.4){const g=grp();for(let i=0;i<n;i++){const p=sph(.06+(i%3)*.02,i%3?'#ff8c1a':'#ffd21f',0,0,0);p.castShadow=false;p.scale.y=.55;const x=(((i*.618)%1)-.5)*2*wd,z=((i*.37)%1)*1.6-.3,ph=(i*.29)%1,sp=.22+(i%4)*.05;p.userData.tick=t=>{const u=(t*sp+ph)%1;p.position.set(x+S(t*1.5+i)*.2,h*(1-u)-.1,z);p.rotation.set(t*2+i,t,0)};g.add(p)}return g}
function sparks(n=22,wd=3.6,h=3.6){const g=grp();for(let i=0;i<n;i++){const p=sph(.05,E(i%2?'#ffe27a':'#ffffff',2),(((i*.618)%1)-.5)*2*wd,.4+((i*.41)%1)*h,((i*.7)%1)-.4);p.castShadow=false;p.userData.tick=t=>{p.scale.setScalar(.3+Math.max(0,S(t*4+i*1.7))*1.2)};g.add(p)}return g}
function gudi(){const g=grp(cyl(.04,.04,2.6,'#8a5a2b',0,1.3,0,8));const cl2=cyl(.05,.4,.9,'#ffb000',0,2.25,0,16);const k=sph(.24,CU,0,2.78,0);k.scale.y=-.9;const n=cyl(.1,.14,.14,CU,0,2.58,0);g.add(cl2,k,n);for(let i=0;i<10;i++){const a=i/10*6.283;g.add(sph(.06,i%2?'#ff8c1a':'#ffd21f',S(a)*.2,2.62,C(a)*.2))}for(let i=0;i<5;i++){const l=box(.08,.35,.02,'#2f9e5a',-.15+i*.08,2.55,.2,.01);l.rotation.z=-.4+i*.2;g.add(l)}return g}
function lingam(){const y=cyl(.75,.8,.25,'#5f6470',0,.13,0,36),s=box(.35,.12,.35,'#5f6470',.8,.2,0,.04),l=cap(.32,.45,'#3f4450',0,.7,0);const g=grp(y,s,l);for(let i=0;i<3;i++)g.add(box(.5,.035,.02,'#f5f5f5',0,.78-i*.08,.32,.01));g.add(sph(.045,RD,0,.92,.31));for(const a of[-.35,0,.35]){const b=sph(.12,'#2f9e5a',S(a)*.3,1.15,.15);b.scale.set(.5,1,.15);b.rotation.z=a*2;g.add(b)}return g}
function matki(){const b=sph(.4,'#a85a2a',0,.4,0);b.scale.y=.9;const g=grp(b,cyl(.2,.25,.15,'#a85a2a',0,.8,0),tor(.22,.04,'#c97a3a',0,.88,0),sph(.19,'#fffdf3',0,.9,0),tor(.4,.02,RD,0,.5,0));g.children[2].rotation.x=g.children[4].rotation.x=1.571;return g}
function wheel(){const g=grp(tor(1,.08,'#a0662a'),tor(.2,.06,GD),cyl(.12,.12,.2,GD));g.children[2].rotation.x=1.571;for(let i=0;i<8;i++){const q=box(.05,.9,.05,'#c98a1b',0,0,0,.02);q.rotation.z=i*.785;g.add(q)}g.userData.tick=t=>{g.rotation.z=t*.5};return grp(g)}
function soop(){const g=grp(box(1.3,.08,1,GD,0,.04,0,.04),box(1.3,.3,.08,GD,0,.18,-.46,.03));[['#ffcf4a',-.3,0],['#ff7a1f',.15,.15],['#2f9e5a',.35,-.2],[RD,-.1,-.25],['#ffcf4a',.4,.25]].forEach(([c,x,z])=>g.add(sph(.13,c,x,.2,z)));return g}
const cane=()=>{const g=grp();for(const x of[-.15,0,.15]){const c=cyl(.05,.05,2.2,'#6b8e23',x,1.1,0,8);c.rotation.z=x*.4;g.add(c);for(let i=0;i<5;i++)g.add(tor(.055,.015,'#4f6b12',x*(1-i*.02),.3+i*.42,0))}return g};
const water=(r=3)=>{const m=cyl(r,r,.06,M('#4fb3e8',{roughness:.2,transparent:true,opacity:.85}),0,.03,0,48);return grp(m)};
function hands(){const g=grp();for(const s of[-1,1]){const p=box(.5,.7,.1,'#c98a5b',s*.28,0,0,.12);p.rotation.z=s*-.15;g.add(p);for(let i=0;i<4;i++)g.add(cap(.045,.2,'#c98a5b',s*(.12+i*.1),.46,0))}return g}
function stars(n=14){const g=grp();for(let i=0;i<n;i++){const p=sph(.06,E('#fff7c2',1.5),(((i*.618)%1)-.5)*7,2.6+((i*.41)%1)*1.4,-1.2);p.castShadow=false;p.userData.tick=t=>{p.scale.setScalar(.5+Math.max(0,S(t*3+i))*.9)};g.add(p)}return g}
function orbit(){const g=grp(sph(.35,E('#ffb020',1)),tor(1.1,.015,'#fff3dc'),tor(1.6,.015,'#fff3dc'));g.children[1].rotation.x=g.children[2].rotation.x=1.3;const p=sph(.14,'#6fb7ff',1.1,0,0),q=sph(.18,'#ff8a5c',-1.6,0,0);g.add(p,q);g.userData.tick=t=>{p.position.set(C(t)*1.1,S(t)*.29,S(t)*1.06);q.position.set(C(t*.6+2)*1.6,S(t*.6+2)*.43,S(t*.6+2)*1.54)};return g}
const chapter=(n,s)=>{const g=grp(box(4.6,1.3,.18,'#fff3d6',0,0,0,.1),box(4.75,1.45,.1,GD,0,0,-.06,.1));const b=cyl(.5,.5,.2,SF,-1.85,0,.1);b.rotation.x=1.571;const p=txt(n,.8,.8,{fg:'#fff',pad:0});p.position.set(-1.85,0,.21);const q=txt(s,3.2,.8,{fg:'#7a2d12'});q.position.set(.5,0,.1);g.add(b,p,q);return g};
const cal=(m,d)=>calendar(m,d);
const gita=()=>book('श्रीमद्|भगवद्गीता','#a33a00');
const quiz=()=>glyph('?','#ffd21f',1.5);
const mins=(s='5 मिनट')=>{const c=clock();const b=board(s,1.5,.45,'#ffd21f','#5a1a00');b.position.set(0,-1.45,.1);c.add(b);return c};
const heart=()=>{const s=new T.Shape();s.moveTo(0,-.5);s.bezierCurveTo(-.9,.1,-.45,.75,0,.32);s.bezierCurveTo(.45,.75,.9,.1,0,-.5);const m=new T.Mesh(new T.ExtrudeGeometry(s,{depth:.18,bevelEnabled:true,bevelSize:.04,bevelThickness:.04,bevelSegments:2}),M('#ff3d6e'));m.castShadow=true;return grp(m)};
const coins=(n=5)=>{const g=grp();for(let i=0;i<n;i++){const c=coin();c.rotation.x=-1.45;c.position.set((i%3-1)*.35,.05+(i/3|0)*.09,(i%2)*.2);g.add(c)}return g};
const dandiya=()=>{const g=grp();for(const s of[-1,1]){const d=cyl(.04,.04,1.2,s>0?'#ff3d8b':'#ffd21f',0,0,0,8);d.rotation.z=s*.5;g.add(d)}return g};
const chunri=()=>{const g=grp(box(1.6,.9,.02,RD,0,0,0,.01));for(let i=0;i<6;i++)g.add(sph(.05,'#ffd21f',-.7+i*.28,-.4,.02));return g};
const sub=()=>board('Follow  +',2.3,.7,'#ef2b3d','#fff');
const puls=(o,t,k)=>{if(t>k)o.scale.multiplyScalar(1+.05*Math.max(0,S((t-k)*6)))};
// wide layout helpers
const X=WD?1:.5;
const L1=[
// 0-7 intro
sc(()=>[[cal('जनवरी','2027'),[-2.7,2.0,0,.3,.95],'2027',sway],[temple(),[.2,0,-1.2,0,.78],-1],[diyas(5,1.4,1.2),[.2,0,1.3,0,1]],[person({...MAA,mood:'o'}),[2.7,0,.6,-.4,1],-1,{look:-.4}],[quiz(),[2.2,2.9,.4,0,.7],'शुभ',rock],[sparks(),[0,0,0],-1]]),
sc(()=>[[temple(),[0,0,-1,0,.82]],[om(),[0,3.1,.6,0,.9],'Simply',bob],[person({...RAM}),[-2.6,0,.5,.45,1],-1,PRAY],[person(MAA),[2.6,0,.5,-.45,1],-1,PRAY],[petals(),[0,0,0]]]),
sc(()=>[[B('नव वर्ष|शुभकामनाएँ',3.6,1.5,'#ff7a1f','#fff'),[0,2.6,.3],'नव',bob],[diyas(7,2.4,1.1),[0,0,1.2]],[sparks(),[0,0,0]],[petals(30,4.5),[0,0,0]]]),
sc(()=>[[sun(),[0,2.7,-.6,0,1.05],'रोशनी',bob],[person({...BAB}),[-2.8,0,.4,.4,.95],-1,JOY],[person(DAD),[-1.6,0,.6,.3,.92],-1,JOY],[person(KID),[1.6,0,.8,-.3,1],-1,JOY],[person(GIRL),[2.6,0,.6,-.4,1],-1,JOY],[rangoli(1.2),[0,.02,1]]]),
sc(w=>[[B('5 बातें',2.6,1,'#ffd21f'),[0,2.9,.2],'5',bob],...[-3.2,-1.6,0,1.6,3.2].map((x,i)=>[cyl(.45,.45,.15,['#ff7a1f','#e0457b','#2f7de1','#17b26a','#8d4fd1'][i]),[x,1.4,.6,0,1],.2+i*.25,(o,t)=>{o.rotation.x=1.571}]),...['1','2','3','4','5'].map((n,i)=>[txt(n,.6,.6,{fg:'#fff',pad:0}),[[-3.2,-1.6,0,1.6,3.2][i],1.4,.7],.2+i*.25])]),
sc(()=>[[temple(),[-2.5,0,-.8,.3,.7],'भक्ति'],[cal('2027','त्योहार'),[.2,2.1,0,0,.95],'त्योहार',sway],[diyas(3,.8,1),[2.6,0,1]],[kite('#ff3d8b'),[2.6,2.6,0,-.2,.8],'त्योहार',bob]]),
sc(()=>[[mala(),[-2.6,2.2,0,.2,1.2],'नियम',sway],[om(),[0,2.3,.3,0,.9],'मंत्र',bob],[quiz(),[2.6,2.3,.3,0,.9],'quiz',rock],[thali(),[0,.0,1.2,0,1]]]),
sc(()=>[[person({...RAM,mood:'smile'}),[-1.4,0,.6,.3,1],-1,WAVE],[person(MAA),[1.4,0,.6,-.3,1],-1,{l:2.3}],[B('अंत तक देखिए',3,.8),[0,2.9,.3],'अंत',bob],[diyas(3,.9,1.6),[0,0,1.4]]]),
// 8-23 new year, new start
sc(()=>[[chapter('1','नया साल, नई शुरुआत'),[0,2.2,.4,0,1.05],0,bob],[diyas(5,2,1.3),[0,0,1.2]],[sun(),[3.5,3.1,-1,0,.5],-1,bob]]),
sc(w=>[[person(BAB),[-2,0,.5,.4,1],-1,HI],[person({...KID}),[-.6,0,.9,.1,1],-1,{look:-.4}],[B('जैसी शुरुआत',2.5,.7,'#ffd21f'),[1.9,2.75,.2,-.15],'जैसी',bob],[B('वैसा सफ़र',2.2,.7,'#ff7a1f','#fff'),[1.9,1.8,.4,-.15],'वैसा',bob],[tree(),[3.3,0,-.6,0,1.2]]]),
sc(()=>[[temple(),[1.6,0,-.9,-.2,.8]],[person(MAA),[-1.8,0,.6,.35,1],-1,PRAY],[thali(),[-.6,1,1.1,0,.6],'भगवान',bob],[cal('जनवरी','1'),[-3.4,2.4,-.2,.3,.75],'पहला',sway],[petals(),[0,0,0]]]),
sc(()=>[[cal('जनवरी','1'),[-2,2,0,.25,1.05],'नया',sway],[B('≠',1,1,'#ffffff'),[0,2,.3],'अलग',rock],[cal('चैत्र','प्रतिपदा'),[2,2,0,-.25,1.05],'हिंदू',sway],[person({...RAM,mood:'o'}),[0,0,1,0,.9],-1,{look:.3,r:1.2}]]),
sc(()=>[[B('विक्रम संवत|2084',3.4,1.5,'#ff7a1f','#fff'),[-1.2,2.5,.2,.1],'संवत',bob],[cal('अप्रैल','7'),[2.3,2.3,0,-.25,1],'7',sway],[gudi(),[3.6,0,-.4,0,.95],-1],[diyas(3,1,1.3),[-1.2,0,1.3]]]),
sc(()=>[[kalash(true),[-2.6,0,.4,0,1.2],'नवरात्रि'],[gudi(),[0,0,0,0,1.1],'गुड़ी'],[rangoli(1),[0,.02,1.2]],[B('उगादी',1.8,.65,'#17b26a','#fff'),[2.6,2.4,.2,-.2],'उगादी',bob],[plate(laddu,5),[2.6,.5,.8,0,.9],'उगादी']]),
sc(()=>[[cal('जनवरी','1'),[-2.5,2.1,0,.25,.95],'1',sway],[B('संकल्प',2.2,.8,'#ffd21f'),[0,2.9,.3],'संकल्प',bob],[cal('चैत्र','✓'),[2.5,2.1,0,-.25,.95],'चैत्र',sway],[person({...RAM}),[0,0,.8,0,1],-1,PRAY]]),
sc(()=>[[cal('2027','?'),[0,2.2,0,0,1.15],-1,sway],[person({...MAA,mood:'o'}),[-2.4,0,.5,.4,1],-1,{look:.4,r:1.5}],[person({...RAM,mood:'o'}),[2.4,0,.5,-.4,1],-1,{look:-.4,l:1.5}],[quiz(),[1.2,3.2,.4,0,.6],'कैसा',rock]]),
sc(()=>[[orbit(),[0,2.4,0,0,1.1],-1],[stars(),[0,0,0]],[B('मान्यताएँ',2.4,.75,'#8d4fd1','#fff'),[0,.75,1.5],'मान्यताएँ',rock],[person(BAB),[-3,0,.3,.4,.9],-1,HI]]),
sc(()=>[[gita(),[-1.8,1.7,.3,.3,.8],'गीता',sway],[wheel(),[1.9,2.1,0,-.2,1]],[B('कर्म ✓',1.9,.7,'#17b26a','#fff'),[1.2,.6,1.4],'कर्म',rock],[B('फल ?',1.6,.7,'#ff4d5e','#fff'),[3.1,.6,1.2],'फल',rock]]),
sc(()=>[[scaleB(),[0,0,0,0,1]],[B('कर्म',1.5,.6,'#17b26a','#fff'),[-1.4,3.2,.2],'कर्म',bob],[B('भाव',1.5,.6,'#e0457b','#fff'),[1.4,3.2,.2],'भाव',bob],[heart(),[1.35,1.25,.3,0,.55],'भाव',sway],[diya(),[-1.35,1.1,.3,0,1.3],'कर्म']]),
sc(()=>[[person(RAM),[-1.8,0,.6,.35,1.05],-1,JOY],...['Gym','पैसा','नौकरी','रोज़ पूजा','किताबें'].map((s,i)=>[B(s,1.5,.5,['#ffd21f','#ff7a1f','#2f7de1','#17b26a','#e0457b'][i],i%2?'#fff':'#5a1a00'),[.6+(i%3)*1.3,1.5+(i/3|0)*.9+(i%2)*.3,.3,-.1],.3+i*.3,bob])]),
sc(()=>[[cal('फ़रवरी','?'),[1.8,2.2,0,-.25,1.05],'फ़रवरी',sway],[person({...RAM,mood:'sad'}),[-1.4,0,.6,.3,1],-1,{look:.4,no:true}],[quiz(),[-1.4,3.1,.5,0,.5],'भूल',rock],[B('भूल गए',2,.65,'#ff4d5e','#fff'),[1.8,.6,1.3],'भूल',rock]]),
sc(()=>[[person(RAM),[-1.5,0,.6,.35,1],-1,PRAY],[mins(),[1.6,2.1,0,-.2,.95],'5',sway],[diya(),[-.5,0,1.3,0,1.4]],[B('रोज़ सुबह',2,.6,'#ffd21f'),[1.6,.5,1.2],'सुबह',rock]]),
sc(()=>[...[0,1,2,3,4,5,6].map(i=>[tick(.3),[-3+i,2.9+S(i)*.1,.2],.2+i*.2]),[person(RAM),[-1.4,0,.6,.3,1],-1,PRAY],[B('छोटा, पर रोज़',2.6,.7,'#17b26a','#fff'),[1.6,1.6,.6,-.15],'छोटा',bob],[diya(),[1.6,0,1.2,0,1.4]]]),
sc(()=>[[person({...RAM}),[0,0,.6,0,1.05],-1,HI],[lotus(),[-2.6,.1,.6,0,1.1],'शांत',slow],[sparks(14,1.2,1.5),[0,1.5,0]],[om('#ffffff',1),[2.4,2.5,.3,0,.8],'मन',bob]]),
// 24-44 festivals
sc(()=>[[chapter('2','2027 के बड़े त्योहार'),[0,2.2,.4,0,1.05],0,bob],[kite(),[-3.5,3,-.6,.2,.6],-1,bob],[diyas(5,2,1.3),[0,0,1.2]],[flag(),[3.6,0,-.5,0,.9]]]),
sc(()=>[[book('पंचांग','#a33a00'),[-1.2,1.8,.3,.25,.85],'पंचांग',sway],[cal('2027','तिथि'),[1.8,2,0,-.25,1],'तारीखें',sway],[person(BAB),[-3.3,0,.3,.4,.9],-1,SHOW]]),
sc(()=>[[cal('± 1','दिन'),[0,2.2,0,0,1.1],'फ़र्क',sway],[temple(),[-3,0,-.8,.35,.55]],[temple(),[3,0,-.8,-.35,.55]],[B('आपका शहर',2.2,.6,'#ffd21f'),[0,.55,1.4],'शहर',rock]]),
sc(()=>[[cal('जनवरी','15'),[-2.6,2.1,0,.25,1],'15',sway],[B('मकर संक्रांति',2.8,.75,'#ff7a1f','#fff'),[0,3.1,.2],'मकर',bob],[sun(),[1.2,2,-.3,0,.8],-1,bob],[kite('#2f7de1','#ffd21f'),[3,2.2,0,-.2,.8],'संक्रांति',bob],[plate(laddu),[0,.0,1.3,0,.9],'पर्व']]),
sc(()=>[[sun(),[0,2.6,-.4,0,1.1],'सूर्य',bob],[B('♑ मकर',1.7,.6,'#ffd21f'),[-2.2,2.8,.2],'मकर',bob],[person(MAA),[-1.9,0,.6,.35,1],-1,{r:1.4,l:1.4}],[carton('दान'),[2,0,.8,-.2,1],'दान']]),
sc(()=>[[plate(laddu,7),[-2.2,.3,.8,0,1.1],'तिल'],...[['#ff4d5e','#ffd21f',-.3],['#2f7de1','#fff',1.4],['#17b26a','#ff7a1f',3.1]].map(([a,b,x],i)=>[kite(a,b),[x,2.3+i*.25,0,-.15,.75],'पतंग',bob]),[person(KID),[1.3,0,.9,-.2,1],-1,{r:2.5}]]),
sc(()=>[[cal('फ़रवरी','11'),[-2.6,2.1,0,.25,1],'11',sway],[B('वसंत पंचमी',2.6,.72,'#ffd21f'),[0,3.1,.2],'वसंत',bob],[lotus('#ffffff','#fff3c4'),[.4,.1,.6,0,1.1],'सरस्वती',slow],[book('विद्या','#e0a000'),[2.6,1.6,.3,-.25,.6],'सरस्वती',sway],[petals(20,4),[0,0,0]]]),
sc(()=>[[cal('मार्च','6'),[-2.8,2.1,0,.25,.95],'6',sway],[B('महाशिवरात्रि',2.7,.72,'#5f6470','#fff'),[0,3.15,.2],'महाशिवरात्रि',bob],[lingam(),[0,0,.3,0,1.15]],[trishul(),[2.5,0,-.3,0,.9],-1],[om('#ffffff',1),[2.5,2.6,.6,0,.75],'ॐ',bob]]),
sc(()=>[[cal('मार्च','21'),[-3.2,2.1,0,.3,.85],'होलिका',sway],[B('होली',1.6,.7,'#ff3d8b','#fff'),[0,3.15,.2],'होली',bob],[gulal(),[0,0,.9,0,1.1],'रंगों'],[puff('#ff3d8b'),[-.55,.3,.9]],[puff('#2fd07a'),[.55,.3,.9]],[cal('मार्च','22/23'),[3.2,2.1,0,-.3,.85],'22',sway]]),
sc(()=>[[cal('अप्रैल','7'),[-3,2.1,0,.3,.85],'7',sway],[kalash(true),[-1,0,.4,0,1.1],'नवरात्रि'],[bow(),[1.4,2,0,0,.85],'राम',bob],[flag(),[2.3,0,-.9,0,.85],'राम'],[cal('अप्रैल','15'),[3.6,2.1,.1,-.3,.8],'15',sway]]),
sc(()=>[[cal('अप्रैल','20'),[-2.8,2.2,0,.3,.9],'20',sway],[gada(),[-1,0,.4,0,1.1],'हनुमान'],[flag(),[-.1,0,-.4,0,.8],'हनुमान'],[kalash(),[1.6,0,.6,0,1],'अक्षय'],[coins(),[2.2,0,1.3]],[cal('मई','9'),[3.4,2.2,-.2,-.3,.8],'9',sway]]),
sc(()=>[[cal('जुलाई','18'),[-2.8,2.1,0,.3,.95],'18',sway],[moon(),[0,3,-.5,0,1.1],-1],[person(BAB),[0,0,0,0,1],-1,{r:1.2}],[person({...KID}),[1.3,0,1,-.6,1],-1,PRAY],[book('गुरु','#a33a00'),[2.8,1.6,.3,-.25,.55],'गुरु',sway]]),
sc(()=>[[cal('अगस्त','17'),[-3.2,2.2,0,.3,.85],'रक्षाबंधन',sway],[rakhi(),[-1.4,2.5,.2,0,1.1],'रक्षाबंधन',sway],[flute(),[1.6,2.6,.2,-.1,.95],'जन्माष्टमी',bob],[matki(),[1.6,0,.8,0,1]],[person(DID),[-2.2,0,.7,.4,.95],-1,SHOW],[cal('अगस्त','25'),[3.4,2.2,-.2,-.3,.8],'25',sway]]),
sc(()=>[[cal('सितंबर','4'),[-2.8,2.1,0,.3,.95],'4',sway],[plate(modak,7),[0,.1,.9,0,1.1],'गणेश'],[B('गणपति बप्पा|मोरया!',3,1.2,'#ff7a1f','#fff'),[.4,2.6,.2],'गणपति',bob],[diyas(2,3.2,1.1),[0,0,.9]],[sparks(),[0,0,0]]]),
sc(()=>[[cal('सितंबर','30'),[-3.2,2.2,0,.3,.85],'30',sway],[trishul(),[-1.5,0,-.3,0,.95]],[chunri(),[-1.5,2.2,.3,0,.8],'नवरात्रि',sway],[dandiya(),[0,2,.4,0,1],'शारदीय',rock],[bow(),[1.7,2.2,0,0,.8],'दशहरा',bob],[cal('अक्टूबर','9'),[3.4,2.2,-.2,-.3,.8],'9',sway]]),
sc(()=>[[cal('अक्टूबर','18'),[-3,2.2,0,.3,.85],'करवा',sway],[moon(),[-1,3,-.3,0,.7],'करवा'],[matki(),[-1,0,.6,0,.9],'करवा'],[coins(7),[1.7,0,1]],[kalash(),[1.7,.0,-.2,0,.9],'धनतेरस'],[cal('अक्टूबर','27'),[3.4,2.2,-.2,-.3,.8],'27',sway]]),
sc(()=>[[cal('अक्टूबर','29'),[-3,2.2,0,.3,.95],'29',sway],[B('दिवाली',2.2,.8,'#ffd21f'),[0,3.1,.2],'दिवाली',bob],[rangoli(1.3),[0,.02,.6]],[diyas(9,3.2,1.2),[0,0,1.2]],[sparks(30,4,3.4),[0,0,0]],[B('शुक्रवार',1.8,.55,'#ff7a1f','#fff'),[3,1.2,.4,-.2],'शुक्रवार',rock]]),
sc(()=>[[lotus(),[-1.2,.1,.5,0,1.3],'लक्ष्मी',slow],[plate(modak,5),[1.5,.05,.7,0,.9],'गणेश'],[coins(6),[-1.2,.15,1.6]],[diyas(5,3.3,-.3),[0,0,-.4]],[temple(),[0,0,-1.8,0,.55]],[sparks(),[0,0,0]]]),
sc(()=>[[cal('अक्टूबर','31'),[-3,2.2,0,.3,.85],'31',sway],[thali(),[-1.2,.9,.9,0,.8],'भाई',bob],[person(DID),[-2.3,0,.6,.4,.9],-1,SHOW],[person(RAM),[-.1,0,.6,-.3,.9]],[water(1.4),[2,0,.6]],[sun(),[2,1.6,-.3,0,.6],'छठ',bob],[soop(),[2,.4,1.3,0,.7],'छठ'],[cal('नवंबर','4'),[3.6,2.3,-.3,-.3,.75],'4',sway]]),
sc(()=>[[cal('नवंबर','10'),[-3,2.2,0,.3,.9],'10',sway],[tulsi(),[-.6,0,.4,0,1.2],'देव'],[cane(),[.5,0,-.2,0,1]],[diyas(3,.9,1.3),[-.3,0,1.3]],[B('शुभ मुहूर्त',2.2,.65,'#ffd21f'),[2.5,2.4,.2,-.2],'विवाह',bob],[rangoli(.7),[2.5,.02,.8]]]),
sc(()=>[[board('2027 त्योहार|जनवरी … नवंबर|Description में',3.6,1.9,'#fff3d6','#7a2d12'),[0,2.3,.2],0,bob],[tick(.5),[2.2,1.4,.8],'save'],[person(MAA),[-2.9,0,.5,.4,.95],-1,SHOW]]),
// 45-47 quiz
sc(()=>[[quiz(),[0,2.1,.3,0,1.5],0,rock],[B('QUIZ',2,.8,'#ff7a1f','#fff'),[0,.6,1.4],0,puls],[sparks(),[0,0,0]]]),
sc(()=>[[om(),[-2.2,2.2,.2,.2,1.1],'गायत्री',bob],[quiz(),[.2,2.4,.3,0,.9],'किस',rock],[sun(),[2.6,2.4,-.2,0,.6],'देवता',bob],[B('Comment करें',2.4,.65,'#ffd21f'),[.4,.65,1.4],'comment',rock]]),
sc(()=>[[clock(),[-1.6,2,.2,.2,1]],[B('जवाब: अंत में',2.6,.75,'#ff7a1f','#fff'),[1.5,2.3,.3,-.15],'आख़िर',bob],[person(RAM),[1.5,0,.6,-.3,.95],-1,{l:1.3,look:-.3}]]),
// 48-57 five daily rules
sc(()=>[[chapter('3','रोज़ के 5 सरल नियम'),[0,2.2,.4,0,1.05],0,bob],[mala(),[-3.5,1.4,.2,.2,.8],-1,sway],[diya(),[3.5,0,.6,0,1.5]]]),
sc(()=>[[badge7('1'),[-3.4,2.9,.2,.2,.7],0,rock],[hands(),[0,2,.4,0,1.5],'हथेलियाँ',bob],[sun(),[2.8,2.8,-.6,0,.55],'सुबह',bob],[person(MAA),[-2,0,.6,.35,1],-1,PRAY]]),
sc(()=>[[badge7('2'),[-3.4,2.9,.2,.2,.7],0,rock],[temple(),[.8,0,-.9,-.15,.7]],[diya(),[.8,0,1.2,0,2.2],'दीपक'],[person(DID),[-1.9,0,.6,.35,1],-1,PRAY]]),
sc(()=>[[badge7('3'),[-3.4,2.9,.2,.2,.7],0,rock],[person({...RAM}),[0,0,.3,0,1.05],-1,PRAY],[mala(),[1.9,2.2,.2,-.2,.9],'जपिए',sway],[mins(),[-2,2.2,0,.25,.75],'5',sway],[lotus(),[0,0,1.5,0,.7]]]),
sc(()=>[[badge7('4'),[-3.4,2.9,.2,.2,.7],0,rock],[person(BAB),[-1,0,.2,.3,1]],[person(DAD),[.2,0,0,.1,1]],[person(KID),[1.4,0,.8,-.6,1],-1,PRAY],[heart(),[.2,3.1,.2,0,.6],'आशीर्वाद',sway]]),
sc(()=>[[badge7('5'),[-3.4,2.9,.2,.2,.7],0,rock],[carton('दान'),[-1.2,0,.6,.2,1.2],'दान'],[plate(laddu,6),[.4,.4,1,0,.8],'सेवा'],[person(MAA),[1.9,0,.5,-.35,1],-1,SHOW],[heart(),[1,2.6,.2,0,.55],'छोटी',sway]]),
sc(()=>[...['1','2','3','4','5'].map((n,i)=>[badge7(n),[-3.2+i*1.6,2.4,.2,0,.8],.1+i*.18,bob]),[tick(.6),[0,1,1.2],'एक'],[person(RAM),[-3.3,0,1.2,.4,.8],-1,HI]]),
sc(()=>[[B('दिखावा',2,.75,'#9aa3b5','#fff'),[-1.9,2.5,.2,.15],'दिखावे',bob],[cross(.5),[-1.9,2.5,.6],'नहीं'],[heart(),[1.9,2.4,.2,-.1,1.1],'मन',sway],[person(MAA),[0,0,.8,0,1],-1,PRAY]]),
sc(()=>[[coins(9),[-2,.0,.8,0,1.2],'महंगी'],[cross(.45),[-2,1,1],'ज़्यादा'],[diya(),[1.6,0,1,0,1.8],'सच्चा'],[heart(),[1.6,2.2,.2,0,.8],'भाव',sway]]),
sc(()=>[[lotus(),[0,.1,.2,0,1.6],0,slow],[water(3),[0,0,0]],[person(MAA),[-2.6,0,.8,.4,.95],-1,PRAY],[person(RAM),[2.6,0,.8,-.4,.95],-1,PRAY],[sparks(),[0,0,0]]]),
// 58-70 mantra
sc(()=>[[chapter('4','गायत्री मंत्र'),[0,2.2,.4,0,1.05],0,bob],[sun(),[3.4,3,-1,0,.6],-1,bob],[om('#ffffff',1),[-3.5,3,-.6,0,.6],-1,bob]]),
sc(()=>[[person({...RAM,mood:'smile'}),[-1.6,0,.5,.3,1],-1,PRAY],[person(MAA),[1.6,0,.5,-.3,1],-1,PRAY],[om(),[0,2.6,.2,0,.9],'दोहराइए',bob],[diyas(3,1,1.4),[0,0,1.2]]]),
sc(()=>[[sun(),[0,2.5,-.5,0,1.35],0,bob],[om(),[-2.6,2.2,.3,.2,.9],0,bob],[lotus(),[0,0,1,0,1]],[stars(),[0,0,0]]]),
sc(()=>[[sun(),[0,2.5,-.5,0,1.35],-1,bob],[mala(),[-2.6,2,.2,.2,1],-1,sway],[diya(),[2.6,0,.6,0,1.6]],[stars(),[0,0,0]]]),
sc(()=>[[sun(),[0,2.5,-.5,0,1.35],-1,bob],[lotus(),[-2.6,.1,.5,0,1]],[kalash(),[2.6,0,.4,0,1]],[stars(),[0,0,0]]]),
sc(()=>[[sun(),[0,2.5,-.5,0,1.35],-1,bob],[om('#ffffff',1.1),[2.6,2.2,.3,-.2,.9],0,bob],[shankh(),[-2.6,1.6,.3,.2,.9],-1,rock],[stars(),[0,0,0]]]),
sc(()=>[[sun(),[0,2.7,-.6,0,1.1],'प्रकाश',bob],[person(MAA),[-2.4,0,.6,.35,1],-1,PRAY],[sparks(),[0,0,0]],[B('दिव्य प्रकाश',2.4,.7,'#ffd21f'),[1.9,1.2,.8,-.2],'दिव्य',rock]]),
sc(()=>[[book('बुद्धि','#2f7de1'),[-1.5,1.8,.3,.25,.6],'बुद्धि',sway],[B('सही राह →',2.4,.7,'#17b26a','#fff'),[2.2,3.1,.2,-.1],'राह',bob],[person(KID),[.8,0,.8,-.3,1],-1,{walk:true}]]),
sc(()=>[[book('ऋग्वेद','#a33a00'),[-1.6,1.8,.3,.25,.85],'ऋग्वेद',sway],[B('हज़ारों साल',2.4,.7,'#ffd21f'),[1.8,2.5,.2,-.15],'हज़ारों',bob],[diya(),[1.8,0,1,0,1.6]],[om('#ffffff',.8),[-3.4,3,.2,0,.7],-1,bob]]),
sc(()=>[[mala(),[0,2.2,.2,0,1.3],-1,(o,t)=>{o.rotation.z=t*.5}],[B('3 या 11 बार',2.4,.7,'#ff7a1f','#fff'),[0,.6,1.4],'3',rock],[sun(),[3,2.9,-.6,0,.5],'सुबह',bob],[person(BAB),[-3,0,.4,.4,.9],-1,PRAY]]),
sc(()=>[[quiz(),[-2.6,2.2,.3,.2,.8],0,rock],[sun(),[0,2.4,-.3,0,1.1],'सविता',bob],[B('सविता देव = सूर्य',3,.75,'#ffd21f'),[0,.65,1.4],'सूर्य',rock],[tick(.6),[2.6,2.2,.4],'सूर्य']]),
sc(()=>[[person(RAM),[-2,0,.6,.35,1],-1,JOY],[person(MAA),[2,0,.6,-.35,1],-1,JOY],[B('बधाई!',2,.8,'#ff7a1f','#fff'),[0,2.8,.3],'बधाई',puls],[petals(30,4.2),[0,0,0]],[sparks(),[0,0,0]]]),
sc(()=>[[board('मेरा 2027 संकल्प|…',3.4,1.4,'#fff3d6','#7a2d12'),[0,2.5,.2],'संकल्प',bob],[person(GIRL),[-2.6,0,.6,.4,1],-1,{r:1.3}],[B('Comment',1.9,.6,'#ffd21f'),[2.3,1.2,.8,-.2],'comment',rock]]),
// 71-72 blessing + follow
sc(()=>[[temple(),[0,0,-1.2,0,.75]],[person(BAB),[-3,0,.4,.4,.9],-1,HI],[person(DAD),[-1.8,0,.6,.3,.9]],[person(RAM),[1.8,0,.6,-.3,.9],-1,PRAY],[person(GIRL),[3,0,.5,-.4,.95],-1,PRAY],[petals(34,4.5),[0,0,0]],[diyas(5,1.6,1.4),[0,0,1.2]]]),
sc(()=>[[om(),[0,2.2,.2,0,.9],-1,bob],[sub(),[0,3.35,.6],'Simply',puls],[diyas(7,2.6,1.2),[0,0,1.1]],[person(MAA),[-2.9,0,.4,.4,.95],-1,WAVE],[person(RAM),[2.9,0,.4,-.4,.95],-1,{l:2.3}],[sparks(),[0,0,0]]])
];
// reel (vertical): x -1.9..1.9, y 0..3.6
const L2=[
sc(()=>[[cal('जनवरी','2027'),[-.9,2.75,0,.2,.85],'2027',sway],[quiz(),[1.1,2.9,.3,0,.75],'शुभ',rock],[temple(),[0,0,-1.2,0,.7]],[diyas(3,1.1,1.2),[0,0,1.2]],[sparks(12,1.8,3),[0,0,0]]]),
sc(()=>[[person(RAM),[-.9,0,.6,.3,1],-1,JOY],...['Gym','पैसा','रोज़ पूजा'].map((s,i)=>[B(s,1.3,.45,['#ffd21f','#2f7de1','#17b26a'][i],i==1?'#fff':'#5a1a00'),[1,1.2+i*.65,.3,-.15],.2+i*.3,bob]),[cal('फ़रवरी','?'),[-.9,3.2,-.3,.2,.6],'फ़रवरी',sway]]),
sc(()=>[[person(RAM),[-.9,0,.6,.3,1],-1,PRAY],[mins(),[1,2.35,0,-.2,.8],'5',sway],[diya(),[.9,0,1.2,0,1.5],'प्रार्थना']]),
sc(()=>[[gita(),[0,2.5,.2,0,.75],'गीता',sway],[B('कर्म ✓',1.6,.6,'#17b26a','#fff'),[-.9,1.0,1.2],'कर्म',rock],[B('फल ?',1.3,.6,'#ff4d5e','#fff'),[.95,1.0,1.2],'फल',rock],[wheel(),[0,2.5,-.8,0,.7]]]),
sc(()=>[[cal('2027','त्योहार'),[0,2.6,0,0,1],'त्योहार',sway],[kite(),[-1.3,1.6,.3,.2,.6],-1,bob],[diyas(3,1,1.2),[0,0,1.2]]]),
sc(()=>[[cal('जनवरी','15'),[-.95,2.8,0,.2,.8],'15',sway],[sun(),[1,2.9,-.4,0,.6],-1,bob],[kite('#2f7de1','#ffd21f'),[1.1,1.7,.2,-.2,.6],'मकर',bob],[plate(laddu),[-.3,0,1.2,0,.8],'पर्व'],[B('मकर संक्रांति',2.4,.6,'#ff7a1f','#fff'),[0,3.75,.2],'मकर',bob]]),
sc(()=>[[cal('अप्रैल','15'),[-1,2.7,0,.2,.8],'15',sway],[bow(),[-1,1.2,.5,0,.6],'राम'],[cal('अगस्त','25'),[1,2.7,0,-.2,.8],'25',sway],[flute(),[1,1.2,.6,0,.6],'जन्माष्टमी']]),
sc(()=>[[cal('अक्टूबर','29'),[0,2.8,0,0,.9],'29',sway],[rangoli(1),[0,.02,.6]],[diyas(5,1.6,1.2),[0,0,1.2]],[sparks(20,1.9,3.2),[0,0,0]],[B('शुक्रवार',1.6,.5,'#ff7a1f','#fff'),[0,1.6,.8],'शुक्रवार',rock]]),
sc(()=>[[lotus(),[-.8,.1,.6,0,.9],'लक्ष्मी',slow],[plate(modak,5),[.9,.05,.8,0,.7],'गणेश'],[coins(5),[-.8,.1,1.5,0,.8]],[temple(),[0,0,-1.6,0,.6]],[diyas(3,1.4,-.2),[0,0,-.3]],[sparks(14,1.8,3.2),[0,0,0]]]),
sc(()=>[[book('पंचांग','#a33a00'),[-.85,2.9,.2,.2,.6],'पंचांग',sway],[cal('± 1','दिन'),[.95,3.0,0,-.2,.72],'फ़र्क',sway],[person(BAB),[0,0,1.2,0,.85],-1,HI]]),
sc(()=>[[cal('2027','सभी'),[-1,2.8,0,.2,.7],'त्योहार',sway],[B('5 नियम',1.6,.55,'#17b26a','#fff'),[1,2.8,.2,-.2],'5',bob],[om(),[0,1.7,.3,0,.8],'मंत्र',bob],[diyas(3,1.1,1.2),[0,0,1.2]]]),
sc(()=>[[B('Detailed Video|Channel पर',3.3,1.2,'#ff7a1f','#fff'),[0,1.5,1.2],'detailed',puls],[sub(),[0,3.4,.6],'Simply',puls],[om('#ffffff',1),[0,2.45,.2,0,.7],-1,bob],[diyas(5,1.7,.3),[0,0,.2]],[sparks(14,1.8,3.4),[0,0,0]]])
];
function badge7(n){const g=grp(cyl(.55,.55,.16,SF),tor(.55,.06,'#ffffff'));g.children[0].rotation.x=1.571;const p=txt(''+n,.95,.95,{fg:'#fff',pad:0});p.position.z=.09;g.add(p);return g}
function scaleB(){const s=K.scales();s.position.y=0;return s}
A['1-nav-varsh-2027']=L1;A['2-nav-varsh-2027-reel']=L2;
export {A};
