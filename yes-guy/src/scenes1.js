const e=require('./engine.js');const{ctx,K,W,H,sin,cos,PI,abs,min,max,floor,clamp,lerp,io,out,inn,back,ela,pr,rnd,wob,L,E,WD,talk,at,alpha,sh,ell,rr,poly,ln,cur,rect,grad,glow,txt,tw,limb,cam,camK,shadow,man,goat,cat,CATS,cone,tuba,cake,balloon,handle,cloud,bird,tree,house,awning,bubble,thought,burst,puff,spark,clock,phone,chair,yes,paper,MOOD,mix}=e;
const S={}; const C=(t,ks,fn)=>{const[x,y,z]=camK(t,ks);cam(x,y,z,0,fn)};
// ===== shared sets
const roofs=['#D9694F','#C2925F','#7E8CA8','#E0A458','#B5573A'];
function townBelow(t,o={}){ // seen from high up
 const y0=o.y??760; rect(-900,y0,3800,1400,grad(y0,y0+420,'#A9CDA0','#86A55C'));
 for(let r=0;r<5;r++)for(let i=0;i<26;i++){const k=r*40+i,s=.4+r*.22,x=-700+i*(60+r*42)*1.25+rnd(k)*30-r*220+ (o.drift||0)*(.4+r*.3),y=y0+22+r*62+rnd(k+3)*18;
  if(rnd(k+9)>.72){ell(x,y,24*s,22*s,'#5E9150',3);continue}
  at(x,y,s,0,()=>{rect(-26,-10,52,28,'#F4EBDD');sh(null,3,()=>c_().rect(-26,-10,52,28));poly([-34,-10,0,-38,34,-10],roofs[k%5],3.5)})}
 sh(null,16,()=>{const c=c_();c.moveTo(-900,y0+120);c.bezierCurveTo(200,y0+60,900,y0+240,2900,y0+110)},'#8FC7E8');
 rect(-900,y0-2,3800,150,grad(y0-2,y0+148,'rgba(226,243,252,.95)','rgba(226,243,252,0)'));}
const c_=ctx;
const sky=(a='#6CBDEB',b='#E2F3FC',y1=800)=>rect(-1200,-1200,4400,3600,grad(0,y1,a,b));
function clouds(t,ys=[180,330,120,450,560],sp=8){ys.forEach((y,i)=>{const x=((i*530+t*(sp+i*3)+rnd(i)*200)%2700)-380;cloud(x,y,.8+rnd(i+4)*.7,.95)})}
/* Milo under the balloon. (x,y) = Milo's feet */
function flyers(t,x,y,o={}){const sw=sin(t*.9)*.035*(o.sway??1);at(x,y-560,1,sw,()=>{ // pivot: ring under balloon
  if(o.balloon!==false){at(0,-262,1.5,-sw*.6,()=>balloon(0,0,1,0,{sag:o.sag}))}
  ln([0,-40,0,70],13);ln([0,-40,0,70],6,'#D8B47A');
  handle(125+(o.hx??0),-20,o.hs??0);
  const milo=Object.assign({who:'milo',x:6,y:560,s:1,air:1,talk:talk(['M']),hands:[[-8,-522],[150,-196]],hold:[null,(X,Y)=>cake(26,-14,.86,{wob:sin(t*2.2)*5,scare:1})],
    back:()=>{tuba(-128,-196,1.12,-.12)}},o.milo||{});
  // Kevin sits in the bell
  if(o.goat!==false)at(-226,224,1,-.06,()=>{});
  milo.back=()=>{at(-214,-388,.92,0,()=>goat(Object.assign({x:-44,y:58,bust:1,shadow:false},o.goat||{})));tuba(-128,-196,1.12,-.12)};
  man(milo);
  cur([30,360+30,-60,560,-150,300],5,'#8A4A2A');
 })}
S.flyers=flyers;S.sky=sky;S.clouds=clouds;S.townBelow=townBelow;
const tag=(s,x,y,p,tx,ty,col='#FFE07A')=>{if(p<=0)return;const w=tw(s,44)+60;cur([x,y,(x+tx)/2,(y+ty)/2-40,lerp(x,tx,clamp(p)),lerp(y,ty,clamp(p))],7);at(x,y,back(clamp(p)),-.03,()=>{rr(-w/2,-36,w,72,18,col,6);txt(s,0,3,44,K)})};
// ===== 1. cold open
S.sky1={draw(t,D){const a5=L('a5'),ins=t>=a5-.1&&t<L('a6')-.15;
 if(ins){ // toddlers
  rect(0,0,W,H,'#F9D8A6');for(let i=0;i<12;i++)rect(i*180,0,90,H,'#F6CD90');rect(0,860,W,220,'#C98B5A');ln([0,860,W,860],6);
  [['g2',430],['miloK',960],['g3',1490]].forEach(([w,x],i)=>{const u=t-a5-1.1-i*.42,p=clamp(u/.25);at(x,900,1,0,()=>{poly([-110,-160,110,-160,140,60,-140,60],null,12);
   man({who:i==1?'juneK':w,x:0,y:-60,s:i==1?1.12:.8,sit:'chair',shadow:false,mood:p>0?'angry':'flat',mouth:p>0?null:undefined,talk:p>0?.7+.3*sin(t*30):0,seed:i*3,hands:p>0?[[-120,-170-40*abs(sin(t*14))],[120,-170-40*abs(cos(t*14))]]:null});
   rr(-150,-190,300,34,12,'#FFF6D8',6);ell(-60,-196,46,12,'#7CC4F0');ell(40,-198,12,8,'#E2483D',4);
   bubble(20,-560,230,120,back(p),-10,120,()=>{for(let k=0;k<2;k++)rr(-70+k*74,-30,66,60,6,K,0);txt('!',88,3,64)})})});return}
 sky();clouds(t+40);const cm=camK(t,[[0,985,360,2.5],[L('a2')-.1,985,350,2.35],[L('a2')+1.6,960,500,1],[L('a4'),960,500,1.04],[L('a4')+1.6,980,350,1.9],[a5,980,350,2],[L('a6')-.15,960,500,1],[D-1.4,960,520,1.05],[D,960,520,1.05]]);
 const z1=max(1,cm[2]);cam(lerp(960,cm[0],.5),lerp(540,cm[1],.5),lerp(1,z1,.35),0,()=>townBelow(t,{drift:-t*3}));
 const dr=pr(t,D-1.3,1.3,inn)*-900;
 cam(cm[0],cm[1],cm[2],0,()=>{for(let i=0;i<5;i++)bird(300+i*60+t*22,420+abs(i-2)*34,1,t*9+i);
  flyers(t,960,820+wob(t,.8)*10+dr,{milo:{mood:t<L('a2')?'happy':t<L('a4')?'worry':'tired',look:t<L('a2')?[0,0]:[sin(t*1.1)*.8,.5],eyes:0},goat:{chew:1,head:sin(t*.7)*.06}});
  if(t<L('a4')-.1){tag('TUBA',420,560,pr(t,WD('a2','tuba')-.1,.35,x=>x),690,640);tag('GOAT',400,250,pr(t,WD('a2','goat')-.1,.35,x=>x),650,330);tag('NOT HIS CAKE',1500,360,pr(t,WD('a2','somebody')-.1,.35,x=>x),1230,480);
   const st=(x,y,w,id,n,s)=>{const p=pr(t,WD(id,w,n),.22,x=>x);if(p>0)at(x,y,lerp(2.4,1,out(p)),-.14,()=>alpha(p,()=>{const ww=tw(s,40)+44;rr(-ww/2,-32,ww,64,12,'#fff',6);sh(null,5,()=>ctx().roundRect(-ww/2+7,-25,ww-14,50,8),'#E2483D');txt(s,0,3,40,'#E2483D')}))};
   st(400,640,'play','a3',0,"CAN'T PLAY IT");st(380,170,'own','a3',0,'WHOSE GOAT?');st(1510,280,'met','a3',0,'TOTAL STRANGERS')}
  const b=pr(t,WD('a4','word')-.1,.4,back);if(t>WD('a4','word')-.1&&t<a5)bubble(1230,250,300,150,b,-130,120,()=>{for(let k=0;k<2;k++)rr(-86+k*96,18,76,10,5,K,0);if(t%.7<.4)ln([-48,-34,-48,8],7)});
 });
 // clouds in front
 cloud(60+t*10,1080,1.6,.9);cloud(1760+t*8,1090,1.9,.9);},
 sfx:()=>[['wind',0,.5,31],['bleat',WD('a2','goat')+.35,.5],['pop',WD('a2','tuba')-.1,.6],['pop',WD('a2','goat')-.1,.6],['pop',WD('a2','somebody')-.1,.6],['stamp',WD('a3','play'),.5],['stamp',WD('a3','own'),.5],['stamp',WD('a3','met'),.5],['whoosh',L('a2')-.1,.5],['pop',WD('a4','word'),.5],['bleep',L('a5')+1.1,.35],['bleep',L('a5')+1.52,.35],['bleep',L('a5')+1.94,.35],['whoosh',L('a6')-.2,.4],['slideup',WD('a6','ice')-.6,.4]]};
