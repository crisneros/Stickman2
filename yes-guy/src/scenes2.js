const e=require('./engine.js');const{ctx,K,W,H,sin,cos,PI,abs,min,max,floor,clamp,lerp,io,out,inn,back,ela,pr,rnd,wob,L,E,WD,talk,at,alpha,sh,ell,rr,poly,ln,cur,rect,grad,glow,txt,tw,limb,cam,shadow,man,goat,cat,CATS,cone,tuba,cake,balloon,handle,cloud,bird,tree,house,awning,bubble,thought,burst,puff,spark,clock,phone,chair,yes,paper,MOOD,mix}=e;
const A=require('./scenes1.js'),{C,flyers,sky,clouds,townBelow,play,streetSet,ladder,tag}=A;const S={};
// ===== bakery street. o.m: 'day','eve','night'
const PALB={day:['#86CBF0','#E2F3FC'],eve:['#F2A65A','#FFE3B3'],night:['#131F47','#3B4C86']};
function bakery(t,o={}){const m=o.m||'eve',p=PALB[m];streetSet(t,{a:p[0],b:p[1],night:m==='night',k:1,skip:4});
 at(960,830,1,0,()=>{rr(-420,-560,840,560,6,'#F6D9B8',7);rr(-450,-590,900,44,10,'#EE7B3C',7);rr(-300,-545,600,120,22,'#FFF6E6',7);txt("JUNE'S",0,-496,92,'#EE7B3C',{st:0});txt('BAKERY',0,-446,30,K);
  const lit=m!=='day';rr(-370,-330,430,250,10,lit?'#FFE9A8':'#BFE3F2',7);if(lit)glow(-150,-200,340,'#FFE07A',.45);
  rr(-370,-120,430,40,6,'#C98B5A',6);for(let i=0;i<5;i++){const x=-325+i*82;if(i%2){ell(x,-140,32,24,'#E0A458',5);cur([x-14,-150,x,-158,x+14,-150],4)}else{rr(x-30,-150,60,30,10,'#D98E3F',5);for(let j=0;j<3;j++)ln([x-16+j*16,-146,x-22+j*16,-134],4)}}
  rr(130,-350,210,350,8,'#8A5AA8',7);rr(158,-322,154,170,8,lit?'#FFE9A8':'#BFE3F2',6);ell(310,-100,9,9,'#F2B632',4);if(o.sign)at(235,-250,1,sin(t*2)*.03,()=>{rr(-56,-26,112,52,8,'#fff',5);txt(o.sign,0,2,30,K)});
  if(!o.crushed)awning(-410,-410,820,56,'#EE7B3C');else{at(-120,-372,1,.05,()=>awning(-290,-38,520,56,'#EE7B3C'));at(260,-350,1,-.22,()=>awning(-130,-30,270,56,'#EE7B3C'))}
 });if(m!=='day')alpha(m==='night'?.16:.08,()=>rect(-600,-600,3600,2600,m==='night'?'#0A1230':'#E9773A'));}
S.june={draw(t,D){const j3=L('j3'),j5=L('j5'),j6=L('j6'),j7=L('j7'),j8=L('j8');
 if(t>=j7&&t<j8-.5){rect(0,0,W,H,'#24356A');burst(960,540,1400,['#24356A','#283B75'],t*.04,12);const u=t-j7,g=pr(t,WD('j7','sounding')-.2,.9);
  C(t,[[j7,960,540,1.5],[WD('j7','but')-.1,960,540,1.5],[WD('j7','but')+1.4,960,540,.92],[j8,960,540,.88]],()=>{for(let r=-2;r<=2;r++)for(let i=-4;i<=4;i++){const c0=r===0&&i===0;const p=c0?1:pr(t,WD('j7','but')+.1+(abs(r)+abs(i))*.07,.3,back);if(p>0&&!c0)yes(960+i*230+(r%2)*60,520+r*150,p,(rnd(i*5+r)-.5)*.1)}
   const k=1.7-.7*g;if(g<1)glow(960,520,330,'#FFE07A',.8*(1-g));yes(960,520,k,0,g<.5?'#E0A020':'#3FB35A');if(g<.5)spark(960,520,(u%1.1)/1.1,1.7)});return}
 C(t,[[0,960,540,1],[L('j2'),900,560,1.1],[j3-.3,880,590,1.35],[j5-.2,880,590,1.45],[j5,1130,640,1.9],[j6-.1,1130,640,2],[j6+2.4,1130,640,2.3],[j7,1130,640,2.3],[j8-.5,880,590,1.35],[D,840,600,1.4]],()=>{bakery(t,{m:'eve',sign:'SOON'});
  // the reserved chair
  const ch=pr(t,j8+.2,.4,back);if(t>j8+.2)at(500,905,ch,0,()=>{chair(0,0,1.05,'#D98E3F',{f:1});at(0,-190,1,-.04,()=>{rr(-58,-30,116,60,8,'#fff',5);txt('MILO',0,3,40,'#EE7B3C')})});
  const jx=t>j8-.5?690:690;man({who:'june',x:jx,y:905,s:1,mood:t>j8?'soft':t>j3?'big':'happy',eyes:t>L('j4')+4?0:0,talk:talk(['J']),look:[.7,0],hands:t>j8?[[-150,-170],[92,-104]]:t>j3-.2&&t<L('j4')?[[-92,-104],[124,-236]]:t<j3-.6?[[-92,-104],[100,-250+sin(t*3)*12]]:null,hold:[null,t<j3-.6?()=>at(0,0,1,.4,()=>{ln([0,10,0,-46],9,'#8A5A33');rr(-16,-74,32,30,5,'#EE7B3C',4)}):t<L('j4')?()=>at(4,-16,1,.3+sin(t*9)*.05,()=>{ln([0,0,-14,-58],8,'#9AA0AE');ln([0,0,14,-58],8,'#9AA0AE');ell(-9,10,11,12,null,6);ell(11,10,11,12,null,6)}):null]});
  man({who:'milo',x:1110,y:905,s:1,f:-1,mood:t>j6+1.4?'worry':t>j5-.2?'big':'happy',talk:talk(['M']),look:[t>j6+1?.2:.7,0],eyes:0,red:t>j5?.1:0});
 });},sfx:()=>[['birds',0,.3,20],['ding',L('j5')+.3,.35],['pop',WD('j7','but')+.2,.4],['pop',WD('j7','but')+.4,.4],['pop',WD('j7','but')+.6,.4],['sad',WD('j7','sounding')-.1,.4],['thud',L('j8')+.35,.45]]};
// ===== the week
S.week={draw(t,D){const q=[['k2','farm','#F7A83A','#FFC53D','GOAT'],['k4','band','#E2483D','#EB6B5E','TUBA'],['k6','groom','#A77BC9','#B892D6','CAKE'],['k8','boss','#2F7FD8','#4C95E4','FAVOR']];const k10=L('k10');
 if(t>=k10-.3){rect(0,0,W,H,'#2F5D50');for(let i=0;i<40;i++)alpha(.05,()=>ell(rnd(i)*W,rnd(i+50)*H,120,14,'#fff',0,-.3));C(t,[[k10,960,540,1.02],[D,960,540,1.12]],()=>{
   rr(140,70,1160,790,12,null,0);const rows=[['9:00','goat'],['11:00','tuba'],['1:00','cake'],['3:00','picnic'],['4:00',"JUNE'S BAKERY"]];rows.forEach(([a,b],i)=>{const p=pr(t,k10-.1+i*.28,.3);alpha(p,()=>{txt(a,250,160+i*105,62,'#FFE9A8',{al:'left',w:600});txt(b,520,160+i*105,62,i==4?'#FFA15C':'#fff',{al:'left',w:600})})});
   [['eat','eat'],['sleep','sleep'],['use stairs','stairs']].forEach(([s,w],i)=>{const a=WD('k10',w),p=pr(t,a-.1,.25,back);if(t>a-.1){const x=330+i*330;txt(s,x,760,64,'#fff',{s:p,w:600});const l=tw(s,64,600)/2+12;const r=pr(t,a+.15,.25);ln([x-l,770,lerp(x-l,x+l,r),lerp(770,750,r)],10,'#FF7A6A')}});
   man({who:'milo',x:1580,y:960,s:1.12,f:-1,mood:t>WD('k10','sleep')?'worry':'happy',look:[.7,-.2],hands:[[-92,-104],[130,-250+sin(t*5)*20]],hold:[null,()=>ln([0,0,16,-34],10,'#fff')]})});return}
 const i=q.findIndex((x,n)=>t<(q[n+1]?L(q[n+1][0])-.15:1e9)),s=q[i],t0=i?L(s[0])-.15:L('k2')-.2;
 if(t<L('k2')-.2){rect(0,0,W,H,'#FFF3DC');['MON','TUE','WED','THU','FRI'].forEach((d,n)=>{const p=pr(t,.1+n*.2,.25,back);at(300+n*330,500,p,(n%2-.5)*.06,()=>{rr(-140,-170,280,340,16,'#fff',7);rr(-140,-170,280,90,16,'#E2483D',7);txt(d,0,-122,60,'#fff');for(let k=0;k<4;k++)ln([-96,-40+k*46,96-rnd(n*3+k)*70,-42+k*46],9,'#C8CDD6')})});return}
 const u=t-t0;burst(960,560,1500,[s[2],s[3]],t*.25,12);const id='k'+(+s[0].slice(1)+1),sy=t>L(id)-.05;
 // Saturday page fills up
 at(960,300,1,.02*sin(t*2),()=>{rr(-190,-210,380,380,16,'#fff',8);rr(-190,-210,380,92,16,'#E2483D',8);txt('SATURDAY',0,-162,58,'#fff');q.forEach((x,n)=>{const p=n<i?1:n==i&&sy?pr(t,L(id),.25,back):0;if(p>0)txt(x[4],0,-82+n*62,50,'#2F7FD8',{s:p})})});
 man({who:s[1],x:lerp(-300,430,pr(u,0,.35,back)),y:1010,s:1.35,mood:'big',look:[.7,0],talk:talk(['FARM','BAND','GROOM','BOSS']),hands:[[-92,-104],[130,-220+sin(t*9)*22]]});
 man({who:'milo',x:1500,y:1010,s:1.35,f:-1,mood:sy?'big':i>1?'worry':'happy',eyes:0,talk:talk(['M']),look:[.7,0],hands:sy?[[-92,-104],[128,-262]]:null,thumb:sy?1:null,lids:i*.12,sq:sy?-.05*sin(clamp((t-L(id))/.3)*PI):0});
 if(i===0)goat({x:760,y:1000,s:.8,chew:1});if(i===1)tuba(730,900,.8);if(i===2)cake(740,970,.95);if(i===3)at(740,960,1,0,()=>{rr(-80,-90,160,90,12,'#C98B5A',6);ln([-80,-54,80,-54],5);cur([-50,-90,0,-170,50,-90],9)});
 },sfx:()=>[...[0,1,2,3,4].map(n=>['pop',.1+n*.2,.4]),['whoosh',L('k2')-.2,.4],['bleat',L('k2')+.2,.3],['whoosh',L('k4')-.15,.4],['whoosh',L('k6')-.15,.4],['whoosh',L('k8')-.15,.4],...['k3','k5','k7','k9'].map(i=>['stamp',L(i),.5]),['chalk',L('k10'),.4],['chalk',WD('k10','eat'),.4],['chalk',WD('k10','sleep'),.4],['chalk',WD('k10','stairs'),.4]]};
