// Props, creatures and the carousel
const e=require('./engine.js');const{K,W,H,sin,cos,PI,abs,min,max,floor,clamp,lerp,io,out,inn,back,ela,pr,rnd,wob,mixc,A2,at,alpha,sh,ell,rr,poly,ln,cur,rect,grad,gradx,glow,clip,txt,tw,limb,shadow,star,SKIN}=e; const C=e.ctx,NOW=e.now;
const BR='#D9A441',BD='#A87420',BL='#F7D98A'; // brass
// ---------- little brass horse stamp, screw, cog, spring
const horseP=()=>{const c=C();c.moveTo(-72,-22);c.bezierCurveTo(-50,-44,0,-34,28,-38);c.bezierCurveTo(44,-44,52,-74,66,-100);c.bezierCurveTo(72,-118,86,-128,98,-126);c.lineTo(103,-146);c.lineTo(115,-122);c.bezierCurveTo(132,-112,152,-92,162,-78);c.bezierCurveTo(168,-64,152,-54,140,-60);c.bezierCurveTo(126,-66,118,-70,108,-68);c.bezierCurveTo(104,-48,98,-20,86,2);c.bezierCurveTo(78,24,52,34,30,32);c.bezierCurveTo(0,40,-30,36,-52,34);c.bezierCurveTo(-90,34,-98,0,-72,-22);c.closePath()};
const LEGS=[[-58,14,-104,40,-134,66],[-44,20,-62,58,-104,82],[54,16,112,20,104,62],[66,8,128,2,150,34]];
const emblem=(x,y,s,col=BD)=>at(x,y,s,0,()=>{at(-14,14,.2,0,()=>{sh(col,0,horseP);for(const l of LEGS)limb(l,17,col,0);cur([-74,-14,-130,-30,-140,22],18,col);cur([92,-124,34,-110,36,-40],16,col)})});
const screw=(x,y,s,r=0,o={})=>at(x,y,s,r,()=>{sh(BR,5,()=>{const c=C();c.moveTo(-15,20);c.lineTo(-13,116);c.lineTo(0,142);c.lineTo(13,116);c.lineTo(15,20);c.closePath()});for(let i=0;i<6;i++)ln([-15,40+i*15,15,32+i*15],5,BD);ell(0,0,52,48,BD,5);ell(0,-5,52,46,BR,5);C().save();emblem(0,-6,.92,'#8A5C14');C().restore();if(!o.nohl)cur([-36,-22,-22,-42,4,-44],5,BL)});
const cog=(x,y,r,n=10,a=0,col=BR,o={})=>at(x,y,1,a,()=>{sh(col,5,()=>{const c=C();for(let i=0;i<n;i++){const q=i/n*PI*2,d=PI/n;c.lineTo(cos(q-d*.62)*r*.82,sin(q-d*.62)*r*.82);c.lineTo(cos(q-d*.4)*r*1.08,sin(q-d*.4)*r*1.08);c.lineTo(cos(q+d*.4)*r*1.08,sin(q+d*.4)*r*1.08);c.lineTo(cos(q+d*.62)*r*.82,sin(q+d*.62)*r*.82)}c.closePath()});ell(0,0,r*.6,r*.6,o.in||mixc(col,'#000000',.14),4);if(o.horse)at(0,0,1,-a,()=>emblem(0,0,r/58,'#8A5C14'));else ell(0,0,r*.2,r*.2,o.bg||'#5a4420',4)});
const spring=(x,y,s,o={})=>at(x,y,s,o.r||0,()=>{const n=6,len=o.len||120;for(const[w,col]of[[17,K],[9,BR]])sh(null,w,()=>{const c=C();c.moveTo(-len/2-16,0);for(let i=0;i<=n*16;i++){const p=i/(n*16);c.lineTo(-len/2+p*len+cos(p*n*2*PI)*9,sin(p*n*2*PI)*26)}c.lineTo(len/2+16,0)},col);if(o.tag)at(len/2+38,0,1,0,()=>{ell(0,0,31,31,BR,5);emblem(0,-1,.58,'#8A5C14')})});
// ---------- toaster. origin bottom centre, ~200 wide
const slice=(x,y,s,r=0,burn=0)=>at(x,y,s,r,()=>{sh(mixc('#E9B46A','#2c211c',burn),5,()=>{const c=C();c.moveTo(-40,40);c.lineTo(-40,-14);c.bezierCurveTo(-66,-30,-44,-60,0,-58);c.bezierCurveTo(44,-60,66,-30,40,-14);c.lineTo(40,40);c.closePath()});sh(mixc('#F8D898','#4a372c',burn),0,()=>{const c=C();c.moveTo(-28,30);c.lineTo(-28,-16);c.bezierCurveTo(-46,-28,-30,-46,0,-45);c.bezierCurveTo(30,-46,46,-28,28,-16);c.lineTo(28,30);c.closePath()})});
const bow=(x,y,s,col='#E2483D')=>at(x,y,s,0,()=>{for(const q of[-1,1]){sh(col,5,()=>{const c=C();c.moveTo(0,0);c.bezierCurveTo(q*20,-40,q*66,-40,q*60,-4);c.bezierCurveTo(q*64,30,q*22,30,0,0)});sh(col,5,()=>{const c=C();c.moveTo(0,4);c.lineTo(q*34,52);c.lineTo(q*12,50);c.closePath()})}ell(0,2,13,13,mixc(col,'#000000',.15),5)});
function toaster(x,y,s,o={}){at(x,y,s,o.r||0,()=>{const b=o.broken,p=o.pop||0;
 if(o.cord!==0)cur([b?-92:-94,-20,-140,-6,-150,b?-40:-8],6,'#333');
 for(const q of[-52,46])if(!(b&&q>0))rr(q-9,-12,18,14,4,'#333',4);
 if(o.toast!=null){slice(-20,-94-p,.74,o.tr||0,o.toast);slice(26,-90-p*1.06,.74,-(o.tr||0),o.toast)}
 at(0,-6,1,b?.05:0,()=>{sh(gradx(-96,96,'#F1F5F9','#C9D3DE','#9DAABA'),5.5,()=>{const c=C();c.moveTo(-94,0);c.lineTo(-94,-74);c.bezierCurveTo(-94,-112,-72,-116,-50,-116);c.lineTo(50,-116);c.bezierCurveTo(72,-116,94,-112,94,-74);c.lineTo(94,0);c.closePath()});
 rr(-62,-120,124,9,4,'#2b2f38',4);rr(-94,-16,188,16,4,'#59616E',5);alpha(.8,()=>rr(-78,-92,14,54,7,'#fff',0));
 rr(88,-84+(o.lever||0)*34,24,14,5,'#333',4);ell(48,-46,17,17,'#59616E',5);ln([48,-46,56,-57],4.5,'#fff');
 if(b){poly([-40,-116,-28,-88,-44,-70,-22,-44],null,4,false);ln([-28,-88,-10,-80],4);at(4,-66,1,-.5,()=>rr(-26,-9,52,18,3,'#E9D9A8',4));at(4,-66,1,.5,()=>rr(-26,-9,52,18,3,'#E9D9A8',4));alpha(.5,()=>{ell(-30,-112,22,8,'#1c1c1c',0);ell(34,-113,18,7,'#1c1c1c',0)})}
 else{star(-66,-98,0,'#fff',0)}
 if(o.brass){at(-52,-34,.2,0,()=>{ell(0,0,52,48,BR,14);emblem(0,0,.9,'#8A5C14')})}
 if(o.ribbon){rect(-10,-114,20,112,'#E2483D');ln([-10,-114,-10,-2],4);ln([10,-114,10,-2],4);bow(0,-122,1)}
 if(o.face)o.face()});
})}
// ---------- desk lamp
function lamp(x,y,s,o={}){at(x,y,s,o.r||0,()=>{const b=o.broken,col=o.col||'#3E9C8F';ell(0,-8,58,16,mixc(col,'#000000',.2),5);ell(0,-14,50,12,col,5);
 if(b){limb([0,-16,-30,-60,-6,-104],8,'#8d97a5');limb([-6,-104,30,-126,70,-104],8,'#8d97a5');for(const[a,c2,r]of[[-14,-62,.3],[-10,-88,-.5],[34,-118,.4]])at(a,c2,1,r,()=>rr(-18,-9,36,18,3,'#E9D9A8',4));at(84,-92,1,.95,()=>{sh(col,5,()=>{const c=C();c.moveTo(-20,-26);c.lineTo(20,-26);c.lineTo(52,34);c.lineTo(-52,34);c.closePath()});poly([-10,34,2,14,14,34],'#2b2f38',4)});cur([96,-60,120,-30,104,-6],4)}
 else{limb([0,-16,-26,-56,-34,-92],8,'#C8CDD6');limb([-34,-92,-6,-140,34,-168],8,'#C8CDD6');ell(-34,-92,9,9,BR,4);at(50,-158,1,.5,()=>{if(o.on)ell(0,36,26,12,'#FFF3B0',0);sh(col,5,()=>{const c=C();c.moveTo(-20,-30);c.lineTo(20,-30);c.lineTo(54,34);c.lineTo(-54,34);c.closePath()});rr(-9,-44,18,16,4,mixc(col,'#000000',.2),4);if(o.on)ell(0,36,50,9,'#FFE9A0',4)})}
})}
// ---------- cuckoo clock. origin centre of dial
function cuckoo(x,y,s,o={}){at(x,y,s,o.r||0,()=>{const w='#9A6236',d='#74452A',g='#5E8F4F',op=o.open||0;
 for(const[q,l]of[[-34,150+(o.wl||0)],[34,190-(o.wl||0)]]){ln([q,96,q,l],4,'#6b6b6b');sh('#7A5A3A',4.5,()=>C().ellipse(q,l+22,14,26,0,0,PI*2));for(let i=0;i<3;i++)cur([q-12,l+12+i*10,q,l+18+i*10,q+12,l+12+i*10],3)}
 at(0,86,1,sin((o.pt??NOW()*4.2))*.22*(o.pend??1),()=>{ln([0,0,0,92],5,'#6b6b6b');ell(0,96,20,20,BR,4.5)});
 poly([-112,-60,0,-186,112,-60,96,-46,96,104,-96,104,-96,-46],w,6);poly([-134,-52,0,-206,134,-52,112,-36,0,-166,-112,-36],d,6);
 for(const[a,b,r]of[[-104,-86,-.7],[104,-86,.7],[-58,-138,-.5],[58,-138,.5],[-108,30,-1.2],[108,30,1.2],[-70,112,.4],[70,112,-.4]])at(a,b,1,r,()=>sh(g,4,()=>{const c=C();c.moveTo(-24,0);c.quadraticCurveTo(0,-20,24,0);c.quadraticCurveTo(0,20,-24,0)}));
 if(o.broken){poly([-80,-46,-62,0,-82,30,-66,80],null,4,false);at(70,-44,1,.4,()=>rr(-22,-8,44,16,3,'#E9D9A8',4))}
 // door + bird
 rr(-24,-124,48,50,5,'#2a1c14',5);
 for(const q of[-1,1])at(q*24,-124,[1-op*1.7,1],0,()=>rr(q<0?0:-24,0,24,50,3,d,4.5));
 ell(0,20,66,66,'#FFF6E0',6);for(let i=0;i<12;i++){const a=i*PI/6;ln([cos(a)*52,20+sin(a)*52,cos(a)*(i%3?57:44),20+sin(a)*(i%3?57:44)],i%3?3.5:6)}
 const h=o.h??3.2,m=(h%1)*2*PI-PI/2,hh=h/12*2*PI-PI/2;ln([0,20,cos(hh)*28,20+sin(hh)*28],8);ln([0,20,cos(m)*44,20+sin(m)*44],5.5);ell(0,20,6,6,BR,3);
 if(o.brass)at(0,20,.24,0,()=>{ell(0,0,52,48,BR,14);emblem(0,0,.9,'#8A5C14')});
 if(op>.02)clip(()=>{const c=C();c.rect(-300,-300,600,op>.35?600:226)},()=>{limb([0,-100,0,-96+op*8,0,-92+op*18],9,'#C8CDD6',4);at(0,-100+op*20,.4+op*.85,o.br||0,()=>bird0(0,0,1,{beak:o.beak||0}))});
})}
const bird0=(x,y,s,o={})=>at(x,y,s,o.r||0,()=>{const b=o.beak||0,col=o.col||'#4FA3D8';sh(col,5,()=>{const c=C();c.moveTo(-22,22);c.quadraticCurveTo(-54,30,-64,12);c.quadraticCurveTo(-40,10,-28,-8);c.bezierCurveTo(-26,-44,30,-44,30,-6);c.quadraticCurveTo(30,30,-22,22)});ell(4,12,16,12,o.bel||'#FBE7C8',0);sh('#F2A33A',4,()=>{const c=C();c.moveTo(27,-16);c.lineTo(56,-14-b*14);c.lineTo(28,-6)});sh('#F2A33A',4,()=>{const c=C();c.moveTo(28,-8);c.lineTo(52,-6+b*14);c.lineTo(25,2)});ell(10,-18,8,9,'#fff',3.5);ell(12,-18,4,5,K,0);cur([-20,2,-8,18,10,4],4)});
// ---------- garden gnome. head: 'none' | 'duck'
function gnome(x,y,s,o={}){at(x,y,s,o.r||0,()=>{const c=C();for(const q of[-30,30])ell(q+6,-10,34,16,'#5a3a24',5);sh('#3F74B5',5,()=>{c.moveTo(-50,-150);c.bezierCurveTo(-92,-110,-88,-40,-66,-16);c.lineTo(66,-16);c.bezierCurveTo(88,-40,92,-110,50,-150);c.closePath()});rect(-80,-66,160,20,'#5a3a24');ln([-81,-66,81,-66],4);ln([-79,-46,79,-46],4);rr(-15,-70,30,28,5,'#F2C14E',4);
 limb([-60,-124,-104,-96,-70,-74],22,'#3F74B5');ell(-66,-74,17,16,SKIN);limb([60,-124,104,-110,92,-150],22,'#3F74B5');ell(92,-154,17,16,SKIN);ln([104,-230,92,-4],8,'#8A5A33');rr(80,-262,50,40,6,'#C8CDD6',5);
 if(o.head==='none'){ell(0,-152,40,13,'#E9EBF0',5);poly([-34,-152,-24,-170,-10,-156,4,-174,16,-156,30,-166,36,-150],'#E9EBF0',5)}
 if(o.head==='duck'){at(0,-150,1,o.hr||0,()=>{ell(0,-62,74,64,'#FFD23F',5.5);sh('#F08A24',5,()=>{c.moveTo(8,-60);c.quadraticCurveTo(60,-84,104,-56);c.quadraticCurveTo(64,-34,8,-42);c.closePath()});ln([20,-54,92,-56],4);for(const q of[-6,44]){ell(q,-86,13,15,'#fff',4.5);ell(q+3,-84,6,8,K,0)}sh('#D8433B',5.5,()=>{c.moveTo(-70,-100);c.quadraticCurveTo(-40,-190,24,-236);c.quadraticCurveTo(48,-150,72,-104);c.quadraticCurveTo(0,-136,-70,-100)})})}
})}
// ---------- squeaky shoe
const shoe=(x,y,s,r=0,col='#7A4B2A')=>at(x,y,s,r,()=>{const c=C();sh(col,5.5,()=>{c.moveTo(-70,-70);c.quadraticCurveTo(-36,-60,-14,-74);c.quadraticCurveTo(10,-40,62,-38);c.bezierCurveTo(98,-34,100,-10,96,0);c.lineTo(-76,0);c.quadraticCurveTo(-64,-36,-70,-70)});rr(-80,-8,180,16,7,'#3A2A20',5);ell(-42,-72,29,9,'#2c1c12',4.5);for(const k of[0,1,2])ln([-4+k*14,-66+k*9,14+k*14,-74+k*9],4.5,'#F3E3C0')});
// ---------- umbrella (opening 0..1)
// ---------- answering machine. origin centre, 340 wide
function ansM(x,y,s,o={}){at(x,y,s,o.r||0,()=>{const c=C(),on=o.on;rr(-176,-70,352,150,22,'#20232C',6);rr(-176,-82,352,146,22,'#454B5A',6);alpha(.25,()=>rr(-160,-74,320,16,8,'#fff',0));
 rr(-152,-50,150,84,10,'#2B2F3A',5);rr(-140,-40,126,64,8,'#0F1218',4);const sp=o.play?NOW()*3.2:0;for(const q of[-1,1])at(-77+q*30,-8,1,sp,()=>{ell(0,0,17,17,'#E9EBF0',4);for(let i=0;i<3;i++)at(0,0,1,i*2.09,()=>rect(-2.5,-15,5,8,'#0F1218'))});rr(-92,14,30,12,2,'#8a90a0',3);
 for(let j=0;j<4;j++)for(let i=0;i<7;i++)ell(24+i*14,-44+j*13,3.6,3.6,'#20232C',0);
 rr(20,14,64,34,8,o.press?'#2F8A4E':'#3FB35A',4.5);sh('#fff',0,()=>{c.moveTo(44,21);c.lineTo(62,31);c.lineTo(44,41);c.closePath()});rr(92,14,34,34,8,'#C9484E',4.5);
 rr(132,-50,32,40,5,'#190a0c',4);txt(o.msg??'1',148,-29,34,on?'#FF5546':'#3a1a1c');ell(148,31,9,9,on?(o.blink&&NOW()%1<.5?'#5a1c1c':'#FF5546'):'#3a2222',4);
 if(o.dust)for(let i=0;i<26;i++)alpha(.35,()=>ell(-160+rnd(i)*320,-70+rnd(i+40)*18,9+rnd(i+9)*12,3.5,'#cfd3dc',0));
 if(o.ribbon){rect(-10,-82,20,146,'#E2483D');ln([-10,-82,-10,64],4);ln([10,-82,10,64],4);bow(0,-88,1.15)}
})}
// ---------- rotary phone
const phone=(x,y,s,o={})=>at(x,y,s,o.r||0,()=>{const c=C(),sk=o.ring?sin(NOW()*62)*.06:0;at(0,0,1,sk,()=>{sh('#C9484E',5.5,()=>{c.moveTo(-60,-86);c.quadraticCurveTo(-70,-30,-98,0);c.lineTo(98,0);c.quadraticCurveTo(70,-30,60,-86);c.closePath()});ell(0,-42,36,34,'#F7F3E8',5);ell(0,-42,14,13,'#C9484E',4);for(let i=0;i<8;i++){const a=i*.62-.4;ell(cos(a)*25,-42+sin(a)*24,4.4,4.4,'#5a2a2c',0)}
 if(!o.off)at(0,-98,1,o.ring?sin(NOW()*50)*.09:0,()=>handset())})});