// ===== title
S.title={draw(t,D){burst(960,620,1500,['#F7A83A','#FFC53D'],t*.12,14);const w=[['THE',.25,560,130,140],['GUY',.5,930,130,140],['WHO',.75,1320,130,140],['ALWAYS',1.05,730,295,155],['SAID',1.35,1330,295,155]];
 const zz=1+t*.012;at(960,500,zz,0,()=>at(-960,-500,1,0,()=>{for(const[s,a,x,y,z]of w){const p=pr(t,a,.28,back);if(p>0)txt(s,x,y,z,'#fff',{st:26,s:p,r:-.03})}
 const p=clamp((t-1.95)/.3);if(p>0){const q=lerp(3,1,out(p));at(960,640,q,-.05+wob(t,2)*.008,()=>alpha(1,()=>{txt('YES',14,18,370,K,{st:50});txt('YES',0,0,370,'#3FB35A',{st:44});txt('YES',0,0,370,'#3FB35A',{st:16,sc:'#fff'});txt('YES',0,0,370,'#3FB35A')}))}
 spark(960,650,(t-2.1)/.6,3.4,'#fff',14)}));
 const m=pr(t,2.5,.5,back);man({who:'milo',x:330,y:1500-m*400,s:1.15,mood:'happy',eyes:t>3?'joy':0,hands:[[-92,-104],[128,-260]],thumb:1,rot:-.04});
 const g=pr(t,3.1,.5,back);goat({x:1600,y:1450-g*330,s:1.5,f:-1,chew:1,shadow:false});},
 sfx:()=>[['pop',.25,.6],['pop',.5,.6],['pop',.75,.6],['pop',1.05,.6],['pop',1.35,.6],['boom',1.98,.8],['ding',2.1,.4],['boing',2.5,.4],['bleat',3.3,.5]]};
// ===== playground
function play(t,o={}){rect(-600,-400,3200,1500,grad(0,800,o.sky||'#F8D9A0','#FFF3DC'));cloud(300+t*5,170,1,.8);cloud(1500+t*7,120,1.2,.8);
 at(980,740,1,0,()=>{rr(0,-420,860,420,4,'#D98468');for(let i=0;i<6;i++)for(let j=0;j<2;j++)if(!(i==3&&j==1)&&!(i==2&&j==1)){rr(40+i*136,-370+j*170,94,110,5,'#CFEAF7',5);ln([87+i*136,-370+j*170,87+i*136,-260+j*170],4)}rr(330,-190,190,190,4,'#7A4B2A',5);ln([425,-190,425,0],4);poly([260,-420,430,-560,600,-420],'#B5573A',6);clock(430,-470,40,o.h??12.4);rr(240,-448,380,34,6,'#fff',5);txt('SCHOOL',430,-430,28,K)});
 rect(-600,735,3200,700,'#B7C77A');sh('#D9C79A',0,()=>{const c=ctx();c.moveTo(-600,880);c.quadraticCurveTo(900,780,2600,880);c.lineTo(2600,1300);c.lineTo(-600,1300)});ln([-600,735,2600,735],5);
 tree(180,790,1.25,'#8DB05A');
 at(560,800,1,0,()=>{ln([-150,0,-110,-300],12,'#4C6FA8');ln([150,0,110,-300],12,'#4C6FA8');ln([-110,-300,110,-300],14,'#4C6FA8');const a=sin(t*1.4)*(o.swing??.1);for(const x of[-50,50])at(x,-300,1,a*(x>0?-.6:1),()=>{ln([-20,0,-20,200],4);ln([20,0,20,200],4);rr(-32,196,64,12,4,'#E2483D',4)})});}
