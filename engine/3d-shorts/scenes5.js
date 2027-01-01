import * as K from './kit.js';
import {end,upd} from './scenes.js';
import {robot,chip,brain,rack,hacker,shield,G0,pops} from './scenes3.js';
import {A} from './scenes4.js';
const {at,ss,cl,back,person,board,paper,cross,tick,glyph,calendar,grp,box,txt,tor}=K;
const S=Math.sin,WD=new URLSearchParams(location.search).get('fmt')==='wide';
Object.assign(A,{
'1-ai-2027':[
(G,w)=>{const c=at(calendar('December','2027'),-1.2,WD?3.0:3.15,-.4,.1,.62),r=at(robot('#f2f5ff','#ff4d5e'),.95,0,.1,-.25,.9),p=at(person({top:'#2f7de1',glasses:true,mood:'o'}),-1.15,0,.6,.3,.9),n=at(board('AI  >  इंसान ?',2.9,.68,'#ffd21f'),WD?0:0,WD?.85:.4,1.7),R=[-3.4,3.4].map(x=>at(rack(),x,0,-.8,0,1.05));G.add(c,r,p,n,...R);const k=w('हर इंसान'),q=w('smart');
 return t=>{pops(c,t,-.2,.62);const u=.9+.42*back((t-k)/.9)*(t>k?1:0);r.scale.setScalar(u);r.anim(t,{r:t>k?2.3:.4,l:t>k?2.1:.4,look:-.3});p.anim(t,{look:.5,shake:t>k,r:t>k?2:.3});pops(n,t,q)}},
(G,w)=>{const b=at(grp(box(3.3,1.45,.16,'#ffffff',0,0,0,.09),at(txt('Mustafa Suleyman',3.05,.62,{fg:'#16203a'}),0,.3,.09),at(txt('CEO, Microsoft AI',2.5,.42,{fg:'#3f5bd0'}),0,-.35,.09)),0,WD?2.85:2.95,.2),n=at(board('15 Predictions',3.4,.7,'#ffd21f'),0,WD?.8:.45,1.6),g=at(brain(22,'#22e6ff'),0,1.45,.2,0,.6),W=[-1,1].map((d,i)=>at(grp(chip()),d*(WD?3.1:1.35),2,0,i?-.35:.35,WD?.85:.42));G.add(b,n,g,...W);const k=w('Mustafa'),q=k+1.1;
 return t=>{pops(b,t,k-.5);pops(g,t,-.1,.6);g.rotation.y=t;W.forEach((c,i)=>{c.position.y=(WD?1.9:1.45)+S(t*2+i)*.15});pops(n,t,q-.1);if(t>q){const s=Math.exp(-(t-q)*1.2)*.05;n.position.x=S(t*55)*s;b.position.x=S(t*48)*s;b.rotation.z=S(t*40)*s*.5}}},
(G,w)=>{const a=at(board('डर?',1.6,.8,'#ff4d5e','#fff'),-.95,2.3,.5),b=at(board('तैयारी?',1.6,.8,'#17b26a','#fff'),.95,2.3,.5),I=[['S','Strengths','#17a35f'],['W','Weakness','#ff7a45'],['O','Opportunity','#2f7de1'],['T','Threats','#e0344a']].map(([c,s,col],i)=>{const g=at(grp(box(1.72,1.42,.2,col,0,0,0,.1),at(txt(c,1.1,.85,{fg:'#fff',pad:0}),0,.2,.11),at(txt(s,1.55,.36,{fg:'#fff'}),0,-.45,.11)),i%2?.93:-.93,(i<2?2.75:1.2)+(WD?0:.6),.5);G.add(g);return g}),p=at(person({top:'#ff7a45',fem:true,leg:'#3d3d8f'}),WD?-3:-.95,WD?0:-.2,WD?.4:1.7,.35,WD?1:.46),r=at(robot(),WD?3:.95,WD?0:-.2,WD?.3:1.7,-.35,WD?.95:.43);G.add(a,b,p,r);const k=w('आज'),q=w('SWOT');
 return t=>{pops(a,t,w('डरें')-.1);pops(b,t,w('तैयारी')-.1);if(t>k+.5)a.visible=b.visible=false;I.forEach((g,i)=>{pops(g,t,k+.55+i*.28);g.rotation.y=(1-cl((t-k-.55-i*.28)*2.5))*1.4+S(t*2+i)*.06;if(t>q)g.scale.multiplyScalar(1+.07*Math.max(0,S((t-q)*9-i*.7)))});p.anim(t,{r:1.3,look:.4});r.anim(t,{l:1.3,look:-.3})}}]});
export {A};
