// Drawing engine: everything on screen is drawn by code on a 1920x1080 canvas.
const { GlobalFonts } = require('@napi-rs/canvas'); const path=require('path');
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
const rnd=n=>{const x=sin(n*127.1+311.7)*43758.5453;return x-floor(x)};
const wob=(t,sp,seed=0)=>sin(t*sp+seed)*.6+sin(t*sp*1.73+seed*2.1)*.4;
// ---------- timeline lookups (times local to the current scene)
const L=id=>TL.lines[id].t0-S0, E=id=>TL.lines[id].t1-S0;
const WD=(id,w,n=0)=>{const a=TL.lines[id].words; if(typeof w==='number')return a[w][1]-S0;
  const f=a.filter(x=>x[0].toLowerCase().replace(/[^a-z0-9'-]/g,'')===w.toLowerCase()); if(!f[n])throw Error(`no word ${w} in ${id}`); return f[n][1]-S0};
const talk=whos=>{for(const id in TL.lines){const l=TL.lines[id]; if(NOW>=l.t0&&NOW<l.t1&&whos.includes(l.who)){const i=(NOW-l.t0)*30,j=floor(i);const a=l.env[j]||0,b=l.env[j+1]||0;return clamp(lerp(a,b,i-j)*1.15,0,1)}}return 0};
// ---------- primitives
const at=(x,y,s,r,fn)=>{c.save();c.translate(x,y);if(r)c.rotate(r);if(s!==1)Array.isArray(s)?c.scale(s[0],s[1]):c.scale(s,s);fn();c.restore()};
const alpha=(a,fn)=>{if(a<=.003)return;c.save();c.globalAlpha*=a;fn();c.restore()};
const sh=(fill,lw,fn,col=K)=>{c.beginPath();fn();if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=col;c.lineJoin='round';c.lineCap='round';c.stroke()}};
const ell=(x,y,rx,ry,fill,lw=5,r=0)=>sh(fill,lw,()=>c.ellipse(x,y,max(.01,rx),max(.01,ry),r,0,PI*2));
const rr=(x,y,w,h,r,fill,lw=5)=>sh(fill,lw,()=>c.roundRect(x,y,w,h,r));
const poly=(p,fill,lw=5,close=true)=>sh(fill,lw,()=>{for(let i=0;i<p.length;i+=2)i?c.lineTo(p[i],p[i+1]):c.moveTo(p[i],p[i+1]);if(close)c.closePath()});
const ln=(p,w=5,col=K)=>sh(null,w,()=>{for(let i=0;i<p.length;i+=2)i?c.lineTo(p[i],p[i+1]):c.moveTo(p[i],p[i+1])},col);
const cur=(p,w=5,col=K)=>sh(null,w,()=>{c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[2],p[3],p[4],p[5])},col);
const rect=(x,y,w,h,f)=>{c.fillStyle=f;c.fillRect(x,y,w,h)};
const grad=(y0,y1,a,b)=>{const g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,a);g.addColorStop(1,b);return g};
const glow=(x,y,r,col,a=1)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,col.length===7?col+'00':'rgba(255,255,255,0)');alpha(a,()=>{c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)})};
const txt=(s,x,y,sz,fill='#fff',o={})=>{c.save();c.font=`${sz}px Fred${o.w||700}`;c.textAlign=o.al||'center';c.textBaseline='middle';c.translate(x,y);if(o.r)c.rotate(o.r);if(o.s!==undefined)c.scale(o.s,o.s);
  if(o.st){c.lineWidth=o.st;c.strokeStyle=o.sc||K;c.lineJoin='round';c.strokeText(s,0,0)}c.fillStyle=fill;c.fillText(s,0,0);c.restore()};
const tw=(s,sz,w=700)=>{c.save();c.font=`${sz}px Fred${w}`;const r=c.measureText(s).width;c.restore();return r};
const limb=(p,w,fill,lw=5)=>{const d=(ww,col)=>sh(null,ww,()=>{c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[2],p[3],p[4],p[5])},col);d(w+lw*2,K);d(w,fill)};
const cam=(x,y,z,r,fn)=>{c.save();c.translate(W/2,H/2);if(r)c.rotate(r);c.scale(z,z);c.translate(-x,-y);fn();c.restore()};
// keyframed camera: [[t,x,y,z],...]  smooth moves between keys
const camK=(t,ks)=>{let i=0;while(i<ks.length-1&&t>=ks[i+1][0])i++;const a=ks[i],b=ks[i+1];if(!b)return a.slice(1);const p=io(clamp((t-a[0])/(b[0]-a[0])));const z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),p));
  // straight screen path for zooms
  const q=abs(b[3]-a[3])<.01?p:(1/z-1/a[3])/(1/b[3]-1/a[3]);return[lerp(a[1],b[1],q),lerp(a[2],b[2],q),z]};
