// Drawing engine: everything on screen is drawn by code on a 1920x1080 canvas.
const { GlobalFonts, createCanvas } = require('@napi-rs/canvas'); const path=require('path');
for (const w of [600,700]) GlobalFonts.registerFromPath(path.join(__dirname,`../node_modules/@fontsource/fredoka/files/fredoka-latin-${w}-normal.woff2`),'Fred'+w);
const TL=require('./timeline.json'); const K='#151515', W=1920,H=1080,{sin,cos,PI,abs,min,max,floor,pow,sqrt}=Math;
let c; const setCtx=x=>{c=x}; const ctx=()=>c;
let NOW=0, S0=0; const setTime=(abs_,s0)=>{NOW=abs_;S0=s0};
// ---------- maths
const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x, lerp=(a,b,p)=>a+(b-a)*p;
const io=p=>p*p*(3-2*p), out=p=>1-pow(1-p,3), inn=p=>p*p*p;
const back=p=>{const s=1.9;p-=1;return p*p*((s+1)*p+s)+1};
const ela=p=>p<=0?0:p>=1?1:pow(2,-9*p)*sin((p*9-.75)*2*PI/3)+1;
const pr=(t,a,d=.5,e=io)=>e(clamp((t-a)/d));
const inOut=(t,a,b,d=.4,e=io)=>pr(t,a,d,e)*(1-pr(t,b-d,d,e));
const rnd=n=>{const x=sin(n*127.1+311.7)*43758.5453;return x-floor(x)};
const wob=(t,sp,seed=0)=>sin(t*sp+seed)*.6+sin(t*sp*1.73+seed*2.1)*.4;
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)), mixc=(a,b,p)=>{const x=hex(a),y=hex(b);return'#'+x.map((v,i)=>Math.round(lerp(v,y[i],clamp(p))).toString(16).padStart(2,'0')).join('')};
// ---------- timeline lookups (times local to the current scene)
const L=id=>TL.lines[id].t0-S0, E=id=>TL.lines[id].t1-S0;
const WD=(id,w,n=0)=>{const a=TL.lines[id].words; if(typeof w==='number')return a[w][1]-S0;
  const f=a.filter(x=>x[0].toLowerCase().replace(/[^a-z0-9'-]/g,'')===w.toLowerCase()); if(!f[n])throw Error(`no word ${w} in ${id}`); return f[n][1]-S0};
const talk=whos=>{for(const id in TL.lines){const l=TL.lines[id]; if(NOW>=l.t0&&NOW<l.t1&&whos.includes(l.who)){const i=(NOW-l.t0)*30,j=floor(i);const a=l.env[j]||0,b=l.env[j+1]||0;return clamp(lerp(a,b,i-j)*1.15,0,1)}}return 0};
// ---------- primitives
const at=(x,y,s,r,fn)=>{c.save();c.translate(x,y);if(r)c.rotate(r);if(s!==1)Array.isArray(s)?c.scale(s[0],s[1]):c.scale(s,s);fn();c.restore()};
const alpha=(a,fn)=>{if(a<=.003)return;c.save();c.globalAlpha*=min(1,a);fn();c.restore()};
const sh=(fill,lw,fn,col=K)=>{c.beginPath();fn();if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=col;c.lineJoin='round';c.lineCap='round';c.stroke()}};
const ell=(x,y,rx,ry,fill,lw=5,r=0)=>sh(fill,lw,()=>c.ellipse(x,y,max(.01,rx),max(.01,ry),r,0,PI*2));
const rr=(x,y,w,h,r,fill,lw=5)=>sh(fill,lw,()=>c.roundRect(x,y,w,h,r));
const poly=(p,fill,lw=5,close=true)=>sh(fill,lw,()=>{for(let i=0;i<p.length;i+=2)i?c.lineTo(p[i],p[i+1]):c.moveTo(p[i],p[i+1]);if(close)c.closePath()});
const ln=(p,w=5,col=K)=>sh(null,w,()=>{for(let i=0;i<p.length;i+=2)i?c.lineTo(p[i],p[i+1]):c.moveTo(p[i],p[i+1])},col);
const cur=(p,w=5,col=K)=>sh(null,w,()=>{c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[2],p[3],p[4],p[5])},col);
const rect=(x,y,w,h,f)=>{c.fillStyle=f;c.fillRect(x,y,w,h)};
const grad=(y0,y1,...s)=>{const g=c.createLinearGradient(0,y0,0,y1);s.forEach((k,i)=>g.addColorStop(i/(s.length-1),k));return g};
const gradx=(x0,x1,...s)=>{const g=c.createLinearGradient(x0,0,x1,0);s.forEach((k,i)=>g.addColorStop(i/(s.length-1),k));return g};
const A2=(col,a)=>col.slice(0,7)+Math.round(clamp(a)*255).toString(16).padStart(2,'0');
const glow=(x,y,r,col,a=1,sy=1)=>{if(a<=.003||r<=0)return;c.save();c.translate(x,y);c.scale(1,sy);const g=c.createRadialGradient(0,0,0,0,0,r);for(const[s,k]of[[0,1],[.18,.82],[.4,.44],[.65,.16],[.85,.04],[1,0]])g.addColorStop(s,A2(col,k*min(1,a)));c.fillStyle=g;c.fillRect(-r,-r,2*r,2*r);c.restore()};
const spot=(x,y,r,col='#ffffff',a=1,sy=1)=>{if(a<=.003)return;c.save();c.translate(x,y);c.scale(1,sy);const g=c.createRadialGradient(0,0,0,0,0,r);g.addColorStop(0,A2(col,a));g.addColorStop(.72,A2(col,a*.94));g.addColorStop(.9,A2(col,a*.35));g.addColorStop(1,A2(col,0));c.fillStyle=g;c.fillRect(-r,-r,2*r,2*r);c.restore()};
const clip=(shape,fn)=>{c.save();c.beginPath();shape();c.clip();fn();c.restore()};
const txt=(s,x,y,sz,fill='#fff',o={})=>{c.save();c.font=`${sz}px Fred${o.w||700}`;c.textAlign=o.al||'center';c.textBaseline='middle';c.translate(x,y);if(o.r)c.rotate(o.r);if(o.s!==undefined)c.scale(o.s,o.s);
  if(o.st){c.lineWidth=o.st;c.strokeStyle=o.sc||K;c.lineJoin='round';c.strokeText(s,0,0)}c.fillStyle=fill;c.fillText(s,0,0);c.restore()};
const tw=(s,sz,w=700)=>{c.save();c.font=`${sz}px Fred${w}`;const r=c.measureText(s).width;c.restore();return r};
const limb=(p,w,fill,lw=5)=>{const d=(ww,col)=>sh(null,ww,()=>{c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[2],p[3],p[4],p[5])},col);if(lw)d(w+lw*2,K);d(w,fill)};
const cam=(x,y,z,r,fn)=>{c.save();c.translate(W/2,H/2);if(r)c.rotate(r);c.scale(z,z);c.translate(-x,-y);fn();c.restore()};
// keyframed camera: [[t,x,y,z],...]  smooth moves between keys
const camK=(t,ks)=>{let i=0;while(i<ks.length-1&&t>=ks[i+1][0])i++;const a=ks[i],b=ks[i+1];if(!b)return a.slice(1);const p=io(clamp((t-a[0])/(b[0]-a[0])));const z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),p));
  const q=abs(b[3]-a[3])<.01?p:(1/z-1/a[3])/(1/b[3]-1/a[3]);return[lerp(a[1],b[1],q),lerp(a[2],b[2],q),z]};