S.play=play;
S.school={draw(t,D){const b2=L('b2'),b7=L('b7'),b8=L('b8'),b9=L('b9'),b10=L('b10');
 if(t>=b7+.2&&t<b8-.35){ // inside the head
  rect(0,0,W,H,'#F7B4BC');burst(960,540,1400,['#F7B4BC','#F5A9B2'],t*.05,10);const ck=WD('b7','click'),q=pr(t,ck,.25,back);
  const gear=(x,y,r,n,a,col)=>at(x,y,1,a,()=>{for(let i=0;i<n;i++)at(0,0,1,i/n*PI*2,()=>rr(-r*.16,-r*1.2,r*.32,r*.5,6,col,6));ell(0,0,r,r,col,6);ell(0,0,r*.4,r*.4,'#F7B4BC',6)});
  gear(620,560,190,10,t*.5,'#E0A458');gear(1010,440,150,8,-t*.62+.2,'#9AA0AE');gear(1000,820,120,7,-t*.7,'#7CC4F0');
  at(1330,520,1,0,()=>{rr(-90,-150,180,300,26,'#FFF6D8',7);at(0,20,1,lerp(-.6,.6,q),()=>{limb([0,0,0,-60,0,-120],22,'#E2483D');ell(0,-130,34,34,'#E2483D',6)});ell(0,20,40,26,'#C8CDD6',6)});
  const p=pr(t,ck+.1,.4,back);if(t>ck+.1){glow(1330,170,330,'#FFE07A',.8);at(1330,190,p,0,()=>yes(0,0,1.9,.04))}spark(1330,190,(t-ck-.1)/.6,2.4);return}
 if(t>=b8-.35&&t<b9-.3){rect(0,0,W,H,'#6BA7A0');for(let i=0;i<9;i++)rect(0,i*130,W,4,'#629C95');const p=pr(t,b8-.3,.5,back);
  at(960,1400-p*880,1,-.03,()=>paper(0,0,1240,690,0,()=>{txt('THE RULE',0,-260,76,K);const row=(y,w,ic)=>{const q=pr(t,WD('b8','yes',w),.3,back),r=pr(t,WD('b8','yes',w)+.9,.35,back);if(t>WD('b8','yes',w))yes(-360,y,1.35*q,-.04);if(r>0){at(-120,y,r,0,()=>{ln([-50,0,60,0],14);ln([26,-32,62,0,26,32],14)});at(240,y,r,0,ic)}};
   row(-80,0,()=>{for(const x of[-90,60,210]){ell(x,0,62,60,'#fff',6);ell(x-20,-10,7,10,K,0);ell(x+20,-10,7,10,K,0);cur([x-26,14,x,40,x+26,14],6)}});
   row(150,1,()=>{for(const x of[-100,40]){at(x,70,.34,0,()=>man({who:x<0?'juneK':'miloK',x:0,y:0,s:1.3,shadow:false}))}ell(170,20,1,1,K,0);sh('#E2483D',6,()=>{const c=ctx();c.moveTo(190,40);c.bezierCurveTo(110,-20,150,-70,190,-30);c.bezierCurveTo(230,-70,270,-20,190,40)})});}));return}
 if(t>=b10+1.55){const u=t-b10-1.55;rect(0,0,W,H,'#0F1A38');const p=pr(t,WD('b10','next'),1.8,out);const n=floor(lerp(7,34,p));burst(960,470,1400,['#13204A','#0F1A38'],t*.2,12);txt(String(n),960,430,430,'#FFC53D',{st:26,s:1+.05*abs(sin(p*27*PI))*(1-p)});if(p>.95)txt('27 YEARS LATER',960,760,90,'#fff',{st:16,s:pr(t,WD('b10','next')+1.6,.3,back)});else txt('AGE',960,170,80,'#fff',{st:14});return}
 const z=[[0,900,560,1],[b2-1.2,700,600,1.3],[b2-.2,720,600,1.25],[b2+1,880,620,1.32],[L('b3')-.2,900,620,1.5],[L('b4'),760,650,1.9],[L('b6')-.1,760,650,2],[L('b6')+.5,930,640,1.75],[b7+.2,900,640,1.9],[b9-.3,960,640,1.6],[b9+1.6,850,600,3],[b10,850,600,3],[b10+1.5,900,580,1]];
 C(t,z,()=>{play(t);const mx=690,jx=lerp(1700,1010,pr(t,b2+.7,1.8,out)),wk=t>b2+.7&&t<b2+2.3?t*11:null;
  // teacher
  const tx=lerp(1120,1900,pr(t,b2-.3,1.6));man({who:'teach',x:tx,y:860,s:1.02,f:t<b2-.3?-1:1,walk:t>b2-.3&&t<b2+1.6?t*10:null,mood:'flat',look:[.6,.5],hands:[[-90,-110],[84,-176]],hold:[null,()=>at(26,-14,1,.1,()=>{rr(-44,-60,88,116,8,'#8A5A33',5);rr(-36,-48,72,96,3,'#fff',3);for(let i=0;i<4;i++)ln([-26,-30+i*20,20,-30+i*20],4,'#aaa')})],talk:0});
  for(const[i,w]of[[0,WD('b1','twice')-.7],[1,WD('b1','twice')]]){const p=pr(t,w,.2,x=>x);if(p>0&&t<b2-.1)at(900+i*60,300+i*110,lerp(2.2,1,out(p)),-.12+i*.1,()=>alpha(p,()=>{rr(-160,-46,320,92,14,'#fff',6);sh(null,6,()=>ctx().roundRect(-150,-36,300,72,9),'#E2483D');txt('ABSENT',0,4,62,'#E2483D')}))}
  const got=pr(t,L('b5')+.7,.35),saw=t>L('b3')-.4;
  man({who:'miloK',x:mx,y:870,s:1.02,mood:t<b2?'flat':t<L('b3')?'shock':t<L('b5')?'worry':t<L('b6')+1?'soft':t<b9?'big':'happy',talk:talk(['MK']),look:[saw||t<b2-.4&&t>1?.7:-.2,t<b2?-.6:0],eyes:t>b9?'joy':0,sq:t>b2+1&&t<b2+1.3?-.06:0,hands:got>0?[[-92,-104],[lerp(92,120,got),lerp(-104,-200,got)]]:t<b2?[[-30,-120],[30,-120]]:null,hold:[null,got>.9?()=>at(0,-32,1.15,0,()=>cone({lean:t>b9?.12+sin(t*3)*.06:0,dx:t>b9?5:0})):null],holdUnder:[0,1],red:pr(t,L('b6')+1,.6)*.12});
  man({who:'juneK',x:jx,y:870,s:1.02,f:-1,walk:wk,mood:t>L('b6')-.1?'big':t>L('b4')?'soft':'worry',eyes:t>L('b6')+.4&&t<b7?'joy':0,talk:talk(['JK']),look:[.6,0],hands:[[-60,-150],[lerp(104,130,got)*(got>.99?.6:1),got>.99?-120:-200]],mid:()=>{rr(-104,-190,86,66,6,'#4C9BD6',5);rr(-98,-182,20,50,3,'#fff',3)},hold:[null,got<.9?()=>at(0,-32,1.15,0,()=>cone({lean:sin(t*2)*.05})):null],holdUnder:[0,1]});
  if(t<L('b5')+.8){cur([jx+8,862,jx-30,880,jx-54,862],5,'#fff');cur([jx-6,862,jx-14,884,jx-40,886],5,'#fff')}
  spark(930,560,(t-L('b6')-.35)/.7,1.6);
  if(t>L('b5')-.02&&t<L('b6'))bubble(620,430,210,110,pr(t,L('b5'),.3,back),40,110,()=>txt('Yes.',0,4,58,K));
  if(t>b9){const p=pr(t,WD('b9','ice')-.2,.6);const c=ctx();sh(null,5,()=>c.ellipse(mx+92,684,56,70,.1,-1.2,-1.2+p*PI*2),'#E2483D');if(t>b9+1.5){const q=pr(t,b9+1.5,.3);ln([mx+240,540,lerp(mx+240,mx+158,q),lerp(560,650,q)],5,'#E2483D');txt('wrong',mx+262,536,34,'#E2483D',{s:pr(t,WD('b9','wrong')-.1,.3,back)})}}
 });},
 sfx:()=>[['birds',0,.4,20],['stamp',WD('b1','twice')-.7,.6],['stamp',WD('b1','twice'),.6],['steps',L('b2')+.7,.3],['ding',L('b6')+.35,.5],['gears',L('b7')+.2,.35],['click',WD('b7','click'),1],['ding',WD('b7','click')+.1,.5],['whoosh',L('b8')-.35,.4],['pop',WD('b8','yes',0),.5],['pop',WD('b8','yes',1),.5],['pop',WD('b8','yes')+.9,.4],['pop',WD('b8','yes',1)+.9,.4],['scratch',WD('b9','ice')-.2,.35],['ticks',WD('b10','next'),.5],['boom',WD('b10','next')+1.6,.5]]};