const shadow=(x,y,rx,a=.16)=>alpha(a,()=>ell(x,y,rx,rx*.16,'#000',0));
// ---------- characters
const SKIN='#FBFBFB';
const LOOK={
 milo:{body:'#2AA596',sh:'#1F8376',pant:'#46536B',hair:'milo',tie:'#F2B632'},
 miloK:{body:'#2AA596',sh:'#1F8376',pant:'#46536B',hair:'milo',kid:1},
 june:{body:'#EE7B3C',sh:'#CC5F25',pant:'#5B4A7A',hair:'june',apron:1},
 juneK:{body:'#EE7B3C',sh:'#CC5F25',pant:'#5B4A7A',hair:'juneK',kid:1},
 pim:{body:'#A77BC9',sh:'#875CAA',pant:'#D9C7E6',hair:'pim'},
 lad:{body:'#E2483D',sh:'#B9342B',pant:'#3A6EA8',hair:'cap',cap:'#F2B632',must:'#7A4B2A',overall:'#3A6EA8'},
 bar:{body:'#F4E3C3',sh:'#D8C49F',pant:'#333',hair:'bar',apron:'#3E7B4F'},
 boss:{body:'#2C3E66',sh:'#1F2C4A',pant:'#1F2C4A',hair:'boss',must:'#8A8A8A',tie:'#E2483D',shirt:1,wide:1.22},
 gary:{body:'#C9B48A',sh:'#A8946C',pant:'#7B6A4A',hair:'gary',lids:.5,stain:1},
 farm:{body:'#D9573F',sh:'#B1412D',pant:'#3A6EA8',hair:'straw',overall:'#3A6EA8',must:'#D9A441'},
 band:{body:'#C22F3B',sh:'#9A222D',pant:'#fff',hair:'shako',buttons:1},
 groom:{body:'#26262C',sh:'#131317',pant:'#26262C',hair:'slick',shirt:1,bow:1},
 bride:{body:'#FFFFFF',sh:'#DDE3EE',pant:'#fff',hair:'bride'},
 teach:{body:'#5C8A5A',sh:'#466E45',pant:'#444',hair:'teach'},
 pet1:{body:'#4C9BD6',sh:'#397BAE',pant:'#444',hair:'long',hc:'#C2502E'},
 pet2:{body:'#8C6A4F',sh:'#6D503A',pant:'#444',hair:'beard',hc:'#3A2A20'},
 g0:{body:'#F2B632',sh:'#CF9620',pant:'#444',hair:'long',hc:'#2B2B33'}, g1:{body:'#6BB36B',sh:'#4E934E',pant:'#444',hair:'slick',hc:'#6B4226'},
 g2:{body:'#E58FB0',sh:'#C56F92',pant:'#555',hair:'pim',hc:'#E0B050'}, g3:{body:'#7E8CE0',sh:'#606DC2',pant:'#333',hair:'gary',hc:'#222'}, g4:{body:'#F07F5A',sh:'#CC623F',pant:'#444',hair:'cap',cap:'#2F7FD8'},
};
const MOOD={ happy:{k:1}, big:{k:1.2,o:.55,br:8}, flat:{k:0}, sad:{k:-.8,ba:.3}, worry:{k:-.45,ba:.36,br:4}, shock:{k:-.2,o:.6,br:16,wide:1.25}, angry:{k:-.6,ba:-.35}, smug:{k:.7,l:.4,br:2}, tired:{k:-.15,l:.5,ba:.12}, soft:{k:.55,br:3}, meh:{k:-.1,l:.45}, strain:{k:-.7,ba:-.3}, cry:{k:-1,ba:.5,o:.4} };
const mix=(a,b,p)=>{const r={};for(const k of['k','o','br','ba','l','wide']){const d=k==='wide'?1:0;r[k]=lerp(a[k]??d,b[k]??d,p)}return r};
function hairBack(h,l,fx){
 if(h==='june'){ell(-78-fx*.2,-425,40,40,'#6B3F2A');ell(0,-346,126,120,'#6B3F2A')}
 if(h==='juneK'){for(const s of[-1,1]){ell(s*128,-330,34,46,'#6B3F2A',5,s*-.4);ell(s*104,-365,12,12,'#F2B632',4)}ell(0,-350,126,118,'#6B3F2A')}
 if(h==='pim'){ell(0,-475,48,40,l.hc||'#C9CDD6');ell(0,-355,130,120,l.hc||'#C9CDD6')}
 if(h==='teach'){ell(0,-490,36,52,'#3A2A20');ell(0,-352,126,120,'#3A2A20')}
 if(h==='bar')ell(-95,-300,34,70,'#2B2B33',5,.3);
 if(h==='long')sh(l.hc,5,()=>{c.moveTo(-122,-370);c.quadraticCurveTo(-160,-240,-118,-205);c.lineTo(118,-205);c.quadraticCurveTo(160,-240,122,-370)});
}
function hairFront(h,l,fx){
 const cap=(col,d=-385)=>sh(col,5,()=>{c.moveTo(-117,d+30);c.bezierCurveTo(-132,-500,132,-500,117,d+30);c.quadraticCurveTo(fx,d-28,-117,d+30)});
 if(h==='milo'){sh('#5A3A22',5,()=>{c.moveTo(-116,-358);c.bezierCurveTo(-134,-445,-60,-478,-8,-468);c.quadraticCurveTo(14,-506,46,-498);c.quadraticCurveTo(34,-480,44,-464);c.bezierCurveTo(100,-450,124,-405,116,-360);c.quadraticCurveTo(92,-392,60+fx*.4,-402);c.quadraticCurveTo(10,-384,-40+fx*.4,-408);c.quadraticCurveTo(-92,-396,-116,-358)})}
 if(h==='june'||h==='juneK'){sh('#6B3F2A',5,()=>{c.moveTo(-119,-330);c.bezierCurveTo(-136,-502,136,-502,119,-330);c.quadraticCurveTo(92,-404,30+fx,-420);c.quadraticCurveTo(-60,-404,-119,-330)}); if(h==='june'){ell(74,-432,13,13,'#F2B632',4)}}
 if(h==='pim'||h==='teach')cap(h==='teach'?'#3A2A20':(l.hc||'#C9CDD6'));
 if(h==='bar'){cap('#2B2B33',-380);sh('#3E7B4F',5,()=>{c.moveTo(-112,-398);c.bezierCurveTo(-100,-480,100,-480,112,-398);c.closePath()});sh('#2F6140',5,()=>{c.moveTo(10,-402);c.lineTo(168,-396);c.quadraticCurveTo(160,-376,112,-380);c.lineTo(10,-388);c.closePath()})}
 if(h==='cap'){sh(l.cap,5,()=>{c.moveTo(-116,-380);c.bezierCurveTo(-110,-485,110,-485,116,-380);c.closePath()});sh(l.cap,5,()=>{c.moveTo(20,-388);c.lineTo(176,-380);c.quadraticCurveTo(164,-360,116,-364);c.lineTo(20,-372);c.closePath()})}
 if(h==='boss'){for(const s of[-1,1])ell(s*112,-352,20,40,'#8A8A8A');cur([-20,-446,0,-462,26,-448],5)}
 if(h==='gary')sh(l.hc||'#C8963E',5,()=>{c.moveTo(-117,-350);c.lineTo(-138,-400);c.lineTo(-104,-408);c.lineTo(-104,-456);c.lineTo(-58,-440);c.lineTo(-26,-484);c.lineTo(8,-452);c.lineTo(58,-478);c.lineTo(68,-434);c.lineTo(118,-432);c.lineTo(108,-392);c.lineTo(117,-350);c.quadraticCurveTo(fx,-425,-117,-350)});
 if(h==='straw'){ell(0,-408,178,28,'#EBC76B');sh('#EBC76B',5,()=>{c.moveTo(-92,-412);c.bezierCurveTo(-90,-510,90,-510,92,-412)});rect(-90,-430,180,16,'#D9573F')}
 if(h==='shako'){sh('#C22F3B',5,()=>{c.moveTo(-96,-402);c.lineTo(-106,-560);c.lineTo(106,-560);c.lineTo(96,-402);c.closePath()});ell(0,-480,24,24,'#F2B632');sh('#fff',5,()=>{c.moveTo(0,-560);c.bezierCurveTo(-40,-600,-26,-660,0,-668);c.bezierCurveTo(26,-660,40,-600,0,-560)});sh('#1c1c1c',5,()=>{c.moveTo(-108,-398);c.quadraticCurveTo(0,-430,108,-398);c.quadraticCurveTo(0,-366,-108,-398)})}
 if(h==='slick')cap(l.hc||'#1E1A18',-392);
 if(h==='long')sh(l.hc,5,()=>{c.moveTo(-120,-318);c.bezierCurveTo(-138,-506,138,-506,120,-318);c.quadraticCurveTo(96,-398,-10+fx,-424);c.quadraticCurveTo(-88,-390,-120,-318)});
 if(h==='beard')cap(l.hc,-388);
 if(h==='bride'){cap('#E0B050',-388);for(let i=-3;i<4;i++)ell(i*26,-448+abs(i)*7,14,14,i%2?'#fff':'#F7B7C8',4)}
}
/* man: origin at the feet, 455 units tall. hands are targets in local space: [back(left), front(right)] */
function man(o){
 const l=LOOK[o.who], t=o.t??NOW, s=(o.s??1)*(l.kid?.72:1), f=o.f??1, seed=o.seed??o.who.length*7.3+(o.who.charCodeAt(0));
 const m=typeof o.mood==='object'?o.mood:MOOD[o.mood||'happy']; const tk=o.talk??0;
 const br=sin(t*2.1+seed)*.012, sq=(o.sq||0)+br, wk=o.walk;
 const bob=wk!=null?-abs(sin(wk))*12:0;
 const drop=o.sit==='floor'?72:o.sit==='chair'?(o.drop??0):0;
 c.save();c.translate(o.x,o.y);
 if(o.shadow!==false&&!o.air)shadow(0,4,100*s);
 c.scale(s*f,s);if(o.rot)c.rotate(o.rot);c.scale(1+sq*.6,1-sq);
 const wd=l.wide||1, HB=[[-50*wd,-188],[50*wd,-188]];
 // legs
 const leg=(i)=>{const sg=i?1:-1;let hx=sg*26,hy=-92+bob+drop,fx=sg*34,fy=0,cx,cy;
  if(wk!=null){const p=wk+(i?0:PI);fx=sin(p)*56;fy=-max(0,cos(p))*34;cx=(hx+fx)/2+16;cy=(hy+fy)/2}
  else if(o.air){fx=sg*24+wob(t,3,i*2+seed)*18;fy=14+wob(t,2.6,i+4)*8;cx=hx+8;cy=-40}
  else if(o.sit==='floor'){fx=118+i*26;fy=-6;cx=78+i*20;cy=-74}
  else if(o.sit){fx=74+i*18;fy=o.footY??0;cx=100+i*18;cy=-110+drop}
  else{cx=(hx+fx)/2+sg*4;cy=-46}
  limb([hx,hy,cx,cy,fx,fy-14],22,l.pant);sh('#3B3B42',5,()=>c.ellipse(fx+12,fy-9,32,15,0,0,PI*2))};
 leg(0);leg(1);
 c.translate(0,bob+drop);
 if(o.back)o.back();
 if(l.hair==='bride'){sh('#F4F7FC',5,()=>{c.moveTo(-100,-420);c.quadraticCurveTo(-190,-200,-150,-20);c.lineTo(40,-40);c.lineTo(90,-420);c.closePath()});sh('#fff',5,()=>{c.moveTo(-50,-120);c.lineTo(-104,-12);c.quadraticCurveTo(0,4,104,-12);c.lineTo(50,-120);c.closePath()})}
 // arms
 const hands=o.hands||[[-92,-104],[92,-104]], HC=[];
 const arm=(i)=>{const [sx,sy]=HB[i];let[hx,hy]=hands[i]; if(!o.hands&&wk!=null){hx=(i?70:-70)+sin(wk+(i?PI:0))*46;hy=-112-abs(cos(wk))*10}
  const d=sqrt((hx-sx)**2+(hy-sy)**2)||1, sag=sqrt(max(0,150*150-d*d))*.5, sg=(i?1:-1)*(o.bend?.[i]??1);
  const nx=-(hy-sy)/d*-sg, ny=(hx-sx)/d*-sg; const mx=(sx+hx)/2+(nx)*sag, my=(sy+hy)/2+ny*sag;
  if(o.hold?.[i]&&o.holdUnder?.[i])at(hx,hy,1,0,o.hold[i]);
  limb([sx,sy,mx,my,hx,hy],20,l.sl||l.body);ell(hx,hy,21,20,SKIN);
  if(o.thumb===i){limb([hx,hy-8,hx+2,hy-24,hx+2,hy-34],11,SKIN,4);ell(hx,hy,19,18,SKIN,0)}
  if(o.point===i){const a=Math.atan2(hy-sy,hx-sx);limb([hx+cos(a)*8,hy+sin(a)*8,hx+cos(a)*24,hy+sin(a)*24,hx+cos(a)*40,hy+sin(a)*40],10,SKIN,4);ell(hx,hy,19,18,SKIN,0)}
  if(o.hold?.[i]&&!o.holdUnder?.[i])at(hx,hy,1,0,o.hold[i])};
 if(o.armsBack?.[0]!==false)arm(0);
 if(o.armsBack?.[1])arm(1);
 // body
 const bodyP=()=>{c.moveTo(-40*wd,-226);c.bezierCurveTo(-78*wd,-200,-92*wd,-120,-66*wd,-84);c.quadraticCurveTo(0,-62,66*wd,-84);c.bezierCurveTo(92*wd,-120,78*wd,-200,40*wd,-226);c.closePath()};
 sh(l.body,0,bodyP);c.save();c.beginPath();bodyP();c.clip();
 ell(-34,-150,120*wd,150,l.body,0);sh(l.sh,0,()=>{c.moveTo(30*wd,-230);c.quadraticCurveTo(62*wd,-150,26*wd,-60);c.lineTo(120*wd,-60);c.lineTo(120*wd,-230)});
 if(l.overall){rect(-52,-165,104,110,l.overall);ln([-40,-226,-40,-160],14,l.overall);ln([40,-226,40,-160],14,l.overall);ell(-40,-160,6,6,'#F2B632',2);ell(40,-160,6,6,'#F2B632',2)}
 if(l.apron){rect(-44,-190,88,130,l.apron===1?'#FFF6E6':l.apron);ln([-44,-190,44,-190],4);ln([-44,-190,-44,-60],4);ln([44,-190,44,-60],4);if(l.apron===1){sh('#E2483D',0,()=>{c.moveTo(0,-120);c.bezierCurveTo(-30,-142,-18,-162,0,-148);c.bezierCurveTo(18,-162,30,-142,0,-120)})}}
 if(l.shirt)poly([-26,-230,26,-230,0,-150],'#fff',4);
 if(l.stain)ell(16,-140,14,18,'#8A6A3A',0);
 if(l.buttons){for(const y of[-190,-160,-130]){ln([-34,y,34,y],6,'#F2B632')}}
 c.restore();sh(null,5,bodyP);
 if(l.tie)sh(l.tie,4,()=>{c.moveTo(-10,-222);c.lineTo(10,-222);c.lineTo(15,-160);c.lineTo(0,-142);c.lineTo(-15,-160);c.closePath()});
 if(l.bow)poly([-24,-226,-24,-202,24,-226,24,-202],'#E2483D',4);
 if(o.mid)o.mid();
 // head
 const lk=o.look||[0,0], fx=(o.turn??16)+lk[0]*12, fy=lk[1]*9;
 c.save();c.translate(0,-226);c.rotate((o.tilt||0)+sin(t*1.3+seed)*.012);c.scale(1+tk*.012,1-tk*.012);c.translate(0,226);
 hairBack(l.hair,l,fx);
 ell(0,-338,118,114,SKIN,0);c.save();c.beginPath();c.ellipse(0,-338,118,114,0,0,PI*2);c.clip();sh('#E9EBF0',0,()=>{c.moveTo(60,-460);c.quadraticCurveTo(118,-330,30,-222);c.lineTo(130,-222);c.lineTo(130,-460)});
 if(o.red)alpha(o.red,()=>rect(-130,-460,260,250,'#F06A5A'));c.restore();ell(0,-338,118,114,null,5.5);
 const ey=-338+fy, ex=40;
 alpha(.75,()=>{ell(fx-68,ey+34,17,10,'#F7B4BC',0);ell(fx+68,ey+34,17,10,'#F7B4BC',0)});
 // eyes
 const bp=((t+seed*1.7)%(3.1+rnd(seed)*1.6)); let bl=bp<.13?sin(bp/.13*PI):0; const lid=max(m.l||0,l.lids||0,bl,o.lids||0), wide=m.wide||1;
 for(const s2 of[-1,1]){const x=fx+s2*ex;
  if(wide>1.05||o.whites){ell(x,ey,25*wide,29*wide,'#fff',4.5);ell(x+lk[0]*8,ey+lk[1]*8,10,12,K,0)}
  else if(o.eyes==='closed'){cur([x-17,ey,x,ey+14,x+17,ey],5.5)}
  else if(o.eyes==='joy'){cur([x-17,ey+6,x,ey-18,x+17,ey+6],5.5)}
  else{ell(x+lk[0]*4,ey,13,max(1.5,18*(1-bl*.92)),K,0);if(bl<.4)ell(x+lk[0]*4+4,ey-7,4,4.5,'#fff',0);
   const lp=max(m.l||0,l.lids||0,o.lids||0);if(lp>.05&&bl<.5){rect(x-19+lk[0]*4,ey-22,38,4+38*lp*.62,SKIN);ln([x-18+lk[0]*4,ey-18+38*lp*.62,x+18+lk[0]*4,ey-18+38*lp*.62],5)}}
  // brows
  const a=(m.ba||0)*s2, by=ey-40-(m.br||0)-(wide>1.05?12:0); if(l.hair!=='bride')at(x,by,1,a,()=>ln([-17,0,17,0],6.5,l.hair==='pim'||l.hair==='boss'?'#8d919b':K));
 }
 if(l.hair==='pim'&&!l.hc||l.hair==='teach'){for(const s2 of[-1,1])ell(fx+s2*ex,ey+2,31,31,null,4.5);ln([fx-10,ey,fx+10,ey],4.5)}
 if(o.tears)for(const s2 of[-1,1])for(let i=0;i<3;i++){const p=(t*1.3+i/3+(s2>0?.17:0))%1;ell(fx+s2*(ex+14+p*36),ey+18+p*p*110-p*30,9*(1-p*.3),12*(1-p*.3),'#7CC4F0',3)}
 // mouth
 const my=ey+(l.must?60:50), op=max((m.o||0)*(o.talk>.02?.6:1),tk), k=m.k??0, mw=o.mw??30;
 if(l.hair==='beard')sh(l.hc,5,()=>{c.moveTo(-112,-318);c.quadraticCurveTo(-96,-196,0,-186);c.quadraticCurveTo(96,-196,112,-318);c.quadraticCurveTo(60,-300,fx,-306);c.quadraticCurveTo(-60,-300,-112,-318)});
 if(o.mouth)o.mouth(fx,my);
 else if(op>.09){const h=op*36,w=mw*(.72+.1*k)+op*5;sh('#7A1F2B',5,()=>{c.moveTo(fx-w,my-k*5);c.quadraticCurveTo(fx,my-5+k*3,fx+w,my-k*5);c.bezierCurveTo(fx+w*.9,my+h*1.2,fx-w*.9,my+h*1.2,fx-w,my-k*5)});if(op>.35)ell(fx,my+h*.62,w*.45,h*.2,'#E8707A',0)}
 else cur([fx-mw*.8,my-k*7,fx,my+k*15,fx+mw*.8,my-k*7],6,l.hair==='beard'?'#fff':K);
 if(l.must)sh(l.must,5,()=>{const y=my-20;c.moveTo(fx,y-8);c.bezierCurveTo(fx+30,y-26,fx+62,y-4,fx+70,y+12);c.quadraticCurveTo(fx+30,y+18,fx,y+6);c.quadraticCurveTo(fx-30,y+18,fx-70,y+12);c.bezierCurveTo(fx-62,y-4,fx-30,y-26,fx,y-8)});
 hairFront(l.hair,l,fx);
 if(o.onHead)o.onHead();
 c.restore();
 if(o.front)o.front();
 if(!o.armsBack?.[1])arm(1);
 if(o.top)o.top();
 c.restore();
}
// ---------- Kevin the goat. origin at hooves
function goat(o){const t=NOW,s=o.s??1;c.save();c.translate(o.x,o.y);if(o.shadow!==false)shadow(0,3,110*s);c.scale(s*(o.f??1),s);if(o.rot)c.rotate(o.rot);
 const w=o.walk,col='#F3EEE4',sd='#D5CCBC';
 if(!o.bust){for(const[i,x]of[-62,-34,40,66].entries()){const p=w!=null?w+i*PI*.55:0,dx=w!=null?sin(p)*24:0,dy=w!=null?-max(0,cos(p))*16:0;limb([x,-74,x+dx*.4,-40,x+dx,-12+dy],15,i%2?col:sd);rr(x+dx-12,-14+dy,24,16,5,'#4A4038',4)}
 cur([-92,-130,-118,-150,-112,-172],22,K);cur([-92,-130,-118,-150,-112,-172],12,col);
 c.save();c.translate(70,-140);c.rotate(o.head||0);limb([-10,24,14,-10,22,-46],44,col);c.restore();
 sh(col,5,()=>{c.moveTo(-88,-140);c.bezierCurveTo(-60,-172,50,-168,84,-148);c.bezierCurveTo(108,-110,92,-66,60,-62);c.quadraticCurveTo(-10,-50,-70,-62);c.bezierCurveTo(-108,-76,-104,-124,-88,-140)});
 alpha(1,()=>{sh(sd,0,()=>{c.moveTo(-84,-78);c.quadraticCurveTo(0,-62,84,-84);c.quadraticCurveTo(76,-64,58,-65);c.quadraticCurveTo(-10,-54,-70,-65)})})}
 else{at(70,-140,1,o.head||0,()=>limb([-40,60,14,-10,22,-46],50,col));limb([-26,-60,-40,-30,-44,2],15,col);limb([60,-60,66,-30,68,2],15,col);rr(-56,-4,24,18,5,'#4A4038',4);rr(56,-4,24,18,5,'#4A4038',4)}
 // neck + head
 c.save();c.translate(70,-140);c.rotate(o.head||0);
 c.translate(26,-74);
 const ea=wob(t,1.1,3)*.12+(o.ears||0);
 at(-22,-22,1,-.5+ea,()=>ell(-26,0,30,12,col));
 sh('#A89A84',5,()=>{c.moveTo(-14,-40);c.quadraticCurveTo(-22,-90,-58,-96);c.quadraticCurveTo(-24,-108,4,-46)});sh('#BCAE97',5,()=>{c.moveTo(6,-44);c.quadraticCurveTo(4,-96,-28,-110);c.quadraticCurveTo(12,-114,26,-42)});
 const mo=o.mouth||0, ch=o.chew?sin(t*7)*5:0;
 sh(sd,5,()=>{c.moveTo(20,22+mo*8);c.quadraticCurveTo(60+ch,30+mo*34,80+ch,16+mo*30);c.lineTo(66,0);c.closePath()});
 sh('#CFC4B0',4,()=>{c.moveTo(34+ch,30+mo*22);c.quadraticCurveTo(46+ch,72+mo*22,30+ch,82+mo*22);c.quadraticCurveTo(20+ch,50,26+ch,26+mo*18)});
 sh(col,5,()=>{c.moveTo(-34,-20);c.bezierCurveTo(-30,-58,24,-58,38,-34);c.quadraticCurveTo(76,-24,90,-4);c.quadraticCurveTo(92,18,66,20);c.quadraticCurveTo(10,34,-22,18);c.quadraticCurveTo(-38,4,-34,-20)});
 ell(80,-2,4,3,K,0);
 const e=(x,y)=>{ell(x,y,14,14,'#F2D27A',4.5);rr(x-9+(o.look||0)*3,y-3.5,18,7,3,K,0);const bl=((t+1.3)%4.3)<.12;const lp=o.wide?0:(bl?1:.4);if(lp){c.save();c.beginPath();c.ellipse(x,y,14,14,0,0,PI*2);c.clip();rect(x-16,y-16,32,30*lp,sd);c.restore();ln([x-14,y-16+30*lp,x+14,y-16+30*lp],4.5)}};
 e(8,-24);e(40,-20);
 at(-10,-18,1,.6-ea,()=>ell(-24,4,28,12,col));
 if(o.food)o.food(84+ch,16);
 c.restore();c.restore();}