const handset=()=>{sh('#A8383F',5.5,()=>{const c=C();c.moveTo(-104,16);c.quadraticCurveTo(-114,-22,-76,-24);c.quadraticCurveTo(0,-44,76,-24);c.quadraticCurveTo(114,-22,104,16);c.lineTo(56,16);c.quadraticCurveTo(58,-4,34,-4);c.lineTo(-34,-4);c.quadraticCurveTo(-58,-4,-56,16);c.closePath()})};
// ---------- lantern
const lantern=(x,y,s,o={})=>at(x,y,s,o.r||0,()=>{sh(null,5,()=>C().arc(0,-4,20,PI,0));rr(-19,0,38,9,3,'#59616E',4.5);rr(-16,8,32,38,5,o.on===0?'#5f6b80':'#FFE28A',4.5);if(o.on!==0)sh('#FF9A3C',0,()=>{const c=C();c.moveTo(0,14);c.quadraticCurveTo(12,30,0,42);c.quadraticCurveTo(-12,30,0,14)});rr(-21,45,42,10,3,'#59616E',4.5)});
// ---------- police car, origin between wheels on the ground
function car(x,y,s,o={}){at(x,y,[s*(o.f||1),s],0,()=>{const c=C(),t=NOW(),j=o.move?sin(t*22)*2.5:0;shadow(0,2,200);at(0,j,1,(o.move?sin(t*7)*.008:0),()=>{
 sh('#345A96',6,()=>{c.moveTo(-190,-44);c.lineTo(-186,-104);c.quadraticCurveTo(-180,-124,-150,-126);c.lineTo(-112,-130);c.quadraticCurveTo(-96,-222,-60,-226);c.lineTo(48,-226);c.quadraticCurveTo(76,-222,104,-130);c.lineTo(160,-120);c.quadraticCurveTo(196,-112,198,-78);c.lineTo(198,-44);c.closePath()});
 sh('#F4F6FA',5,()=>{c.moveTo(-100,-128);c.lineTo(94,-128);c.lineTo(86,-46);c.lineTo(-94,-46);c.closePath()});
 sh('#BFE3F2',5,()=>{c.moveTo(-90,-134);c.quadraticCurveTo(-78,-204,-54,-208);c.lineTo(-10,-208);c.lineTo(-10,-134);c.closePath()});
 if(!o.open)sh('#BFE3F2',5,()=>{c.moveTo(6,-134);c.lineTo(6,-208);c.lineTo(42,-208);c.quadraticCurveTo(62,-204,84,-134);c.closePath()});
 else{sh('#1f2b40',5,()=>{c.moveTo(6,-134);c.lineTo(6,-208);c.lineTo(42,-208);c.quadraticCurveTo(62,-204,84,-134);c.closePath()});if(o.driver)o.driver()}
 if(o.door!==0){star(-4,-88,24,'#F2C14E',4.5);ln([-2,-130,-2,-46],4,'#c9cfdb');sh('#F4F6FA',0,()=>{});star(-4,-88,24,'#F2C14E',4.5)}
 rr(-198,-62,400,22,8,'#59616E',5.5);ell(184,-88,13,13,'#FFE9A0',4.5);rr(-196,-98,14,24,4,'#E2483D',4);
 at(-6,-228,1,o.lampR??.28,()=>{rr(-34,-12,68,14,4,'#59616E',5);sh(o.siren?'#FF4B3E':'#C9484E',5,()=>{c.moveTo(-22,-12);c.bezierCurveTo(-24,-46,24,-46,22,-12);c.closePath()});if(!o.fixed){cur([0,-42,18,-60,34,-50],4);at(-4,-26,1,.3,()=>rr(-20,-6,40,12,2,'#E9D9A8',3.5))}});
 for(const q of[-116,118]){ell(q,-34,40,40,'#23262F',6);at(q,-34,1,(o.roll??0),()=>{ell(0,0,19,19,'#C8CDD6',5);for(let i=0;i<4;i++)at(0,0,1,i*PI/2,()=>ln([0,6,0,15],4))})}
 })})}