// ===== goat
const timeCard=(t,s,a)=>{const p=pr(t,a,.35,back)*(1-pr(t,a+2.4,.3));if(p>0)at(250,130,p,-.04,()=>{rr(-170,-60,340,120,18,'#1D2A4A',7);txt(s,0,4,76,'#FFE07A')})};
S.goat={draw(t,D){const l2=L('l2'),f=E('l2')+.35;C(t,[[0,960,540,1.05],[l2-.2,960,600,1.15],[l2+1.6,1080,640,1.5],[f-.1,1040,640,1.5],[f+.3,960,560,1.08]],()=>{sky('#86CBF0','#E2F3FC',800);clouds(t);sh('#A9CDA0',5,()=>{const c=ctx();c.moveTo(-400,760);c.quadraticCurveTo(300,520,1000,740);c.quadraticCurveTo(1600,540,2400,760);c.lineTo(2400,1500);c.lineTo(-400,1500)});rect(-400,780,2800,800,'#86A55C');ln([-400,780,2400,780],5);
  at(1560,785,1,0,()=>{poly([-200,0,-200,-260,0,-400,200,-260,200,0],'#C2502E',7);poly([-230,-240,0,-420,230,-240,206,-220,0,-384,-206,-220],'#fff',6);rr(-80,-170,160,170,4,'#8A3420',6);ln([-80,-170,80,0],6,'#fff');ln([80,-170,-80,0],6,'#fff')});
  for(let i=0;i<9;i++){rr(-60+i*150,690,22,110,4,'#fff',5)}rr(-80,714,1260,20,4,'#fff',5);rr(-80,756,1260,20,4,'#fff',5);
  const pull=t>l2-.3,fall=clamp((t-f)/.45);const mx=lerp(660,600,pr(t,l2-.3,.5));
  goat({x:1210,y:900,s:1.15,f:-1,chew:1,head:pull&&fall<=0?-.05+sin(t*20)*.012:0,ears:pull?.3:0,look:0});
  const hx=pull?mx+76:mx+110,hy=fall>0?930:pull?653:760;
  if(fall<=0)cur([hx,hy,(hx+1130)/2,pull?700:860,1140,730],7,'#8A4A2A');else{cur([1140,730,1090,900,980,935],7,'#8A4A2A')}
  if(fall>0)man({who:'milo',x:lerp(mx,760,out(fall)),y:905-sin(fall*PI)*150,s:1,rot:-PI/2*out(fall),mood:'shock',hands:[[-92,-250],[92,-250]],shadow:false});
  else man({who:'milo',x:mx,y:905,s:1,rot:pull?-.32+sin(t*18)*.015:0,mood:pull?'strain':'happy',red:pull?.22:0,look:[.6,.2],hands:pull?[[100,-230],[150,-216]]:[[-92,-104],[110,-145]],armsBack:[false,false]});
  puff(560,900,(t-f-.35)/.6,1.3,'#D8D3C8');
  if(t>WD('l1','kevin')-.1&&t<l2+.4)bubble(1210,470,290,120,pr(t,WD('l1','kevin')-.1,.3,back)*(1-pr(t,l2,.3)),-20,110,()=>txt('KEVIN',0,4,64,K));
 });timeCard(t,'9:00',.2)},sfx:()=>[['birds',0,.35,11],['bleat',WD('l1','kevin'),.6],['strain',L('l2')+.4,.4],['bleat2',E('l2')-.1,.6],['slip',E('l2')+.35,.5],['thud',E('l2')+.8,.8]]};
// ===== parade
S.parade={draw(t,D){const bl=E('l3')-.25,b=t>bl,hit=clamp((t-bl)/.5);const boom=b&&t<bl+1.3;const sk=boom?sin(t*80)*9:0;C(t,[[0,960,560,1.05],[WD('l3','tuba')-.5,960,560,1.1],[WD('l3','tuba')+1,860,600,1.4],[bl-.05,860,600,1.5],[bl+.15,980,560,1],[D,980,560,1.05]],()=>at(sk,0,1,0,()=>{streetSet(t,{k:3});
  for(let k=0;k<2;k++){cur([-200+k*1100,150,350+k*1100,330,900+k*1100,150],5);for(let i=0;i<9;i++){const u=(i+.5)/9,x=lerp(-200,900,u)+k*1100,y=150+4*u*(1-u)*90;poly([x-24,y,x+24,y,x,y+54],['#E2483D','#F2B632','#3FB35A','#2F7FD8'][i%4],5)}}
  for(let i=0;i<9;i++){man({who:'g'+(i%5),x:60+i*230,y:850,s:.62,mood:b?'shock':'big',seed:i*3,rot:b?.12*hit:0,hands:!b&&i%2?[[-110,-250-sin(t*8+i)*20],[110,-250-sin(t*8+i)*20]]:null})}
  const ph=t*8.5,mv=b?0:sin(t*.3)*20;
  [1330,1590,1850].forEach((x,i)=>{const d=b?out(hit)*120:0,rs=b?1:0;man({who:'band',x:x+d+mv,y:960,s:.92,walk:b?null:ph+i,mood:b?'shock':'happy',rot:b?.28*sin(clamp(hit)*PI)+.05:0,hands:[[60,-190],[120,-200]],armsBack:[false,false],hold:[null,()=>at(0,0,1,0,()=>{ln([-60,2,54,-12],13);ln([-60,2,54,-12],7,'#C8CDD6')})]})});
  const bw=b?1+.13*abs(sin(t*30))*(boom?1:0):1;
  man({who:'milo',x:720+mv,y:965,s:1.05,walk:b?null:ph,mood:b?'worry':'happy',red:boom?.4:0,look:[.4,0],mouth:t>WD('l3','tuba')-.2&&!((t>bl+1.3))?(x,y)=>ell(x,y,9,9,'#7A1F2B',5):null,hands:[[60,-170],[116,-150]],armsBack:[false,false],back:()=>tuba(-60,-190,1.3*bw,.12)});
  if(boom)for(let i=0;i<4;i++){const p=((t-bl)*1.6+i/4)%1;const c=ctx();alpha(1-p,()=>sh(null,16*(1-p)+3,()=>c.arc(560,560,90+p*560,-PI*.75,PI*.1),'#fff'))}
  if(boom)at(620,300,pr(t,bl,.2,back)*(1+.05*sin(t*50)),-.12,()=>txt('BLAAAT',0,0,190,'#FFC53D',{st:28}));
  }));timeCard(t,'11:00',.2)},sfx:()=>[['march',.1,.42],['tuba',E('l3')-.25,1],['crowdoh',E('l3')+.9,.5]]};
// ===== cake
S.cake={draw(t,D){C(t,[[0,960,560,1],[1.2,960,560,1.05],[WD('l4','very')-.3,960,520,1.2],[WD('l4','very')+.6,968,345,3.4],[D,968,345,3.7]],()=>{rect(-300,-300,2600,1700,'#F9D3DE');for(let i=0;i<14;i++)rect(-300+i*190,-300,95,1700,'#F7C7D5');rr(300,200,420,16,6,'#fff',5);rr(1240,200,420,16,6,'#fff',5);for(let i=0;i<4;i++){ell(360+i*100,178,34,26,['#E0A458','#fff','#F9B8CB','#8A5A33'][i],5);ell(1300+i*100,178,34,26,['#F9B8CB','#E0A458','#8A5A33','#fff'][i],5)}
  man({who:'groom',x:lerp(560,480,pr(t,1.5,.6)),y:930,s:1.05,mood:'big',look:[.7,0]});man({who:'milo',x:1430,y:930,s:1.05,f:-1,mood:'worry',look:[.7,.1]});
  A.counter();const s=2.1,w=sin(t*1.8)*7;at(960,lerp(-300,702,pr(t,.1,.45,out)),1,0,()=>cake(0,0,s,{wob:w,scare:t>WD('l4','worried')-.4}));
  });timeCard(t,'1:00',.2)},sfx:()=>[['shop',0,.5],['thud',.5,.6],['ding',WD('l4','roses')-.2,.3],['squeak',WD('l4','worried')-.4,.5]]};