// ===== hallway
S.hallSet=(t,o={})=>{rect(-400,-400,2800,1300,'#E9D6B4');for(let i=0;i<30;i++)rect(-400+i*96,-400,40,1240,'#E4CEA8');rect(-400,640,2800,190,'#A77A54');for(let i=0;i<20;i++)rr(-380+i*150,664,120,140,6,'#B98A62',4);ln([-400,640,2400,640],8);rect(-400,830,2800,600,'#8C5F46');rect(-400,880,2800,110,'#B5443A');ln([-400,880,2400,880],5,'#F2B632');ln([-400,990,2400,990],5,'#F2B632');ln([-400,830,2400,830],6);
 const door=(x,n,col,open)=>{rr(x-20,250,340,582,6,'#7A4B2A',6);if(open)rect(x,270,300,560,'#3A2A38');const w=lerp(300,60,open||0);rr(x,270,w,560,4,col,6);if(!open){rr(x+34,310,232,190,6,null,5);rr(x+34,540,232,230,6,null,5)}ell(x+w-30,560,13,13,'#F2B632',5);if(!open)txt(n,x+150,400,70,'#F2B632',{st:12})};
 door(260,'4A','#4C7FA8',0);door(1160,'4B','#8A5AA8',o.open||0);
 at(820,240,1,0,()=>{ln([0,-300,0,-20],6);sh('#FFE07A',6,()=>{const c=ctx();c.moveTo(-60,40);c.quadraticCurveTo(-50,-30,0,-30);c.quadraticCurveTo(50,-30,60,40);c.closePath()});glow(0,60,260,'#FFE9A8',.5)});};
S.hall={draw(t,D){const c4=L('c4'),c5=L('c5');const op=pr(t,.2,.4,out)>0?1:0;
 C(t,[[0,900,560,1],[L('c2')-.2,1000,580,1.2],[L('c3'),900,590,1.3],[c4-.1,960,600,1.2],[c4+.8,1050,620,1.15],[c5,1060,620,1.12],[D,960,600,1.05]],()=>{S.hallSet(t,{open:t>.2?1:0});
  const gone=pr(t,L('c3')+.7,1.1,inn);
  // cats spill out
  for(let i=0;i<11;i++){const a=WD('c4','eleven')-.05+i*.11,p=clamp((t-a)/.4);if(p<=0)continue;const tx=[1290,1180,1420,1080,1540,980,1660,900,1770,800,1330][i],ty=[850,900,890,930,860,890,930,950,890,930,960][i];const x=lerp(1310,tx,out(p)),y=ty-sin(p*PI)*150;cat(x,y,.98,CATS[i],{f:i%2?1:-1,lx:sin(t+i)})}
  man({who:'pim',x:1310+gone*1000,y:850+(gone?20:0),s:.98,f:gone>0?1:-1,walk:gone>0&&gone<1?t*14:null,mood:'big',talk:talk(['PIM']),hands:[[-96,-120],[100,-100]],hold:[()=>{rr(-54,10,100,76,10,'#C2502E',5);ln([-54,40,46,40],5);cur([-24,10,-4,-14,16,10],6)},null]});
  const cs=t>c4+.6;man({who:'milo',x:720,y:870,s:1,mood:cs?'worry':'happy',talk:talk(['M']),look:[.8,cs?.5:0],hands:t>L('c3')&&t<c4+.3?[[-92,-104],[130,-250]]:cs?[[-60,-150],[60,-150]]:null,thumb:t>L('c3')&&t<c4+.3?1:null,onHead:t>c4+1.7?()=>cat(0,-450,.62,CATS[4]):null});
  if(t>c5-.3){const m=['MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV'];const k=min(8,floor(max(0,t-c5-.9)*6));at(1010,430,pr(t,c5-.3,.4,back),.02,()=>{rr(-100,-110,200,220,10,'#fff',6);rr(-100,-110,200,58,10,'#E2483D',6);txt(m[k],0,34,82,K);for(let i=0;i<k;i++){const p=clamp((t-c5-.9-(i+1)/6)/.8);if(p<1)at(p*160,-20+p*p*420-p*120,1,p*2,()=>alpha(1-p,()=>{rr(-90,-50,180,130,6,'#fff',5);txt(m[i],0,14,60,K)}))}})}
 });},
 sfx:()=>[['door',.2,.6],['steps',L('c3')+.7,.4],...Array.from({length:11},(_,i)=>['pop',WD('c4','eleven')-.05+i*.11,.35]),['meow',L('c4')+1.5,.5],['meow2',L('c4')+2,.4],['ticks',L('c5')+.9,.35]]};
