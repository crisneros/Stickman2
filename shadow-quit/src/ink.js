// The drawing engine: ink, grey wash, rubber limbs and shadows, all drawn by code on a 1920x1080 sheet.
const { GlobalFonts, createCanvas } = require('@napi-rs/canvas'); const path=require('path');
for(const [n,f] of [['limelight','Lime'],['chango','Chango'],['yellowtail','Hand'],['special-elite','Type'],['abril-fatface','News']])GlobalFonts.registerFromPath(path.join(__dirname,`../node_modules/@fontsource/${n}/files/${n}-latin-400-normal.woff2`),f);
const TL=require('./timeline.json'); const K='#0c0c0c', W=1920,H=1080,{sin,cos,PI,abs,min,max,floor,pow,sqrt,atan2,hypot,exp}=Math;
let c; const setCtx=x=>{c=x}; const ctx=()=>c;
let NOW=0,S0=0,BT=.5; const setTime=(a,s)=>{NOW=a;S0=s.t0;BT=60/s.bpm}; const now=()=>NOW, bt=()=>BT;
// ---------- maths
const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x, lerp=(a,b,p)=>a+(b-a)*p, io=p=>p*p*(3-2*p), out=p=>1-pow(1-p,3), inn=p=>p*p*p;
const back=p=>{const s=1.9;p-=1;return p*p*((s+1)*p+s)+1}, ela=p=>p<=0?0:p>=1?1:pow(2,-9*p)*sin((p*9-.75)*2*PI/3)+1;
const pr=(t,a,d=.5,e=io)=>e(clamp((t-a)/d)), inOut=(t,a,b,d=.4,e=io)=>pr(t,a,d,e)*(1-pr(t,b-d,d,e));
const rnd=n=>{const x=sin(n*127.1+311.7)*43758.5453;return x-floor(x)}, wob=(t,sp,seed=0)=>sin(t*sp+seed)*.6+sin(t*sp*1.73+seed*2.1)*.4, fr=x=>x-floor(x);
const g=v=>'#'+Math.round(clamp(v,0,255)).toString(16).padStart(2,'0').repeat(3), A2=(v,a)=>`rgba(${v|0},${v|0},${v|0},${clamp(a)})`;
const key=(t,ks)=>{let i=0;while(i<ks.length-1&&t>=ks[i+1][0])i++;const a=ks[i],b=ks[i+1];if(!b)return a.slice(1);const q=io(clamp((t-a[0])/(b[0]-a[0])));return a.slice(1).map((v,j)=>lerp(v,b[j+1],q))};
const shot=(t,a)=>{let i=0;while(i<a.length-1&&t>=a[i+1])i++;return[i,t-a[i]]};
// ---------- the beat. B: beats since the scene began; dn: 1 on the beat, 0 between; sway: from side to side, turning on the beat; hit: a kick on every beat
const B=t=>t/BT, dn=(t,k=1)=>.5+.5*cos(2*PI*B(t)*k), sway=(t,k=1)=>cos(PI*B(t)*k), hit=(t,k=1,d=5)=>exp(-fr(B(t)*k+1e-4)*d), snap=(t,k=1)=>floor(t/BT*k+.5)*BT/k;
// ---------- timeline lookups (times local to the current scene)
const L=id=>TL.lines[id].t0-S0, E=id=>TL.lines[id].t1-S0;
const WD=(id,w,n=0)=>{const a=TL.lines[id].words;if(typeof w==='number')return a[w][1]-S0;const f=a.filter(x=>x[0].toLowerCase().replace(/[^a-z0-9'-]/g,'')===w.toLowerCase());if(!f[n])throw Error(`no word ${w} in ${id}`);return f[n][1]-S0};
const talk=whos=>{for(const id in TL.lines){const l=TL.lines[id];if(NOW>=l.t0&&NOW<l.t1&&whos.includes(l.who)){const i=(NOW-l.t0)*30,j=floor(i),a=l.env[j]||0,b=l.env[j+1]||0;return clamp(lerp(a,b,i-j)*1.15,0,1)}}return 0};
// ---------- sheets: draw something on its own sheet first, then lay the sheet on the picture
const POOL={};let DEP=0;
function layer(q,fn,comp){const cv=c.canvas,w=Math.round(cv.width/q),h=Math.round(cv.height/q),k=w/cv.width,id=w+'x'+h+':'+DEP,Y=POOL[id]||(POOL[id]=createCanvas(w,h)),x=Y.getContext('2d'),z=c.getTransform();x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.clearRect(0,0,w,h);x.setTransform(z.a*k,z.b*k,z.c*k,z.d*k,z.e*k,z.f*k);
 const s=c;c=x;DEP++;x.save();x.lineJoin=x.lineCap='round';fn();x.restore();DEP--;c=s;c.save();c.setTransform(1,0,0,1,0,0);c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high';comp(Y,cv.width,cv.height);c.restore()}
// a real shadow: everything fn draws becomes one dark shape. eyes:1 gives it a face
let SIL=null; const sil=()=>SIL, raw=fn=>{const s=SIL;SIL=null;fn();SIL=s};
const shade=(fn,o={})=>{const a=o.a??.86;if(a<=.003)return;layer(o.q??2,()=>{const s=SIL;SIL={c:o.c||'#121212',rim:o.rim===0?null:o.rim||'#5c5c5c',rw:o.rw??6,eyes:o.eyes??0};fn();SIL=s},(Y,w,h)=>{c.globalAlpha*=a;if(o.op)c.globalCompositeOperation=o.op;c.drawImage(Y,0,0,w,h)})};
const soft=(a,fn,q=1)=>{if(a<=.003)return;if(a>=.997&&q===1)return fn();layer(q,fn,(Y,w,h)=>{c.globalAlpha*=a;c.drawImage(Y,0,0,w,h)})};
// the light goes straight through him: v 1 = solid, 0 = gone. The body goes first, the ink lines last
const ghost=(v,fn,f)=>{if(v>=.995)return fn();if(v<=.008)return;layer(1,fn,(Y,w,h)=>{const F=f??clamp((v-.16)/.84)**1.1,M=clamp(.10+.90*v),g0=c.globalAlpha;c.globalAlpha=g0*F;c.drawImage(Y,0,0,w,h);c.globalCompositeOperation='multiply';c.globalAlpha=g0*M;c.drawImage(Y,0,0,w,h)})};
// ---------- primitives
const at=(x,y,s,r,fn)=>{c.save();c.translate(x,y);if(r)c.rotate(r);if(s!==1)Array.isArray(s)?c.scale(s[0],s[1]):c.scale(s,s);fn();c.restore()};
const alpha=(a,fn)=>{if(a<=.003)return;c.save();c.globalAlpha*=min(1,a);fn();c.restore()};
const sh=(fill,lw,fn,col=K)=>{c.beginPath();fn();c.lineJoin='round';c.lineCap='round';if(SIL){if(!fill)return;if(SIL.rim){c.globalCompositeOperation='source-atop';c.lineWidth=(lw||0)+SIL.rw;c.strokeStyle=SIL.rim;c.stroke();c.globalCompositeOperation='source-over'}c.fillStyle=SIL.c;c.fill();if(lw){c.lineWidth=lw;c.strokeStyle=SIL.c;c.stroke()}return}
 if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=col;c.stroke()}};
const ell=(x,y,rx,ry,fill,lw=7,r=0,col)=>sh(fill,lw,()=>c.ellipse(x,y,max(.01,rx),max(.01,ry),r,0,PI*2),col);
const rr=(x,y,w,h,r,fill,lw=7,col)=>sh(fill,lw,()=>c.roundRect(x,y,w,h,r),col);
const poly=(p,fill,lw=7,col)=>sh(fill,lw,()=>{for(let i=0;i<p.length;i+=2)i?c.lineTo(p[i],p[i+1]):c.moveTo(p[i],p[i+1]);c.closePath()},col);
const ln=(p,w=6,col=K)=>sh(null,w,()=>{for(let i=0;i<p.length;i+=2)i?c.lineTo(p[i],p[i+1]):c.moveTo(p[i],p[i+1])},col);
const cur=(p,w=6,col=K)=>sh(null,w,()=>{c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[2],p[3],p[4],p[5])},col);
const rect=(x,y,w,h,f)=>{c.fillStyle=SIL?SIL.c:f;c.fillRect(x,y,w,h)};
// smooth line through a list of points [x,y,x,y,...]
const spl=(p,closed,k=1)=>{const n=p.length/2,P=i=>closed?[p[2*((i+n)%n)],p[2*((i+n)%n)+1]]:[p[2*clamp(i,0,n-1)],p[2*clamp(i,0,n-1)+1]];c.moveTo(p[0],p[1]);for(let i=0;i<(closed?n:n-1);i++){const a=P(i-1),b=P(i),d=P(i+1),e=P(i+2);c.bezierCurveTo(b[0]+(d[0]-a[0])/6*k,b[1]+(d[1]-a[1])/6*k,d[0]-(e[0]-b[0])/6*k,d[1]-(e[1]-b[1])/6*k,d[0],d[1])}if(closed)c.closePath()};
const blob=(p,fill,lw=7,col,k)=>sh(fill,lw,()=>spl(p,true,k),col), crv=(p,w=6,col=K)=>sh(null,w,()=>spl(p,false),col);
const grad=(y0,y1,...s)=>{const q=c.createLinearGradient(0,y0,0,y1);s.forEach((k,i)=>q.addColorStop(i/(s.length-1),typeof k==='number'?g(k):k));return q}, gradx=(x0,x1,...s)=>{const q=c.createLinearGradient(x0,0,x1,0);s.forEach((k,i)=>q.addColorStop(i/(s.length-1),typeof k==='number'?g(k):k));return q};
const glow=(x,y,r,v=255,a=1,sy=1)=>{if(a<=.003||r<=0)return;c.save();c.translate(x,y);c.scale(1,sy);const q=c.createRadialGradient(0,0,0,0,0,r);for(const[s,k]of[[0,1],[.18,.82],[.4,.44],[.65,.16],[.85,.04],[1,0]])q.addColorStop(s,A2(v,k*min(1,a)));c.fillStyle=q;c.fillRect(-r,-r,2*r,2*r);c.restore()};
const spot=(x,y,r,v=255,a=1,sy=1)=>{if(a<=.003)return;c.save();c.translate(x,y);c.scale(1,sy);const q=c.createRadialGradient(0,0,0,0,0,r);q.addColorStop(0,A2(v,a));q.addColorStop(.8,A2(v,a*.95));q.addColorStop(.92,A2(v,a*.4));q.addColorStop(1,A2(v,0));c.fillStyle=q;c.fillRect(-r,-r,2*r,2*r);c.restore()};
const clip=(f,fn)=>{c.save();c.beginPath();f();c.clip();fn();c.restore()};
const txt=(s,x,y,z,fill='#fff',o={})=>{c.save();c.font=`${z}px ${o.f||'Lime'}`;c.textAlign=o.al||'center';c.textBaseline=o.bl||'middle';c.translate(x,y);if(o.r)c.rotate(o.r);if(o.s!==undefined)Array.isArray(o.s)?c.scale(o.s[0],o.s[1]):c.scale(o.s,o.s);if(o.st){c.lineWidth=o.st;c.strokeStyle=SIL?SIL.c:o.sc||K;c.lineJoin='round';c.strokeText(s,0,0)}c.fillStyle=SIL?SIL.c:fill;c.fillText(s,0,0);c.restore()};
const tw=(s,z,f='Lime')=>{c.save();c.font=`${z}px ${f}`;const r=c.measureText(s).width;c.restore();return r};
// rubber limb: [x0,y0, ctrl, x1,y1]. Black limbs get a shine
const limb=(p,w,fill=K,lw=7,sheen=1)=>{const d=(ww,col)=>{c.beginPath();c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[2],p[3],p[4],p[5]);c.lineCap='round';c.lineWidth=ww;c.strokeStyle=col;c.stroke()};if(SIL){if(SIL.rim){c.globalCompositeOperation='source-atop';d(w+lw+SIL.rw,SIL.rim);c.globalCompositeOperation='source-over'}d(w+lw,SIL.c);return}
 d(w+lw,K);if(fill!==K){d(w-lw*.6,fill);return}if(sheen){c.save();c.translate(-w*.14,-w*.16);d(w*.16,A2(255,.5));c.restore()}};
const cam=(x,y,z,r,fn)=>{c.save();c.translate(W/2,H/2);if(r)c.rotate(r);c.scale(z,z);c.translate(-x,-y);fn();c.restore()};
const camK=(t,ks)=>{let i=0;while(i<ks.length-1&&t>=ks[i+1][0])i++;const a=ks[i],b=ks[i+1];if(!b)return a.slice(1);const p=io(clamp((t-a[0])/(b[0]-a[0]))),z=exp(lerp(Math.log(a[3]),Math.log(b[3]),p)),q=abs(b[3]-a[3])<.01?p:(1/z-1/a[3])/(1/b[3]-1/a[3]);return[lerp(a[1],b[1],q),lerp(a[2],b[2],q),z]};
// ---------- light: lit(how bright the dark is, lamps) multiplies a small light map over everything drawn so far
let LM,LX;const LW=480,LH=270;
const lit=(amb,fn)=>{const z=c.getTransform(),cv=c.canvas,k=LW/cv.width;if(!LM){LM=createCanvas(LW,LH);LX=LM.getContext('2d')}LX.setTransform(1,0,0,1,0,0);LX.globalAlpha=1;LX.globalCompositeOperation='source-over';LX.fillStyle=typeof amb==='number'?g(amb):amb;LX.fillRect(0,0,LW,LH);LX.globalCompositeOperation='lighter';LX.setTransform(z.a*k,z.b*k,z.c*k,z.d*k,z.e*k,z.f*k);const s=c;c=LX;LX.save();if(fn)fn();LX.restore();c=s;
 c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='multiply';c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high';c.drawImage(LM,0,0,cv.width,cv.height);c.restore()};
const blend=(m,fn)=>{c.save();c.globalCompositeOperation=m;fn();c.restore()};
const cone=(p,v=255,a=.3,y0,y1)=>{c.save();const q=c.createLinearGradient(0,y0??p[1],0,y1??p[p.length-1]);q.addColorStop(0,A2(v,a));q.addColorStop(1,A2(v,a*.25));c.fillStyle=q;c.beginPath();for(let i=0;i<p.length;i+=2)i?c.lineTo(p[i],p[i+1]):c.moveTo(p[i],p[i+1]);c.closePath();c.fill();c.restore()};
// ---------- painted scenery: drawn once, washed, warped a little so that no line is quite straight, then kept
const NOISE=(()=>{const n=512,v=createCanvas(n,n),y=v.getContext('2d'),I=y.createImageData(n,n);let s=9,p=0;for(let i=0;i<n*n;i++){s=(s*16807)%2147483647;p=p*.4+(s/2147483647-.5)*.6;const q=128+p*170;I.data[i*4]=I.data[i*4+1]=I.data[i*4+2]=q;I.data[i*4+3]=255}y.putImageData(I,0,0);return v})();
const BGS=new Map();
function paint(k,w,h,fn,o={}){let b=BGS.get(k);if(b)return b;const s=o.s||1.15,v=createCanvas(w*s|0,h*s|0),x=v.getContext('2d'),old=c,os=SIL;SIL=null;c=x;x.scale(s,s);x.lineJoin=x.lineCap='round';fn(w,h);
 const sd=[...k].reduce((a,q)=>a*31+q.charCodeAt(0)|0,7);x.globalCompositeOperation=o.alpha?'source-atop':'source-over';for(let i=0;i<46;i++){const X=rnd(sd+i)*w,Y=rnd(sd+i*3.7)*h,R=w*(.05+rnd(sd+i*7.1)*.13);glow(X,Y,R,rnd(sd+i*1.9)<.5?0:255,.06*(o.wash??1),.6+rnd(i)*.5)}
 if(!o.alpha){x.globalCompositeOperation='overlay';x.globalAlpha=.30*(o.grain??1);x.save();x.scale(1.9,1.9);x.fillStyle=x.createPattern(NOISE,'repeat');x.fillRect(0,0,w,h);x.restore();x.globalAlpha=1;x.globalCompositeOperation='source-over'}
 c=old;SIL=os;const A=o.warp??5;if(A){const Wd=v.width,Hd=v.height,I=x.getImageData(0,0,Wd,Hd),D=x.createImageData(Wd,Hd),a=new Uint32Array(I.data.buffer),d=new Uint32Array(D.data.buffer),q=A*s,ch=!!o.alpha,S=I.data,O=D.data;const dx1=new Float32Array(Hd),dy1=new Float32Array(Wd);for(let y=0;y<Hd;y++)dx1[y]=q*sin(y/s*.0105+sd%7)+q*.45*sin(y/s*.027+sd%5);for(let X=0;X<Wd;X++)dy1[X]=q*sin(X/s*.0087+sd%6)+q*.45*sin(X/s*.0235+sd%4);
  for(let y=0;y<Hd;y++)for(let X=0;X<Wd;X++){let u=X+dx1[y]+q*.4*sin(X/s*.012),w2=y+dy1[X]+q*.4*sin(y/s*.014);u=u<0?0:u>Wd-1.01?Wd-1.01:u;w2=w2<0?0:w2>Hd-1.01?Hd-1.01:w2;const x0=u|0,y0=w2|0,fx=u-x0,fy=w2-y0,i=(y0*Wd+x0)*4,j=i+Wd*4,o_=(y*Wd+X)*4,w00=(1-fx)*(1-fy),w10=fx*(1-fy),w01=(1-fx)*fy,w11=fx*fy;if(ch){const al=S[i+3]*w00+S[i+7]*w10+S[j+3]*w01+S[j+7]*w11;if(al>0){const l=(S[i]*S[i+3]*w00+S[i+4]*S[i+7]*w10+S[j]*S[j+3]*w01+S[j+4]*S[j+7]*w11)/al;O[o_]=O[o_+1]=O[o_+2]=l;O[o_+3]=al}}else{O[o_]=O[o_+1]=O[o_+2]=S[i]*w00+S[i+4]*w10+S[j]*w01+S[j+4]*w11;O[o_+3]=255}}
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,Wd,Hd);x.putImageData(D,0,0)}
 b={cv:v,w,h};if(BGS.size>9)BGS.delete(BGS.keys().next().value);BGS.set(k,b);return b}
const put=(b,x=0,y=0,s=1)=>{c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high';c.drawImage(b.cv,x,y,b.w*s,b.h*s)};
module.exports={TL,K,W,H,sin,cos,PI,abs,min,max,floor,pow,sqrt,atan2,hypot,exp,setCtx,ctx,setTime,now,bt,clamp,lerp,io,out,inn,back,ela,pr,inOut,rnd,wob,fr,g,A2,key,shot,B,dn,sway,hit,snap,L,E,WD,talk,layer,sil,raw,shade,soft,ghost,at,alpha,sh,ell,rr,poly,ln,cur,rect,spl,blob,crv,grad,gradx,glow,spot,clip,txt,tw,limb,cam,camK,lit,blend,cone,paint,put,NOISE,createCanvas};