// ===== run
S.run={draw(t,D){const l6=L('l6');const v=620,x=t*v;const ph=t*17;rect(0,0,W,H,'#fff');cam(960,540,1.04,0,()=>{sky('#86CBF0','#E2F3FC',800);clouds(t*4);const cl=['#E9B27A','#D98468','#A9BFD6','#E8D29A','#B7C77A','#D6A3B8'];const pk=t>l6;
  for(let i=floor(x*.8/400)-1;i<floor(x*.8/400)+7;i++){const X=i*400-x*.8;const park=(X+x*.8)>(l6+.3)*v*.8+700;if(!park)house(X,830,384,400+rnd(i+20)*200,cl[(i%6+6)%6],{door:'#5B4A7A'});else tree(X+100,840,1.3)}
  const gx=(l6+.3)*v*.8+800-x*.8;rect(-100,828,2200,92,'#D8D3C8');ln([-100,828,2100,828],6);ln([-100,919,2100,919],6);rect(-100,922,2200,400,'#6B7080');for(let i=0;i<10;i++)rr(((i*280-x)%2800+2800)%2800-300,1004,150,14,4,'#EDE9DC',0);
  if(gx<2000){rect(max(-100,gx),831,2300,86,'#86A55C')}
  // distance signs
  for(let n=6;n>=2;n--){const X=1700+(6-n)*(v*1.02)*1.28-x;if(X>-300&&X<2200)at(X,840,1,0,()=>{ln([0,0,0,-230],12,'#8A5A33');rr(-130,-330,260,116,12,'#EE7B3C',6);txt("JUNE'S",0,-296,40,'#fff');txt(n+' STREETS',0,-250,36,'#fff')})}
  if(t>l6+.5){const X=1900-(t-l6-.5)*560;at(X,840,1,0,()=>{ln([-140,0,-140,-300],12,'#8A5A33');ln([140,0,140,-300],12,'#8A5A33');rr(-220,-400,440,120,14,'#2C3E66',7);txt('COMPANY PICNIC',0,-338,50,'#fff')})}
  const by=-abs(sin(ph))*16;
  cur([890,700,800,860,640,800+by*.4],6,'#8A4A2A');
  goat({x:500,y:912+by*.6,s:.95,walk:ph*1.1,ears:-.3,head:.1+sin(ph)*.05,chew:0});
  man({who:'milo',x:960,y:915,s:1.02,walk:ph,rot:.13,mood:t>L('l5')+5?'big':'worry',look:[.8,0],hands:[[-60,-150],[158,-236]],hold:[null,()=>at(26,-14,.9,-.13+sin(ph)*.05,()=>cake(0,0,1,{wob:sin(ph)*9,scare:1}))],back:()=>tuba(-80,-190,1.1,-.1+sin(ph)*.03)});
  for(let i=0;i<4;i++){const p=(t*2.2+i/4)%1;alpha((1-p)*.7,()=>ell(880-p*330,905-p*30,16+p*18,13+p*14,'#fff',0))}
 });const h=t<WD('l5','three')-.1?14+t*.3:15+(t-WD('l5','three'))*.12;at(230,190,1,sin(t*20)*.02,()=>clock(0,0,130,h%12))},sfx:D=>[['run',0,.5,D],['ticks',WD('l5','two'),.3],['ding',WD('l5','actually'),.3]]};
// ===== picnic
function park(t){sky('#86CBF0','#E2F3FC',800);clouds(t,[-200,60,-420,-700,-900],8);for(let i=0;i<9;i++)tree(-300+i*330,770+rnd(i)*20,1+rnd(i+3)*.5,i%2?'#6FA85A':'#7DB567');rect(-900,770,4000,900,'#86A55C');ln([-900,770,3100,770],5);
 for(const x of[260,1720]){at(x,880,1,0,()=>{poly([-150,-90,150,-90,190,0,-190,0],'#fff',6);for(let i=0;i<4;i++)poly([-112+i*75,-90,-75+i*75,-90,-95+i*95,0,-142+i*95,0],'#E2483D',0);ell(-40,-60,34,14,'#F2B632',5);rr(30,-104,40,50,6,'#7CC4F0',5)})}}
S.park=park;
S.picnic={draw(t,D){const m2=L('m2'),m3=L('m3'),m4=L('m4'),m5=L('m5');const lift=t>m4+1.1?t-m4-1.1:0;const up=lift>0?lift*lift*150+lift*60:0;
 if(t>=m5-.35){const u=t-m5+.35;sky();clouds(t);C(t,[[m5-.35,960,560,1.5],[E('m5')+.3,960,560,1.45],[E('m5')+1.2,960,520,1],[D,960,500,1]],()=>{const g=u*70;cam(960,540+0,1,0,()=>{});rect(-900,900+g,4000,900,'#86A55C');for(let i=0;i<24;i++)tree(-600+i*140+rnd(i)*60,930+g+rnd(i+7)*160,.34);at(960,940+g,.32,0,()=>{man({who:'boss',x:120,y:120,s:1,mood:'happy',look:[0,-1],hands:[[-100,-104],[150,-330+sin(t*10)*30]]})});
   flyers(t,960,840,{milo:{mood:t>E('m5')?'worry':'shock',look:[0,.9]},goat:{chew:1}})});return}
 C(t,[[0,960,590,1.15],[L('m1')+.3,960,590,1.2],[m2-.2,1130,600,1.3],[m3-.2,1130,600,1.33],[m3+.5,900,520,1.25],[E('m3')-1.0,800,-330,.95],[m4-.6,800,-370,.95],[m4-.2,960,590,1.2],[m4+1.1,960,590,1.2],[m4+2.2,960,300,.95],[D,960,200,.95]],()=>{park(t);
  const bx=760,grab=t>m4+.25;const by=-560-up+sin(t*1.1)*8;const hand=[t>m4?lerp(1050,1010,pr(t,m4,.3)):0,0];
  // tether
  const hx=grab?1012:705,hy=grab?(lift>0?430-up:430):610;
  balloon(grab?lerp(780,1005,pr(t,m4+.5,.6)):780,by-60,1.35);const kx=grab?lerp(780,1005,pr(t,m4+.5,.6)):780;cur([kx,by+145,kx-(grab?0:50),(by+hy)/2+60,hx,hy],8,K);cur([kx,by+145,kx-(grab?0:50),(by+hy)/2+60,hx,hy],3.5,'#D8B47A');
  if(!grab){cur([705,610,690,800,620,905],8);cur([705,610,690,800,620,905],3.5,'#D8B47A')}
  man({who:'boss',x:560,y:905,s:1.05,mood:'big',look:[.8,grab&&lift>0?-.8:0],talk:talk(['BOSS']),hands:grab?[[-110,-104],[120,-260+sin(t*12)*20]]:[[-100,-104],[138,-282]]});
  const my=905-up;const gx=lift>0?1010:1330;
  if(lift<=0){cur([1070,745,1260,930,1430,770],6,'#8A4A2A');goat({x:1500,y:905,s:1,f:-1,chew:1,rot:0})}
  man({who:'milo',x:1040,y:my,s:1,f:lift>0?1:t<m4+.2?-1:1,air:lift>0,shadow:lift<=0,mood:lift>.15?'shock':t>m4?'big':t<L('m1')?'worry':'happy',talk:talk(['M']),look:[lift>0?0:.7,lift>.2?1:0],
   hands:grab?[[-28,-475],[150,-196]]:[[-60,-150],[150,-196]],armsBack:grab?[true,false]:[true,false],
   hold:[null,()=>cake(26,-14,.86,{wob:sin(t*3)*4,scare:t>m3})],back:()=>{if(lift>0)goat({x:-258,y:-332,s:.92,bust:1,shadow:false,wide:lift<.8});tuba(-128,-196,1.12,-.12)}});
  if(t>m2+1.4&&t<m3-.1){tag('TUBA',1330,310,pr(t,WD('m2','tuba')-.1,.3,x=>x),1190,560);tag('GOAT',1540,470,pr(t,WD('m2','goat')-.1,.3,x=>x),1470,610);tag('CAKE',790,350,pr(t,WD('m2','cake')-.1,.3,x=>x),880,560)}
  if(lift>0)puff(1040,905,lift/.6,1.6,'#D8D3C8');
 });},sfx:()=>[['birds',0,.35,18],['pop',WD('m2','tuba')-.1,.4],['pop',WD('m2','goat')-.1,.4],['pop',WD('m2','cake')-.1,.4],['reveal',E('m3')-1.6,.6],['creak',L('m4')+.5,.6],['launch',L('m4')+1.05,.8],['bleat',L('m4')+1.5,.6],['wind',L('m5')-.3,.5,3.5]]};
// ===== sky 2
const msgs=['Could you walk my dog?','Could you lend me 20?','Could you cover Sunday?','Could you fix my printer?','Could you move my piano?','Could you be in our band?','Could you hold this snake?','Could you water my cactus?','Could you be my alibi?'];
const phoneBig=(x,y,s,r,fn)=>at(x,y,s,r,()=>{rr(-250,-430,500,860,54,'#26262C',9);const c=ctx();c.save();c.beginPath();c.roundRect(-222,-396,444,792,30);c.clip();rect(-222,-396,444,792,'#DCEBF5');fn();c.restore();sh(null,6,()=>c.roundRect(-222,-396,444,792,30));rr(-60,-420,120,14,7,'#111',0)});
S.sky2={draw(t,D){const n4=L('n4'),n5=L('n5'),n6=L('n6'),n7=L('n7'),n8=L('n8'),n9=L('n9');
 const ph=pr(t,n5-.4,.5,back)*(1-pr(t,n9-.5,.4));
 sky(t>n9-1?'#74B4DE':'#6CBDEB');clouds(t+90);cam(960,540,1,0,()=>townBelow(t,{drift:-t*3}));
 C(t,[[0,960,500,.92],[L('n2'),960,500,.95],[L('n3')-.5,960,470,1.25],[n4,960,470,1.3],[n4+.8,960,620,1.6],[n5-.4,1000,560,1.4],[n5+.4,800,520,1.12],[n9-.5,800,520,1.12],[n9+1.6,980,350,2.3],[D,980,350,2.5]],()=>{
  if(t<n4)for(let i=0;i<5;i++)bird(-100+i*60+t*70,300+abs(i-2)*34,1,t*8+i);
  const buzz=t>WD('n4','signal')-.1&&t<n5;flyers(t,960,820+wob(t,.8)*10,{milo:{mood:t<L('n2')?'worry':t<n4?'soft':t<n6?'worry':'sad',eyes:t>L('n3')-.3&&t<n4?'closed':0,look:t>n9?[-.1,.7]:t>n4?[.8,.6]:[0,0],lids:t>n9+1?.25:0,front:()=>at(48,-104,.5,.1+(buzz?sin(t*70)*.12:0),()=>phone(0,0,1,0,'#2B2B33',buzz))},goat:{chew:t<n7,look:t>n7?1:0,head:t>n9?.12:sin(t*.6)*.05}})});
 if(ph>0)phoneBig(430,lerp(1600,480,ph),1,-.05,()=>{const last=pr(t,n6-.2,.7);const sc=min(1,pr(t,n5,4.2,x=>x))*2900;for(let i=0;i<46;i++){const y=330-(sc-i*70)+last*0;const Y=y-0;if(Y>-470&&Y<460&&last<1)alpha(1-last,()=>{rr(-200,Y-30,330,56,18,'#fff',4);txt(msgs[i%9],-184,Y-1,24,K,{al:'left',w:600})})}
  rect(-222,-396,444,86,'#2C3E66');txt(last>.5?'June':'47 messages',0,-346,40,'#fff');
  if(last>.9&&t<n7-.1)for(let i=0;i<3;i++)ell(-170+i*34,-236-max(0,sin(t*7-i))*12,10,10,'#8FA0AE',0);if(last>.4){const words=e.TL.lines.n7.words,lines=[["Hey. It's four."],["We're going to start."],["Don't worry about it."],["I know you're busy."]];const st=[0,3,7,11];lines.forEach((l,i)=>{const a=words[st[i]][1]-e.TL.scenes.find(s=>s.name=='sky2').t0,p=pr(t,a-.1,.25,back);if(t>a-.1){const w=tw(l[0],32,600)+48;at(-200,-240+i*92,p,0,()=>{rr(0,-34,w,68,24,'#FFE3CC',4.5);txt(l[0],24,1,32,K,{al:'left',w:600})})}});if(t>n7+.2)txt('4:02',-196,140,24,'#7a8794',{al:'left'})}
 });
 if(t>WD('n8','angry')-.2&&t<n9-.4){[['angry','>:('],['question','?']].forEach(([w,s],i)=>{const p=pr(t,WD('n8',w)-.1,.3,back);if(p>0)at(1620,430+i*160,p,0,()=>{ell(0,0,56,56,'#fff',6);if(i)txt('?',0,4,80,K);else{ell(0,0,46,46,'#F07A5A',0);ln([-26,-22,-8,-12],6);ln([26,-22,8,-12],6);ell(-15,-4,5,6,K,0);ell(15,-4,5,6,K,0);cur([-16,24,0,10,16,24],6)}ln([-66,58,66,-58],13,'#fff');ln([-66,58,66,-58],8,'#E2483D')})})}
 cloud(1860,1060,1.7,.9)},
 sfx:()=>[['wind',0,.4,43],['buzz',WD('n4','signal')-.1,.7],['buzz',WD('n4','signal')+.6,.7],...Array.from({length:14},(_,i)=>['blip',L('n5')+i*.3,.25]),['ding',L('n7')-.15,.35],['wood',WD('n8','angry')-.1,.4],['wood',WD('n8','question')-.1,.4]]};