// ===== street
S.streetSet=(t,o={})=>{rect(-600,-600,3600,1600,grad(0,800,o.a||'#86CBF0',o.b||'#E2F3FC'));clouds(t,[150,240,90],6);const cl=['#E9B27A','#D98468','#A9BFD6','#E8D29A','#B7C77A','#D6A3B8'];for(let i=0;i<8;i++)house(-560+i*400,830,384,430+rnd(i+2)*190,cl[(i+(o.k||0))%6],{door:i!==o.skip&&'#5B4A7A',night:o.night,trim:'#fff',m:1,shop:i===o.shopAt?o.shop:0,sign:o.sign});
 rect(-600,828,3600,90,'#D8D3C8');ln([-600,828,3000,828],6);ln([-600,918,3000,918],6);for(let i=0;i<20;i++)ln([-600+i*190,830,-620+i*190,916],3,'#B9B3A6');rect(-600,921,3600,500,'#6B7080');for(let i=0;i<14;i++)rr(-560+i*280,1004,150,14,4,'#EDE9DC',0)};
function ladder(x,y,r=0){at(x,y,1,r,()=>{ln([-44,0,-32,-620],16);ln([44,0,32,-620],16);for(let i=0;i<9;i++)ln([-42+i,-50-i*66,42-i,-50-i*66],13);ln([-44,0,-32,-620],7,'#E0A458');ln([44,0,32,-620],7,'#E0A458');for(let i=0;i<9;i++)ln([-40+i,-50-i*66,40-i,-50-i*66],5,'#E0A458')})}
S.ladder=ladder;
S.street={draw(t,D){const d4=L('d4'),d5=L('d5');const tl=pr(t,WD('d4','four')-.3,1.6);
 C(t,[[0,900,520,1],[L('d2')-.2,900,540,1.12],[d4,900,540,1.12],[d5-.1,900,530,1.1],[d5+2.6,1050,520,1],[WD('d5','waved')-.2,1050,520,1],[WD('d5','waved')+.9,1640,590,1.55],[D,1640,590,1.6]],()=>{const nt=sin(tl*PI);S.streetSet(t+tl*60,{k:2,skip:5});
  // sun arcs during the time-lapse
  ell(lerp(300,1500,tl),lerp(200,140,sin(tl*PI)),64,64,'#FFE07A',6);
  // restaurant
  at(1430,830,1,0,()=>{rr(0,-420,430,420,4,'#C2502E');rr(30,-280,370,190,8,'#FFE9B8',6);awning(0,-340,430,46,'#2F7FD8');txt("LUIGI'S",215,-378,52,'#FFE07A',{st:12});
   if(t>d4+.5){const c=ctx();c.save();c.beginPath();c.rect(33,-277,364,184);c.clip();const wv=t>WD('d5','waved')-.2;man({who:'lad',x:190,y:0,s:.6,shadow:false,mood:'happy',eyes:wv?'joy':0,look:[-.8,0],hands:wv?[[-190,-330+sin(t*12)*30],[112,-190]]:[[-60,-160],[70,-210+sin(t*8)*20]],hold:[null,()=>{ln([0,10,4,-60],6,'#9AA0AE');ell(4,-66,14,14,'#8A4A2A',4)}]});c.restore();rr(70,-116,260,26,8,'#fff',5);ell(200,-122,60,10,'#F2B632',4);sh(null,7,()=>ctx().roundRect(30,-280,370,190,8))}});
  rr(640,300,330,120,10,'#fff',6);txt(t<d4?'FRESH PAI':'FRESH PAINT',805,362,t<d4?56:52,'#E2483D');
  ladder(800,900,.02);
  if(t<d4+.3){const u=pr(t,L('d3')+.3,.8);man({who:'lad',x:lerp(880,800,pr(t,L('d2')+.4,.5)),y:lerp(900,560,u),s:.92,f:-1,look:[.7,.5],mood:'happy',talk:talk(['LAD']),shadow:t<L('d3')+.3,hands:[[-40,-230],[60,-250]]})}
  const pg=(i)=>t>WD('d4','four')+i*.5;
  man({who:'milo',x:lerp(100,585,pr(t,.2,1.7,out)),y:905,s:1,walk:t<1.6?t*11:null,mood:t>d5+2?'worry':tl>.5?'meh':'happy',talk:talk(['M']),look:t>d5+2.4?[.9,0]:[.5,t<d4?-.6:0],hands:t>L('d2')+.3?[[150,-262],[186,-206]]:null,armsBack:[false,false],top:null,
   onHead:pg(1)?()=>{const pig=(x,y,f)=>at(x,y,[f*.9,.9],0,()=>{ell(0,-22,34,22,'#9AA0AE');ell(26,-48,15,15,'#8790A0');poly([38,-50,54,-44,38,-41],'#F2B632',3);ell(30,-51,3,3,K,0);poly([-30,-26,-60,-18,-30,-10],'#8790A0',4)});pig(-34,-462,1);if(pg(2.2))pig(44,-470,-1)}:null});
  if(t>L('d2')+.3)0;
  if(tl>0&&t<d5+.4)at(330,300,pr(t,WD('d4','four')-.3,.3,back)*(1-pr(t,d5,.4)),0,()=>clock(0,0,110,9+tl*4));
 });},
 sfx:()=>[['city',0,.35,18],['steps',.2,.3],['climb',L('d3')+.3,.4],['ticks',WD('d4','four')-.3,.5],['coo',WD('d4','four')+.6,.5],['coo',WD('d4','four')+1.2,.4],['whoosh',WD('d5','waved')-.2,.4],['fork',WD('d5','waved')+.9,.4]]};