// ---------- props
function cat(x,y,s,col,o={}){at(x,y,[s*(o.f||1),s],o.r||0,()=>{const t=NOW+x*.01;
 if(o.sleep){sh(col,5,()=>{c.ellipse(0,-26,58,30,0,0,PI*2)});cur([54,-22,70,0,20,-4],14,K);cur([54,-22,70,0,20,-4],7,col);at(-34,-34,1,0,()=>{poly([-24,-14,-22,-36,-6,-22],col,4);poly([6,-22,20,-36,24,-14],col,4);ell(0,-4,28,23,col);cur([-14,-4,-9,1,-4,-4],4);cur([4,-4,9,1,14,-4],4)});return}
 cur([30,-10,74,-10,58+sin(t*3)*8,-66],16,K);cur([30,-10,74,-10,58+sin(t*3)*8,-66],8,col);
 sh(col,5,()=>{c.moveTo(-32,0);c.bezierCurveTo(-40,-70,40,-70,36,0);c.closePath()});
 poly([-36,-98,-36,-132,-12,-112],col,5);poly([12,-112,36,-132,36,-98],col,5);ell(0,-84,42,35,col);
 for(const i of[-1,1]){ell(i*16,-88,9,11,'#CDE86B',3.5);ell(i*16+(o.lx||0)*3,-88,3,8,K,0)}poly([-4,-76,4,-76,0,-71],'#F08A9A',2);cur([-8,-66,0,-60,8,-66],3);for(const i of[-1,1]){ln([i*24,-74,i*54,-80],2.5);ln([i*24,-70,i*54,-68],2.5)}})}