// ===== looking down + the real math
S.look={draw(t,D){const o2=L('o2'),o3=L('o3'),o4=L('o4');
 if(t<o2-.1){C(t,[[0,960,540,1],[WD('o1','bakery'),960,540,1.25],[WD('o1','ribbon'),960,560,1.7],[WD('o1','empty')-.2,960,590,2],[WD('o1','empty')+1,1068,640,4.4],[o2,1068,640,4.7]],()=>{rect(-400,-400,2800,2000,'#A5BF7C');rect(-400,470,2800,230,'#8C919E');for(let i=0;i<20;i++)rr(-380+i*150,580,80,8,2,'#EDE9DC',0);rect(-400,700,2800,18,'#D8D3C8');rect(-400,452,2800,18,'#D8D3C8');
   for(let i=0;i<14;i++){const x=-300+i*200;if(abs(x-960)<190)continue;rr(x,180+rnd(i)*30,160,220,4,['#D9694F','#C2925F','#7E8CA8','#E0A458'][i%4],5);ln([x+80,180+rnd(i)*30,x+80,400],4);rr(x,770,160,200,4,['#7E8CA8','#D9694F','#E0A458','#B5573A'][i%4],5);ln([x,870,x+160,870],4)}
   for(let i=0;i<18;i++)ell(-300+i*150,440+(i%2)*280,26,26,'#5E9150',4);
   rr(800,170,320,250,6,'#EE7B3C',6);txt("JUNE'S",960,300,64,'#fff',{st:12});
   // crowd from above, in front of the shop
   const cl=['#5A3A22','#C2502E','#E0B050','#2B2B33','#C9CDD6','#3A2A20','#C8963E'];for(let i=0;i<13;i++){const x=790+(i%7)*42+(i>6?20:0),y=622+floor(i/7)*30;chairTop(x,y);ell(x,y,13,12,cl[i%7],3)}
   chairTop(1064,652,1);
   ln([850,500,1070,500],6,'#E2483D');ell(960,500,9,9,'#E2483D',3);ell(960,474,15,14,'#6B3F2A',3);ell(952,466,7,7,'#6B3F2A',3);
   if(t>WD('o1','empty')-.1){glow(1064,652,60,'#FFE07A',.9*pr(t,WD('o1','empty'),.5))}
  });
  if(t<WD('o1','ribbon')){cloud(300-t*30,240,1.8,.8);cloud(1600+t*30,900,2,.8)}return}
 if(t<o3-.2){sky('#5AA3CF','#CFE6F2');clouds(t+20);C(t,[[o2-.1,980,350,2.1],[o3,980,350,2.4]],()=>flyers(t,960,820,{milo:{mood:'sad',look:[0,.6],lids:.2},goat:{head:.1,look:1}}));return}
 if(t<o4-.3){rect(0,0,W,H,'#1D2A4A');burst(960,540,1400,['#1D2A4A','#21304F'],0,12);
  const it=[['eleven',330,()=>{cat(-60,60,1.1,CATS[0]);cat(60,64,1.1,CATS[3])}],['nine',790,()=>{phone(-50,0,1.1,-.2,'#E2483D',1);phone(50,6,1.1,.2,'#2F7FD8',1)}],['man',1250,()=>{const c=ctx();man({who:'lad',x:0,y:200,s:.62,shadow:false,hands:[[-92,-104],[150,-300+sin(t*10)*30]]})}]];
  const jn=WD('o3','june'),all=pr(t,jn-.5,.5);cam(lerp(790,960,all),540,lerp(1.1,1,all),0,()=>{it.forEach(([w,x,fn])=>{const a=WD('o3',w)-.1,p=pr(t,a,.3,back);if(t>a)at(x,430,p,0,()=>{rr(-190,-200,380,400,24,'#F4EBDD',7);const c=ctx();c.save();c.beginPath();c.roundRect(-186,-196,372,392,22);c.clip();fn();c.restore();const q=clamp((t-a-.55)/.18);if(q>0)yes(0,240,lerp(2,1.2,q),-.05)})});
   const p=pr(t,jn-.25,.35,back);if(t>jn-.25)at(1690,430,p,0,()=>{rr(-190,-200,380,400,24,'#FFE3CC',9);const c=ctx();c.save();c.beginPath();c.roundRect(-186,-196,372,392,22);c.clip();man({who:'june',x:0,y:230,s:.85,shadow:false,mood:'soft'});c.restore();const a=WD('o3','same');const q=clamp((t-a)/.18);if(q>0)yes(0,240,lerp(2,1.2,q),-.05)})});return}
 // the queue
 rect(0,0,W,H,'#E8DCC8');rect(0,820,W,300,'#CDBB9E');ln([0,820,W,820],6);C(t,[[o4-.3,560,560,1.35],[WD('o4','people')-.2,560,560,1.35],[WD('o4','standing')+.3,1420,580,1.5],[D,1500,590,1.75]],()=>{rect(-300,820,3000,500,'#CDBB9E');ln([-300,820,2700,820],6);
  at(170,820,1,0,()=>{rr(-150,-470,300,470,8,'#2AA596',7);rr(-110,-330,220,190,8,'#FFF6D8',6);const c=ctx();c.save();c.beginPath();c.rect(-107,-327,214,184);c.clip();man({who:'milo',x:0,y:20,s:.72,shadow:false,mood:'tired',look:[.8,0]});c.restore();rr(-130,-150,260,24,5,'#C98B5A',6);rr(-150,-450,300,84,8,'#1D2A4A',6);txt('ASK MILO',0,-406,54,'#FFE07A')});
  const w=['boss','gary','bar','pet2','lad','band','farm','groom','teach','g0'];w.forEach((q,i)=>man({who:q,x:410+i*112,y:900+(i%2)*14,s:.62,f:-1,mood:i%3?'flat':'happy',look:[.7,0],seed:i*2.7}));
  man({who:'june',x:1590,y:910,s:.72,f:-1,mood:'soft',look:[.5,-.1],hands:[[-92,-104],[112,-150]],hold:[null,()=>at(30,86,.7,0,()=>chair(0,40,1))]});
 });},sfx:()=>[['wind',0,.35,8],['pop',WD('o3','eleven')-.1,.4],['stamp',WD('o3','eleven')+.5,.6],['pop',WD('o3','nine')-.1,.4],['stamp',WD('o3','nine')+.5,.6],['pop',WD('o3','man')-.1,.4],['stamp',WD('o3','man')+.5,.6],['pop',WD('o3','june')-.25,.4],['stamp',WD('o3','same')+.05,.8]]};