// ===== petition
S.petition={draw(t,D){const e2=L('e2'),e3=L('e3');
 C(t,[[0,560,560,1.25],[e2-.3,560,560,1.3],[e2+.5,1560,560,1.3],[e3-.2,1560,560,1.3],[e3+.6,1060,520,.92],[D,1060,520,.95]],()=>{S.streetSet(t,{k:4});
  const booth=(x,s1,s2,col)=>at(x,900,1,0,()=>{ln([-190,0,-190,-470],14,'#8A5A33');ln([190,0,190,-470],14,'#8A5A33');rr(-230,-580,460,140,12,col,7);txt(s1,0,-538,56,'#fff',{st:10});txt(s2,0,-480,50,'#fff',{st:10})});
  booth(400,'SAVE','THE BRIDGE','#3FB35A');booth(1720,'KNOCK DOWN','THE BRIDGE','#E2483D');
  man({who:'pet1',x:330,y:890,s:.95,mood:'big',look:[.7,0],talk:t<2&&t>.4?abs(sin(t*9))*.5:0});man({who:'pet2',x:1790,y:890,s:.95,f:-1,mood:'happy',look:[.7,0]});
  const table=(x)=>at(x,905,1,0,()=>{rr(-150,-150,300,22,6,'#C98B5A',6);ln([-130,-128,-130,0],12,'#8A5A33');ln([130,-128,130,0],12,'#8A5A33');at(20,-156,1,0,()=>{poly([-70,0,70,0,56,-22,-56,-22],'#fff',5)})});
  const x=t<e2?lerp(1000,690,pr(t,.1,1.2,out)):lerp(690,1400,pr(t,e2-.3,1.3));const wk=(t<1.2||t>e2-.3&&t<e2+.95)?t*13:null;const ac=t>=e3-.2;
  const fx=ac?lerp(1400,1060,pr(t,e3-.2,.7)):x, sg=(t>WD('e1','yes')-.4&&t<e2-.4)||(t>WD('e2','yes')-.5&&t<e3-.3);
  man({who:'milo',x:fx,y:905,s:1,f:(t<e2-.3)?-1:1,walk:wk||(ac&&t<e3+.45?t*13:null),mood:ac?'worry':'happy',look:ac?[sin(t*3),0]:[.4,.5],hands:sg?[[-92,-104],[120+sin(t*22)*12,-166]]:null,hold:[null,sg?()=>ln([0,0,14,-40],8,'#2F7FD8'):null]});
  table(520);table(1590);
  for(const[a,xx]of[[WD('e1','yes'),520],[WD('e2','yes'),1590]])if(t>a)at(xx,640,pr(t,a,.3,back),-.06,()=>yes(0,0,1.3));
  if(ac)at(1060,250,pr(t,e3,.45,back),0,()=>{rr(-330,-130,660,250,20,'#1D2A4A',8);txt('SAVE IT',-170,-80,44,'#7FE08F');txt('KNOCK IT',170,-80,44,'#FF8A7A');txt('4,212',-170,10,100,'#fff');txt('4,212',170,10,100,'#fff');txt('TIE',0,90,48,'#FFE07A',{s:pr(t,WD('e3','tie'),.3,back)})});
 });},sfx:()=>[['city',0,.3,17],['steps',.1,.3],['scratch',WD('e1','yes')-.4,.4],['stamp',WD('e1','yes'),.6],['steps',L('e2')-.3,.35],['scratch',WD('e2','yes')-.5,.4],['stamp',WD('e2','yes'),.6],['ding',WD('e3','tie'),.5]]};
// ===== cafe
S.cafeSet=t=>{rect(-300,-300,2600,1700,'#3E5F55');for(let i=0;i<9;i++)for(let j=0;j<16;j++)rr(-200+j*150+(i%2)*75,-20+i*60,142,52,4,'#476B60',0);rr(520,60,900,250,16,'#22322D',8);txt('COFFEE',970,120,60,'#FFE07A');['small ......... 2','large ......... 3','bucket ....... 9'].forEach((s,i)=>txt(s,970,180+i*44,34,'#fff',{w:600}));for(const x of[300,1650]){ln([x,-300,x,60],5);sh('#F2B632',6,()=>{const c=ctx();c.moveTo(x-70,130);c.quadraticCurveTo(x-60,50,x,50);c.quadraticCurveTo(x+60,50,x+70,130);c.closePath()});glow(x,150,260,'#FFE9A8',.45)}};
const counter=()=>{rr(-300,700,2600,40,8,'#E0A458',7);rect(-300,740,2600,600,'#8A5A33');for(let i=0;i<14;i++)ln([-280+i*180,744,-280+i*180,1300],5,'#6E4526')};
S.counter=counter;
const cup=(x,y,s,sx=1)=>at(x,y,[s*sx,s],0,()=>{poly([-46,-130,46,-130,34,0,-34,0],'#fff',6);poly([-43,-96,43,-96,38,-40,-38,-40],'#E0A458',5);rr(-54,-150,108,24,8,'#3B3B42',5)});S.cup=cup;
S.cafe={draw(t,D){const s1=t>E('f2'),s2=t>E('f4'),b=E('f6')+.1,bk=clamp((t-b)/.25);const shk=bk>0&&t<b+.5?sin(t*90)*14*(1-(t-b)/.5):0;
 C(t,[[0,960,520,1.05],[L('f5'),960,520,1.15],[L('f5')+1.6,960,470,1.45],[L('f6'),960,480,1.4],[b,960,540,1]],()=>at(0,shk,1,0,()=>{S.cafeSet(t);man({who:'bar',x:620,y:885,s:1.12,look:[.7,0],mood:t>L('f5')?'smug':'happy',talk:talk(['BAR']),turn:20});
  man({who:'milo',x:1330,y:885,s:1.12,f:-1,look:[.7,bk?0:t>L('f5')?.2:0],mood:bk?'shock':t>L('f5')+1&&t<L('f6')?'worry':'happy',talk:talk(['M'])});counter();
  if(!bk){const g=s2?lerp(1.35,2,pr(t,E('f4'),.35,back)):s1?lerp(.8,1.35,pr(t,E('f2'),.35,back)):.8;cup(960,712,g)}
  else{at(960,712-(1-bk)*700,1,0,()=>{const q=bk>=1?1+.12*sin(pr(t,b+.25,.4)*PI):1;at(0,0,[q,2-q],0,()=>{poly([-190,-300,190,-300,150,0,-150,0],'#C8CDD6',8);poly([-184,-250,184,-250,166,-110,-166,-110],'#E0A458',6);txt('BUCKET',0,-178,64,K);sh(null,9,()=>ctx().arc(0,-300,186,PI*1.02,PI*1.98));ell(0,-300,190,34,'#4A2C18',8);if(bk>=1)for(let i=0;i<3;i++){const p=(t*.5+i/3)%1;alpha((1-p)*.6,()=>cur([-60+i*60,-330-p*120,-90+i*60,-370-p*120,-60+i*60,-420-p*120],9,'#fff'))}})});puff(960,720,(t-b-.22)/.6,2,'#E9D6B4',12)}}));
 },sfx:()=>[['cafe',0,.3,9],['pop',E('f2'),.6],['pop',E('f4'),.7],['whistle',E('f6')-.25,.4],['boom',E('f6')+.33,.9]]};