// ---------- the raccoon (Dennis). origin at feet, ~200 tall
function coon(o){const t=NOW(),s=o.s||1,g='#8E93A3',d='#343743',lt='#CDD1DB';at(o.x,o.y,[s*(o.f||1),s],o.rot||0,()=>{const c=C();if(o.shadow!==false)shadow(0,3,70);
 const wk=o.walk,sw=wob(t,2,3)*6;
 // tail
 const T=[[-34,-30],[-86-sw*.4,-18],[-118-sw,-60],[-104-sw*1.6,-112]];const B=k=>{const u=1-k;return[0,1].map(i=>u*u*u*T[0][i]+3*u*u*k*T[1][i]+3*u*k*k*T[2][i]+k*k*k*T[3][i])};
 for(const ps of[1,0])for(let i=0;i<=26;i++){const k=i/26,[a,b]=B(k),r=16+sin(k*PI*.86)*10;ell(a,b,r+(ps?5:0),r+(ps?5:0),ps?K:(floor(k*6.6)%2?d:g),0)}
 // legs
 for(const q of[-1,1]){let fx=q*22,fy=0;if(wk!=null){fx=q*10+sin(wk+(q>0?0:PI))*30;fy=-max(0,cos(wk+(q>0?0:PI)))*16}limb([q*18,-34,q*24,-18,fx,fy-10],16,d,4.5);ell(fx+8,fy-7,20,10,d,4.5)}
 const by=wk!=null?-abs(sin(wk))*7:0;at(0,by,1,0,()=>{
 if(o.behind)o.behind();
 ell(0,-68,48,56,g,5);ell(6,-60,30,42,lt,0);
 const hd=o.hands||[[-46,-60],[50,-60]];const arm=i=>{const q=i?1:-1;limb([q*36,-92,q*60,-78,hd[i][0],hd[i][1]],15,g,4.5);ell(hd[i][0],hd[i][1],12,11,d,4.5)};
 if(o.mid)o.mid();arm(0);
 at(0,-108,1,(o.tilt||0)+sin(t*1.7)*.02,()=>{at(0,-34,1,0,()=>{
  for(const q of[-1,1]){ell(q*46,-38,19,21,g,5);ell(q*46,-36,9,11,'#F0C4CC',0)}
  sh(g,5,()=>{c.moveTo(-60,-20);c.bezierCurveTo(-56,-58,56,-58,60,-20);c.lineTo(82,6);c.lineTo(62,10);c.lineTo(66,26);c.bezierCurveTo(30,50,-30,50,-66,26);c.lineTo(-62,10);c.lineTo(-82,6);c.closePath()});
  for(const q of[-1,1]){at(q*27,-2,1,q*.42,()=>ell(0,0,31,18,d,0));at(q*30,-26,1,q*.35,()=>ell(0,0,22,6,'#F4F5F8',0))}
  ell(4,22,25,17,'#F4F5F8',0);const lx=(o.look?.[0]||0)*4,ly=(o.look?.[1]||0)*4,bl=((t+1.1)%3.7)<.12;
  for(const q of[-1,1]){if(bl||o.eyes==='closed')ln([q*25-9,-2,q*25+9,-2],4.5,'#fff');else{ell(q*25,-2,11,12,'#fff',0);ell(q*25+lx+2,-2+ly,6,7.5,K,0);ell(q*25+lx+4,-5+ly,2,2.4,'#fff',0)}}
  ell(4,12,9.5,7,K,0);ell(1,10,3,2,'#fff',0);if(o.smile)cur([-10,24,4,38,20,24],4.5);else cur([-6,26,4,31,14,26],4.5);
  if(o.food)o.food()})});
 arm(1);if(o.front)o.front()})})}