const chairTop=(x,y,g)=>{rr(x-15,y-13,30,28,5,g?'#FFC53D':'#D98E3F',3);rr(x-16,y+12,32,7,3,g?'#E9A020':'#B5703A',3)};
// ===== NO
S.no={draw(t,D){const p1=L('p1'),p3=L('p3'),p4=L('p4'),p5=L('p5'),p6=L('p6'),p7=L('p7'),p8=L('p8'),p9=L('p9'),p10=L('p10'),p11=L('p11'),p12=L('p12'),p13=L('p13'),p14=L('p14');
 const g=WD('p14','gary');
 if(t>=g-.35){const u=t-g+.35;rect(0,0,W,H,grad(0,H,'#FFD98A','#FFF6D8'));burst(960,480,1600,['#FFE9A8','#FFF3CC'],t*.15,16);glow(960,430,620,'#FFFFFF',.9);at(0,lerp(500,0,pr(u,0,.9,out)),1,0,()=>{man({who:'gary',x:960,y:930,s:1.5,mood:'meh',look:[0,0],turn:0,shadow:false,hands:[[-92,-104],[128,-230]],hold:[null,()=>at(8,-18,1,0,()=>A.sandwich(1))]});const c=ctx();sh(null,16,()=>c.ellipse(960,190,120,26,0,0,PI*2));sh(null,8,()=>c.ellipse(960,190,120,26,0,0,PI*2),'#FFC53D')});for(let i=0;i<7;i++)cloud(140+i*280,900+((i*37)%60),2,1);return}
 const z=t>=p8&&t<p9-.7,strain=t>p5&&t<p8,froz=t>p8&&t<p10-1;
 const T2=froz?p8:t;sky();clouds(T2+60);const shake=z?Math.exp(-(t-p8)*2.2)*26:strain?((t>p7?6:3)):0;
 at(sin(t*77)*shake,cos(t*91)*shake,1,0,()=>{cam(960,540,1,0,()=>townBelow(T2,{drift:-T2*3}));
 const c2=[[0,960,500,1],[p1+1,960,500,1.1],[L('p2')-.1,980,360,1.7],[p3,980,350,2.2],[p4-.1,980,350,2.3],[p4,980,350,2.3],[p5,980,350,2.4],[p6-.1,900,340,2.2],[p6+.5,820,320,2.2],[p7,840,330,2.3],[p8-.02,960,350,2.9],[p8+.12,960,520,.95],[p9-.6,960,520,.98],[p9,960,500,1.15],[p10,970,400,1.6],[p12-.1,970,390,1.7],[p13,970,380,1.6],[D,970,370,2]];
 C(t,c2,()=>{for(let i=0;i<4;i++)bird(300+i*70+(T2-0)*10,360+abs(i-1.5)*40,1,froz?1.2:t*8+i);
  let mood='worry';if(t>L('p2')+.6)mood={k:.3,o:.25,br:4};if(t>p3)mood='worry';if(strain)mood='strain';if(z)mood={k:-.1,o:1.1,ba:-.2,br:6};if(t>=p9-.7)mood={k:-.1,br:12,o:.12};if(t>p10+1)mood='flat';if(t>E('p11'))mood='soft';if(t>p13)mood='happy';
  const NN=(x,y)=>{const j=sin(t*50)*3;poly([x-34,y-8+j,x-17,y+6-j,x,y-8+j,x+17,y+6-j,x+34,y-8+j],null,7,false)};
  const nod=t>p6?pr(t,p6,.6,back):0;
  flyers(froz?p8:t,960,820+(froz?0:wob(t,.8)*8),{sway:froz?0:1,milo:{mood,talk:z?0:talk(['M']),mouth:strain&&t<p8?NN:null,red:strain?.15+.5*pr(t,p5,p8-p5):0,look:t>p4&&t<p5?[-.3,.9]:t>p9-.5&&t<p10-.2?[sin((t-p9)*3.4),-.9+pr(t,p9+1,.6)*1.6]:t<L('p2')?[.6,.5]:[0,0],lids:0,sq:z?-.06*Math.exp(-(t-p8)*4):0,front:()=>at(64,-120,1,.08,()=>{const on=talk(['BR'])>.03;rr(-24,-44,48,80,8,'#3B4A3A',5);ln([-12,-44,-16,-90],7);ell(0,-20,13,13,on?'#7FE08F':'#22322D',4);for(let k=0;k<3;k++)ln([-13,4+k*10,13,4+k*10],4)})},goat:{chew:t<p6,head:.02+nod*.32*(1-pr(t,p8+.1,.4)),wide:t>p6&&t<p9,look:nod?1:0,mouth:t>p6+.5&&t<p8?.5+.5*sin(t*13):0}});
  // the word trying to come out
  const lt=(s,a,b,col)=>{if(t>a&&t<b){const p=pr(t,a,.2,back);txt(s,1130,285,s.length>1?72:112,col,{st:16,s:p,r:sin(t*30)*.05})}};lt('Y',p3,p4-.4,'#3FB35A');lt('N',p5,p6-.5,'#E2483D');lt('NNN',p7,p8,'#E2483D');
 });
 // boss on the radio
 const br=(a,b)=>pr(t,a-.1,.3,back)*(1-pr(t,b,.25));const bp=max(br(p1,E('p1')+.4),br(p10,E('p10')+.35),br(p12,E('p12')+.5));if(bp>.01)at(1570,430,bp,0,()=>{const c=ctx();poly([-180,60,-310,150,-110,165],'#151515',0);ell(0,0,206,206,'#86A55C',9);c.save();c.beginPath();c.arc(0,0,201,0,PI*2);c.clip();rect(-210,-210,420,240,'#A9DBF3');man({who:'boss',x:0,y:310,s:1.05,shadow:false,mood:t>p12&&t<p12+.7?'flat':'big',talk:talk(['BR']),look:[-.4,-.5],hands:[[-96,-150],[104,-264]],hold:[null,()=>{rr(-18,-46,36,66,7,'#3B4A3A',5);ln([-8,-46,-10,-86],6)}]});c.restore();});
 if(z){const u=t-p8,p=clamp(u/.12);alpha(max(0,.8-u*3),()=>rect(0,0,W,H,'#fff'));const q=lerp(.25,1,out(p))+u*.02,o=1-pr(t,p9-1.1,.4);alpha(o,()=>at(960,500,q,-.05,()=>{txt('NO.',22,28,640,K,{st:70});txt('NO.',0,0,640,'#E2483D',{st:60});txt('NO.',0,0,640,'#E2483D',{st:24,sc:'#fff'});txt('NO.',0,0,640,'#E2483D')}))}
 if(t>=WD('p11','no',1)-.02&&t<p12-.3)txt('NO',1200,240,150,'#E2483D',{st:26,s:pr(t,WD('p11','no',1),.2,back)*(1-pr(t,p12-.6,.25)),r:-.08});
 });},sfx:()=>[['wind',0,.35,20],['radio',L('p1')-.25,.5],['strain',L('p5'),.35],['bleat',L('p6')+1.6,.5],['strain',L('p7'),.45],['nohit',L('p8')-.02,1],['crickets',L('p8')+1.5,.35,3.4],['radio',L('p10')-.25,.5],['stamp',WD('p11','no',1),.6],['radio',L('p12')-.25,.5],['radio',E('p12')+.2,.35],['choir',WD('p14','gary')-.35,.7]]};
// ===== handle
S.handle={draw(t,D){const q1=L('q1'),q2=L('q2'),pl=E('q2')+.75;const dn=t>pl?(t-pl):0;sky();clouds(t+30,[180,330,120,450,560],8);if(dn>0)for(let i=0;i<14;i++){const x=rnd(i)*W,p=(t*2.2+rnd(i+9))%1;ln([x,H+100-p*1400,x,H+260-p*1400],6,'rgba(255,255,255,.7)')}
 cam(960,540-dn*30,1+dn*.05,0,()=>townBelow(t,{drift:-t*3}));
 C(t,[[0,960,460,1.2],[WD('q1','right')-.3,960,420,1.25],[WD('q1','red')-.3,1130,238,2.5],[q2,1130,238,2.7],[E('q2')-1.6,1010,290,1.75],[pl-.1,1010,290,1.8],[pl+.3,960,500,1]],()=>{const hs=1.05;const reach=pr(t,E('q2')+.1,.55);const pull=pr(t,pl,.2);
  flyers(t,960,820+(dn>0?sin(t*26)*7:0)+dn*dn*6,{hs:pull>0&&dn<9?hs:hs,hx:0,sag:dn>0?min(1,dn*.5):0,sway:dn>0?3:1,goat:{chew:dn<=0,wide:dn>0,mouth:dn>0?.8:0,ears:dn>0?.7:0},milo:{mood:dn>0?'shock':t>q2?'flat':'happy',lids:t>q2+1.2&&t<E('q2')?.4:0,look:t>q1?(dn>0?[0,.8]:t>q2+2.2&&t<E('q2')?[0,0]:[.35,-1]):[0,0],hands:reach>0?[[-8,-522],[lerp(150,119,reach),lerp(-196,-560,reach)+pull*24]]:undefined??[[-8,-522],[150,-196]],hold:reach>0?null:[null,()=>cake(26,-14,.86,{wob:sin(t*2.2)*5,scare:1})],onHead:reach>0?()=>cake(10,-466,.8,{wob:sin(t*9)*5,scare:1}):null}})
 });if(dn>0){puff(960,-20,(dn%.5)/.5,1.5,'#fff',10)}},sfx:()=>[['wind',0,.35,12],['ding',WD('q1','red')-.1,.45],['wood',E('q2')+.1,.3],['click',E('q2')+.75,.8],['hiss',E('q2')+.85,.7,3],['bleat2',E('q2')+1.4,.7],['slidedown',E('q2')+1,.4]]};
// ===== landing
const wreck=(t)=>{ // balloon cloth draped over the bakery
 at(960,300,1,0,()=>{const w=sin(t*1.2)*6;sh('#E2483D',8,()=>{const c=ctx();c.moveTo(-440,60);c.bezierCurveTo(-420,-110+w,-250,-130,-150,-70);c.bezierCurveTo(-40,-170-w,170,-160,240,-60);c.bezierCurveTo(330,-120,470,-20,430,110);c.quadraticCurveTo(400,190+w,350,120);c.quadraticCurveTo(280,60,200,130);c.quadraticCurveTo(120,180,40,110);c.quadraticCurveTo(-60,60,-140,130);c.quadraticCurveTo(-240,190,-300,120);c.quadraticCurveTo(-400,190-w,-440,60)});
 for(const[a,b]of[[-330,-250],[-90,0],[170,260]])sh('#FFF3DC',5,()=>{const c=ctx();c.moveTo(a,-90+(a<-200?-10:-6));c.quadraticCurveTo(a-30,10,a-20,108);c.lineTo(b-10,104);c.quadraticCurveTo(b-14,0,b,-92);c.closePath()})})};