const CATS=['#E9963A','#5B5B66','#F3EEE4','#2B2B33','#C98B5A','#9AA0AE','#F0C987','#7A5540','#D8D8DE','#444450','#E5A15E'];
const cone=(o={})=>{poly([-15,-4,15,-4,0,50],'#E0A458',4.5);ln([-8,6,6,26],2.5,'#A8702E');ln([8,6,-4,24],2.5,'#A8702E');at(o.dx||0,0,1,o.lean||0,()=>{sh('#F9B8CB',4.5,()=>{c.moveTo(-20,-2);c.bezierCurveTo(-32,-46,32,-46,20,-2);c.quadraticCurveTo(10,8,2,-1);c.quadraticCurveTo(-10,8,-20,-2)});ell(-7,-24,5,4,'#fff',0);ell(4,-40,7,7,'#E2483D',4)})};
function tuba(x,y,s,r=0){at(x,y,s,r,()=>{const g='#F2B632',d='#C98F18';
 const tube=(p,w)=>{limb(p,w,g,5)};
 sh(null,38,()=>c.ellipse(0,20,66,84,0,0,PI*2));sh(null,27,()=>c.ellipse(0,20,66,84,0,0,PI*2),g);sh(null,6,()=>c.ellipse(4,24,66,84,0,.2,1.5),d);
 tube([-10,-40,0,20,0,84],20);tube([24,-30,30,20,26,84],20);for(const i of[0,1,2]){rr(-20+i*22,-12,16,52,5,'#FCE08A',4);ell(-12+i*22,-20,9,6,'#fff',4)}
 tube([66,20,110,-30,92,-74],14);ell(90,-80,13,9,d,4);
 sh(g,5,()=>{c.moveTo(-86,10);c.bezierCurveTo(-84,-60,-100,-110,-164,-146);c.lineTo(16,-190);c.bezierCurveTo(-34,-130,-46,-70,-48,10);c.closePath()});
 at(-74,-168,1,-.24,()=>{ell(0,0,96,26,d);ell(0,2,74,16,'#7d560c',0)})})}