// ===== office
S.officeSet=(t)=>{rect(-300,-300,2600,1200,'#C9D6DC');rect(-300,800,2600,600,'#8E9AA6');ln([-300,800,2300,800],6);for(let i=0;i<3;i++){rr(120+i*330,120,250,260,6,'#DDF0F8',7);ln([245+i*330,120,245+i*330,380],5);for(let j=0;j<7;j++)ln([126+i*330,140+j*18,364+i*330,140+j*18],4,'#fff')}rr(1240,130,380,200,8,'#fff',7);txt('SALES',1430,165,30,K);ln([1290,200,1370,240,1440,220,1580,300],8,'#E2483D')};
const desk=(x,w=460)=>at(x,900,1,0,()=>{rr(-w/2,-200,w,26,6,'#D9A566',6);rect(-w/2+14,-174,w-28,174,'#C08A4E');sh(null,6,()=>ctx().rect(-w/2+14,-174,w-28,174))});
const stack=(x,y,n)=>{for(let i=0;i<n;i++){const dx=sin(i*2.3)*8;rr(x-62+dx,y-13*(i+1),124,13,2,i%4==3?'#FFE7A8':'#fff',3.5)}};
S.sandwich=(b)=>{const c=ctx();c.save();c.beginPath();c.rect(-200,-200,400,400);for(let i=0;i<b;i++){c.moveTo(86-i*34,-34);c.ellipse(60-i*34,-34,26,36,0,0,PI*2)}c.clip('evenodd');rr(-56,-20,112,24,10,'#E0A458',5);cur([-54,-22,0,-36,54,-22],12,'#6FA85A');rr(-52,-36,104,12,4,'#E2483D',4);rr(-56,-60,112,28,14,'#E0A458',5);c.restore()};
S.office={draw(t,D){const g=k=>L(k),fall=(a)=>clamp((t-a)/.3);
 C(t,[[0,960,560,1],[g('g2'),760,560,1.2],[g('g6')-.1,760,560,1.25],[g('g6')+.6,760,560,1.4],[g('g8')-.4,760,560,1.35],[g('g8')+.5,1430,600,1.4],[D,1450,600,1.55]],()=>{S.officeSet(t);
  // Milo
  const n1=fall(g('g3')+.35),n2=fall(g('g5')+.35);chair(820,900,1.1,'#5B6B8C',{f:1});man({who:'milo',x:800,y:890,s:1,f:-1,sit:'chair',mood:t>g('g8')?'tired':t>g('g6')+1?'worry':'happy',look:t>g('g8')?[-.8,0]:[.7,-.1],talk:talk(['M']),hands:t>g('g7')?[[-60,-140],[90,-200]]:[[-40,-130],[60,-130]],hold:[null,t>g('g7')?()=>at(0,-14,.8,0,()=>S.sandwich(2)):null]});
  desk(700);if(n1>0)at(0,-(1-n1)*600,1,0,()=>stack(560,700,16));if(n2>0)at(0,-(1-n2)*600,1,0,()=>stack(560,492,18));
  rr(640,690,16,12,3,'#888',4);rr(840,560,20,140,4,'#3B3B42',0);at(850,640,1,0,()=>{rr(-10,-80,130,100,8,'#3B3B42',5);rr(40,20,24,36,3,'#3B3B42',4)});
  // boss
  const bx=lerp(-160,330,pr(t,g('g2')-1.3,1.2,out));man({who:'boss',x:bx,y:900,s:1.08,walk:t>g('g2')-1.3&&t<g('g2')-.2?t*10:null,mood:'big',look:[.7,.1],talk:talk(['BOSS']),hands:t>g('g6')-.2&&t<g('g7')?[[-100,-104],[150,-300]]:t>g('g2')?[[-100,-104],[130,-190+sin(t*8)*20*(talk(['BOSS'])>.05)]]:null,hold:[null,t>g('g6')-.2&&t<g('g7')?()=>at(30,-14,1,0,()=>S.sandwich(1)):null]});
  // Gary
  chair(1540,900,1.1,'#5B6B8C');man({who:'gary',x:1520,y:890,s:1,f:-1,sit:'chair',mood:'meh',tilt:.14+sin(t*1.1)*.05,lids:t>g('g8')+2?1:.5,hands:[[-30,-120],[60,-118]]});desk(1440,520);
  at(1290,700,1,0,()=>{rr(-30,-50,60,50,6,'#fff',5);cur([-30,-40,-56,-26,-30,-14],7);txt('meh',0,-24,20,K)});
  at(1420,700,1,0,()=>{poly([-60,0,60,0,46,-18,-46,-18],'#8FC7E8',5);for(let i=0;i<3;i++)rr(-40+i*30,-16,22,12,2,'#F2B632',3)});
  at(1590,700,1,0,()=>{for(let i=0;i<4;i++)rr(-40+i*2,-13*(i+1),60,13,2,['#E2483D','#3FB35A','#F2B632','#2F7FD8'][i],4)});
  if(t>g('g8')+.4){[['REPORT','2%'],['PUZZLE','6%'],['LUNCH','71%']].forEach(([a,b],i)=>{const p=pr(t,WD('g8','not')-.2+i*.35,.3,back);at(1250+i*190,370,p,0,()=>{rr(-86,-46,172,92,14,'#fff',5);txt(a,0,-20,28,K);rr(-66,6,132,22,9,'#E3E6EC',4);rr(-66,6,max(14,132*parseInt(b)/100),22,9,'#F2B632',4)})});
   for(let i=0;i<3;i++){const p=(t*.45+i/3)%1;if(t>g('g8')+2)txt('z',1590+p*70,560-p*130,34+p*24,'#fff',{st:8,s:sin(p*PI)})}}
 });},sfx:()=>[['office',0,.3,23],['steps',L('g2')-1.3,.4],['thud',L('g3')+.6,.7],['thud',L('g5')+.6,.8],['pop',L('g6')-.1,.4],['munch',L('g7')+.4,.5],['pop',WD('g8','not')-.2,.4],['pop',WD('g8','not')+.15,.4],['pop',WD('g8','not')+.5,.4],['snore',L('g8')+3,.45]]};