// ---------- carousel horse. pole at x=0
const HC=[['#FBFBFB','#E2483D','#F2C14E','#8FB9E8'],['#F3D9A6','#345A96','#E2483D','#7A4B2A'],['#F7C6D2','#2AA596','#F2C14E','#fff'],['#CFE3F5','#C9484E','#F2C14E','#345A96'],['#8A5A3A','#F2B632','#E2483D','#2B1D14'],['#FBFBFB','#7E6BB0','#F2C14E','#F08CA8'],['#444A5C','#E2483D','#F2C14E','#F1F1F4'],['#F6EBC8','#3E7B4F','#F2C14E','#C2502E']];
function horse(x,y,s,o={}){const [col,sd,trim,mane]=HC[(o.k||0)%HC.length],c=C(),un=o.plain;const cc=un?'#E8E2D6':col,mm=un?'#D5CCBC':mane;at(x,y,s,o.r||0,()=>{
 if(o.pole!==0){const a=o.p0??-330,b=o.p1??240;rr(-7,a,14,b-a,5,BR,4.5);for(let i=0;i<(b-a)/26;i++)ln([-7,a+i*26+14,7,a+i*26+4],3.5,BD)}
 const sdw=mixc(cc,'#26304f',.18);
 for(const i of[1,3]){limb(LEGS[i],17,sdw);hoof(LEGS[i],un)}
 for(const ps of[1,0])for(let i=0;i<4;i++)cur([-76,-14,-122-i*8,-52+i*16,-150-i*2+(i==3?18:0),-6+i*22],ps?25:14,ps?K:mm);
 sh(cc,5.5,horseP);clip(horseP,()=>{sh(sdw,0,()=>{c.moveTo(-100,16);c.quadraticCurveTo(0,40,60,12);c.quadraticCurveTo(92,-20,110,-70);c.lineTo(180,-50);c.lineTo(120,60);c.lineTo(-100,60);c.closePath()})});sh(null,5.5,horseP);
 for(const i of[0,2]){limb(LEGS[i],19,cc);hoof(LEGS[i],un)}
 for(const ps of[1,0])for(let i=0;i<6;i++){const u=i/5,px=lerp(96,34,u),py=lerp(-126,-44,u);cur([px,py,px-22,py-6,px-36-u*6,py+20+u*8],ps?23:13,ps?K:mm)}
 cur([94,-128,106,-112,118,-104],12,K);cur([94,-128,106,-112,118,-104],6,mm);
 if(!un){sh(sd,5,()=>{c.moveTo(-46,-38);c.quadraticCurveTo(-8,-26,34,-38);c.lineTo(40,14);c.quadraticCurveTo(-4,30,-46,16);c.closePath()});cur([-46,8,-4,22,40,6],5,trim);sh(mixc(sd,'#000000',.22),5,()=>{c.moveTo(-34,-40);c.quadraticCurveTo(-44,-66,-26,-62);c.quadraticCurveTo(0,-46,26,-60);c.quadraticCurveTo(34,-48,26,-38);c.quadraticCurveTo(-4,-26,-34,-40)});ell(-4,2,9,9,trim,3.5);
  cur([106,-116,112,-92,108,-70],6,sd);cur([110,-86,134,-84,152,-88],6,sd);cur([84,-14,60,10,42,2],8,sd);ell(74,-4,7,7,trim,3);}
 ell(118,-98,6,7,K,0);ell(120,-101,2.2,2.4,'#fff',0);ell(154,-74,3,3,'#7a5a5a',0);cur([140,-62,148,-60,154,-66],3.5);
 if(o.rider)o.rider()})}