function cake(x,y,s,o={}){at(x,y,s,o.r||0,()=>{const wb=(o.wob||0);ell(0,0,98,15,'#DADFE8');
 const lay=(w,h,yy,sx)=>{rr(sx-w,yy-h,2*w,h,10,'#FFFDF8');sh('#F9B8CB',4.5,()=>{c.moveTo(sx-w,yy-h+8);c.quadraticCurveTo(sx-w,yy-h-4,sx-w+10,yy-h-4);c.lineTo(sx+w-10,yy-h-4);c.quadraticCurveTo(sx+w,yy-h-4,sx+w,yy-h+8);const n=5,st=2*w/n;for(let i=0;i<n;i++)c.quadraticCurveTo(sx+w-st*(i+.5),yy-h+26+(i%2)*10,sx+w-st*(i+1),yy-h+8)});for(let i=-1;i<2;i++)ell(sx+i*w*.62,yy-7,9,8,'#E8637F',3.5)};
 lay(80,54,-4,0);lay(56,48,-60,wb*.5);lay(34,40,-110,wb);
 const mini=(x,b)=>at(x,-154,1,0,()=>{b?poly([-13,0,13,0,6,-26,-6,-26],'#fff',3.5):rr(-9,-26,18,26,4,'#26262C',3.5);ell(0,-36,13,13,SKIN,3.5);ell(-4,-37,2,o.scare?3.5:2.5,K,0);ell(5,-37,2,o.scare?3.5:2.5,K,0);o.scare?ell(0,-29,3,3.5,K,0):cur([-4,-29,0,-32,4,-29],2);b?sh('#E0B050',3,()=>{c.arc(0,-38,13,PI,0);c.closePath()}):sh('#222',3,()=>{c.arc(0,-40,12,PI,0);c.closePath()})});
 mini(wb-13,1);mini(wb+13,0);
 if(o.bite){c.save();c.globalCompositeOperation='source-over';ell(76,-44,20,20,o.bg||'#fff',0);sh(null,5,()=>c.arc(80,-44,22,PI*.62,PI*1.2));c.restore()}})}
