// Places
const e=require('./engine.js'),p=require('./props.js');const{K,W,H,sin,cos,PI,abs,min,max,floor,clamp,lerp,io,out,pr,rnd,wob,mixc,A2,at,alpha,sh,ell,rr,poly,ln,cur,rect,grad,gradx,glow,spot,clip,txt,tw,limb,shadow,star,SKIN,man,bloom,lit,beam}=e;const C=e.ctx,NOW=e.now;
const{BR,BD,BL}=p;
// ---------- skies
const SKY={day:['#7FC6EE','#E6F5FC'],morn:['#8CC9EE','#FDEBCB'],night:['#0D1536','#2C3C78'],snow:['#141D44','#3C4C86'],dawn:['#26336E','#8C6FA6','#F6A581','#FFE0A8'],blue:['#101A44','#33498C','#6C7FBE'],eve:['#2B2F6B','#A2628F','#F2976E','#FFD08A'],gray:['#A9BDCB','#DCE6EA']};
const sky=(k,y1=760,x0=-2400,w=6800)=>{const s=Array.isArray(k)?k:SKY[k];rect(x0,-1700,w,1700+y1+20,grad(-300,y1,...s))};
const mixSky=(a,b,q)=>{a=SKY[a];b=SKY[b];const n=4,f=(s,i)=>{const u=i/(n-1)*(s.length-1),j=min(s.length-2,floor(u));return mixc(s[j],s[j+1],u-j)};return[0,1,2,3].map(i=>mixc(f(a,i),f(b,i),q))};
const stars=(a=1,n=90,y1=560,x0=-300,w=2600)=>alpha(a,()=>{for(let i=0;i<n;i++){const tk=.5+.5*sin(NOW()*(1+rnd(i)*2)+i*3);ell(x0+rnd(i*1.9)*w,-260+rnd(i*4.1)*(y1+260),1.6+rnd(i+7)*2.2,1.6+rnd(i+7)*2.2,A2('#ffffff',.35+.65*tk),0)}});
const moon=(x,y,r,a=1)=>alpha(a,()=>{glow(x,y,r*4.2,'#BFD0FF',.5);ell(x,y,r,r,'#FFF6D8',0);ell(x-r*.3,y-r*.2,r*.2,r*.17,'#EFE2B8',0);ell(x+r*.32,y+r*.3,r*.26,r*.22,'#EFE2B8',0);ell(x+r*.1,y-r*.5,r*.12,r*.1,'#EFE2B8',0)});
const cloud=(x,y,s,a=1,c1='#fff',c2='#B9D6E8')=>alpha(a,()=>at(x,y,s,0,()=>{const b=[[0,0,70,44],[-66,14,48,32],[66,12,54,34],[-26,-26,44,38],[34,-22,40,34]];for(const q of b)ell(q[0],q[1],q[2]+5,q[3]+5,c2,0);for(const q of b)ell(q[0],q[1],q[2],q[3],c1,0)}));
const clouds=(t,o={})=>(o.ys||[140,250,90,320]).forEach((y,i)=>cloud(((i*640+t*(o.sp||7)+rnd(i)*240)%2900)-420,y,.8+rnd(i+4)*.6,o.a??.95,o.c1,o.c2));
// ---------- small outdoor things
const tree=(x,y,s,o={})=>at(x,y,s,0,()=>{const col=o.col||'#6FA85A',lw=o.lw??5;sh('#7A5236',lw,()=>{const c=C();c.moveTo(-16,0);c.lineTo(-9,-130);c.lineTo(9,-130);c.lineTo(16,0)});const q=sin(NOW()*.8+x)*4;
 if(o.fir){for(let i=0;i<3;i++){const y0=-60-i*74,w=100-i*24;poly([-w+q*i*.3,y0,q*(i+1)*.4,y0-118,w+q*i*.3,y0],o.col||'#4E7F5A',lw);if(o.snow){const X=q*(i+1)*.4;sh('#fff',0,()=>{const c=C();c.moveTo(X,y0-114);c.lineTo(X+w*.56,y0-50);c.quadraticCurveTo(X+w*.3,y0-60,X+w*.16,y0-44);c.quadraticCurveTo(X-w*.1,y0-66,X-w*.24,y0-46);c.quadraticCurveTo(X-w*.4,y0-60,X-w*.56,y0-50);c.closePath()})}}return}
 const b=[[0,-230,92,86],[-66,-176,62,56],[66,-176,64,56]];for(const v of b)ell(v[0]+q,v[1],v[2]+lw,v[3]+lw,K,0);for(const v of b)ell(v[0]+q,v[1],v[2],v[3],col,0);alpha(.22,()=>ell(-30+q,-262,34,22,'#fff',0));if(o.snow)for(const v of b)ell(v[0]+q,v[1]-v[3]*.55,v[2]*.72,v[3]*.42,'#fff',0)});