// ===== home: phones + calendar
S.home={draw(t,D){const h2=L('h2'),h3=L('h3');
 if(t>=h3-.5){ // calendar becomes a monster
  rect(0,0,W,H,'#4A5578');const u=t-h3+.5,m=pr(t,WD('h3','more')-.2,.8,back),sk=m>.5?sin(t*40)*3:0;
  C(t,[[h3-.5,960,520,1],[h3+2,960,520,1.1],[D,960,520,1.3]],()=>{at(960+sk,500,[1+m*.08,1+m*.1],sin(t*2)*.02*m,()=>{rr(-430,-400,860,800,16,'#fff',9);rr(-430,-400,860,130,16,m>.3?'#B3221B':'#E2483D',9);txt('OCTOBER',0,-332,78,'#fff');
   for(let i=0;i<35;i++){const x=-420+(i%7)*121,y=-262+floor(i/7)*126;rr(x+4,y+4,113,118,4,'#FFFDF5',3.5);const n=floor(clamp((u-.2-i*.035)/.5)*5);for(let k=0;k<n;k++)ln([x+14,y+24+k*20,x+50+rnd(i*5+k)*52,y+22+k*20+rnd(k+i)*4],5,['#E2483D','#2F7FD8','#3FB35A','#8A5AA8','#E9773A'][(i+k)%5])}
   if(m>0){for(const s of[-1,1]){at(s*170,-90,m,0,()=>{ell(0,0,86,86,'#fff',9);ell(s*-20+sin(t*3)*8,18,26,34,K,0);poly([-104,-100,104,-100,104,s<0?-8:-66,-104,s<0?-66:-8],'#B3221B',8)})}
    at(0,190,[1,m],0,()=>{sh('#3A0D12',9,()=>{const c=ctx();c.moveTo(-330,-60);c.quadraticCurveTo(0,20,330,-60);c.quadraticCurveTo(280,170+sin(t*6)*20,0,180+sin(t*6)*20);c.quadraticCurveTo(-280,170+sin(t*6)*20,-330,-60)});for(let i=0;i<8;i++){const x=-270+i*77;poly([x-34,-44+30*(1-abs(x)/330),x+34,-44+30*(1-abs(x)/330),x,30+30*(1-abs(x)/330)],'#fff',6)}})}});
   man({who:'milo',x:390+wob(t,20)*3*m,y:1030,s:.9,turn:14,mood:m>.3?'shock':'worry',look:[.8,-.6],shadow:false})});return}
 C(t,[[0,960,560,1.1],[h2-.2,960,560,1.2],[h2+1.4,960,560,1.2],[h2+3,960,560,1]],()=>{rect(-300,-300,2600,1150,'#7E93B8');for(let i=0;i<16;i++)rect(-300+i*170,-300,80,1150,'#788DB2');rect(-300,850,2600,500,'#B98A62');ln([-300,850,2300,850],6);rr(300,140,300,240,8,'#FFF6D8',8);cat(450,370,.9,'#2B2B33');rr(1330,160,260,200,8,'#24345C',8);ell(1520,210,24,24,'#FFF6D8',0);
  at(960,900,1,0,()=>{rr(-430,-330,860,220,50,'#C2502E',7);rr(-470,-230,130,220,40,'#D9694F',7);rr(340,-230,130,220,40,'#D9694F',7);rr(-350,-160,700,130,24,'#D9694F',7)});
  const nine=WD('h2','nine');const wh=t<h2?[]:0;
  man({who:'milo',x:940,y:900,s:1.05,sit:'chair',drop:-30,mood:t>nine+.8?'worry':t>h2?'flat':'happy',look:t>nine?[sin(t*7),.2]:[.6,0],turn:6,hands:t<nine?[[-60,-120],[112,-300]]:[[-110,-230],[110,-230]],hold:t<nine?[null,()=>phone(6,-10,.8,.2,'#2B2B33',t<1.6)]:null,talk:0,onHead:()=>{}});
  const pp=[[560,560],[680,350],[840,250],[1090,250],[1250,350],[1370,560],[720,760],[1200,770],[960,820]];pp.forEach(([x,y],i)=>{const p=pr(t,nine-.1+i*.1,.3,back);if(t>nine-.1+i*.1)at(x,y,p,0,()=>phone(0,0,1.15,sin(i*3)*.3,['#E2483D','#2F7FD8','#3FB35A','#F2B632','#8A5AA8','#E9773A','#26262C','#7CC4F0','#F9B8CB'][i],t>nine+.9))});
 });},sfx:()=>[['ring',0,.5],['ring',1.1,.5],...Array.from({length:9},(_,i)=>['pop',WD('h2','nine')-.1+i*.1,.4]),['ringall',WD('h2','nine')+.9,.55],['scratch',L('h3')-.2,.4],['scratch',L('h3')+.5,.4],['growl',WD('h3','more')-.2,.7]]};
// ===== bed
S.bed={draw(t,D){const i3=L('i3');rect(0,0,W,H,'#1B2A55');C(t,[[0,960,540,1],[L('i2'),900,480,1.15],[i3-.2,860,480,1.2],[i3+2,620,560,1.9],[D,600,560,2.2]],()=>{rect(-300,-300,2600,1150,'#24356A');rr(1180,110,420,420,8,'#101B40',9);ell(1450,240,60,60,'#FFF6D8',0);for(let i=0;i<14;i++)ell(1200+rnd(i)*380,130+rnd(i+40)*370,2.5,2.5,'#fff',0);ln([1390,110,1390,530],7);ln([1180,320,1600,320],7);alpha(.13,()=>poly([1180,110,1600,110,1200,900,300,900],'#CFE0FF',0));
  rect(-300,850,2600,500,'#3A2F55');ln([-300,850,2300,850],6);
  rr(250,380,60,520,14,'#7A4B2A',7);rr(1500,600,46,300,14,'#7A4B2A',7);rr(280,690,1240,150,16,'#8A5A33',7);rr(300,610,1190,110,30,'#E8ECF6',7);rr(330,560,300,110,46,'#fff',7);
  // Milo lying down: the standing rig turned on its side
  const md=t>i3+1.6?'tired':t>L('i2')?'tired':'soft';man({who:'milo',x:1060,y:590,s:.98,rot:-PI/2,shadow:false,mood:md,talk:talk(['M']),turn:0,lids:t>L('i4')?.35:.55,look:[-.3,.2],hands:[[-20,-140],[20,-140]]});
  sh('#4C6FB0',7,()=>{const c=ctx();c.moveTo(820,520);c.bezierCurveTo(900,470,1300,480,1480,560);c.lineTo(1500,730);c.lineTo(790,730);c.quadraticCurveTo(770,600,820,520)});for(let i=0;i<4;i++)cur([900+i*150,500+i*4,880+i*150,620,905+i*150,724],5,'#3C5A96');
  const br=sin(t*1.6)*3;[[880,512],[1010,498],[1140,500],[1270,512],[1400,540],[960,690],[1230,700]].forEach(([x,y],i)=>cat(x,y+br*(i<5?1:.3),.95,CATS[i],{sleep:1,f:i%2?1:-1}));
  // yes sheep
  if(t>WD('i1','count')&&t<i3+.6)for(let k=0;k<3;k++){const w=L('i2')+(k)*((E('i2')-L('i2'))/3)-.4,p=clamp((t-w)/1.7);if(p>0&&p<1)at(lerp(560,1250,p),400-sin(p*PI)*190,1,0,()=>{for(const s of[1,0])for(let j=0;j<8;j++){const a=j/8*PI*2;ell(cos(a)*66,sin(a)*34,34,28,s?K:'#fff',s?9:0)}ell(0,0,72,40,'#fff',0);txt('YES',0,3,48,'#3FB35A');ln([-40,58,-48+sin(t*14)*10,88],8);ln([40,58,46-sin(t*14)*10,88],8);txt(String(31+k),0,-100,64,'#FFE07A',{st:12})})}
 });alpha(pr(t,D-1.2,1.1)*.8,()=>rect(0,0,W,H,'#0A1230'))},sfx:()=>[['night',0,.4,21],['purr',.5,.4,20],['pop',L('i2')-.3,.3],['pop',L('i2')+.6,.3],['pop',L('i2')+1.4,.3]]};
module.exports=S;S.C=C;S.tag=tag;