function balloon(x,y,s,r=0,o={}){at(x,y,s,r,()=>{const cols=['#E2483D','#FFF3DC'];const sg=o.sag||0;const P=(a,b,f)=>sh(f,0,()=>{c.moveTo(0,-420);c.bezierCurveTo(a*330*(1-sg*.2),-420,a*330*(1-sg*.5),-60+sg*40,a*62,60);c.lineTo(b*62,60);c.bezierCurveTo(b*330*(1-sg*.5),-60+sg*40,b*330*(1-sg*.2),-420,0,-420)});
 const e=[-1,-.72,-.4,-.13,.13,.4,.72,1];for(let i=0;i<7;i++)P(e[i],e[i+1],cols[i%2]);
 c.save();c.beginPath();c.moveTo(0,-420);c.bezierCurveTo(330,-420,330,-60,62,60);c.lineTo(-62,60);c.bezierCurveTo(-330,-60,-330,-420,0,-420);c.clip();alpha(.13,()=>sh('#3a0f28',0,()=>{c.moveTo(120,-430);c.quadraticCurveTo(230,-180,20,70);c.lineTo(340,70);c.lineTo(340,-430)}));alpha(.35,()=>ell(-130,-280,34,74,'#fff',0,.5));c.restore();
 sh(null,7,()=>{c.moveTo(0,-420);c.bezierCurveTo(330*(1-sg*.2),-420,330*(1-sg*.5),-60+sg*40,62,60);c.lineTo(-62,60);c.bezierCurveTo(-330*(1-sg*.5),-60+sg*40,-330*(1-sg*.2),-420,0,-420)});
 rr(-196,-248,392,86,18,'#2C3E66',6);txt('BRANDT & CO.',0,-203,54,'#fff');
 rr(-66,56,132,26,8,'#8A5A33',5);ln([-50,82,0,150],5);ln([50,82,0,150],5);ell(0,150,10,10,'#C8CDD6',4);})}