const evening=(t,o={})=>{bakery(t,{m:'eve',crushed:1,sign:'OPEN'});wreck(t);if(o.stack!==false)at(1690,905,1,0,()=>{for(let i=4;i>=0;i--)chair(i*7,-i*42,.95)});ln([350,905,360,740],8,'#8A5A33');cur([360,745,395,870,372,905],8,'#E2483D')};
S.land={draw(t,D){const r1=L('r1'),imp=2.35;
 if(t<r1-.1){const f=clamp(t/imp);const sk=t>imp?Math.exp(-(t-imp)*4)*34:0;at(sin(t*80)*sk,cos(t*70)*sk,1,0,()=>C(t,[[0,960,520,.95],[r1,960,540,1]],()=>{bakery(t,{m:'eve',crushed:t>imp});if(t<imp){const y=lerp(-500,700,inn(f)*.35+f*.65);at(0,0,1,0,()=>flyers(t*2.5,lerp(1200,960,f),y,{sag:1,sway:4,goat:{wide:1,mouth:1,ears:.7},milo:{mood:'shock',look:[0,.9]}}))}else wreck(t);
   puff(960,420,(t-imp)/.9,3.4,'#F3E6D2',14);puff(700,560,(t-imp-.1)/.9,2,'#F3E6D2',10);puff(1240,560,(t-imp-.12)/.9,2,'#F3E6D2',10)}));return}
 C(t,[[r1-.1,960,540,1],[L('r2'),960,560,1.08],[WD('r2','except')-.2,1100,620,1.2],[WD('r2','except')+.9,560,680,1.9],[L('r3')-.35,560,680,1.95],[L('r3')-.3,940,640,1.45],[D,940,650,1.65]],()=>{evening(t);const c=e.clamp;
  chair(430,905,1.05,'#D98E3F');at(430,715,1,-.04,()=>{rr(-58,-30,116,60,8,'#fff',5);txt('MILO',0,3,40,'#EE7B3C')});
  const pop=pr(t,r1+1.6,.5,back);const seen=t>L('r2')+2.6;
  man({who:'june',x:710,y:905,s:1,f:1,mood:t<L('r2')?'shock':t>L('r8')?'smug':'flat',look:[.7,t>L('r7')-.2?-.05:0],talk:talk(['J']),hands:t>L('r2')?[[-60,-140],[58,-134]]:null});
  const gx=1470,appear=pr(t,r1+1.4,.5,back);
  if(appear>0){goat({x:gx,y:905+(1-appear)*0,s:.95*appear,f:-1,chew:1,food:(x,y)=>cur([x-6,y+4,x+10,y+30,x+26+sin(t*7)*4,y+44],8,'#E2483D')});
   man({who:'milo',x:1090,y:905,s:appear,f:-1,mood:t>L('r8')?'worry':'worry',talk:talk(['M']),look:[t>L('r7')+.8&&t<L('r8')+.6?-.2:.6,t>L('r7')+.7&&t<L('r8')?-.6:0],hands:[[-92,-104],[-196,-206]].reverse().map((h,i)=>i?[92,-104]:h),hold:[()=>cake(0,-14,.72,{scare:1,wob:14,r:.06}),null],onHead:()=>{at(30,-468,1,.3,()=>{poly([-44,0,-30,-26,0,-14,26,-34,44,2],'#E2483D',5)})}})}
 });},sfx:()=>[['falling',0,.6],['crash',2.35,1],['bleat',3.0,.5],['pop',L('r1')+1.4,.4],['crickets',L('r3')-.3,.18,10],['bleat',L('r5')+.95,.4]]};
// ===== the talk
S.talk={draw(t,D){const s2=L('s2'),s3=L('s3'),s4=L('s4'),s5=L('s5'),s6=L('s6'),s7=L('s7');
 C(t,[[0,920,620,1.6],[s2,1060,640,1.95],[s3-.1,1040,620,1.85],[s3+.3,940,500,1.25],[s4-.2,940,500,1.28],[s4,790,630,1.95],[s5+1.2,790,630,2.05],[s6-.05,1090,630,2.2],[s7-.1,1090,630,2.2],[s7,920,520,1.3],[D,920,520,1.35]],()=>{evening(t);
  man({who:'june',x:740,y:905,s:1,mood:t>s4?'soft':t>s2+2?'worry':'flat',look:[.7,0],talk:talk(['J']),tilt:t>s4?.06:0,hands:t>s5-.1?[[-92,-104],[106,-170]]:[[-60,-140],[58,-134]]});
  goat({x:1360,y:905,s:.95,f:-1,chew:1,look:0});cake(1240,905,.72,{scare:0,wob:12,r:.05});
  man({who:'milo',x:1090,y:905,s:1,f:-1,mood:t>s6-.1?'shock':t>s3?'soft':'sad',look:t>s6-.1?[.7,0]:t>s3&&t<s4?[.2,-.6]:[.3,.55],talk:talk(['M']),hands:t>s2&&t<s4?[[-60,-140],[70,-150+sin(t*4)*8]]:null});
  // memory bubble
  const p=pr(t,s3+1,.4,back)*(1-pr(t,s4-.3,.25)),p2=pr(t,s7-.05,.35,back);
  const kid=(sm)=>at(0,120,.42,0,()=>{rect(-560,-20,1120,10,'#B7C77A');man({who:'miloK',x:-170,y:0,s:1.3,shadow:false,mood:sm?'big':'shock',look:sm?[.7,0]:[.4,.9],hands:[[-92,-104],[120,-200]],holdUnder:[0,1],hold:[null,sm?()=>at(0,-32,1.15,0,()=>cone()):null]});man({who:'juneK',x:190,y:0,s:1.3,f:-1,shadow:false,mood:sm?'big':'cry',tears:!sm,eyes:sm?'joy':0});if(!sm){const f=clamp((t-WD('s7','dropped'))/.4);if(f<1)at(-10,-190+f*f*170,1.4,f*2.6,()=>cone());else{sh('#F9B8CB',5,()=>{const c=ctx();c.ellipse(0,-6,80,20,0,0,PI*2)});at(0,-34,1.4,PI,()=>poly([-15,-4,15,-4,0,50],'#E0A458',4.5))}}});
  thought(930,250,330,190,p,130,190,()=>kid(true));if(p2>0)thought(930,250,330,190,p2,-150,190,()=>kid(false));
 });},sfx:()=>[['crickets',0,.18,25],['pop',L('s3')+1,.4],['bleat2',L('s2')+.0,.001],['record',L('s5')-.45,.4],['pop',L('s7')-.05,.4],['splat',WD('s7','dropped')+.4,.8]]};
// ===== what really happened
S.memory={draw(t,D){const t1=L('t1'),t2=L('t2'),t3=L('t3'),t4=L('t4'),t5=L('t5');const hit=WD('t2','hit'),cry=WD('t2','burst'),sit=WD('t3','sat')-.1;const h=12.4+1.1*pr(t,t4-.1,3,x=>x);
 C(t,[[0,860,620,1.3],[t2-.4,820,640,1.5],[hit+.1,850,680,1.8],[cry-.1,900,620,1.6],[WD('t2','and',0),880,620,1.5],[WD('t2','milo')-.1,700,620,1.8],[t3,760,620,1.6],[sit+1,860,640,1.45],[t4,860,640,1.4],[t4+1.4,900,560,1],[t5-1.6,880,640,1.6],[t5,870,650,1.95],[D,870,650,2.2]],()=>{play(t,{h,swing:.05,sky:e.now()?'#F8D9A0':''});const drop=clamp((t-hit+.35)/.35),sitP=pr(t,sit,.5),jsit=pr(t,cry+.3,.5);
  const lx=700,jx=1010;const cx=868;
  if(drop>=1){sh('#F9B8CB',5,()=>{const c=ctx();c.ellipse(cx,884,62+pr(t,hit,6)*20,14,0,0,PI*2)});if(t<sit+.3)at(cx+4,860,1.3,PI+.3,()=>poly([-15,-4,15,-4,0,50],'#E0A458',4.5));puff(cx,880,(t-hit)/.4,.6,'#F9B8CB',6)}
  const mS=t>sit,mx=mS?lerp(lx,800,sitP):lx;
  const pan=t>WD('t2','milo')-.2&&t<t3;const near=t>t5-.2;
  man({who:'juneK',x:jx,y:870,s:1.02,f:-1,sit:t>cry+.5?'floor':null,mood:near?'big':t>t4+2?'sad':t>cry?'cry':t>hit?'shock':'happy',eyes:t>t5+.9?'joy':0,tears:t>cry&&t<t4+.6,red:t>cry&&t<t4?.12:0,look:near||t>WD('t4','looked')?[.7,0]:[.2,.6],tilt:near?.08:0,hands:t>cry&&t<t4?[[-46,-292],[46,-292]].map(([a,b],i)=>[a*1.7,b+16]):null,armsBack:[false,false],mid:null});
  if(t>=hit&&t<hit+0)0;
  man({who:'miloK',x:mx,y:870,s:1.02,sit:mS?'floor':null,rot:0,mood:near?'soft':mS?'worry':pan?'shock':t>hit-.1?'shock':'happy',look:mS?(t>t4?[.6,.1]:[.4,.5]):pan?[sin(t*7),.2]:[.4,.8],hands:pan?[[-120,-210+sin(t*16)*30],[120,-210-sin(t*16)*30]]:mS?[[-60,-110],[60,-110]]:t<hit-.35?[[-92,-104],[120,-200]]:[[-92,-104],[120,-190]],hold:[null,t<hit-.35?()=>at(0,-32,1.15,0,()=>cone({lean:.1+.2*pr(t,t2-.6,.8),dx:pr(t,t2-.6,.8)*8})):null],holdUnder:[0,1],top:mS||t>hit?()=>{}:null});
  if(t>hit){const fx=mS?mx+128:mx+36;alpha(1,()=>{ell(fx+6,mS?848:858,16,8,'#F9B8CB',4);ell(fx+26,mS?854:852,7,5,'#F9B8CB',3)})}
  if(drop>0&&drop<1)at(lerp(790,cx,drop),lerp(690,850,drop*drop),1.15,drop*3,()=>cone());
  if(near)glow(900,640,420,'#FFE9A8',.16*pr(t,t5,1));spark(1010,600,(t-t5-1)/.8,1.5);
 });
 // aged photo edge
 alpha(.5*(1-pr(t,t5,1)),()=>{const c=ctx(),g=c.createRadialGradient(960,540,520,960,540,1150);g.addColorStop(0,'rgba(120,70,20,0)');g.addColorStop(1,'rgba(120,70,20,.75)');c.fillStyle=g;c.fillRect(0,0,W,H)})},
 sfx:()=>[['birds',0,.25,25],['slip',WD('t2','hit')-.35,.4],['splat',WD('t2','hit'),.8],['cry',WD('t2','burst'),.35],['ticks',L('t4')+.3,.25],['ding',L('t5')+1,.5]]};