const hoof=(l,un)=>{const a=Math.atan2(l[5]-l[3],l[4]-l[2]);at(l[4],l[5],1,a,()=>rr(-6,-11,18,22,5,un?'#BFB6A4':'#4A3F36',4))};
/* carousel: base centre at x,y. about 1100 wide, 760 tall at s=1.
   a = turn angle, on = lights 0..1 (sweeps), run = chasing bulbs, parts: how finished it is 0..1, riders: {horseIndex: fn} */
function carousel(x,y,s,o={}){const t=NOW(),a=o.a||0,on=o.on||0,c=C(),done=o.done??1,bc=(i,n)=>{const lit=on>(i%n)/n+.001;if(!lit)return done<.4&&rnd(i+3)<.5?null:'#7c7566';return o.run&&((i+floor(t*7))%3===0)?'#FFB648':'#FFF1B5'};
 const bulb=(bx,by,i,n,r=8)=>{const k=bc(i,n);if(!k)return;ell(bx,by,r,r,k,3)};
 at(x,y,s,o.r||0,()=>{
 // base
 ell(0,30,548,100,'#5a2530',6);rect(-548,2,1096,28,'#8F3E4C');ln([-548,0,-548,30],6);ln([548,0,548,30],6);
 sh('#8F3E4C',6,()=>{c.ellipse(0,0,548,100,0,0,PI);c.lineTo(-548,30);c.ellipse(0,30,548,100,0,PI,0,true);c.closePath()});
 for(let i=0;i<13;i++){const q=(i+.5)/13*PI,px=-cos(q)*540,py=15+sin(q)*99;at(px,py,[max(.25,sin(q)),1],0,()=>{sh('#F2C14E',3.5,()=>{c.moveTo(0,-10);c.lineTo(16,0);c.lineTo(0,10);c.lineTo(-16,0);c.closePath()})})}
 ell(0,0,548,100,'#D9A97A',6);ell(0,0,500,88,null,4,'#B98754');for(let i=0;i<12;i++){const q=a+i*PI/6;ln([sin(q)*150,cos(q)*27,sin(q)*540,cos(q)*98],3,'#B98754')}
 // roof underside
 ell(0,-452,560,84,'#6E2F3B',6);for(let i=0;i<12;i++){const q=a+i*PI/6;ln([0,-452,sin(q)*556,-452+cos(q)*82],5,'#8F4B57')}
 const items=[];const N=o.n||8;for(let i=0;i<N;i++){const q=a+i/N*PI*2;items.push({z:cos(q),q,i,r:408,s:.78})}for(let i=0;i<5;i++){const q=a*1.0+.3+i/5*PI*2;items.push({z:cos(q)*.55,q,i:i+3,r:235,s:.6,inn:1})}
 items.push({z:0,col:1});items.sort((p,q)=>p.z-q.z);
 for(const it of items){ if(it.col){ // centre column with mirrors
   const cw=92;rect(-cw,-452,cw*2,470,'#C9484E');for(let i=0;i<8;i++){const q=a+i*PI/4;if(cos(q)<=0)continue;const px=sin(q)*cw,wd=cos(q)*cw*.62;rr(px-wd/2,-400,wd,150,8,on>.5?'#FFF3C9':'#BFD6E6',4.5);if(wd>26){ell(px,-190,wd*.32,34,'#F2C14E',4);rr(px-wd/2,-130,wd,90,6,'#345A96',4)}}
   ln([-cw,-452,-cw,0],6);ln([cw,-452,cw,0],6);sh('#8F3E4C',5.5,()=>c.ellipse(0,0,cw+16,22,0,0,PI*2));rr(-cw-10,-440,cw*2+20,22,8,'#F2C14E',5);continue}
  const dep=(it.z+1)/2,ss=it.s*lerp(.8,1.06,dep),px=sin(it.q)*it.r,py=cos(it.q)*it.r*.18;const fc=cos(it.q),sx=(fc>=0?1:-1)*max(.3,Math.pow(abs(fc),.55));const bobb=o.still?((it.i%2)*26-12):sin(a*5+it.i*1.9)*26;
  const miss=done<1&&rnd(it.i*3.3+(it.inn?9:0))>done+.15;
  const hy=-168*ss/.78+py+bobb;
  if(miss){at(px,py,1,.06*(it.i%2?1:-1),()=>{rr(-6,-440,12,440,5,BR,4.5)});continue}
  at(px,0,1,0,()=>{rr(-6*ss/.78,-448+py*.4,12*ss/.78,448+py*.6,5,BR,4.5)});
  at(px,hy,[sx,1],(o.wonk&&!it.inn?(rnd(it.i)-.5)*.5*o.wonk:0),()=>{horse(0,0,ss,{k:it.i+(it.inn?4:0),pole:0,plain:o.plain?rnd(it.i*1.7+(it.inn?5:0))<o.plain:0,rider:!it.inn&&o.riders&&o.riders[it.i]?()=>o.riders[it.i](sx):null})});
  if(it.z<0||it.inn)alpha((1-dep)*.34*(it.inn?.7:1),()=>at(px,hy,[sx*ss,ss],0,()=>{sh('#1b1530',0,horseP)}));
 }
 // canopy
 const seg=16,top=-742;const roof=()=>{c.moveTo(0,top+10);c.quadraticCurveTo(-568*.42,lerp(top,-470,.62)-20,-568,-470);c.ellipse(0,-470,568,70,0,PI,0,true);c.quadraticCurveTo(568*.42,lerp(top,-470,.62)-20,0,top+10);c.closePath()};sh('#FFF3DC',0,roof);clip(roof,()=>{for(let i=0;i<seg*2;i++){const q0=a+i/(seg*2)*PI*2*1,q1=a+(i+1)/(seg*2)*PI*2;const f0=((q0+PI/2)%(2*PI)+2*PI)%(2*PI),f1=f0+PI/seg;if(f0>=PI)continue;const A=max(0,f0),Bb=min(PI,f1);const xa=-cos(A)*568,xb=-cos(Bb)*568,ya=-470+sin(A)*70,yb=-470+sin(Bb)*70;
  sh(i%2?'#FFF3DC':'#D9473F',0,()=>{c.moveTo(0,top+10);c.quadraticCurveTo(xa*.42,lerp(top,ya,.62)-20,xa,ya);c.lineTo(xb,yb);c.quadraticCurveTo(xb*.42,lerp(top,yb,.62)-20,0,top+10)});
 }});
 {alpha(.16,()=>clip(roof,()=>sh('#1a1030',0,()=>{c.moveTo(120,top);c.quadraticCurveTo(260,-600,330,-380);c.lineTo(620,-380);c.lineTo(620,top)})));sh(null,6,roof);
  if(done<.6){for(const[qx,qy,r]of[[-250,-540,.3],[190,-590,-.2]])at(qx,qy,1,r,()=>{poly([-40,-26,36,-30,44,24,-34,30],'#8a7f98',5);ln([-30,-16,-22,-10],4);ln([26,18,34,12],4)})}}
 // valance
 const V=18;for(let i=0;i<V;i++){const q0=i/V*PI,q1=(i+1)/V*PI,xa=-cos(q0)*568,xb=-cos(q1)*568,ya=-470+sin(q0)*70,yb=-470+sin(q1)*70,mx=(xa+xb)/2,my=(ya+yb)/2;const hang=done<.5&&rnd(i*2.2)<.25;
  sh(i%2?'#F2C14E':'#345A96',5,()=>{c.moveTo(xa,ya);c.lineTo(xb,yb);c.lineTo(xb,yb+36);c.quadraticCurveTo(mx,my+(hang?120:86),xa,ya+36);c.closePath()});if(xb-xa>44)star(mx,my+34,12,i%2?'#C9484E':'#F2C14E',0)}
 sh(null,8,()=>c.ellipse(0,-470,568,70,0,0,PI));sh(null,4,()=>c.ellipse(0,-470,568,70,0,0,PI),'#F2C14E');
 for(let i=0;i<=V*2;i++){const q=i/(V*2)*PI;bulb(-cos(q)*568,-470+sin(q)*70,i,V*2+1,8.5)}
 for(const k of[-.72,-.36,0,.36,.72])for(let j=1;j<6;j++){const u=j/6,xe=k*568,ye=-470+sqrtc(1-k*k)*70;const mx=xe*.42,my=lerp(top,ye,.62)-20,v=1-u;bulb(v*v*0+2*v*u*mx+u*u*xe,v*v*(top+10)+2*v*u*my+u*u*ye,j+floor((k+1)*9),24,7)}
 for(let i=0;i<=22;i++){const q=i/22*PI;bulb(-cos(q)*548,32+sin(q)*100,i,23,7)}
 // finial
 ln([0,top+14,0,top-60],12);ln([0,top+14,0,top-60],5,BR);ell(0,top+6,30,20,'#F2C14E',5);sh('#D9473F',5,()=>{const w=sin(t*5)*8;c.moveTo(2,top-60);c.quadraticCurveTo(40,top-72+w,84,top-40+w);c.quadraticCurveTo(40,top-28+w,2,top-22);c.closePath()});ell(0,top-64,10,10,'#F2C14E',4.5);
 })}