const handle=(x,y,s,o={})=>at(x,y,s,0,()=>{ln([-32,-116,0,0],5);rr(-34,-4,68,20,9,'#E2483D',5);at(34,14,1,.08+sin(NOW*1.7)*.05,()=>{ln([0,0,20,14],3);rr(14,8,170,62,8,'#FFF6D8',4);txt('PULL TO',99,27,24,K);txt('GO DOWN',99,52,24,'#E2483D')})});
const cloud=(x,y,s,a=1)=>alpha(a,()=>at(x,y,s,0,()=>{const b=[[0,0,70,44],[-66,14,48,32],[66,12,54,34],[-26,-26,44,38],[34,-22,40,34]];for(const e of b)ell(e[0],e[1],e[2]+5,e[3]+5,'#B9D6E8',0);for(const e of b)ell(e[0],e[1],e[2],e[3],'#fff',0);rect(-100,30,206,30,'#0000')}));
const bird=(x,y,s,p)=>at(x,y,s,0,()=>{const w=sin(p)*16;cur([-34,-w,-14,-14-w*.3,0,0],5);cur([0,0,14,-14-w*.3,34,-w],5)});
const tree=(x,y,s,col='#6FA85A',sw=0)=>at(x,y,s,0,()=>{sh('#8A5A33',5,()=>{c.moveTo(-16,0);c.lineTo(-10,-130);c.lineTo(10,-130);c.lineTo(16,0)});const q=sin(NOW*.8+x)*4+sw;const b=[[0,-230,92,86],[-66,-176,62,56],[66,-176,64,56]];for(const e of b)ell(e[0]+q,e[1],e[2],e[3],K,10);for(const e of b)ell(e[0]+q,e[1],e[2],e[3],col,0);alpha(.25,()=>{ell(-30+q,-262,34,22,'#fff',0)})});
function house(x,y,w,h,col,o={}){at(x,y,1,0,()=>{rr(0,-h,w,h,4,col);const n=o.cols||floor(w/95),m=o.rows||floor((h-150)/120),gx=w/n;for(let j=0;j<m;j++)for(let i=0;i<n;i++){const lit=o.night&&rnd(i*7+j*13+x)>.45;rr(gx*(i+.5)-24,-h+34+j*118,48,66,5,lit?'#FFE07A':o.night?'#31406B':'#CFEAF7',4.5);ln([gx*(i+.5),-h+34+j*118,gx*(i+.5),-h+100+j*118],3);rr(gx*(i+.5)-30,-h+100+j*118,60,9,3,'#fff',3.5)}
 rr(-8,-h-16,w+16,24,5,o.trim||'#fff');if(o.door){rr(w/2-34,-112,68,112,6,o.door);ell(w/2+18,-54,5,5,'#F2B632',2)}if(o.shop){rr(18,-150,w-36,118,6,'#BFE3F2');awning(6,-190,w-12,44,o.shop);if(o.sign)txt(o.sign,w/2,-214,34,K)}})}