S.stay={draw(t,D){const u2=L('u2');
 if(t<u2-.4){C(t,[[0,840,640,1.7],[u2,830,640,2]],()=>{evening(t);man({who:'june',x:720,y:905,s:1,mood:t>WD('u1','it',1)?'soft':'big',eyes:t>E('u1')?'joy':0,look:[.7,0],talk:talk(['J']),tilt:.05,hands:[[-92,-104],[t>WD('u1','idiot')-.2&&t<WD('u1','idiot')+.9?200+sin((t-WD('u1','idiot'))*9)*18:120,-200]]});goat({x:1330,y:905,s:.95,f:-1,chew:1});
   man({who:'milo',x:1000,y:905,s:1,f:-1,mood:t>WD('u1','stayed')?{k:.7,ba:.3,br:5}:'worry',look:[.6,0],tears:0,red:t>WD('u1','stayed')?.12:0});if(t>WD('u1','stayed')-.1)for(const x of[-1]){ell(962,615+min(40,(t-WD('u1','stayed'))*22),7,9,'#7CC4F0',3)}});return}
 rect(0,0,W,H,'#8A6A4F');for(let i=0;i<10;i++)rect(0,i*120,W,5,'#7D5F46');const j=pr(t,WD('u2','half')-.5,.7,back),dim=pr(t,WD('u2','half')+.3,.8);C(t,[[u2-.4,960,540,1.05],[D,960,540,1.15]],()=>{
  const half=(s)=>{const c=ctx();c.save();c.beginPath();const z=[];for(let i=0;i<=10;i++)z.push([(i%2?14:-14),-330+i*66]);if(s<0){c.moveTo(-520,-330);z.forEach(p=>c.lineTo(p[0],p[1]));c.lineTo(-520,330)}else{c.moveTo(520,-330);z.forEach(p=>c.lineTo(p[0],p[1]));c.lineTo(520,330)}c.closePath();c.fillStyle='#FFFDF5';c.fill();c.lineWidth=7;c.strokeStyle=K;c.stroke();c.clip();
   rect(s<0?-490:0,-300,490,520,'#FCE8C2');rect(s<0?-490:0,100,490,120,'#D9C79A');
   if(s<0){man({who:'miloK',x:-330,y:190,s:.95,shadow:false,mood:'big',look:[.7,0],hands:[[-92,-104],[120,-200]],holdUnder:[0,1],hold:[null,()=>at(0,-32,1.15,0,()=>cone())]});man({who:'juneK',x:-110,y:190,s:.95,f:-1,shadow:false,mood:'happy'});yes(-250,-230,1.05,-.05);txt('what he kept',-250,272,40,K,{w:600})}
   else{man({who:'miloK',x:130,y:190,s:.95,shadow:false,sit:'floor',mood:'soft',look:[.7,0]});man({who:'juneK',x:390,y:190,s:.95,f:-1,shadow:false,sit:'floor',mood:'big',eyes:'joy'});sh('#F9B8CB',5,()=>ctx().ellipse(262,190,44,10,0,0,PI*2));txt('what he lost',250,272,40,K,{w:600})}c.restore()};
  at(960-lerp(260,2,j)*1,480,1,lerp(-.06,-.015,j),()=>half(-1));if(j>0)at(lerp(2100,962,j),480,1,lerp(.4,-.015,j),()=>half(1));if(dim>0)glow(1210,440,420,'#FFE07A',.35*dim)});},sfx:()=>[['bump',WD('u1','idiot')-.1,.4],['paper',L('u2')-.4,.5],['paper',WD('u2','half')-.5,.5],['ding',WD('u2','half')+.2,.5]]};
// ===== wedding
S.deliver={draw(t,D){const bi=WD('v1','bite');C(t,[[0,960,560,1.02],[WD('v1','hour'),960,580,1.12],[WD('v1','one')-.2,960,580,1.2],[bi-.1,1060,760,1.9],[bi+1.1,1060,760,2],[WD('v1','nobody')-.1,960,560,1.05],[D,960,560,1.1]],()=>{rect(-300,-300,2600,1300,'#FBEAF0');for(let k=0;k<4;k++){cur([-200+k*580,60,90+k*580,230,380+k*580,60],16,'#F9B8CB');for(let i=0;i<3;i++)ell(-200+k*580+i*0,60,26,26,'#fff',4)}rect(-300,830,2600,500,'#D9C2A0');ln([-300,830,2300,830],6);for(let i=0;i<16;i++){const p=(t*.12+rnd(i))%1;at(rnd(i+30)*W,p*900-40,1,p*9+i,()=>rr(-8,-5,16,10,2,['#F2B632','#E2483D','#7CC4F0','#3FB35A'][i%4],0))}
  const ch=t>WD('v1','nobody')-.1;man({who:'bride',x:560,y:900,s:.98,mood:'big',eyes:ch?'joy':0,look:[.7,0],hands:ch?[[-110,-290],[110,-290]]:null});man({who:'groom',x:350,y:905,s:.98,mood:'big',eyes:ch?'joy':0,look:[.7,0],hands:ch?[[-110,-290],[110,-290]]:null});
  man({who:'milo',x:1340,y:900,s:.98,f:-1,mood:ch?'big':'worry',look:[.7,0],eyes:0});man({who:'june',x:1570,y:905,s:.98,f:-1,mood:'big',look:[.7,0]});
  at(960,960,1,0,()=>{poly([-200,-190,200,-190,230,0,-230,0],'#fff',7);cur([-200,-190,0,-140,200,-190],5,'#DDE3EE')});const b=t>WD('v1','goat')-1.2;cake(960,768,1.7,{bite:1,bg:'#FBEAF0',wob:10,r:.02});
  at(1130,968,1,0,()=>goat({x:60,y:0,s:.86,f:-1,chew:1,food:(x,y)=>ell(x-8,y-2,10,7,'#F9B8CB',4)}));
 });},sfx:()=>[['bells',.1,.5],['ding',WD('v1','one'),.3],['munch',WD('v1','bite')-.1,.5],['cheer',WD('v1','nobody')-.1,.5]]};
// ===== Monday
S.monday={draw(t,D){C(t,[[0,960,580,1.1],[L('w2'),980,590,1.3],[L('w3'),900,590,1.4],[D,960,590,1.3]],()=>{A.hallSet(t,{open:1});for(let i=0;i<5;i++)cat([1140,1480,1560,1080,1620][i],[870,880,930,950,890][i],.95,CATS[i],{f:i%2?1:-1,lx:-1});man({who:'pim',x:1310,y:860,s:.98,f:-1,mood:t>L('w4')-.1?'big':t>L('w3')&&t<L('w4')-.4?'flat':'happy',eyes:t>L('w4')+.3?'joy':0,talk:talk(['PIM']),look:[.7,0],hands:t>L('w4')?[[-60,-190],[60,-190]]:null});
  const nx=lerp(500,770,pr(t,.6,1.6));man({who:'milo',x:nx,y:875,s:1,walk:t>.6&&t<2.2?t*9:null,mood:t>L('w3')-.2&&t<E('w3')?'soft':t>E('w3')?(t<L('w4')+.4?'worry':'big'):'happy',look:[.7,0],talk:talk(['M']),hands:t>L('w3')&&t<E('w3')?[[-92,-104],[118,-236]]:null});
  // the word on a leash
  if(t<L('w2')+.3){const wx=nx-240;at(nx-240,850,max(.01,1-pr(t,L('w2')-.1,.35)),0,()=>at(240-nx,-850,1,0,()=>{cur([nx-70,760,nx-140,840,wx+70,830],6,'#8A4A2A');at(wx,850-abs(sin(t*9))*14,1,0,()=>{txt('NO',0,-34,130,'#E2483D',{st:20});for(const s of[-1,1])ln([s*40,14,s*40+sin(t*9+s)*12,36],10);ell(-46,-40,6,8,'#fff',2)})}))}
  if(t>WD('w3','thursday')-.2){at(1010,380,pr(t,WD('w3','thursday')-.2,.3,back)*(1-pr(t,D-.5,.3)),.03,()=>{rr(-90,-90,180,180,12,'#fff',6);rr(-90,-90,180,52,12,'#2AA596',6);txt('THU',0,-62,38,'#fff');cat(0,74,.72,CATS[0])})}
 });},sfx:()=>[['steps',.6,.3],['pop',WD('w3','thursday')-.2,.4],['meow',L('w4')+.9,.4]]};
S.monday2={draw(t,D){const f=E('w6')+.35,p=clamp((t-f)/.7);C(t,[[0,860,600,1.2],[f-.2,860,600,1.25],[f+.3,960,580,1],[D,960,580,1.05]],()=>{streetSet(t+80,{k:2,skip:9});rr(640,300,330,120,10,'#fff',6);txt('FRESH PAINT',805,362,52,'#E2483D');
  const bounce=p>=1?max(0,sin((t-f-.7)*14))*.05*Math.exp(-(t-f-.7)*4):0;ladder(860,905,inn(p)*1.56-bounce);
  man({who:'lad',x:p>0?1110:1010,y:905,s:.98,f:p>0?-1:-1,mood:t>L('w6')+.2?(p>=1?'flat':'shock'):'big',look:[t>f?.5:.7,p>=1?.8:0],talk:talk(['LAD']),hands:t<L('w6')?[[-92,-104],[140,-262]]:null});
  const mx=lerp(520,40,pr(t,E('w6')+.1,2,x=>x));man({who:'milo',x:mx,y:910,s:1,f:t>E('w6')+.1?-1:1,walk:t>E('w6')+.1?t*9:null,mood:t>L('w6')?'soft':'happy',look:[.7,0],talk:talk(['M'])});puff(1300,890,(t-f-.68)/.6,1.6,'#D8D3C8');
  if(t>L('w7')){[1180,1420,1640].forEach((x,i)=>{if(i<2){}});}
 });},sfx:()=>[['city',0,.3,8],['creak',E('w6')+.3,.4],['crash2',E('w6')+1.03,.8]]};
S.monday3={draw(t,D){C(t,[[0,960,520,1.1],[D,960,520,1.2]],()=>{A.cafeSet(t);man({who:'bar',x:620,y:885,s:1.12,look:[.7,0],mood:t>L('w9')?'happy':'smug',talk:talk(['BAR']),turn:20,hands:t<L('w9')?[[-92,-104],[150,-250]]:null});man({who:'milo',x:1330,y:885,s:1.12,f:-1,look:[.7,t>E('w9')+.3?.3:0],mood:'soft',eyes:t>E('w9')+.7?'joy':0,talk:talk(['M'])});A.counter();
  if(t<L('w9')+.1)at(960,712-pr(t,L('w9')-.1,.2)*0,1,0,()=>{poly([-150,-240,150,-240,120,0,-120,0],'#C8CDD6',8);txt('BUCKET',0,-120,56,K);sh(null,8,()=>ctx().arc(0,-240,146,PI*1.02,PI*1.98))});else{const q=pr(t,L('w9')+.35,.3,back);A.cup(960,712,.62*q);spark(960,660,(t-L('w9')-.4)/.6,1)}});},sfx:()=>[['cafe',0,.3,4],['pop',L('w9')+.35,.7],['ding',L('w9')+.6,.4]]};