const shadow=(x,y,rx,a=.16)=>alpha(a,()=>ell(x,y,rx,rx*.16,'#000',0));
// ---------- light
// lit(ambient colour, draw lights): multiplies a small light map over everything drawn so far, in the current camera space
let LM,LX; const LW=480,LH=270;
const lit=(amb,fn)=>{const z=c.getTransform(),cv=c.canvas,k=LW/cv.width;if(!LM){LM=createCanvas(LW,LH);LX=LM.getContext('2d')}
 LX.setTransform(1,0,0,1,0,0);LX.globalAlpha=1;LX.globalCompositeOperation='source-over';LX.fillStyle=amb;LX.fillRect(0,0,LW,LH);LX.globalCompositeOperation='lighter';
 LX.setTransform(z.a*k,z.b*k,z.c*k,z.d*k,z.e*k,z.f*k);const s=c;c=LX;LX.save();if(fn)fn();LX.restore();c=s;
 c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='multiply';c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high';c.drawImage(LM,0,0,cv.width,cv.height);c.restore()};
const blend=(mode,fn)=>{c.save();c.globalCompositeOperation=mode;fn();c.restore()};
const bloom=fn=>blend('screen',fn);
const beam=(x,y,a,len,w0,w1,col,al)=>at(x,y,1,a,()=>{const g=c.createLinearGradient(0,0,len,0);g.addColorStop(0,A2(col,al));g.addColorStop(.6,A2(col,al*.45));g.addColorStop(1,A2(col,0));sh(g,0,()=>{c.moveTo(0,-w0);c.lineTo(len,-w1);c.lineTo(len,w1);c.lineTo(0,w0);c.closePath()})});
const SMS={};const soft=(al,fn,q=2)=>{if(al<=.003)return;if(q===1&&al>=.997)return fn();const cv=c.canvas,w=q===1?cv.width:W/q,h=q===1?cv.height:H/q,k=w/cv.width;const id=w+'x'+h;const SM=SMS[id]||(SMS[id]=createCanvas(w,h)),SX=SM.getContext('2d');const z=c.getTransform();SX.setTransform(1,0,0,1,0,0);SX.clearRect(0,0,w,h);SX.setTransform(z.a*k,z.b*k,z.c*k,z.d*k,z.e*k,z.f*k);const s=c;c=SX;SX.save();fn();SX.restore();c=s;c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha*=al;c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high';c.drawImage(SM,0,0,cv.width,cv.height);c.restore()};
let VG;const vignette=(a=.35)=>{if(!VG){VG=createCanvas(320,180);const v=VG.getContext('2d'),g=v.createRadialGradient(160,90,70,160,90,190);g.addColorStop(0,'rgba(4,8,24,0)');g.addColorStop(1,'rgba(4,8,24,1)');v.fillStyle=g;v.fillRect(0,0,320,180)}alpha(a,()=>{c.save();c.imageSmoothingQuality='high';c.drawImage(VG,0,0,W,H);c.restore()})};
const snowfall=(t,o={})=>{const n=o.n||150,wd=o.wind??-26,f=o.f||1;for(let i=0;i<n;i++){const z=.35+rnd(i*3.1)*1.05,m=2300;let x=(rnd(i*7.7)*m+t*wd*z+sin(t*.7+i)*22*z)%m;if(x<0)x+=m;const y=(rnd(i*5.3)*1240+t*(52+70*z)*f)%1240-70;ell(x-190,y,3.6*z+.8,3.6*z+.8,o.col||'#fff',0)}};
// ---------- characters
const SKIN='#FBFBFB';
const LOOK={
 dot:{body:'#345A96',sh:'#27457A',pant:'#27324A',hair:'dot',hc:'#B4532C',badge:1,belt:1},
 wren:{body:'#D0933F',sh:'#AE7527',pant:'#4B5570',hair:'wren',hc:'#4A3026',kid:1,coat:1,boots:'#8A4132',freck:1,pack:1},
 otto:{body:'#8F3E4C',sh:'#742F3C',pant:'#8FB0D0',hair:'otto',hc:'#F1F1F4',walrus:'#F4F4F7',glasses:1,robe:'#D9A9A0',slip:'#4A6FA5',brow:'#E4E4EA',bt:9},
 ottoY:{body:'#E9E2D2',sh:'#CFC6B2',pant:'#4B5570',hair:'otto',hc:'#8E8F99',walrus:'#8E8F99',glasses:1,brow:'#77787F',bt:9,apron:'#8A5A33'},
 crumb:{body:'#EDA9BC',sh:'#D2879D',pant:'#F6DDE4',hair:'crumb',hc:'#D7CDE6',cat:1,robe:'#FBE3EA',slip:'#F6C4D2',brow:'#9a93ab'},
 mayor:{body:'#3A3F52',sh:'#2A2E3E',pant:'#2A2E3E',hair:'tophat',hc:'#7C7F8A',must:'#6B5340',sash:1,wide:1.26},
 mayorN:{body:'#7FA3C7',sh:'#6488AD',pant:'#7FA3C7',hair:'ncap',cap:'#C9484E',must:'#6B5340',sash:1,wide:1.26,pj:'#fff',slip:'#C9484E'},
 olsen:{body:'#7D9A62',sh:'#64804B',pant:'#5E5348',hair:'comb',hc:'#8A6A4A',must:'#8A6A4A',wide:.86,buttonsV:1},
 olsenN:{body:'#A9C48C',sh:'#8CA970',pant:'#A9C48C',hair:'ncap',cap:'#64804B',must:'#8A6A4A',wide:.86,pj:'#fff',slip:'#5E5348'},
 mrsO:{body:'#4C86B8',sh:'#3A6C99',pant:'#46536B',hair:'bun',hc:'#D98A3D',glasses:1},
 baker:{body:'#F3EBDD',sh:'#D8CDB8',pant:'#6B7A94',hair:'toque',hc:'#2E2A28',beard:'#3A302B',apron:'#fff',wide:1.12},
 g0:{body:'#F2B632',sh:'#CF9620',pant:'#444',hair:'long',hc:'#2B2B33'}, g1:{body:'#6BB36B',sh:'#4E934E',pant:'#444',hair:'slick',hc:'#6B4226'},
 g2:{body:'#C46F92',sh:'#A65676',pant:'#555',hair:'bun',hc:'#8D6BB0'}, g3:{body:'#7E8CE0',sh:'#606DC2',pant:'#333',hair:'messy',hc:'#222'}, g4:{body:'#F07F5A',sh:'#CC623F',pant:'#444',hair:'cap',cap:'#2F7FD8'},
 g5:{body:'#5DA9A0',sh:'#478A82',pant:'#444',hair:'long',hc:'#C2502E'}, g6:{body:'#8C6A4F',sh:'#6D503A',pant:'#444',hair:'slick',beard:'#3A2A20',hc:'#3A2A20'},
 k0:{body:'#E2483D',sh:'#B9342B',pant:'#3A6EA8',hair:'messy',hc:'#C8963E',kid:1}, k1:{body:'#6FBFE0',sh:'#4E9CBD',pant:'#444',hair:'pig',hc:'#2E2A28',kid:1},
 n0:{body:'#F1D27C',sh:'#D7B558',pant:'#F1D27C',hair:'ncap',cap:'#7E6BB0',pj:'#fff',slip:'#7E6BB0'}, n1:{body:'#B7A1DD',sh:'#9A82C4',pant:'#B7A1DD',hair:'long',hc:'#5A3A22',pj:'#fff',slip:'#fff'},
 n2:{body:'#8FCFB2',sh:'#71B296',pant:'#8FCFB2',hair:'messy',hc:'#2B2B33',pj:'#fff',slip:'#3E7B4F'}, n3:{body:'#F0A285',sh:'#D28367',pant:'#F0A285',hair:'curl',hc:'#8B4A2B',pj:'#fff',slip:'#C2502E'},
 n4:{body:'#92B7E8',sh:'#7499CC',pant:'#92B7E8',hair:'ncap',cap:'#2F7FD8',beard:'#D9D9DE',pj:'#fff',slip:'#2F5FA8'}, n5:{body:'#E8E2D0',sh:'#CBC4AE',pant:'#E8E2D0',hair:'toque',hc:'#2E2A28',beard:'#3A302B',wide:1.12,slip:'#6B7A94'},
 m5:{body:'#8FB7DD',sh:'#7098BF',pant:'#8FB7DD',hair:'bun',hc:'#D98A3D',glasses:1,pj:'#fff',slip:'#fff'},
};
const MOOD={ happy:{k:1}, big:{k:1.2,o:.55,br:8}, flat:{k:0}, sad:{k:-.8,ba:.3}, worry:{k:-.45,ba:.36,br:4}, shock:{k:-.2,o:.6,br:16,wide:1.25}, angry:{k:-.6,ba:-.35}, smug:{k:.7,l:.4,br:2}, tired:{k:-.15,l:.5,ba:.12}, soft:{k:.55,br:3}, tender:{k:.35,ba:.28,br:4}, meh:{k:-.1,l:.45}, strain:{k:-.7,ba:-.3}, cry:{k:-1,ba:.5,o:.4}, hush:{k:.1,ba:.18}, stern:{k:-.25,ba:-.22}, awe:{k:.25,o:.42,br:14} };
const mix=(a,b,p)=>{const r={};for(const k of['k','o','br','ba','l','wide']){const d=k==='wide'?1:0;r[k]=lerp(a[k]??d,b[k]??d,p)}return r};
const mood=(...a)=>{let r=MOOD[a[0]];for(let i=1;i<a.length;i+=2)r=mix(r,MOOD[a[i]],a[i+1]);return r};
function hairBack(h,l,fx){const hc=l.hc;
 if(h==='dot'){ell(-104-fx*.2,-268,40,38,hc);ell(0,-344,125,118,hc)}
 if(h==='wren'){for(const s of[-1,1]){sh(hc,5,()=>{c.moveTo(s*70,-430);c.quadraticCurveTo(s*158,-380,s*134,-262);c.lineTo(s*116,-280);c.lineTo(s*98,-244);c.lineTo(s*70,-300);c.closePath()})}ell(0,-350,128,120,hc)}
 if(h==='crumb'){ell(0,-352,132,122,hc)}
 if(h==='bun'){ell(0,-486,42,46,hc);ell(0,-352,127,120,hc)}
 if(h==='pig'){for(const s of[-1,1]){ell(s*128,-330,32,44,hc,5,s*-.4);ell(s*104,-365,12,12,'#F2B632',4)}ell(0,-350,126,118,hc)}
 if(h==='long')sh(hc,5,()=>{c.moveTo(-122,-370);c.quadraticCurveTo(-160,-240,-118,-205);c.lineTo(118,-205);c.quadraticCurveTo(160,-240,122,-370)});
 if(h==='curl')for(let i=0;i<9;i++){const a=PI*.9+i/8*PI*1.2;ell(cos(a)*118,-346+sin(a)*112,38,36,hc)}
}
function hairFront(h,l,fx){const hc=l.hc;
 const cap=(col,d=-385)=>sh(col,5,()=>{c.moveTo(-117,d+30);c.bezierCurveTo(-132,-500,132,-500,117,d+30);c.quadraticCurveTo(fx,d-28,-117,d+30)});
 if(h==='dot'){sh(hc,5,()=>{c.moveTo(-119,-318);c.bezierCurveTo(-134,-470,134,-470,119,-318);c.quadraticCurveTo(104,-376,64+fx*.5,-392);c.quadraticCurveTo(-20,-372,-66+fx*.3,-394);c.quadraticCurveTo(-104,-374,-119,-318)});
  if(!l.nocap){sh('#2C4C82',5,()=>{c.moveTo(-116,-410);c.bezierCurveTo(-176,-462,-118,-532,0,-526);c.bezierCurveTo(118,-532,176,-462,116,-410);c.closePath()});sh('#22396A',0,()=>{c.moveTo(48,-524);c.bezierCurveTo(130,-520,170,-460,114,-412);c.lineTo(70,-412);c.quadraticCurveTo(108,-470,48,-524)});
   sh('#1B2B4E',5,()=>{c.moveTo(-122,-388);c.lineTo(-117,-420);c.quadraticCurveTo(0,-446,117,-420);c.lineTo(122,-388);c.quadraticCurveTo(0,-416,-122,-388)});sh('#14171F',5,()=>{c.moveTo(fx-92,-396);c.quadraticCurveTo(fx,-424,fx+92,-396);c.quadraticCurveTo(fx+4,-346,fx-92,-396)});cur([fx-54,-390,fx,-376,fx+40,-388],4,'#4a5266');star(fx*.7,-470,24,'#F2C14E',4)}}
 if(h==='wren'){sh(hc,5,()=>{c.moveTo(-120,-322);c.bezierCurveTo(-140,-440,-96,-474,-52,-474);c.lineTo(-62,-502);c.lineTo(-20,-482);c.lineTo(6,-518);c.lineTo(26,-480);c.lineTo(64,-496);c.lineTo(58,-466);c.bezierCurveTo(112,-446,136,-404,120,-322);c.lineTo(98,-372);c.lineTo(78+fx*.4,-350);c.lineTo(52+fx*.4,-384);c.lineTo(22+fx*.4,-356);c.lineTo(-8+fx*.4,-386);c.lineTo(-42+fx*.4,-358);c.lineTo(-70,-382);c.lineTo(-96,-352);c.closePath()});
  if(!l.nogog){cur([-121,-396,fx*.4,-442,121,-396],22,K);cur([-121,-396,fx*.4,-442,121,-396],13,'#8A5A33');for(const s of[-1,1]){ell(fx*.8+s*36,-424,31,30,'#D9A441',5);ell(fx*.8+s*36,-424,20,19,'#A9D8E8',4);ell(fx*.8+s*36-6,-431,6,5,'#fff',0)}rr(fx*.8-7,-430,14,10,4,'#D9A441',4)}}
 if(h==='otto'){for(const s of[-1,1]){sh(hc,5,()=>{c.moveTo(s*104,-398);c.bezierCurveTo(s*150,-404,s*156,-362,s*140,-346);c.bezierCurveTo(s*160,-326,s*144,-290,s*112,-296);c.quadraticCurveTo(s*122,-350,s*104,-398)})}cur([-22,-448,-10,-484,22,-470],5);cur([-2,-450,14,-478,40,-458],5)}
 if(h==='crumb'){cap(hc,-392);const p=[[-92,-420,-.9],[-52,-456,-.42],[0,-470,0],[52,-456,.42],[92,-420,.9]];for(const[x,y,r]of p)at(x,y,1,r,()=>{rr(-27,-19,54,38,14,'#F08CA8',5);for(const k of[-12,0,12])ln([k,-14,k,14],3,'#C9607F');ell(-27,0,6,13,'#C9607F',3.5)})}
 if(h==='tophat'){for(const s of[-1,1])ell(s*112,-352,20,40,hc);rr(-82,-590,164,184,10,'#23252E',5.5);rect(-79,-446,158,34,'#C9484E');ln([-80,-446,80,-446],4);ell(0,-412,150,22,'#23252E',5.5);alpha(.18,()=>rr(-66,-576,24,120,10,'#fff',0))}
 if(h==='ncap'){sh(l.cap,5,()=>{c.moveTo(-116,-384);c.bezierCurveTo(-110,-500,60,-556,150,-470);c.quadraticCurveTo(176,-430,168,-388);c.quadraticCurveTo(140,-440,104,-432);c.quadraticCurveTo(116,-410,116,-384);c.closePath()});for(const k of[0,1,2])cur([-86+k*50,-440-k*20,-56+k*52,-400-k*8,-30+k*50,-392],4,'#ffffff88');ell(168,-372,21,21,'#fff',5);rr(-126,-400,252,32,15,'#fff',5)}
 if(h==='comb'){for(const s of[-1,1])ell(s*113,-344,17,38,hc);for(let i=0;i<4;i++)cur([-104+i*7,-392-i*11,-10,-470-i*5,84-i*4,-414-i*9],6,hc)}
 if(h==='bun')cap(hc,-386); if(h==='pig'||h==='curl')cap(hc,-392);
 if(h==='toque'){cap(hc,-398);for(const e of[[-58,-506,58,50],[58,-506,58,50],[0,-532,70,60]])ell(e[0],e[1],e[2],e[3],'#fff',5);for(const e of[[-58,-500,54,42],[58,-500,54,42],[0,-520,66,60]])ell(e[0],e[1],e[2],e[3],'#fff',0);sh('#fff',5,()=>{c.moveTo(-100,-404);c.lineTo(-94,-482);c.quadraticCurveTo(0,-464,94,-482);c.lineTo(100,-404);c.quadraticCurveTo(0,-432,-100,-404)});for(const k of[-50,0,50])ln([k,-468,k,-436],3.5,'#C9CDD6')}
 if(h==='cap'){sh(l.cap,5,()=>{c.moveTo(-116,-380);c.bezierCurveTo(-110,-485,110,-485,116,-380);c.closePath()});sh(l.cap,5,()=>{c.moveTo(20,-388);c.lineTo(176,-380);c.quadraticCurveTo(164,-360,116,-364);c.lineTo(20,-372);c.closePath()})}
 if(h==='messy')sh(hc,5,()=>{c.moveTo(-117,-350);c.lineTo(-138,-400);c.lineTo(-104,-408);c.lineTo(-104,-456);c.lineTo(-58,-440);c.lineTo(-26,-484);c.lineTo(8,-452);c.lineTo(58,-478);c.lineTo(68,-434);c.lineTo(118,-432);c.lineTo(108,-392);c.lineTo(117,-350);c.quadraticCurveTo(fx,-425,-117,-350)});
 if(h==='slick')cap(hc,-392);
 if(h==='long')sh(hc,5,()=>{c.moveTo(-120,-318);c.bezierCurveTo(-138,-506,138,-506,120,-318);c.quadraticCurveTo(96,-398,-10+fx,-424);c.quadraticCurveTo(-88,-390,-120,-318)});
}
const star=(x,y,r,col,lw=4,rot=0)=>sh(col,lw,()=>{for(let i=0;i<10;i++){const a=rot-PI/2+i*PI/5,q=i%2?r*.46:r;i?c.lineTo(x+cos(a)*q,y+sin(a)*q):c.moveTo(x+cos(a)*q,y+sin(a)*q)}c.closePath()});
const scarf=(t,wind=0,col='#D93A3A',sd='#B32A2E')=>{const w=(k)=>sin(t*2.2-k*1.1)*(4+wind*10)*k;const pts=[[-34,-214],[-52-wind*34+w(.3),-176-wind*6],[-58-wind*78+w(.7),-138-wind*22],[-60-wind*122+w(1),-100-wind*34]];
 const L1=(q,ww,cc)=>sh(null,ww,()=>{c.moveTo(q[0][0],q[0][1]);c.bezierCurveTo(q[1][0],q[1][1],q[2][0],q[2][1],q[3][0],q[3][1])},cc);
 for(let i=-1;i<2;i++)ln([pts[3][0]+i*9,pts[3][1],pts[3][0]+i*11-wind*10,pts[3][1]+20-wind*8],7,K),ln([pts[3][0]+i*9,pts[3][1],pts[3][0]+i*11-wind*10,pts[3][1]+19-wind*8],3.5,col);
 L1(pts,44,K);L1(pts,34,col);for(const k of[.3,.55,.8]){const u=1-k,x=u*u*u*pts[0][0]+3*u*u*k*pts[1][0]+3*u*k*k*pts[2][0]+k*k*k*pts[3][0],y=u*u*u*pts[0][1]+3*u*u*k*pts[1][1]+3*u*k*k*pts[2][1]+k*k*k*pts[3][1];ell(x,y,13,4.5,sd,0,-wind*.4)}
 sh(col,5,()=>{c.moveTo(-72,-238);c.quadraticCurveTo(0,-206,72,-238);c.quadraticCurveTo(88,-212,68,-196);c.quadraticCurveTo(0,-166,-68,-196);c.quadraticCurveTo(-88,-212,-72,-238)});for(const x of[-44,-16,14,42])cur([x,-218+abs(x)*-.08,x+6,-204,x,-190],4,sd)};
/* man: origin at the feet, 455 units tall. hands are targets in local space: [back(left), front(right)] */
function man(o){
 const l=o.look2?Object.assign({},LOOK[o.who],o.look2):LOOK[o.who], t=o.t??NOW, s=(o.s??1)*(l.kid?.72:1), f=o.f??1, seed=o.seed??o.who.length*7.3+(o.who.charCodeAt(0)+(o.who.charCodeAt(1)||0));
 const m=typeof o.mood==='object'?o.mood:MOOD[o.mood||'happy']; if(!m)throw Error('mood '+o.mood); const tk=o.talk??0;
 const br=sin(t*2.1+seed)*.012, sq=(o.sq||0)+br, wk=o.walk;
 const bob=wk!=null?-abs(sin(wk))*(o.bobA??12):0;
 const drop=o.sit==='floor'?72:o.sit==='chair'?(o.drop??0):0;
 const lk=o.look||[0,0], fx=(o.turn??16)+lk[0]*12, fy=lk[1]*9;
 c.save();c.translate(o.x,o.y);
 if(o.shadow!==false&&!o.air)shadow(0,4,100*s);
 c.scale(s*f,s);if(o.rot)c.rotate(o.rot);c.scale(1+sq*.6,1-sq);
 const wd=l.wide||1, HB=[[-50*wd,-188],[50*wd,-188]];
 const foot=(x,y,r=0)=>at(x,y,1,r,()=>{
  if(l.boots){sh(l.boots,5,()=>{c.moveTo(-34,-82);c.lineTo(24,-82);c.quadraticCurveTo(24,-52,30,-42);c.bezierCurveTo(66,-44,76,-26,74,-6);c.lineTo(-38,-6);c.quadraticCurveTo(-30,-46,-34,-82);c.closePath()});rr(-42,-12,118,14,6,'#3A2A24',4.5);rr(-39,-94,68,20,8,'#A95A45',5);for(const k of[0,1])ln([10,-66+k*16,28,-62+k*16],4.5,'#F2C14E')}
  else if(l.slip)sh(l.slip,5,()=>{c.moveTo(-20,-3);c.quadraticCurveTo(-24,-26,4,-26);c.quadraticCurveTo(46,-28,46,-3);c.closePath()});
  else sh('#3B3B42',5,()=>c.ellipse(12,-9,32,15,0,0,PI*2))});
 const leg=(i)=>{const sg=i?1:-1,bt=l.boots?1:0;let hx=sg*26,hy=-92+bob+drop,fx=sg*(bt?40:34),fy=0,cx,cy,r=0;
  if(o.feet){[fx,fy]=o.feet[i];cx=(hx+fx)/2+10;cy=(hy+fy)/2}
  else if(wk!=null){const p=wk+(i?0:PI);fx=sin(p)*(o.stride??56);fy=-max(0,cos(p))*34;cx=(hx+fx)/2+16;cy=(hy+fy)/2;r=max(0,cos(p))*.18-max(0,-sin(p))*.16}
  else if(o.air){fx=sg*24+wob(t,3,i*2+seed)*18;fy=14+wob(t,2.6,i+4)*8;cx=hx+8;cy=-40}
  else if(o.sit==='floor'){fx=118+i*26;fy=-6;cx=78+i*20;cy=-74}
  else if(o.sit){fx=74+i*18;fy=o.footY??0;cx=100+i*18;cy=-110+drop}
  else{cx=(hx+fx)/2+sg*4;cy=-46}
  limb([hx,hy,cx,cy,fx,fy-14],22,l.pant);foot(fx,fy,r)};
 if(l.pack&&!o.nopack)at(0,bob+drop,1,0,()=>pack());
 leg(0);leg(1);
 c.translate(0,bob+drop);
 if(o.back)o.back();
 // arms
 const hands=o.hands||[[-92,-104],[92,-104]];
 const arm=(i)=>{const [sx,sy]=HB[i];let[hx,hy]=hands[i]; if(!o.hands&&wk!=null){hx=(i?70:-70)+sin(wk+(i?PI:0))*46;hy=-112-abs(cos(wk))*10}
  const d=sqrt((hx-sx)**2+(hy-sy)**2)||1, sag=sqrt(max(0,150*150-d*d))*.5, sg=(i?1:-1)*(o.bend?.[i]??1);
  const nx=-(hy-sy)/d*-sg, ny=(hx-sx)/d*-sg; const mx=(sx+hx)/2+(nx)*sag, my=(sy+hy)/2+ny*sag;
  if(o.hold?.[i]&&o.holdUnder?.[i])at(hx,hy,1,0,o.hold[i]);
  const wA=l.coat?28:l.robe?26:20;limb([sx,sy,mx,my,hx,hy],wA,l.sl||l.body);
  if(l.coat||l.robe){const a=Math.atan2(hy-my,hx-mx);at(hx,hy,1,a,()=>{rr(-20,-19,22,38,7,l.coat?'#E9C078':l.robe,5)})}
  at(l.coat||l.robe?hx+(hx-mx)/(sqrt((hx-mx)**2+(hy-my)**2)||1)*12:hx,l.coat||l.robe?hy+(hy-my)/(sqrt((hx-mx)**2+(hy-my)**2)||1)*12:hy,1,0,()=>{
   ell(0,0,21,20,SKIN);
   if(o.thumb===i){limb([0,-8,2,-24,2,-34],11,SKIN,4);ell(0,0,19,18,SKIN,0)}
   if(o.point===i){const a=Math.atan2(hy-sy,hx-sx);limb([cos(a)*8,sin(a)*8,cos(a)*24,sin(a)*24,cos(a)*40,sin(a)*40],10,SKIN,4);ell(0,0,19,18,SKIN,0)}});
  if(o.hold?.[i]&&!o.holdUnder?.[i])at(hx,hy,1,0,o.hold[i])};
 if(o.armsBack?.[0]!==false)arm(0);
 if(o.armsBack?.[1])arm(1);
 // body
 const longP=(a,b,h)=>()=>{c.moveTo(-44*wd,-226);c.bezierCurveTo(-a*wd,-200,-b*wd,-110,-(b-6)*wd,h);c.quadraticCurveTo(0,h+20,(b-6)*wd,h);c.bezierCurveTo(b*wd,-110,a*wd,-200,44*wd,-226);c.closePath()};
 const bodyP=l.coat?longP(94,110,-58):l.robe?longP(88,100,-42):()=>{c.moveTo(-40*wd,-226);c.bezierCurveTo(-78*wd,-200,-92*wd,-120,-66*wd,-84);c.quadraticCurveTo(0,-62,66*wd,-84);c.bezierCurveTo(92*wd,-120,78*wd,-200,40*wd,-226);c.closePath()};
 sh(l.body,0,bodyP);c.save();c.beginPath();bodyP();c.clip();
 sh(l.sh,0,()=>{c.moveTo(34*wd,-230);c.quadraticCurveTo(68*wd,-150,30*wd,-20);c.lineTo(140*wd,-20);c.lineTo(140*wd,-230)});
 if(l.coat){poly([-20,-230,20,-230,30,-20,-30,-20],'#F7F3E8',0);for(let y=-222;y<-20;y+=26)rect(-34,y,68,12,'#3E4A63');ln([-20,-230,-30,-20],5);ln([20,-230,30,-20],5);for(const s2 of[-1,1]){rr(s2*66-22,-118,44,40,6,l.sh,4.5);rr(s2*66-26,-124,52,14,5,l.body,4.5)}ell(38,-168,6,6,'#7A4B2A',3);ell(44,-134,6,6,'#7A4B2A',3)}
 if(l.robe){for(const k of[-70,-36,36,70])ln([k*wd,-226,k*wd*1.15,-30],3,l.sh);sh(l.robe,4.5,()=>{c.moveTo(-34,-230);c.lineTo(0,-150);c.lineTo(34,-230);c.lineTo(52,-226);c.lineTo(10,-126);c.lineTo(8,-20);c.lineTo(-8,-20);c.lineTo(-10,-126);c.lineTo(-52,-226);c.closePath()});rect(-120*wd,-128,240*wd,18,l.robe);ln([-120*wd,-128,120*wd,-128],4);ln([-120*wd,-110,120*wd,-110],4);limb([14,-116,34,-90,30,-66],7,l.robe,4);limb([14,-116,6,-88,12,-60],7,l.robe,4)}
 if(l.pj){for(const y of[-200,-172,-144,-116])ell(0,y,5,5,l.pj,2.5);poly([-26,-232,26,-232,0,-196],l.pj,4)}
 if(l.apron){rect(-46*wd,-186,92*wd,130,l.apron);ln([-46*wd,-186,46*wd,-186],4);ln([-46*wd,-186,-46*wd,-60],4);ln([46*wd,-186,46*wd,-60],4);rr(-24,-130,48,30,6,null,4)}
 if(l.belt){rect(-100,-112,200,20,'#1B2438');ln([-100,-112,100,-112],4);ln([-100,-92,100,-92],4);rr(-14,-114,28,24,4,'#F2C14E',4)}
 if(l.buttonsV){ln([0,-226,0,-60],4);for(const y of[-176,-146,-116])ell(9,y,4.5,4.5,'#3d4a30',0);poly([-24,-230,24,-230,0,-190],'#fff',4)}
 if(l.sash){poly([-70*wd,-230,-40*wd,-230,80*wd,-90,80*wd,-56,64*wd,-56],'#C9484E',4)}
 c.restore();sh(null,5,bodyP);
 if(l.badge){star(-34,-168,19,'#F2C14E',4);if(!o.scarf)poly([-26,-229,0,-206,26,-229,16,-190,0,-204,-16,-190],'#D6E2F2',4)}
 if(l.sash){ln([-30,-222,0,-176,30,-222],8,K);ln([-30,-222,0,-176,30,-222],4,'#F2C14E');ell(0,-168,18,18,'#F2C14E',4);star(0,-168,10,'#fff',0)}
 if(l.coat)for(const s2 of[-1,1])sh(l.body,5,()=>{c.moveTo(s2*18,-230);c.lineTo(s2*58,-222);c.lineTo(s2*50,-176);c.lineTo(s2*22,-190);c.closePath()});
 if(l.pack&&!o.nopack)for(const s2 of[-1,1])cur([s2*40,-222,s2*62,-180,s2*56,-140],11,K),cur([s2*40,-222,s2*62,-180,s2*56,-140],5,'#5B7F4A');
 if(o.scarf)scarf(t+seed,o.wind||0);
 if(o.mid)o.mid();
 // head
 c.save();c.translate(0,-226);c.rotate((o.tilt||0)+sin(t*1.3+seed)*.012);c.scale(1+tk*.012,1-tk*.012);c.translate(0,226);
 hairBack(l.hair,l,fx);
 ell(0,-338,118,114,SKIN,0);c.save();c.beginPath();c.ellipse(0,-338,118,114,0,0,PI*2);c.clip();sh('#E9EBF0',0,()=>{c.moveTo(60,-460);c.quadraticCurveTo(118,-330,30,-222);c.lineTo(130,-222);c.lineTo(130,-460)});
 if(o.red)alpha(o.red,()=>rect(-130,-460,260,250,'#F06A5A'));c.restore();ell(0,-338,118,114,null,5.5);
 const ey=-338+fy, ex=40;
 alpha(o.cold?.95:.75,()=>{ell(fx-68,ey+34,17,10,o.cold?'#F08A92':'#F7B4BC',0);ell(fx+68,ey+34,17,10,o.cold?'#F08A92':'#F7B4BC',0)});
 if(l.freck)for(const s2 of[-1,1])for(const[a,b]of[[56,28],[68,24],[80,30]])ell(fx+s2*a,ey+b,3,3,'#C98B6A',0);
 // eyes
 const bp=((t+seed*1.7)%(3.1+rnd(seed)*1.6)); let bl=o.noblink?0:bp<.13?sin(bp/.13*PI):0; const wide=m.wide||1;
 for(const s2 of[-1,1]){const x=fx+s2*ex;
  if(wide>1.05||o.whites){ell(x,ey,25*wide,29*wide,'#fff',4.5);ell(x+lk[0]*8,ey+lk[1]*8,10,12,K,0);ell(x+lk[0]*8+3,ey+lk[1]*8-4,3,3.5,'#fff',0)}
  else if(o.eyes==='closed'){cur([x-17,ey,x,ey+14,x+17,ey],5.5)}
  else if(o.eyes==='joy'){cur([x-17,ey+6,x,ey-18,x+17,ey+6],5.5)}
  else{ell(x+lk[0]*4,ey,13,max(1.5,18*(1-bl*.92)),K,0);if(bl<.4){ell(x+lk[0]*4+4,ey-7,4.2,4.8,'#fff',0);if(o.wet){alpha(o.wet,()=>{ell(x+lk[0]*4-4,ey+7,4,3,'#fff',0);ell(x+lk[0]*4,ey+17,13,4.5,'#9AD4F5',0)})}}
   const lp=max(m.l||0,l.lids||0,o.lids||0);if(lp>.05&&bl<.5){rect(x-19+lk[0]*4,ey-22,38,4+38*lp*.62,SKIN);ln([x-18+lk[0]*4,ey-18+38*lp*.62,x+18+lk[0]*4,ey-18+38*lp*.62],5)}}
  const a=(m.ba||0)*s2, by=ey-40-(m.br||0)-(wide>1.05?12:0)-(l.glasses||l.cat?4:0);at(x,by,1,a,()=>ln([-17,0,17,0],l.bt||6.5,l.brow||K));
  if(o.lash)ln([x+s2*14,ey-14,x+s2*24,ey-22],4.5);
 }
 if(l.glasses){for(const s2 of[-1,1]){ell(fx+s2*ex,ey+2,32,32,null,4.5);alpha(.3,()=>cur([fx+s2*ex-20,ey-8,fx+s2*ex-12,ey-22,fx+s2*ex+2,ey-24],4,'#fff'))}ln([fx-9,ey,fx+9,ey],4.5);ln([fx-72,ey-4,-114,ey-12],4);ln([fx+72,ey-4,114,ey-12],4)}
 if(l.cat){for(const s2 of[-1,1])sh(null,5,()=>{c.moveTo(fx+s2*12,ey-10);c.quadraticCurveTo(fx+s2*40,ey-34,fx+s2*84,ey-36);c.quadraticCurveTo(fx+s2*78,ey+28,fx+s2*42,ey+30);c.quadraticCurveTo(fx+s2*10,ey+28,fx+s2*12,ey-10)},'#C9607F');ln([fx-12,ey-4,fx+12,ey-4],5,'#C9607F')}
 if(o.tears)for(const s2 of[-1,1])for(let i=0;i<3;i++){const p=(t*1.3+i/3+(s2>0?.17:0))%1;ell(fx+s2*(ex+14+p*36),ey+18+p*p*110-p*30,9*(1-p*.3),12*(1-p*.3),'#7CC4F0',3)}
 if(o.tear!=null&&o.tear>0&&o.tear<1){const p=o.tear;ell(fx+ex+8+sin(p*3)*6,ey+22+p*88,8,11,'#8CD0F5',3.5)}
 // mouth
 const my=ey+(l.walrus?64:l.must?60:50), op=max((m.o||0)*(o.talk>.02?.6:1),tk), k=m.k??0, mw=o.mw??30;
 if(l.beard)sh(l.beard,5,()=>{c.moveTo(-112,-318);c.quadraticCurveTo(-96,-196,0,-186);c.quadraticCurveTo(96,-196,112,-318);c.quadraticCurveTo(60,-300,fx,-306);c.quadraticCurveTo(-60,-300,-112,-318)});
 if(o.mouth)o.mouth(fx,my);
 else if(op>.09){const h=op*36,w=mw*(.72+.1*k)+op*5;sh('#7A1F2B',5,()=>{c.moveTo(fx-w,my-k*5);c.quadraticCurveTo(fx,my-5+k*3,fx+w,my-k*5);c.bezierCurveTo(fx+w*.9,my+h*1.2,fx-w*.9,my+h*1.2,fx-w,my-k*5)});if(op>.35)ell(fx,my+h*.62,w*.45,h*.2,'#E8707A',0)}
 else cur([fx-mw*.8,my-k*7,fx,my+k*15,fx+mw*.8,my-k*7],6,l.beard?'#fff':K);
 if(l.must)sh(l.must,5,()=>{const y=my-20;c.moveTo(fx,y-8);c.bezierCurveTo(fx+30,y-26,fx+62,y-4,fx+70,y+12);c.quadraticCurveTo(fx+30,y+18,fx,y+6);c.quadraticCurveTo(fx-30,y+18,fx-70,y+12);c.bezierCurveTo(fx-62,y-4,fx-30,y-26,fx,y-8)});
 if(l.walrus)sh(l.walrus,5,()=>{const y=my-24+tk*-4;c.moveTo(fx,y-10);c.bezierCurveTo(fx+34,y-26,fx+72,y-6,fx+76,y+26);c.quadraticCurveTo(fx+58,y+34,fx+46,y+22);c.quadraticCurveTo(fx+34,y+34,fx+18,y+18);c.quadraticCurveTo(fx+6,y+24,fx,y+14);c.quadraticCurveTo(fx-6,y+24,fx-18,y+18);c.quadraticCurveTo(fx-34,y+34,fx-46,y+22);c.quadraticCurveTo(fx-58,y+34,fx-76,y+26);c.bezierCurveTo(fx-72,y-6,fx-34,y-26,fx,y-10)});
 hairFront(l.hair,l,fx);
 if(o.onHead)o.onHead(fx,ey);
 c.restore();
 if(o.front)o.front();
 if(!o.armsBack?.[1])arm(1);
 if(o.top)o.top();
 c.restore();
}
function pack(){ // backpack full of tools: the "hump"
 at(-86,-250,1,-.28,()=>{rr(-9,-62,18,80,5,'#C8CDD6',4.5);sh('#C8CDD6',4.5,()=>{c.arc(0,-70,20,PI*.72,PI*2.28);c.lineTo(8,-66);c.arc(0,-70,9,PI*.1,PI*.9,true);c.closePath()})});
 at(-54,-256,1,.06,()=>{rr(-6,-40,12,60,4,'#C8CDD6',4);rr(-11,-86,22,50,9,'#E2483D',4.5)});
 at(-116,-226,1,-.5,()=>{rr(-10,-54,20,90,3,'#F2C14E',4.5);for(let i=0;i<4;i++)ln([-10,-44+i*16,-1,-44+i*16],3)});
 rr(-140,-252,108,160,32,'#6B965A',5);rr(-140,-252,108,62,28,'#7DA96B',5);rr(-126,-166,74,56,12,'#5B7F4A',4.5);ln([-88,-206,-88,-180],6,'#F2C14E')}
module.exports={setCtx,ctx,setTime,TL,K,W,H,sin,cos,PI,abs,min,max,floor,pow,sqrt,clamp,lerp,io,out,inn,back,ela,pr,inOut,rnd,wob,mixc,A2,L,E,WD,talk,at,alpha,sh,ell,rr,poly,ln,cur,rect,grad,gradx,glow,spot,clip,txt,tw,limb,cam,camK,shadow,lit,soft,blend,bloom,beam,vignette,snowfall,man,star,scarf,pack,LOOK,MOOD,mix,mood,SKIN,now:()=>NOW,createCanvas};