function awning(x,y,w,h,col){const n=max(4,floor(w/52)),st=w/n;for(let i=0;i<n;i++)sh(i%2?'#fff':col,4.5,()=>{c.moveTo(x+i*st,y);c.lineTo(x+(i+1)*st,y);c.lineTo(x+(i+1)*st,y+h);c.arc(x+(i+.5)*st,y+h,st/2,0,PI);c.closePath()})}
const bubble=(x,y,w,h,s,tx,ty,fn,fill='#fff')=>{if(s<=.01)return;at(x,y,s,0,()=>{const a=Math.atan2(ty,tx),R=()=>c.roundRect(-w/2,-h/2,w,h,min(44,h/2)),Q=()=>{const y=ty>0?h/2-14:-h/2+14;c.moveTo(tx*.42-26,y);c.lineTo(tx*.42+26,y);c.lineTo(tx,ty);c.closePath()};sh(null,12,R);sh(null,12,Q);sh(fill,0,R);sh(fill,0,Q);fn()})};
const thought=(x,y,rx,ry,s,tx,ty,fn)=>{if(s<=.01)return;at(x,y,s,0,()=>{const N=11;for(const pass of[1,0])for(let i=0;i<N;i++){const a=i/N*PI*2;ell(cos(a)*rx*.8,sin(a)*ry*.76,rx*.3,ry*.34,pass?K:'#fff',pass?12:0)}ell(0,0,rx*.92,ry*.9,'#fff',0);ell(tx*.78,ty*.78,24,20,'#fff',5);ell(tx*.93,ty*.93,13,11,'#fff',5);fn()})};
const burst=(x,y,r,cols,rot=0,n=12)=>{for(let i=0;i<n*2;i++){sh(cols[i%2],0,()=>{c.moveTo(x,y);c.lineTo(x+cos(rot+i*PI/n)*r,y+sin(rot+i*PI/n)*r);c.lineTo(x+cos(rot+(i+1.03)*PI/n)*r,y+sin(rot+(i+1.03)*PI/n)*r);c.closePath()})}};
const puff=(x,y,p,s=1,col='#fff',n=9)=>{if(p<=0||p>=1)return;for(const ps of[1,0])for(let i=0;i<n;i++){const a=i/n*PI*2+rnd(i)*.7,d=out(p)*(90+rnd(i+5)*70)*s,r=(34+rnd(i+9)*20)*s*(1-p);ell(x+cos(a)*d,y+sin(a)*d*.6,r,r,ps?K:col,ps?9:0)}};
const spark=(x,y,p,s=1,col='#FFC53D',n=8)=>{if(p<=0||p>=1)return;for(let i=0;i<n;i++){const a=i/n*PI*2,d0=lerp(30,120,out(p))*s,d1=lerp(60,140,out(p))*s;ln([x+cos(a)*d0,y+sin(a)*d0,x+cos(a)*d1,y+sin(a)*d1],8*(1-p)+1,col)}};
const clock=(x,y,r,h)=>{ell(x,y,r,r,'#fff',7);for(let i=0;i<12;i++){const a=i*PI/6;ln([x+cos(a)*r*.8,y+sin(a)*r*.8,x+cos(a)*r*.9,y+sin(a)*r*.9],4)}const m=(h%1)*2*PI-PI/2,hh=h/12*2*PI-PI/2;ln([x,y,x+cos(hh)*r*.5,y+sin(hh)*r*.5],9);ln([x,y,x+cos(m)*r*.74,y+sin(m)*r*.74],6);ell(x,y,7,7,'#E2483D',3)};
const phone=(x,y,s,r,col,on)=>at(x,y,s,r+(on?sin(NOW*60)*.07:0),()=>{rr(-34,-62,68,124,14,col);rr(-26,-50,52,94,5,on?'#CFF5C8':'#39435A',3);if(on){ell(0,-6,14,14,'#3FB35A',3)}});
const chair=(x,y,s,col='#D98E3F',o={})=>at(x,y,[s*(o.f||1),s],o.r||0,()=>{ln([-44,-100,-52,0],12);ln([44,-100,52,0],12);ln([-44,-100,-52,0],5,col);ln([44,-100,52,0],5,col);rr(-58,-226,16,130,7,col);rr(-58,-112,116,20,8,col);rr(-60,-232,20,44,7,col)});
const yes=(x,y,s,r=0,col='#3FB35A')=>at(x,y,s,r,()=>{rr(-84,-42,168,84,20,'#fff',6);rr(-74,-32,148,64,14,null,0);sh(null,6,()=>c.roundRect(-72,-30,144,60,12),col);txt('YES',0,3,54,col)});
const paper=(x,y,w,h,r,fn)=>at(x,y,1,r,()=>{alpha(.18,()=>rect(-w/2+10,-h/2+12,w,h,'#000'));rr(-w/2,-h/2,w,h,6,'#FFFDF5',5);fn()});
const ice=()=>{}; 
module.exports={setCtx,ctx,setTime,TL,K,W,H,sin,cos,PI,abs,min,max,floor,clamp,lerp,io,out,inn,back,ela,pr,rnd,wob,L,E,WD,talk,at,alpha,sh,ell,rr,poly,ln,cur,rect,grad,glow,txt,tw,limb,cam,camK,shadow,man,goat,cat,CATS,cone,tuba,cake,balloon,handle,cloud,bird,tree,house,awning,bubble,thought,burst,puff,spark,clock,phone,chair,yes,paper,MOOD,mix,SKIN,now:()=>NOW};