// ===== who stays
S.fade={draw(t,D){const x2=L('x2');rect(0,0,W,H,'#EADFCB');rect(0,820,W,300,'#D5C5A8');ln([0,820,W,820],6);C(t,[[0,960,560,1],[x2-.2,960,560,1.03],[x2+1.2,960,600,1.4],[D,960,600,1.5]],()=>{rect(-300,820,2600,500,'#D5C5A8');ln([-300,820,2300,820],6);
  const go=[['band',130,1],['pet1',330,2],['g3',1610,3],['farm',1800,4],['pet2',1450,5],['bar',480,6]];const s0=WD('x1','sighed'),st=WD('x1','stopped');go.forEach(([w,x,i])=>{const a=st-.2+i*.32,p=clamp((t-a)/.3);if(p<1)man({who:w,x,y:880+(i%2)*20,s:[.8*(1-inn(p)),.8*(1-inn(p))][0]||.01,f:x>960?-1:1,mood:t>s0?'meh':'happy',look:[.6,0],rot:p*.4,sq:t>s0-.1&&t<s0+.8?.05*sin((t-s0+.1)*3.5):0});puff(x,720,(t-a-.15)/.5,1.1,'#fff')});
  const near=pr(t,x2-.1,1);const hp=t>x2;man({who:'pim',x:lerp(640,700,near),y:880,s:.82,mood:hp?'big':'happy',look:[.6,0]});man({who:'june',x:lerp(1240,1150,near),y:890,s:.88,f:-1,mood:hp?'big':'soft',look:[.6,0],eyes:t>x2+1.4?'joy':0});
  man({who:'milo',x:940,y:900,s:.95,mood:hp?'big':t>st?'worry':'soft',eyes:t>x2+1.4?'joy':0,look:hp?[0,0]:[sin(t*1.5),0],turn:4,hands:hp?[[lerp(-92,-150,near),lerp(-104,-190,near)],[lerp(92,150,near),lerp(-104,-190,near)]]:null});
  goat({x:lerp(1500,1360,near),y:910,s:.8,f:-1,chew:1});cat(lerp(500,800,near),920,.8,CATS[0]);cat(lerp(440,560,near),925,.8,CATS[3]);cat(1080,935,.75,CATS[2],{f:-1})
 });if(t>x2+1.6)alpha(max(0,.9-(t-x2-1.6)*3),()=>rect(0,0,W,H,'#fff'));},sfx:()=>[['sigh',WD('x1','sighed')-.1,.4],...[1,2,3,4,5,6].map(i=>['pop2',WD('x1','stopped')-.2+i*.32,.4]),['shutter',L('x2')+1.6,.6]]};
// ===== Gary
S.gary={draw(t,D){const y2=L('y2'),up0=E('y2')+.35,l=max(0,t-up0),up=l*l*180+l*50;C(t,[[0,960,590,1.2],[up0,960,590,1.25],[up0+1.2,960,250,.9],[D,960,120,.9]],()=>{park(t+50);const gr=t>y2+.1;const kx=gr?1000:780,by=-560-up;balloon(kx,by-60,1.35);const hx=gr?1012:705,hy=gr?430-up:610;ln([kx,by+145,hx,hy],8);ln([kx,by+145,hx,hy],3.5,'#D8B47A');
  man({who:'boss',x:560,y:905,s:1.05,mood:'big',look:[.8,l>0?-.8:0],talk:talk(['BOSS']),hands:gr?[[-110,-104],[120,-260+sin(t*12)*20]]:[[-100,-104],[138,-282]]});
  man({who:'gary',x:1040,y:905-up,s:1,f:gr?1:-1,mood:'meh',air:l>0,shadow:l<=0,look:[gr?0:.7,l>.7?.6:0],talk:talk(['GARY']),hands:gr?[[-28,-475],[92,-104]]:[[-92,-104],[100,-190]],armsBack:[true,false],hold:[null,()=>at(8,-14,.9,0,()=>A.sandwich(1))]});if(l>0)puff(1040,905,l/.6,1.6,'#D8D3C8')});},sfx:()=>[['birds',0,.3,6],['launch',E('y2')+.3,.8],['slideup',E('y2')+.5,.35]]};
// ===== end
S.end={draw(t,D){const z2=L('z2'),z4=L('z4'),z5=L('z5'),z6=L('z6'),z7=L('z7'),z8=L('z8');const th=t>E('z2')+.3&&t<z5;
 C(t,[[0,960,540,1],[z2-.2,960,600,1.25],[E('z2')+.4,1080,620,1.5],[z4,1120,610,1.9],[E('z4')+.2,1120,600,2.1],[E('z4')+1.4,1120,600,2.2],[E('z4')+1.5,700,620,2],[E('z4')+2.3,700,620,2.05],[E('z4')+2.35,1390,720,2.2],[E('z4')+3.2,1390,720,2.25],[E('z4')+3.25,1120,610,2.1],[z5,1120,610,2.15],[z6-.3,1000,610,1.6],[z7-1.2,960,560,1.15],[z7,960,470,.98],[D,960,450,.96]],()=>{bakery(t,{m:'night',sign:'CLOSED'});
  for(let i=0;i<30;i++)alpha(.5+.5*sin(t*2+i*4),()=>ell(rnd(i)*2400-240,-160+rnd(i+60)*330,3,3,'#fff',0));ell(1600,60,78,78,'#FFF6D8',0);ell(1576,44,13,13,'#EFE3BC',0);ell(1622,84,18,18,'#EFE3BC',0);
  glow(960,820,700,'#FFD98A',.32);
  // Gary drifts across the moon
  const gx=lerp(2250,1150,clamp((t-z7+2.4)/(D-z7+2.4)));at(gx,262+sin(t)*8,.3,sin(t*.8)*.05,()=>{balloon(0,-560,1.35);ln([0,-360,-28,-475+0],8);man({who:'gary',x:0,y:0,s:1,air:1,mood:'meh',talk:talk(['GFAR'])*1.4,hands:[[-28,-475],[92,-104]],hold:[null,()=>at(8,-14,.9,0,()=>A.sandwich(2))]})});
  const c1=pr(t,WD('z1','pulled'),.4,back),c2=pr(t,WD('z1','two'),.4,back);if(t>WD('z1','pulled'))chair(760,905,1.05*max(.01,c1),'#D98E3F');if(t>WD('z1','two'))chair(1130,905,1.05*max(.01,c2),'#D98E3F',{f:-1});
  const js=t>WD('z1','two')+.8,ms=t>z5+.5&&t>z5;const up=t>z7+.2;
  man({who:'june',x:js?770:lerp(600,660,pr(t,1,1)),y:905,s:1,sit:js?'chair':null,drop:-22,mood:t>z5+.2?'big':'soft',look:up?[.7,-1]:[.7,0],eyes:t>z5+.4&&t<z7-1?'joy':0,talk:talk(['J']),hands:js?[[-50,-130],[70,-140]]:null});
  const mm=th?{k:0,br:4+sin(t*1.5)*3,ba:.1}:t>z5?'soft':'happy';
  man({who:'milo',x:ms?1120:1190,y:905,s:1,f:-1,sit:ms?'chair':null,drop:-22,mood:t>z5-.05&&t<z5+1?'big':mm,look:up?(t>z8-.2?[-.3,-1]:[-.2,-1]):th?[sin((t-z4)*1.1)*.7,-.55]:[.7,0],eyes:t>z6+1&&t<z7-1?'joy':0,talk:talk(['M','MB']),hands:th&&t>z4?[[-60,-140],[52,-222]]:up&&t>z8-.1?[[-92,-104],[-120,-330]].map((h,i)=>i?[120,-300]:h):null,point:th&&t>z4?null:null});
  goat({x:1420,y:905,s:.9,f:-1,chew:!(t>E('z4')+2.35&&t<E('z4')+3.2)||sin(t*3)>0,food:(x,y)=>rr(x-6,y-6,34,22,3,'#fff',4)});
  if(th&&t>z4+.6)for(let i=0;i<3;i++){const p=pr(t,z4+.8+i*.45,.25,back);ell(1320+i*34,520,10*p,10*p,'#fff',4)}
 });
 },sfx:()=>[['crickets',0,.22,30],['thud',WD('z1','pulled')+.25,.4],['thud',WD('z1','two')+.25,.4],...[0,1,2,3].map(i=>['tock',E('z4')+.3+i*1,.5]),['munch',E('z4')+2.45,.4],['ding',L('z5')+.4,.5]]};
S.credits={draw(t,D){burst(960,560,1500,['#24356A','#2A3E7A'],t*.08,14);const eat=clamp((t-2.2)/1.8);const p=pr(t,.2,.5,back);at(900,430,p,-.03,()=>{const c=ctx();c.save();c.beginPath();c.rect(-700,-300,1400,600);const b=[[430,-20],[360,60],[400,-90],[300,0]];b.forEach(([x,y],i)=>{if(eat>i/4){c.moveTo(x+110,y);c.ellipse(x,y,110,100,0,0,PI*2)}});c.clip(b.length&&eat>0?'nonzero':'nonzero');c.restore();txt(eat>.75?'THE E':eat>.35?'THE EN':'THE END',-430,0,230,'#FFF6E6',{st:34,al:'left'})});
 const gx=lerp(2300,1560,pr(t,1.1,1));goat({x:gx,y:930,s:1.7,f:-1,walk:t<2.1&&t>1.1?t*9:null,chew:t>2.2,shadow:false,head:t>2&&t<4?-.08+abs(sin(t*5))*.12:0,food:t>2.7?(x,y)=>txt(eat>.75?'N':'D',x+8,y+4,84,'#FFF6E6',{st:14,r:.5}):null});
 man({who:'milo',x:360,y:1010,s:.95,mood:t>2.8?'worry':'happy',look:[.8,-.2]});},sfx:()=>[['pop',.2,.6],['steps',1.1,.35],['munch',2.6,.6],['munch',3.5,.6],['bleat',4.5,.6]]};
module.exports=S;