const lampPost=(x,y,s,on=1,o={})=>at(x,y,s,0,()=>{rr(-20,-18,40,18,4,'#2F3646',5);rr(-7,-430,14,416,4,'#2F3646',5);cur([0,-424,0,-470,44,-470],12,K);cur([0,-424,0,-470,44,-470],5,'#2F3646');poly([24,-462,64,-462,74,-404,14,-404],on?'#FFE9A8':'#8b95a8',5);poly([10,-462,44,-488,78,-462],'#2F3646',5);if(o.snow)sh('#fff',4,()=>{const c=C();c.moveTo(12,-466);c.quadraticCurveTo(44,-500,76,-466);c.closePath()})});
const lampPos=(x,y,s)=>[x+44*s,y-430*s];
const PAL=['#F1DDB8','#E9C79C','#D7E0E2','#F0C9B4','#CFE0C3','#E8D9EE','#F6E7A8','#C9D7EC'],ROOF=['#C2604A','#7C8CA8','#A85A4A','#5F8A84','#B57B45','#8A6A8F'];
// cottage: origin bottom centre
const cottage=(x,y,s,o={})=>at(x,y,s,o.r||0,()=>{const k=o.k??0,w=o.w||170+rnd(k)*50,h=o.h||112+rnd(k+1)*26,rh=o.rh||84+rnd(k+2)*30,col=o.col||PAL[floor(rnd(k+3)*8)],rf=o.rf||ROOF[floor(rnd(k+4)*6)],lw=o.lw??5,c=C();
 const cx=w*(rnd(k+5)>.5?.22:-.3);rr(cx,-h-rh-12,28,66,3,'#A87C64',lw);rr(cx-5,-h-rh-18,38,13,3,'#8E6650',lw);if(o.snow)rr(cx-5,-h-rh-28,38,15,7,'#fff',lw*.8);
 rr(-w/2,-h,w,h+3,3,col,lw);rect(w/2-w*.16,-h+lw/2,w*.16-lw/2,h-lw/2,mixc(col,'#5a4a5a',.16));
 poly([-w/2-22,-h+7,-w/2+24,-h-rh,w/2-24,-h-rh,w/2+22,-h+7],rf,lw);if(lw>3)for(let j=1;j<4;j++)ln([-w/2+24-j*11.5+8,-h-rh+j*(rh+7)/4,w/2-24+j*11.5-8,-h-rh+j*(rh+7)/4],2.5,mixc(rf,'#000000',.22));
 if(o.snow)sh('#FFFFFF',lw*.8,()=>{c.moveTo(-w/2+20,-h-rh-8);c.lineTo(w/2-20,-h-rh-8);c.quadraticCurveTo(w/2-6,-h-rh+2,w/2,-h-rh*.42);c.quadraticCurveTo(w/2-18,-h-rh*.52,w/2-34,-h-rh*.36);c.quadraticCurveTo(w*.12,-h-rh*.62,0,-h-rh*.4);c.quadraticCurveTo(-w*.16,-h-rh*.62,-w/2+34,-h-rh*.38);c.quadraticCurveTo(-w/2+16,-h-rh*.54,-w/2,-h-rh*.42);c.quadraticCurveTo(-w/2+6,-h-rh+2,-w/2+20,-h-rh-8)});
 const li=o.lit===undefined?false:rnd(k+6)<o.lit;rr(-w*.34,-h*.74,36,40,3,li?'#FFD977':o.night?'#33446F':'#CFEAF7',lw*.8);ln([-w*.34+18,-h*.74,-w*.34+18,-h*.74+40],lw*.55);ln([-w*.34,-h*.74+20,-w*.34+36,-h*.74+20],lw*.55);
 const l2=o.lit===undefined?false:rnd(k+8)<o.lit;rr(w*.34-36,-h*.74,36,40,3,l2?'#FFD977':o.night?'#33446F':'#CFEAF7',lw*.8);ln([w*.34-18,-h*.74,w*.34-18,-h*.74+40],lw*.55);
 rr(-15,-62,30,64,[15,15,2,2],o.door||ROOF[floor(rnd(k+9)*6)],lw*.8);ell(8,-28,3,3,'#F2C14E',lw*.3);
 if(o.smoke)for(let i=0;i<4;i++){const q=(NOW()*.16+i/4+rnd(k))%1;alpha((1-q)*.55,()=>ell(cx+14+sin(q*4+i)*14+q*18,-h-rh-26-q*90,8+q*20,7+q*17,o.night?'#6877A8':'#fff',0))}
});
// ---------- the whole town, with the hill and the covered carousel
const TOWN=[];(()=>{let k=1;for(let r=0;r<5;r++){const n=[8,8,7,6,5][r];for(let i=0;i<n;i++){const y=596+r*78+rnd(k*2.3)*26,s=.3+r*.135;const x=-190+(i+.2+rnd(k)*.5)*(1180+r*110)/n-r*40;TOWN.push([x,y,s,k++])}}})();
function town(t,o={}){const n=o.night,sn=o.snow,g=sn?(n?['#A9B8E0','#DCE6FA']:['#E9F0F8','#FFFFFF']):n?['#3F5B62','#2F4650']:['#9CC48A','#7FA95E'];
 if(!o.nosky){sky(o.sky||(n?(sn?'snow':'night'):'day'),640);if(n)stars(o.stars??1);if(o.moon!==0&&n)moon(o.mx??420,o.my??170,54)}
 if(!n&&!o.nosky)clouds(t,{ys:[150,250,90]});
 const c=C(),far=sn?(n?'#7F90C4':'#D3DFEE'):n?'#2B3F5C':'#B7D3B4';sh(far,0,()=>{c.moveTo(-900,640);c.bezierCurveTo(-400,470,100,560,500,540);c.bezierCurveTo(900,470,1300,600,2900,500);c.lineTo(2900,900);c.lineTo(-900,900)});
 // hill
 sh(grad(330,1000,...(sn?g.slice().reverse():g)),5,()=>{c.moveTo(560,760);c.bezierCurveTo(900,640,1060,366,1290,352);c.lineTo(1640,352);c.bezierCurveTo(1900,370,2100,640,2900,740);c.lineTo(2900,1300);c.lineTo(560,1300);c.closePath()},n?'#1b2444':sn?'#8f9cc4':'#4a6b45');
 // road up the hill
 const rd=()=>{c.moveTo(1440,356);c.bezierCurveTo(1300,420,1660,470,1560,560);c.bezierCurveTo(1470,650,1130,610,1090,700);c.bezierCurveTo(1060,780,1330,800,1180,900);c.bezierCurveTo(1100,970,820,960,700,1120)};
 sh(null,o.rw||30,rd,sn?(n?'#8FA0D2':'#C9D6E6'):n?'#5b6a6e':'#E3D3A6');
 if(o.carousel)o.carousel();else p.covered(1465,362,.2,{wind:1});
 sh(grad(620,1100,...g),0,()=>{c.moveTo(-900,640);c.bezierCurveTo(-200,560,500,590,900,700);c.bezierCurveTo(1100,770,1200,980,1500,1040);c.lineTo(2900,1000);c.lineTo(2900,1400);c.lineTo(-900,1400)});
 sh(null,o.rw?o.rw*1.3:40,()=>{c.moveTo(1010,880);c.bezierCurveTo(800,960,560,940,420,1150)},sn?(n?'#8FA0D2':'#C9D6E6'):n?'#5b6a6e':'#E3D3A6');
 for(const[x,y,s]of[[1210,560,.34],[1120,640,.4],[1760,470,.34],[1830,540,.44],[1960,640,.55],[1700,650,.5],[1330,700,.45]])tree(x,y,s,{fir:1,snow:sn,lw:4,col:n?'#2E5566':'#4E7F5A'});
 // church
 at(505,640,.62,0,()=>{rr(-46,-250,92,250,3,'#E9E2D2',5);poly([-60,-246,0,-390,60,-246],'#7C8CA8',5);ell(0,-196,30,30,'#fff',5);const m=(o.h||9.2);ln([0,-196,cos(m/12*2*PI-PI/2)*14,-196+sin(m/12*2*PI-PI/2)*14],5);ln([0,-196,cos(m%1*2*PI-PI/2)*22,-196+sin(m%1*2*PI-PI/2)*22],4);if(sn)poly([-38,-300,0,-392,38,-300,14,-312,-8,-298],'#fff',4);rr(-15,-70,30,70,[15,15,0,0],'#7A4B2A',4)});
 for(const[x,y,s,k]of TOWN){if(rnd(k*7)>.8)tree(x-150*s,y+4,s*.7,{snow:sn,lw:4,col:n?'#3E6A6A':'#6FA85A'});cottage(x,y,s,{k,r:(rnd(k+11)-.5)*.09,night:n,snow:sn,lit:o.lit,lw:4+s,smoke:rnd(k+13)>.7})}
}
const townGlow=(a=1,lit_=.5)=>{for(const[x,y,s,k]of TOWN)if(rnd(k+6)<lit_||rnd(k+8)<lit_)glow(x,y-60*s,120*s,'#FFCF7A',a)};
// ---------- Plum Street, number nine close up. door at 960
function plum(t,o={}){const n=o.night,sn=o.snow,c=C();sky(o.sky||(n?(sn?'snow':'night'):'morn'),900);if(n)stars(1,70,420);if(n&&o.moon!==0)moon(o.mx??1610,o.my??130,48);if(!n)clouds(t,{ys:[90,190,60]});
 for(const[x,s,k]of[[-60,3.1,21],[1990,3.2,33],[-640,2.9,5],[2620,3,8]])cottage(x,868,s,{k,night:n,snow:sn,lit:o.lit??(n?0:undefined),lw:1.9,r:k==21?-.02:.025});
 // number nine
 at(960,870,1,.006,()=>{rr(150,-810,84,190,4,'#A87C64',6);rr(138,-826,108,28,4,'#8E6650',6);if(sn)rr(138,-846,108,30,14,'#fff',5);
  rr(-380,-470,760,474,4,'#F3DFB6',6);rect(300,-467,77,468,'#DCC59A');for(const[a,b]of[[-330,-430],[-270,-90],[250,-420],[210,-60],[-350,-200],[318,-260]])cur([a,b,a+18,b-5,a+34,b],4,'#CDB689');
  poly([-440,-446,-300,-660,300,-660,440,-446],'#C2604A',6.5);for(let j=1;j<5;j++)for(let i=0;i<13;i++){const y=-660+j*43,hw=300+j*28,x=-hw+((i+(j%2)*.5)*2*hw/13);if(x+2*hw/13<hw+6)cur([x,y,x+hw/13,y+16,x+2*hw/13,y],3.5,'#96442F')}
  if(sn)sh('#fff',5,()=>{c.moveTo(-306,-672);c.lineTo(306,-672);c.quadraticCurveTo(340,-640,362,-566);c.quadraticCurveTo(300,-600,250,-556);c.quadraticCurveTo(170,-606,90,-560);c.quadraticCurveTo(10,-612,-80,-562);c.quadraticCurveTo(-170,-606,-250,-560);c.quadraticCurveTo(-310,-596,-362,-566);c.quadraticCurveTo(-340,-640,-306,-672)});
  for(const q of[-1,1]){const li=o.win;rr(q*238-84,-352,168,190,6,li?'#FFDC86':n?'#2C3C68':'#CFEAF7',6);if(!n||li){sh('#F7C6D2',4.5,()=>{c.moveTo(q*238-80,-348);c.lineTo(q*238-6,-348);c.quadraticCurveTo(q*238-34,-250,q*238-80,-230);c.closePath()});sh('#F7C6D2',4.5,()=>{c.moveTo(q*238+80,-348);c.lineTo(q*238+6,-348);c.quadraticCurveTo(q*238+34,-250,q*238+80,-230);c.closePath()})}ln([q*238,-352,q*238,-162],5);ln([q*238-84,-258,q*238+84,-258],5);rr(q*238-98,-166,196,18,4,'#fff',5);if(q<0&&!sn)for(let i=0;i<5;i++){ell(q*238-66+i*33,-178,13,12,['#E2483D','#F2C14E','#F08CA8'][i%3],4)}if(sn)rr(q*238-98,-180,196,18,9,'#fff',4.5)}
  rr(-86,-330,172,336,[20,20,0,0],'#8E6650',6);const op=o.open||0;rect(-72,-316,144,320,op>0?(o.inside||'#1a1528'):'#4F8A6A');
  at(-72,0,[1-op*.72,1],0,()=>{rr(0,-318,144,322,[12,12,0,0],'#4F8A6A',5.5);rr(20,-150,104,120,6,null,4.5);rr(20,-292,104,110,6,null,4.5);txt('9',72,-236,84,'#F2C14E',{st:12});ell(122,-160,9,9,'#F2C14E',4)});
  rr(-120,-4,240,26,5,'#C9B9A6',5.5);if(o.mat!==0)rr(-74,-14,148,14,4,'#9A6236',4.5);if(sn)alpha(.95,()=>{sh('#fff',0,()=>{c.moveTo(-124,4);c.quadraticCurveTo(-60,-14,0,0);c.quadraticCurveTo(70,-12,124,4);c.lineTo(124,8);c.lineTo(-124,8)})})});
 // fence + ground
 rect(-2400,866,6800,900,sn?(n?'#C9D6F2':'#F4F8FC'):n?'#4A6A5E':'#9CC06E');ln([-2400,868,4400,868],5);
 for(let i=0;i<46;i++){const x=-900+i*82;if(x>770&&x<1130)continue;poly([x-19,892,x-19,790,x,768,x+19,790,x+19,892],'#fff',5);if(sn)ell(x,772,17,10,'#fff',4)}for(const[a,b]of[[-920,800],[1122,2850]]){rr(a,812,b-a,15,3,'#fff',5);rr(a,858,b-a,15,3,'#fff',5)}
 sh(sn?(n?'#B4C4EA':'#E4ECF5'):n?'#77808C':'#D9CDB8',5,()=>{c.moveTo(850,892);c.lineTo(1070,892);c.lineTo(1180,1010);c.lineTo(740,1010);c.closePath()});
 rect(-2400,1008,6800,760,sn?(n?'#B9C8EC':'#EAF1F8'):n?'#59606E':'#B9B4AE');ln([-2400,1008,4400,1008],6);if(!sn)for(let i=0;i<30;i++)ln([-900+i*170,1008,-920+i*170,1046],4,n?'#454b57':'#98938d');if(!sn)ln([-2400,1046,4400,1046],5);
}
// ---------- Mrs. Crumb's kitchen. 3200 wide. toaster spot at 2560,700
const TOAST=[2560,700];
function kitchen(t,o={}){const n=o.night,c=C();rect(-700,-600,4600,1500,'#F6E3C0');for(let i=0;i<46;i++){rect(-700+i*100,-600,46,1420,'#F1D9AE');}for(let i=0;i<24;i++)for(let j=0;j<5;j++){const x=-650+i*200+(j%2)*100,y=60+j*150;at(x,y,.8,0,()=>{for(let k=0;k<5;k++)ell(cos(k*1.257)*10,sin(k*1.257)*10,7,7,'#E9A9A0',0);ell(0,0,5,5,'#F2C14E',0)})}
 rect(-700,820,4600,700,'#B98455');for(let i=0;i<30;i++)ln([-700+i*160,820,-900+i*180,1500],4,'#9C6B42');rr(-700,800,4600,26,2,'#8A5A3A',5);
 // window with moonlight
 rr(70,150,330,400,8,'#fff',7);rr(90,170,290,360,4,n?'#26366C':'#BFE3F5',5);if(n){clip(()=>c.rect(92,172,286,356),()=>{moon(290,270,36);for(let i=0;i<9;i++)ell(110+rnd(i)*250,190+rnd(i+3)*300,2.4,2.4,'#fff',0)})}else cloud(230,300,.7);ln([235,170,235,530],7);ln([90,350,380,350],7);for(const q of[-1,1])sh('#E58F8A',5,()=>{const x=235+q*200;c.moveTo(x,120);c.lineTo(235+q*36,120);c.quadraticCurveTo(235+q*70,330,235+q*150,420);c.lineTo(235+q*176,590);c.lineTo(x+q*12,590);c.closePath()});rr(10,104,450,22,8,'#8A5A3A',5);
 // sideboard with silver
 at(760,820,1,0,()=>{rr(-270,-270,540,270,8,'#8A5232',6);for(const q of[-1,1]){rr(q*133-118,-232,236,190,6,'#9E6440',5);ell(q*36,-136,9,9,BR,4)}rr(-290,-292,580,28,6,'#6E3F26',6);const sv='#DDE4EC',sd='#A9B4C2';
  at(-170,-292,1,0,()=>{rr(-34,-14,68,14,5,sd,5);rr(-7,-150,14,140,4,sv,5);cur([-66,-128,-60,-92,0,-96],16,K);cur([66,-128,60,-92,0,-96],16,K);cur([-66,-128,-60,-92,0,-96],7,sv);cur([66,-128,60,-92,0,-96],7,sv);for(const q of[-66,0,66]){rr(q-13,q?-140:-164,26,13,4,sv,4.5);rr(q-8,q?-196:-220,16,56,3,'#FFF9EA',4.5)}});
  at(10,-292,1,0,()=>{rr(-34,-12,68,12,5,sd,5);cur([54,-86,104,-84,60,-34],15,K);cur([54,-86,104,-84,60,-34],6,sv);poly([-50,-54,-104,-104,-92,-112,-44,-84],sv,5);sh(sv,5.5,()=>{c.moveTo(-52,-100);c.bezierCurveTo(-76,-40,-50,-10,0,-10);c.bezierCurveTo(50,-10,76,-40,52,-100);c.closePath()});sh(sv,5,()=>{c.moveTo(-50,-100);c.quadraticCurveTo(0,-142,50,-100);c.closePath()});ell(0,-128,9,9,sd,4);alpha(.8,()=>cur([-34,-88,-46,-54,-26,-28],8,'#fff'))});
  at(180,-292,1,0,()=>{ell(0,-66,74,74,sv,6);ell(0,-66,52,52,sd,4);ell(0,-66,52,52,'#EEF2F7',0);rr(-30,-10,60,10,3,'#6E3F26',4)})});
 // the cash
 at(1330,820,1,0,()=>{rr(-150,-250,300,20,5,'#6E3F26',6);ln([-120,-232,-130,0],16);ln([120,-232,130,0],16);ln([-120,-232,-130,0],8,'#8A5232');ln([120,-232,130,0],8,'#8A5232');rr(-116,-222,232,50,4,'#8A5232',5);ell(0,-197,8,8,BR,4);
  const bill=(x,y,r)=>at(x,y,1,r,()=>{rr(-54,-24,108,46,4,'#9CCB8C',4.5);rr(-46,-17,92,32,3,null,3,'#5E9150');ell(0,-1,13,13,'#CFE8C2',3.5);txt('$',0,0,20,'#3E7B4F')});for(let i=0;i<7;i++)bill(-54+(i%2)*3,-268-i*9,0);rr(-82,-338,56,72,2,'#F7F3E8',4);for(let i=0;i<6;i++)bill(68+(i%2)*4,-268-i*9,(i%3-1)*.05);at(6,-252,1,0,()=>{sh('rgba(200,226,240,.55)',5,()=>{c.moveTo(-40,0);c.lineTo(-44,-96);c.quadraticCurveTo(-44,-112,-30,-116);c.lineTo(30,-116);c.quadraticCurveTo(44,-112,44,-96);c.lineTo(40,0);c.closePath()});for(let i=0;i<14;i++)ell(-26+rnd(i)*52,-10-rnd(i+5)*66,10,10,i%3?'#F2C14E':'#D9DEE6',3.5);rr(-34,-134,68,20,5,'#C9484E',5)})});
 // the painting
 at(1900,390,1,0,()=>{painting(o.pose||{})});
 // counter with toaster spot
 at(2560,820,1,0,()=>{rr(-460,-120,920,130,4,'#E9EEF0',6);for(let i=0;i<4;i++){rr(-440+i*225,-92,205,96,6,'#D3DEDF',5);ell(-338+i*225,-72,20,6,BR,4)}rr(-490,-148,980,34,8,'#C98B5A',6);
  // canisters and bread
  if(o.cans!==0){for(const[a,s2,l]of[[-400,1,'TEA'],[-316,.86,'JAM']])at(a,-148,s2,0,()=>{rr(-34,-92,68,92,8,'#8FB9C9',5);rr(-38,-104,76,18,6,'#6E9BAD',5);txt(l,0,-44,26,'#fff')});at(330,-148,1,0,()=>{rr(-104,-16,208,16,5,'#9E6440',5);sh('#D99A55',5.5,()=>{c.moveTo(-84,-16);c.bezierCurveTo(-104,-84,-60,-100,0,-96);c.bezierCurveTo(60,-100,104,-84,84,-16);c.closePath()});for(const q of[-40,0,40])cur([q-12,-84,q,-66,q+12,-84],5,'#A86B32')})}
 });
 // cupboards above
 at(2560,120,1,0,()=>{for(let i=0;i<3;i++){const dr=(o.cup&&i==2);rr(-420+i*280,-150,270,250,6,'#D3DEDF',6);if(dr){rect(-414+i*280,-144,258,238,'#7f8f92');rr(-400+i*280,-10,230,12,2,'#D3DEDF',4);for(let k=0;k<3;k++)rr(-380+i*280+k*66,-60,46,50,6,['#C9484E','#F2C14E','#8FB9C9'][k],4.5)}at(-410+i*280,-140,1,dr?o.cup*1.35:0,()=>{rr(0,0,250,230,6,'#E9EEF0',5.5);rr(20,20,210,190,5,null,4);ell(228,190,8,8,BR,4)})}});
}
// Portrait worth more than the house. pose: {look:[x,y], brow, mouth, warm}
function painting(o={}){const c=C();rr(-196,-236,392,472,8,'#B9842F',7);rr(-184,-224,368,448,8,'#F2C14E',5);for(let i=0;i<22;i++){const a=i/22*PI*2;ell(clamp(cos(a)*1.4,-1,1)*178,clamp(sin(a)*1.4,-1,1)*218,13,13,'#D9A441',4)}rr(-156,-196,312,392,4,'#3E5A4A',5);
 clip(()=>c.rect(-154,-194,308,388),()=>{rect(-156,-196,312,392,grad(-196,196,'#6F8F78','#8A7A4E'));sh('#5B7A62',0,()=>{c.moveTo(-160,40);c.quadraticCurveTo(-60,-60,40,30);c.quadraticCurveTo(110,-20,170,40);c.lineTo(170,200);c.lineTo(-160,200)});
  sh('#3A2418',5,()=>{c.moveTo(-92,60);c.bezierCurveTo(-126,-160,126,-160,92,60);c.lineTo(110,150);c.lineTo(-110,150);c.closePath()});sh('#4A3A2E',5,()=>{c.moveTo(-150,210);c.bezierCurveTo(-140,90,-60,78,0,78);c.bezierCurveTo(60,78,140,90,150,210);c.closePath()});ell(0,84,42,20,SKIN,4.5);
  ell(0,-10,80,88,SKIN,5.5);sh('#3A2418',5,()=>{c.moveTo(-82,0);c.bezierCurveTo(-90,-116,90,-116,82,0);c.quadraticCurveTo(60,-66,0,-74);c.quadraticCurveTo(-60,-66,-82,0)});
  const lx=(o.look?.[0]||0)*8,ly=(o.look?.[1]||0)*5;for(const q of[-1,1]){if(o.wide){ell(q*28,-10,17,20,'#fff',4);ell(q*28+lx*1.1,-10+ly,7,8.5,K,0)}else{ell(q*28,-10,13,11,'#fff',3.5);ell(q*28+lx,-10+ly,6.5,8,K,0);if(o.lid)rect(q*28-15,-24,30,4+16*o.lid,SKIN),ln([q*28-14,-20+16*o.lid,q*28+14,-20+16*o.lid],4)}ln([q*28-13,-34-(o.brow||0)*10-(q>0?(o.skew||0)*10:0),q*28+13,-34-(o.brow||0)*10+(q>0?0:-(o.skew||0)*4)],4.5)}
  ell(-46,22,11,6,'#F7B4BC',0);ell(46,22,11,6,'#F7B4BC',0);const m=o.mouth??.4;if(o.gasp)ell(0,38,11,14*o.gasp,'#7A1F2B',4);else cur([-20,34-m*4,0,34+m*10,20,34-m*4],4.5);
  limb([-70,170,-20,140,40,160],22,'#4A3A2E');ell(48,160,17,14,SKIN,4)});
 rr(-60,200,120,24,4,'#F7D98A',4);txt('PRICELESS',0,213,19,K)}
module.exports={SKY,sky,mixSky,stars,moon,cloud,clouds,tree,lampPost,lampPos,cottage,town,townGlow,TOWN,plum,kitchen,painting,TOAST,PAL,ROOF};
