const e=require('./engine.js'),{TL,W,H,K,clamp,io,back,pr,txt,tw,rr,at,alpha,rect,poly,floor,sin,PI,lerp}=e;
const SC=Object.assign({},require('./scenes1.js'));try{Object.assign(SC,require('./scenes2.js'))}catch(x){if(!/Cannot find module '.\/scenes2/.test(x.message))throw x}
// swipes on the big chapter changes
const SWIPE={title:'#F7A83A',school:'#FFF3DC',hall:'#2AA596',street:'#F2B632',petition:'#4C9BD6',cafe:'#3E7B4F',office:'#2C3E66',home:'#7E93B8',june:'#EE7B3C',goat:'#E9773A',parade:'#C22F3B',cake:'#F9B8CB',run:'#FFC53D',land:'#EE7B3C',deliver:'#F9B8CB',monday:'#2AA596',monday2:'#F2B632',monday3:'#3E7B4F',gary:'#6FA85A',end:'#24356A'};
// caption chunks
const CH=[];for(const id in TL.lines){const l=TL.lines[id];let b=[];const fl=()=>{if(b.length)CH.push({w:b,t0:b[0][1],t1:b[b.length-1][2]});b=[]};
 const ws=l.words;for(let i=0;i<ws.length;i++){b.push(ws[i]);const len=b.map(x=>x[0]).join(' ').length,x=ws[i][0],left=ws.slice(i+1).map(q=>q[0]).join(' ').length;if(/[.!?]$/.test(x)&&!/Mrs\.$/.test(x)&&(len>12||left>14)||/[,:]$/.test(x)&&len>22&&left>6||len>34&&left>9)fl()}fl();CH[CH.length-1].last=l.t1}
for(let i=0;i<CH.length;i++){const n=CH[i+1];CH[i].end=Math.min((CH[i].last||CH[i].t1)+.35,n?n.t0-.01:1e9);}
function captions(t){const k=CH.find(x=>t>=x.t0-.03&&t<x.end);if(!k)return;const z=52,sp=tw(' ',z),ws=k.w.map(x=>tw(x[0],z)),tot=ws.reduce((a,b)=>a+b,0)+sp*(ws.length-1);let x=W/2-tot/2;for(let pass=0;pass<2;pass++){let q=x;k.w.forEach((w,i)=>{const on=t>=w[1]-.03&&t<(k.w[i+1]?k.w[i+1][1]-.03:k.end);txt(w[0],q,1016,z,on?'#FFD84A':'#fff',{al:'left',st:pass?0:15});q+=ws[i]+sp})}}
// running gag: the yes counter
const YES=['c3','d3','f2','f4','f6','g3','g5','g7','j5','k3','k5','k7','k9','m4'].map(i=>TL.lines[i].t0).concat([TL.lines.e1.words.find(w=>w[0]=='yes.')[1],TL.lines.e2.words.find(w=>/^yes/.test(w[0]))[1]]).sort((a,b)=>a-b);
function hud(t){const pan=(lab,n,a,col,hold=2.2)=>{const p=pr(t,a-.35,.3,back)*(1-pr(t,a+hold,.3));if(p<=.01)return;at(1700,-70+150*p,1,.02,()=>{rr(-176,-50,352,100,20,'#1D2A4A',7);txt(lab,-108,4,48,col);const s=String(n).replace(/\B(?=(\d{3})+$)/g,','),b=t>a?1+.25*Math.exp(-(t-a)*9):1;at(56,4,b,0,()=>txt(s,0,0,50,'#fff'))})};
 let i=-1;YES.forEach((y,k)=>{if(t>=y-.35)i=k});if(i>=0){const a=YES[i],base=214318+[0,1,3,3,4,5,40,41,42,90,91,92,93,94,120,121][i];const next=YES[i+1];const close=i>0&&a-YES[i-1]<2.8;const nx=next&&next-a<2.8;const p=(close?1:pr(t,a-.35,.3,back))*(nx?1:1-pr(t,a+2.2,.3));if(p>.01)at(1700,-70+150*p,1,.02,()=>{rr(-176,-50,352,100,20,'#1D2A4A',7);txt('YES',-114,4,46,'#7FE08F');const n=(t>=a?base+1:base).toLocaleString('en-US');at(48,4,t>a?1+.25*Math.exp(-(t-a)*9):1,0,()=>txt(n,0,0,46,'#fff'))})}
 pan('NO',t>=TL.lines.p11.t0?2:t>=TL.lines.p8.t0?1:0,t>TL.lines.p11.t0-.5?TL.lines.p11.t0:TL.lines.p8.t0+1.6,'#FF8A7A');
 pan('YES',t>=TL.lines.z5.t0?1:0,TL.lines.z5.t0,'#7FE08F',3.4)}
function render(c,t){e.setCtx(c);t=Math.min(t,TL.dur-.001);const i=Math.max(0,TL.scenes.findIndex(s=>t<s.t1)),s=TL.scenes[i],D=s.t1-s.t0;e.setTime(t,s.t0);c.save();c.globalAlpha=1;c.fillStyle='#000';c.fillRect(0,0,W,H);
 if(SC[s.name]){c.save();SC[s.name].draw(t-s.t0,D);c.restore()}else txt(s.name,960,540,100);
 // swipe
 const n=TL.scenes[i+1];const sw=(p,col)=>{const x=lerp(-2700,W+300,p);poly([x+300,-10,x+2700,-10,x+2400,H+10,x,H+10],col,10);};
 if(n&&SWIPE[n.name]&&t>n.t0-.28)sw(.5*io((t-n.t0+.28)/.28),SWIPE[n.name]);if(SWIPE[s.name]&&t<s.t0+.28)sw(.5+.5*io((t-s.t0)/.28),SWIPE[s.name]);
 if(!['title','credits'].includes(s.name))hud(t);captions(t);
 if(t<.4)alpha(1-t/.4,()=>rect(0,0,W,H,'#000'));if(t>TL.dur-.9)alpha((t-TL.dur+.9)/.8,()=>rect(0,0,W,H,'#000'));c.restore()}
const cues=()=>{const r=[];for(const s of TL.scenes){e.setTime(s.t0,s.t0);if(SWIPE[s.name])r.push(['swipe',s.t0-.28,.35,0]);const f=SC[s.name]?.sfx;if(f)for(const q of f(s.t1-s.t0))r.push([q[0],q[1]+s.t0,q[2],q[3]||0])}for(const y of YES)r.push(['tick',y,.3,0]);return r};
module.exports={render,cues,CH,TL,YES};