const sqrtc=x=>Math.sqrt(Math.max(0,x));
// carousel light pools, in the same space (call inside lit / bloom)
const carLight=(x,y,s,on,mode)=>at(x,y,s,0,()=>{if(mode==='bloom'){glow(0,-430,760,'#FFC46B',.34*on,.62);glow(0,40,820,'#FF9E4A',.2*on,.3)}else{glow(0,-240,1050,'#FFDFA8',1.0*on,.86);glow(0,60,1500,'#FFB868',.75*on,.42)}});
/* the old gray sheet over the carousel; lift 0..1 pulls it up and away */
function covered(x,y,s,o={}){const t=NOW(),w=o.wind??1,c=C(),lf=o.lift||0;at(x,y,s,0,()=>{const f=(i,k)=>sin(t*1.5*w+i*1.3)*k*w;const P=()=>{c.moveTo(0,-770);c.quadraticCurveTo(-270,-630,-576,-478);c.quadraticCurveTo(-566+f(0,8),-240,-590+f(1,16),40);for(let i=0;i<6;i++){const xa=-590+i*196.6;c.quadraticCurveTo(xa+98,(i%2?14:86)+f(i,10),xa+196.6+(i<5?f(i+2,8):0),40+(i%2?22:0))}c.quadraticCurveTo(566+f(3,8),-240,576,-478);c.quadraticCurveTo(270,-630,0,-770);c.closePath()};
 at(0,-lf*900,1,lf*.12,()=>{sh('#8D93A3',6,P);clip(P,()=>{for(const[a,b,q]of[[-420,-520,-470],[-250,-590,-270],[-70,-640,-60],[120,-640,150],[300,-570,330],[450,-510,490]])cur([a*.5,-660,a,b+160,q+f(a,14),80],26,'#7b8193');sh('#747A8D',0,()=>{c.moveTo(180,-720);c.quadraticCurveTo(420,-420,400,90);c.lineTo(700,90);c.lineTo(700,-720)});alpha(.4,()=>cur([-520,-440,-540,-200,-560,40],16,'#B2B8C6'))});sh(null,6,P);
 sh(null,5,()=>c.ellipse(0,-440,574,70,0,.1,PI-.1),'#6b7082');for(const[a,b]of[[-330,-120],[250,-260]])at(a,b,1,.15,()=>{poly([-46,-34,40,-40,48,34,-40,38],'#A39A86',5);ln([-36,-22,-28,-16],4);ln([28,24,38,18],4);ln([-34,28,-26,22],4)});
 for(const q of[-1,1]){ln([q*560,-6,q*700,64],7);ln([q*560,-6,q*700,64],3.5,'#C9B48A');rr(q*700-7,46,14,34,3,'#7A5A3A',4.5)}});
})}
// ---------- misc
const bubble=(x,y,w,h,s,tx,ty,fn,fill='#fff')=>{if(s<=.01)return;at(x,y,s,0,()=>{const c=C(),R=()=>c.roundRect(-w/2,-h/2,w,h,min(44,h/2)),Q=()=>{const y=ty>0?h/2-14:-h/2+14;c.moveTo(tx*.42-26,y);c.lineTo(tx*.42+26,y);c.lineTo(tx,ty);c.closePath()};sh(null,12,R);sh(null,12,Q);sh(fill,0,R);sh(fill,0,Q);fn()})};
const thought=(x,y,rx,ry,s,tx,ty,fn)=>{if(s<=.01)return;at(x,y,s,0,()=>{const N=11;for(const pass of[1,0])for(let i=0;i<N;i++){const a=i/N*PI*2;ell(cos(a)*rx*.8,sin(a)*ry*.76,rx*.3,ry*.34,pass?K:'#fff',pass?12:0)}ell(0,0,rx*.92,ry*.9,'#fff',0);ell(tx*.78,ty*.78,24,20,'#fff',5);ell(tx*.93,ty*.93,13,11,'#fff',5);fn()})};
const burst=(x,y,r,cols,rot=0,n=12)=>{const c=C();for(let i=0;i<n*2;i++){sh(cols[i%2],0,()=>{c.moveTo(x,y);c.lineTo(x+cos(rot+i*PI/n)*r,y+sin(rot+i*PI/n)*r);c.lineTo(x+cos(rot+(i+1.03)*PI/n)*r,y+sin(rot+(i+1.03)*PI/n)*r);c.closePath()})}};
const puff=(x,y,p,s=1,col='#fff',n=9)=>{if(p<=0||p>=1)return;for(const ps of[1,0])for(let i=0;i<n;i++){const a=i/n*PI*2+rnd(i)*.7,d=out(p)*(90+rnd(i+5)*70)*s,r=(34+rnd(i+9)*20)*s*(1-p);ell(x+cos(a)*d,y+sin(a)*d*.6,r+(ps?4.5:0),r+(ps?4.5:0),ps?K:col,0)}};
const spark=(x,y,p,s=1,col='#FFC53D',n=8)=>{if(p<=0||p>=1)return;for(let i=0;i<n;i++){const a=i/n*PI*2,d0=lerp(30,120,out(p))*s,d1=lerp(60,140,out(p))*s;ln([x+cos(a)*d0,y+sin(a)*d0,x+cos(a)*d1,y+sin(a)*d1],8*(1-p)+1,col)}};
const twinkle=(x,y,p,s=1,col='#fff')=>{if(p<=0||p>=1)return;const q=sin(p*PI)*s;at(x,y,q,p*.8,()=>sh(col,0,()=>{const c=C();for(let i=0;i<8;i++){const a=i*PI/4,r=i%2?9:46;i?c.lineTo(cos(a)*r,sin(a)*r):c.moveTo(r,0)}c.closePath()}))};
const smoke=(x,y,t,n=5,s=1,col='#59616E')=>{for(let i=0;i<n;i++){const p=(t*.5+i/n)%1;alpha((1-p)*.6,()=>ell(x+sin(p*5+i)*16*s,y-p*130*s,(10+p*26)*s,(9+p*22)*s,col,0))}};
const paper=(x,y,w,h,r,fn,col='#FFFDF5')=>at(x,y,1,r,()=>{alpha(.18,()=>rect(-w/2+10,-h/2+12,w,h,'#000'));rr(-w/2,-h/2,w,h,6,col,5);fn&&fn()});
const chair=(x,y,s,col='#D98E3F',o={})=>at(x,y,[s*(o.f||1),s],o.r||0,()=>{ln([-44,-100,-52,0],12);ln([44,-100,52,0],12);ln([-44,-100,-52,0],5,col);ln([44,-100,52,0],5,col);rr(-58,-226,16,130,7,col);rr(-58,-112,116,20,8,col);rr(-60,-232,20,44,7,col)});
const note=(x,y,s,r=0,col='#fff',k=0)=>at(x,y,s,r,()=>{for(const[w,cc]of[[12,K],[0,col]]){ell(0,0,15+w/2,11+w/2,cc,0,-.4);ln([13,-2,13,-54],6+w,cc);if(k)poly([13,-54,40,-40,40,-26,13,-38],cc,w,true);else cur([13,-54,36,-46,34,-26],6+w,cc)}});
const magnifier=(x,y,r,fn,bg='#E9EEF5',o={})=>{const c=C();at(x,y,1,o.r||0,()=>{at(0,0,1,.8,()=>{rr(r-6,-19,r*.95,38,14,'#7A4B2A',6);rr(r-14,-15,34,30,6,BR,5)})});clip(()=>c.arc(x,y,r,0,PI*2),()=>{rect(x-r,y-r,2*r,2*r,bg);fn();alpha(.35,()=>cur([x-r*.7,y-r*.2,x-r*.6,y-r*.66,x-r*.1,y-r*.78],r*.09,'#fff'))});ell(x,y,r,r,null,22);ell(x,y,r,r,null,12*0);sh(null,12,()=>c.arc(x,y,r,0,PI*2),BR)};
// evidence card
const tag=(x,y,s,r,no,name,cond,fn,o={})=>at(x,y,s,r,()=>{const w=560,h=720;alpha(.25,()=>rr(-w/2+14,-h/2+18,w,h,26,'#000',0));rr(-w/2,-h/2,w,h,26,'#EBCB8E',7);ell(0,-h/2+44,17,17,'#5a4a34',5);rr(-w/2+34,-h/2+86,w-68,360,14,'#FFF9EA',5);at(0,-h/2+266,1,0,fn);txt('EVIDENCE No. '+no,0,130,42,K,{w:600});txt(name,0,192,name.length>13?52:62,K);txt(cond,0,262,44,o.cc||'#B9342B')});
const stamp=(s,x,y,p,col='#E2483D',r=-.14,z=64)=>{if(p<=0)return;at(x,y,lerp(2.4,1,out(clamp(p))),r,()=>alpha(clamp(p*1.6),()=>{const w=tw(s,z)+48;rr(-w/2,-z*.78,w,z*1.56,14,'#ffffffdd',0);sh(null,7,()=>C().roundRect(-w/2,-z*.78,w,z*1.56,14),col);txt(s,0,4,z,col)}))};
module.exports={BR,BD,BL,emblem,horseP,screw,cog,spring,slice,bow,toaster,lamp,cuckoo,bird0,gnome,shoe,ansM,phone,handset,lantern,car,coon,horse,carousel,carLight,covered,bubble,thought,burst,puff,spark,twinkle,smoke,paper,chair,note,magnifier,tag,stamp};
