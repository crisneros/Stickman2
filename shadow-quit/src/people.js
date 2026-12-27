// The cast: rubber limbs, pie-cut eyes, white gloves. One rig draws everybody, in ink or as a shadow.
const e=require('./ink.js');const{K,sin,cos,PI,abs,min,max,floor,sqrt,atan2,hypot,clamp,lerp,io,rnd,fr,g,A2,now,dn,sil,raw,at,alpha,sh,ell,rr,poly,ln,cur,blob,crv,limb,clip,rect}=e;const C=e.ctx;const WH='#f6f6f6';
// ---------- faces
// pie-cut eye. ex,ey: where it looks (-1..1). lid 0..1, la: slant of the lid
function pie(x,y,rx,ry,ex=0,ey=0,o={}){const S=sil();if(S&&!S.eyes)return;raw(()=>{const c=C(),col=S?WH:K,w=o.w??5.5;if(o.shut){crv([x-rx,y+ry*.1,x,y+(o.joy?-ry*.55:ry*.5),x+rx,y+ry*.1],w+1,col);return}if(o.x){ln([x-rx*.8,y-ry*.6,x+rx*.8,y+ry*.6],w+1.5,col);ln([x-rx*.8,y+ry*.6,x+rx*.8,y-ry*.6],w+1.5,col);return}
 ell(x,y,rx,ry,'#fdfdfd',0);c.save();c.beginPath();c.ellipse(x,y,rx,ry,0,0,7);c.clip();const px=rx*(o.p??.56),py=ry*(o.p??.56)*1.08,cx=x+ex*rx*.44,cy=y+ey*ry*.36,s=o.sl??-.8;c.beginPath();c.moveTo(cx,cy);c.ellipse(cx,cy,px,py,0,s+.36,s+2*PI-.36);c.closePath();c.fillStyle=S?S.c:K;c.fill();
 if(o.lid>.01){const yy=y-ry+2*ry*o.lid,d=(o.la||0)*rx;c.beginPath();c.moveTo(x-rx*1.3,y-ry*1.4);c.lineTo(x+rx*1.3,y-ry*1.4);c.lineTo(x+rx*1.3,yy+d);c.lineTo(x-rx*1.3,yy-d);c.closePath();c.fillStyle=S?S.c:(o.skin||WH);c.fill();if(!S){c.lineWidth=w;c.strokeStyle=K;c.beginPath();c.moveTo(x-rx*1.3,yy-d);c.lineTo(x+rx*1.3,yy+d);c.stroke()}}c.restore();if(!S)ell(x,y,rx,ry,null,w)})}
// mouth: k -1 sad..1 glad, o how far open 0..1
function mouth(x,y,w,k,o=0,q={}){const S=sil();if(S&&!S.eyes)return;raw(()=>{const c=C(),col=S?WH:K,lw=q.lw??6,cy=y-k*w*.42;if(o>.06){const hz=o*w,sadO=k<-.1,F=sadO?()=>{c.moveTo(x-w*.78,y+hz*1.2);c.bezierCurveTo(x-w*.98,y-hz*.1,x-w*.5,y-hz*.55,x,y-hz*.55);c.bezierCurveTo(x+w*.5,y-hz*.55,x+w*.98,y-hz*.1,x+w*.78,y+hz*1.2);c.quadraticCurveTo(x,y+hz*(1.25+(1+max(k,-1))*.95),x-w*.78,y+hz*1.2);c.closePath()}:()=>{c.moveTo(x-w,cy);c.quadraticCurveTo(x,y+k*w*.42,x+w,cy);c.bezierCurveTo(x+w*1.02,y+o*w*1.35,x+w*.5,y+k*w*.2+o*w*1.75,x,y+k*w*.2+o*w*1.75);c.bezierCurveTo(x-w*.5,y+k*w*.2+o*w*1.75,x-w*1.02,y+o*w*1.35,x-w,cy);c.closePath()};sh(S?WH:'#141414',S?0:lw,F);if(!S)clip(F,()=>{if(sadO)ell(x,y+hz*1.95,w*.62,hz*.8,g(150),lw*.6);else ell(x,y+k*w*.2+o*w*1.75,w*.66,o*w*.85,g(150),lw*.6);if(q.teeth)rect(x-w,y-w*.6,w*2,w*.6+w*.22,'#fff')})}else crv([x-w,cy,x-w*.5,y+k*w*.07,x,y+k*w*.2,x+w*.5,y+k*w*.07,x+w,cy],lw+.5,col);
 if(q.tick!==0&&!(k<-.1&&o>.25))for(const s of[-1,1])cur([x+s*w*1.0-s*5,cy-9,x+s*(w+7),cy,x+s*w-s*2,cy+8],lw*.75,col)})}
const MOOD={calm:{k:.25},happy:{k:.9},big:{k:1.1,o:.55,br:9},flat:{k:0},glum:{k:-.35,l:.38},sad:{k:-.8,ba:.34},worry:{k:-.5,ba:.34,br:5},shock:{k:-.2,o:.62,br:18,wide:1.2},angry:{k:-.6,ba:-.4},smug:{k:.75,l:.42,br:3},tired:{k:-.12,l:.52,ba:.1},soft:{k:.55,br:4,l:.12},tender:{k:.35,ba:.28,br:5},meh:{k:-.08,l:.45},strain:{k:-.7,ba:-.3},cry:{k:-1,ba:.5,o:.4},hush:{k:.05,ba:.2},stern:{k:-.25,ba:-.25,l:.15},awe:{k:.3,o:.42,br:15,wide:1.1},stiff:{k:.06,l:.3},joy:{k:1.15,o:.7,br:12,wide:1.06}};
const mix=(a,b,p)=>{const r={};for(const k of['k','o','br','ba','l','wide']){const d=k==='wide'?1:0;r[k]=lerp(a[k]??d,b[k]??d,p)}return r}, mood=(...a)=>{let r=MOOD[a[0]];for(let i=1;i<a.length;i+=2)r=mix(r,MOOD[a[i]],a[i+1]);return r};
const M_=m=>typeof m==='object'?m:(MOOD[m||'calm']||(()=>{throw Error('mood '+m)})());
// a face for anything: clocks, pots, streetcars, the sun
function face(x,y,s,o={}){const m=M_(o.mood),t=o.t??now(),bl=!o.noblink&&fr((t+(o.seed||0)*.77)/3.1)<.05,ex=o.look?o.look[0]:0,ey=o.look?o.look[1]:0,sp=o.sp??25,op=max(m.o||0,(o.talk||0)*.8);at(x,y,s,o.r||0,()=>{for(const q of[-1,1]){const sx=q*sp+(o.fx||0);pie(sx,0,o.rx??20,(o.ry??32)*(m.wide||1),ex,ey,{shut:o.shut||bl,joy:o.joy,x:o.x,lid:m.l||0,skin:o.skin,w:o.w});if(o.lash&&!o.shut)for(const a of[.35,.8,1.25])ln([sx+q*(o.rx??20)*cos(a)*1.02,-(o.ry??32)*sin(a),sx+q*(o.rx??20)*cos(a)*1.5,-(o.ry??32)*sin(a)*1.32],4.5,sil()?WH:K);if((m.ba||m.br)&&o.brow!==0)brow(sx,-(o.ry??32)-14-(m.br||0),18,q*(m.ba||0),6)}
 if(o.nose)ell((o.fx||0)*1.3,28,o.nose,o.nose*.8,o.nc||WH,5);if(o.cheek)for(const q of[-1,1])ell(q*(sp+26),34,11,8,g(o.cheek),0);mouth((o.fx||0)*1.1,o.my??54,o.mw??26,m.k||0,op,{teeth:o.teeth})})}
const brow=(x,y,w,a,lw=8,col)=>{const S=sil();if(S&&!S.eyes)return;raw(()=>at(x,y,1,a,()=>cur([-w,3,0,-7,w,3],lw,S?WH:col||K)))};
// ---------- hands and feet
// white glove: r=0 points up. pose: open mitt fist point hold wave flat
const POSE={open:[[-.62,46],[-.1,52],[.4,48],[1.32,42]],wave:[[-.7,48],[-.18,54],[.32,50],[1.35,44]],mitt:[[-.34,42],[0,46],[.34,42],[1.15,35]],point:[[.42,60],[1.35,34],[-.45,27],[-.02,29]],hold:[[-.95,34],[-.5,37],[0,37],[1.05,30]],fist:[[.95,24]],flat:[[-.2,50],[0,54],[.2,50],[1.35,38]],two:[[-.28,58],[.24,58],[1.2,30]],pinch:[[.05,44],[.62,40]]};
function glove(x,y,r,pose='mitt',f=1,s=1,o={}){at(x,y,[s*f,s],r*f,()=>{const F=POSE[pose]||POSE.mitt,S=sil(),fg=(w,col)=>{for(const[a,l]of F){const c=C();c.beginPath();c.moveTo(sin(a)*6,-cos(a)*6);c.lineTo(sin(a)*l,-cos(a)*l);c.lineCap='round';c.lineWidth=w;c.strokeStyle=col;c.stroke()}};const palm=(rx,ry,col)=>{const c=C();c.beginPath();c.ellipse(0,0,rx,ry,0,0,7);c.fillStyle=col;c.fill()},c=C();
 if(S){if(S.rim){c.globalCompositeOperation='source-atop';fg(24+S.rw,S.rim);palm(28+S.rw/2,29+S.rw/2,S.rim);c.globalCompositeOperation='source-over'}fg(24,S.c);palm(28,29,S.c);rr(-23,20,46,17,7,S.c,5);return}
 fg(26,K);palm(30,31,K);fg(14,WH);palm(24,25,WH);if(pose==='fist')for(const q of[-11,0,11])ln([q-2,-22,q,-9],4);rr(-23,20,46,17,8,WH,5.5);if(!o.palm)for(const q of[-9,0,9])ln([q,4,q*.9,15],3.6)})}
function shoe(x,y,r,l={}){const S=sil(),k=l.ss||1;at(x,y,k,r,()=>{if(l.heel){blob([-22,-30,-4,-38,16,-26,48,-16,54,-4,20,-2,2,-8],l.shoe||g(40),6);poly([-22,-28,-8,-20,-14,2,-22,2],l.shoe||g(40),5);return}if(l.bare){blob([-22,-2,-24,-22,-4,-30,30,-28,52,-18,52,-2],l.skin||WH,6.5);return}
 if(l.boot){blob([-26,-4,-24,-70,20,-72,22,-42,50,-38,68,-22,66,-3],l.shoe||g(30),6.5);if(!S)cur([-14,-60,-16,-40,-14,-24],6,A2(255,.6));ln([-26,-5,66,-4],7);return}blob([-28,-3,-32,-24,-14,-40,12,-37,36,-44,64,-36,76,-17,70,-2],l.shoe||g(38),7);if(!S){crv([34,-34,50,-33,60,-24],6,A2(255,.75));ln([-26,-6,72,-5],4,g(120))}})}
// ---------- hats and hair, on a head of radius 90 around 0,0
const HAT={
 bowler(){blob([-66,-50,-68,-96,-40,-142,0,-152,40,-142,68,-96,66,-50],g(46),7);if(!sil()){crv([-46,-92,-36,-122,-14,-134],8,A2(255,.55));poly([-67,-72,67,-72,67,-52,-67,-52],g(16),0)}blob([-108,-66,-92,-48,-40,-40,40,-40,92,-48,108,-66,96,-34,40,-24,-40,-24,-96,-34],g(46),6.5)},
 top(o){blob([-58,-52,-64,-190,0,-198,64,-190,58,-52],g(36),7,K,.5);if(!sil()){ln([-44,-170,-40,-90],8,A2(255,.5));poly([-61,-84,61,-84,60,-58,-60,-58],o.band||g(180),5)}blob([-104,-62,-60,-44,60,-44,104,-62,92,-34,0,-26,-92,-34],g(36),6.5)},
 waitress(){blob([-44,-82,-34,-112,0,-122,34,-112,44,-82,0,-92],WH,6);if(!sil())for(const q of[-22,0,22])cur([q-10,-90,q,-104,q+10,-90],4)},
 sailor(){blob([-70,-62,-84,-96,-40,-112,40,-112,84,-96,70,-62],WH,6.5);rr(-72,-78,144,26,8,WH,6);if(!sil())ln([-60,-65,60,-65],4,g(150))},
 cap(){blob([-88,-34,-80,-92,-20,-118,50,-108,86,-62,86,-34],g(110),7);blob([20,-52,96,-54,146,-30,90,-24,20,-32],g(90),6.5);ell(-4,-114,9,7,g(110),5)},
 beret(){blob([-92,-44,-110,-82,-50,-120,40,-116,108,-84,84,-42,0,-56],g(30),7);ln([6,-116,10,-134],8)},
 feather(o){blob([-98,-40,-70,-64,-46,-104,20,-112,60,-74,100,-44,40,-34,-40,-34],g(70),7);const t=now();at(44,-80,1,.5+.12*sin(t*7),()=>{blob([0,0,-18,-50,4,-116,24,-60],WH,5.5);ln([2,-6,6,-104],4)})},
 night(){blob([-86,-34,-76,-92,-10,-130,70,-112,128,-60,138,-14,112,-26,84,-34],g(200),7);if(!sil())for(const q of[0,1,2])cur([-58+q*42,-52-q*4,-44+q*40,-86-q*4,-26+q*40,-108+q*4],6,g(120));ell(140,-2,17,17,WH,6);rr(-92,-48,184,28,13,WH,6.5)},
 chef(){for(const q of[[-46,-134,46,40],[46,-134,46,40],[0,-152,54,46]])ell(q[0],q[1],q[2],q[3],WH,6.5);rr(-64,-116,128,66,6,WH,6.5);rect(-60,-122,120,22,WH)},
 peaked(){blob([-84,-56,-100,-96,-40,-122,40,-122,100,-96,84,-56],g(60),7);rr(-84,-70,168,24,6,g(24),6);blob([-60,-48,60,-48,84,-28,0,-18,-84,-28],g(16),6);if(!sil())ell(0,-92,14,14,g(230),5)},
 boater(){blob([-62,-52,-62,-112,-30,-118,30,-118,62,-112,62,-52],g(226),7,K,.35);if(!sil()){poly([-63,-82,63,-82,63,-56,-63,-56],g(40),5)}else ln([-62,-80,62,-80],5);blob([-114,-58,-60,-46,60,-46,114,-58,100,-34,0,-26,-100,-34],g(236),7)},
 goggles(){blob([-90,-20,-84,-78,-30,-108,30,-108,84,-78,90,-20,60,-52,-60,-52],g(50),7)},
};
const HAIR={ // [behind the head, in front]
 three:[()=>{},()=>{crv([-12,-84,-34,-110,-10,-122],6);crv([0,-88,-4,-122,22,-126],6);crv([12,-84,24,-106,44,-100],6);for(const s of[-1,1])blob([s*78,-30,s*96,-22,s*98,6,s*84,18,s*80,-4],g(50),5)}],
 sides:[()=>{},()=>{for(const s of[-1,1])blob([s*70,-52,s*100,-44,s*108,-6,s*92,24,s*80,0],WH,6)}],
 curl1:[()=>{},()=>{blob([-78,-46,-70,-84,-20,-106,40,-98,78,-56,82,-26,56,-56,10,-70,-40,-62,-70,-34],g(26),6);crv([-4,-92,-20,-120,8,-130,22,-112],7)}],
 bob:[()=>blob([-62,-86,-112,-40,-122,28,-104,62,-74,58,-60,20,60,20,74,58,104,62,122,28,112,-40,62,-86,0,-108],g(22),7),()=>{blob([-88,-8,-92,-56,-56,-96,0,-104,56,-96,92,-56,88,-8,74,-44,52,-34,30,-60,4,-40,-22,-60,-46,-34,-70,-46],g(22),6);if(!sil()){crv([-66,-62,-44,-84,-16,-90],6,A2(255,.5))}}],
 curls:[()=>{for(let i=0;i<9;i++){const a=PI*.92+i/8*PI*1.16;ell(cos(a)*92,sin(a)*88-2,32,30,g(210),6)}},()=>{for(let i=0;i<5;i++)ell(-62+i*31,-74-14*sin(i/4*PI),24,22,g(210),6)}],
 slick:[()=>{},()=>{blob([-88,-14,-90,-62,-50,-100,10,-106,68,-88,92,-44,88,-12,72,-46,30,-66,-30,-60,-74,-40],g(16),6);if(!sil())crv([-50,-76,-10,-90,40,-80],6,A2(255,.6))}],
 bun:[()=>{ell(-10,-112,36,32,g(120),6.5);blob([-60,-80,-100,-30,-90,20,90,20,100,-30,60,-80,0,-104],g(120),6.5)},()=>blob([-86,-10,-88,-58,-40,-98,40,-98,88,-58,86,-10,60,-52,0,-72,-60,-52],g(120),6)],
 long:[()=>blob([-60,-86,-116,-30,-128,60,-112,120,-60,110,60,110,112,120,128,60,116,-30,60,-86,0,-106],g(225),7),()=>{blob([-88,0,-92,-60,-40,-100,40,-102,92,-60,88,0,66,-46,20,-74,-30,-58,-70,-30],g(225),6);for(const s of[-1,1])crv([s*100,10,s*112,44,s*100,80],5,g(140))}],
 cow:[()=>{},()=>blob([-86,-20,-84,-66,-40,-98,-10,-100,-20,-128,14,-110,34,-126,36,-98,78,-70,86,-20,56,-60,20,-46,-10,-66,-50,-50],g(30),6)],
 bald:[()=>{},()=>{}],
 wave:[()=>{},()=>{blob([-88,-12,-94,-60,-60,-104,0,-112,40,-128,84,-98,92,-44,88,-12,66,-54,20,-64,-34,-50,-74,-34],g(24),6);if(!sil()){crv([-60,-70,-20,-92,30,-98],6,A2(255,.55))}}],
};
const HEAD={egg:[0,-1,.70,-.76,.95,-.05,.84,.58,.42,.95,0,1.02,-.42,.95,-.84,.58,-.95,-.05,-.70,-.76],round:[0,-1,.71,-.71,1,0,.71,.71,0,1,-.71,.71,-1,0,-.71,-.71],long:[0,-1.12,.6,-.86,.78,-.1,.70,.62,.36,1.10,0,1.18,-.36,1.10,-.70,.62,-.78,-.1,-.6,-.86],pear:[0,-.96,.58,-.76,.78,-.12,1.02,.42,.74,.90,0,1.04,-.74,.90,-1.02,.42,-.78,-.12,-.58,-.76],jaw:[0,-.92,.66,-.78,.80,-.14,.96,.44,.80,.92,.30,1.06,-.30,1.06,-.80,.92,-.96,.44,-.80,-.14,-.66,-.78],heart:[0,-1,.72,-.72,.98,-.08,.76,.55,.30,.95,0,1.02,-.30,.95,-.76,.55,-.98,-.08,-.72,-.72]};
// ---------- who is who
const LOOK={
 norman:{head:'egg',hair:'three',nose:'bulb',body:'jacket',col:158,bow:1,lid:.0,snose:1},
 boy:{head:'round',R:84,mo:.66,my:.50,hair:'cow',nose:'small',body:'pyjama',col:226,leg:56,tor:84,sw:34,ww:40,hw:44,bare:1,ey:-4,snose:.7},
 mabel:{head:'heart',R:86,hair:'bob',hat:'waitress',lash:1,nose:'dot',lips:1,body:'dress',col:64,dots:1,apron:1,limb:WH,heel:1,leg:112,tor:128,sw:34,ww:32,hw:58,hem:112,aw:14,lw:14,shoe:g(24)},
 mabelD:{head:'heart',R:86,hair:'bob',lash:1,nose:'dot',lips:1,body:'dress',col:64,dots:1,limb:WH,heel:1,leg:112,tor:128,sw:34,ww:32,hw:62,hem:130,aw:14,lw:14,shoe:g(24),flower:1},
 doctor:{head:'long',hair:'sides',nose:'long',body:'labcoat',col:244,limb:WH,beard:'goat',mirror:1,leg:150,tor:176,sw:42,ww:46,hw:54,must:'thin',mc:WH},
 kid:{head:'round',R:82,mo:.75,my:.52,hair:'cow',hat:'cap',nose:'small',body:'stripe',col:240,leg:54,tor:80,sw:32,ww:38,hw:42,ey:-2},
 sailor:{head:'pear',hair:'bald',hat:'sailor',nose:'big',body:'stripe',col:240,beard:'full',bc:60,sw:62,ww:70,hw:62,aw:24,lw:22,leg:104,tor:150},
 lady:{head:'round',R:84,hair:'curls',hat:'feather',lash:1,nose:'dot',lips:1,body:'dress',col:120,limb:WH,heel:1,hem:140,leg:110,tor:140,sw:46,ww:56,hw:78,aw:18,pearls:1,shoe:g(24)},
 tall:{head:'long',R:88,hair:'slick',hat:'top',nose:'long',must:'thin',body:'tails',col:42,leg:250,tor:230,sw:46,ww:44,hw:44},
 man1:{head:'pear',hair:'bald',hat:'bowler',nose:'big',must:'brush',body:'jacket',col:96,sw:52,ww:70,hw:66},
 man2:{head:'long',hair:'slick',nose:'long',body:'jacket',col:190,sw:40,ww:44,hw:44,leg:140,tie:1},
 woman2:{head:'heart',R:84,hair:'bun',nose:'dot',lash:1,lips:1,body:'dress',col:176,limb:WH,heel:1,hem:120,leg:112,tor:126,sw:34,ww:34,hw:54,aw:14,shoe:g(24)},
 fernando:{head:'jaw',R:82,hair:'slick',nose:'small',must:'handle',body:'leotard',col:236,limb:WH,sw:78,ww:44,hw:40,tor:150,aw:22,lw:19,leg:126,bare:1},
 boxer:{head:'jaw',R:80,hair:'curl1',nose:'big',body:'shorts',col:30,limb:WH,sw:112,ww:70,hw:50,tor:180,aw:34,lw:22,leg:104,boxg:1,boot:1,ears:1.2},
 referee:{head:'egg',R:84,hair:'slick',nose:'small',must:'thin',body:'shirt',col:240,bow:1,sw:42,ww:44,hw:42},
 star:{head:'heart',R:84,hair:'long',lash:1,nose:'dot',lips:1,body:'gown',col:234,limb:WH,heel:1,hem:176,leg:128,tor:132,sw:34,ww:30,hw:50,aw:13},
 lover:{head:'jaw',R:82,hair:'slick',nose:'small',must:'thin',body:'tails',col:26,bow:1,sw:56,ww:46,hw:42,leg:136,tor:150},
 director:{head:'pear',R:86,hair:'bald',hat:'beret',nose:'big',must:'thin',body:'jacket',col:206,scarf:1,boot:1,sw:50,ww:62,hw:58,leg:104,tor:132},
 tamer:{head:'jaw',R:82,hair:'slick',hat:'top',nose:'small',must:'handle',body:'tails',col:210,sw:66,ww:48,hw:44,boot:1,leg:124,tor:146,epa:1},
 drummer:{head:'round',R:84,hair:'slick',nose:'small',body:'tails',col:236,bow:1,sw:44,ww:46,hw:44},
 band:{head:'egg',R:82,hair:'slick',nose:'small',body:'tails',col:236,bow:1,sw:42,ww:44,hw:42},
 cop:{head:'pear',hair:'bald',hat:'peaked',nose:'big',must:'brush',body:'jacket',col:50,sw:58,ww:74,hw:66},
};
const BASE={R:90,leg:118,tor:142,sw:44,ww:57,hw:58,aw:17,lw:18,limb:K,col:150};
function torso(l,o,d,T,sw){const c=C(),S=sil(),col=typeof l.col==='number'?g(l.col):l.col,b=l.body,bean=(x=0)=>[-l.sw,-T+14,-l.ww-x,-T*.48,-l.hw-x,-8,-l.hw*.55,14,l.hw*.55,14,l.hw+x,-8,l.ww+x,-T*.48,l.sw,-T+14,0,-T-6];
 if(b==='jacket'||b==='shirt'){blob(bean(),col,7);if(S)return;if(b==='jacket'){blob([d-26,-T+4,d+26,-T+4,d+4,-T*.44,d-4,-T*.44],WH,5);for(const s of[-1,1])blob([d+s*24,-T+2,d+s*40,-T+22,d+s*30,-T+40,d+s*3,-T*.40],col,5)}else ln([d,-T+20,d,0],4);for(const q of[.30,.12])ell(d+4,-T*q,6,6,K,0);if(l.tie)blob([d-9,-T+12,d+9,-T+12,d+15,-T*.52,d,-T*.40,d-15,-T*.52],g(20),4);if(l.scarf){blob([d-44,-T+2,d,-T+20,d+44,-T+2,d+40,-T+30,d,-T+42,d-40,-T+30],WH,5.5);blob([d-30,-T+26,d-52,-T+80,d-30,-T+86,d-12,-T+34],WH,5.5)}return}
 if(b==='pyjama'||b==='stripe'){blob(bean(),col,7);if(S)return;clip(()=>e.spl(bean(),true),()=>{if(b==='stripe')for(let i=0;i<6;i++)cur([-90,-T+18+i*T*.19,0,-T+30+i*T*.19,90,-T+18+i*T*.19],T*.075,g(30));else for(let i=-4;i<5;i++)ln([i*17+d*.4,-T-10,i*21+d*.4,30],5,g(130))});blob(bean(),null,7);if(b==='pyjama')for(const q of[.66,.36])ell(d+3,-T*q,6,6,WH,4);else if(l.beard)0;return}
 if(b==='dress'||b==='gown'){const h=l.hem,q=(o.skirt||0)*26,f=l.hw*1.5+(o.flare||0)*46;blob([-l.sw,-T+12,-l.ww,-T*.46,-l.hw,-6,-f+q,h*.72,-f*.94+q*1.3,h,0+q*1.2,h+10,f*.94+q*1.3,h,f+q,h*.72,l.hw,-6,l.ww,-T*.46,l.sw,-T+12,0,-T-4],col,7);if(S)return;const F=()=>e.spl([-l.sw,-T+12,-l.ww,-T*.46,-l.hw,-6,-f+q,h*.72,-f*.94+q*1.3,h,0+q*1.2,h+10,f*.94+q*1.3,h,f+q,h*.72,l.hw,-6,l.ww,-T*.46,l.sw,-T+12,0,-T-4],true);
  if(l.dots)clip(F,()=>{for(let i=0;i<8;i++)for(let j=0;j<7;j++)ell(-150+i*42+(j%2)*21+q*.6*(j/6),-T+18+j*40,6.5,6.5,WH,0)});if(b==='gown')for(const s of[-.5,0,.5])cur([s*l.hw*.8,10,s*f*.8+q*.6,h*.5,s*f*1.2+q*1.1,h-6],4,g(150));
  if(l.apron){blob([d*.6-l.ww*.8,-T*.44,d*.6+l.ww*.8,-T*.44,d*.6+l.hw*.95+q*.7,h*.52,d*.6+q*.9,h*.70,d*.6-l.hw*.95+q*.7,h*.52],WH,5.5);blob([d-20,-T+34,d+20,-T+34,d+24,-T*.44,d-24,-T*.44],WH,5.5);rr(d*.6+q*.6-14,4,40,30,6,WH,4.5)}
  blob([d-30,-T+2,d,-T+16,d+30,-T+2,d+24,-T+22,d,-T+30,d-24,-T+22],WH,5);if(l.pearls)for(let i=-3;i<4;i++)ell(d+i*11,-T+22+8*cos(i*.5),6.5,6.5,WH,3.5);F&&blob([-l.sw,-T+12,-l.ww,-T*.46,-l.hw,-6,-f+q,h*.72,-f*.94+q*1.3,h,0+q*1.2,h+10,f*.94+q*1.3,h,f+q,h*.72,l.hw,-6,l.ww,-T*.46,l.sw,-T+12,0,-T-4],null,7);return}
 if(b==='labcoat'){const h=l.leg*.62;blob([-l.sw,-T+12,-l.ww,-T*.45,-l.hw-6,h*.6,-l.hw-14,h,0,h+8,l.hw+14,h,l.hw+6,h*.6,l.ww,-T*.45,l.sw,-T+12,0,-T-6],col,7);if(S)return;blob([d-22,-T+4,d+22,-T+4,d+2,-T*.55],g(150),5);poly([d-6,-T+16,d+6,-T+16,d+3,-T*.62],g(20),3);ln([d+2,-T*.55,d+4,h+4],5);for(const q of[.34,.12])ell(d+12,-T*q,5.5,5.5,K,0);rr(d+18,-T*.62,28,24,4,WH,4.5);rr(d+20,10,36,32,5,WH,4.5);crv([d-24,-T+8,d-34,-T*.5,d-14,-T*.34,d+6,-T*.5,d+24,-T+8],5.5,g(60));ell(d-13,-T*.32,12,12,g(170),5);return}
 if(b==='tails'){const tl=l.leg*.52;blob([-l.sw,-T+14,-l.ww,-T*.48,-l.hw,0,-l.hw-6,tl,-l.hw*.5,tl*.96,-6,10,6,10,l.hw*.5,tl*.96,l.hw+6,tl,l.hw,0,l.ww,-T*.48,l.sw,-T+14,0,-T-6],col,7,K,.7);if(S)return;blob([d-24,-T+4,d+24,-T+4,d+18,-T*.3,d,-8,d-18,-T*.3],WH,5);for(const s of[-1,1])blob([d+s*22,-T+2,d+s*38,-T+20,d+s*30,-T+36,d+s*18,-T*.26,d+s*12,-T*.3],col,5);for(const q of[.52,.34])ell(d,-T*q,4.5,4.5,K,0);if(l.epa)for(const s of[-1,1]){ell(s*l.sw*.94,-T+14,22,11,WH,5);for(const q of[-10,0,10])ln([s*l.sw*.94+q,-T+20,s*l.sw*.94+q*1.2,-T+34],4)}return}
 if(b==='leotard'||b==='shorts'){const P=[-l.sw,-T+16,-l.sw*.92,-T*.6,-l.ww,-T*.22,-l.hw,0,-l.hw*.5,16,l.hw*.5,16,l.hw,0,l.ww,-T*.22,l.sw*.92,-T*.6,l.sw,-T+16,0,-T-6];blob(P,b==='shorts'?WH:col,7);if(S)return;if(b==='shorts'){for(const s of[-1,1])cur([d+s*8,-T*.56,d+s*l.sw*.5,-T*.44,d+s*l.sw*.76,-T*.62],5.5);ell(d,-T*.2,5,6,K,0);clip(()=>e.spl(P,true),()=>rect(-150,-T*.12,300,80,g(30)));blob([-l.hw-4,-T*.13,l.hw+4,-T*.13,l.hw+14,36,l.hw*.25,40,0,20,-l.hw*.25,40,-l.hw-14,36],g(30),7);rr(-l.hw-6,-T*.16,l.hw*2+12,20,6,WH,5.5)}
  else{star(d,-T*.55,26,K);clip(()=>e.spl(P,true),()=>poly([-90,-T*.16,90,-T*.16,90,40,-90,40],g(40),5));blob(P,null,7);for(const s of[-1,1])cur([s*l.sw*.5,-T+8,s*l.sw*.42,-T*.8,d,-T*.74],4.5)}return}
}
const star=(x,y,r,col,lw=0,rot=0)=>sh(col,lw,()=>{const c=C();for(let i=0;i<10;i++){const a=rot-PI/2+i*PI/5,q=i%2?r*.45:r;i?c.lineTo(x+cos(a)*q,y+sin(a)*q):c.moveTo(x+cos(a)*q,y+sin(a)*q)}c.closePath()});
/* fig: anybody. x,y: the feet. f: 1 faces right, -1 left. hands/feet: targets measured from the feet. dip: knees bend. walk: step count */
function fig(o){const l={...BASE,...LOOK[o.who],...(o.as||{})},t=o.t??now(),s=o.s??1,f=o.f??1,m=M_(o.mood),tk=o.talk??0,S=sil(),kR=l.R/90,lk=o.look||[0,0],sd=o.seed??(o.who.length*7.3+o.who.charCodeAt(0)+o.who.charCodeAt(o.who.length-1)*.3);
 const wk=o.walk,bn=o.still?0:(o.bnc??1),dip=(o.dip||0)+(wk!=null?16*abs(cos(PI*wk)):9*bn*dn(t)),lean=o.lean||0,tilt=(o.tilt||0)+(o.still?0:.02*bn*e.sway(t)),fx=((o.turn??15)+lk[0]*13)*kR,fy=(lk[1]*9+(o.fy||0))*kR,T=l.tor*(1-(o.sq||0)),hip=-(l.leg+26)+dip+(o.sit?o.drop??0:0);
 C().save();C().translate(o.x||0,o.y||0);Array.isArray(s)?C().scale(s[0]*f,s[1]):C().scale(s*f,s);if(o.rot){C().translate(0,o.piv??-200);C().rotate(o.rot);C().translate(0,-(o.piv??-200))}
 const inB=(p)=>{const X=p[0],Y=p[1]-hip,a=-lean;return[X*cos(a)-Y*sin(a),X*sin(a)+Y*cos(a)]};
 // legs keep their length: what is left over becomes the bend
 const leg=i=>{const q=i?1:-1;let hx=q*l.hw*.42,ax,ay,r=0,kn=q*.9;if(o.feet){ax=o.feet[i][0];ay=o.feet[i][1];r=o.feet[i][2]||0;kn=o.feet[i][3]??.8}else if(wk!=null){const p=PI*(wk+i),st=o.stride??58;ax=st*cos(p);const up=max(0,-sin(p));ay=-up*(o.lift??38);r=up*.35*cos(p)-.12*max(0,cos(p))*(up>0?1:0);kn=1}else if(o.sit){ax=(o.sx??74)+i*20;ay=o.footY??0;kn=1}else if(o.air){ax=q*(22+8*sin(t*5+i*2+sd));ay=16+10*sin(t*4+i*3);r=.4;kn=.8}else{ax=q*l.hw*.62;ay=0}
  const hy=hip+(o.sit?-6:0),an=[ax-10*cos(r),ay-(l.boot?60:34)],dx=an[0]-hx,dy=an[1]-hy,D=hypot(dx,dy)||1,b=sqrt(max(0,(l.leg*.5)**2-(D*.5)**2))*1.7+4;const px=dy/D*b*kn,py=-dx/D*b*kn;limb([hx,hy,(hx+an[0])/2+px,(hy+an[1])/2+py*(o.sit?1:.6),an[0],an[1]],l.lw,l.pant||l.limb);if(l.sock)ell(an[0],an[1]+4,l.lw*.7,8,WH,5);shoe(ax,ay,r,l)};
 if(o.under)o.under();if(!o.noleg){leg(0);leg(1)}
 C().save();C().translate(0,hip);C().rotate(lean);const hd=(o.hands||[]).map(h=>h&&inB(h)),HP=o.hp||[],HR=o.hr||[];
 const arm=i=>{const q=i?1:-1,sx=q*(l.sw-2),sy=-T+24;let h=hd[i];if(!h){if(wk!=null){const p=PI*(wk+i+1);h=[sx+q*10+(o.swing??54)*cos(p),-T*.10-10*abs(cos(p))]}else h=[q*(l.ww+36),-T*.02+6*bn*dn(t)]}
  const LA=l.arm||T*.88+24,dx=h[0]-sx,dy=h[1]-sy,D=hypot(dx,dy)||1,b=sqrt(max(0,(LA*.5)**2-(D*.5)**2))*1.5+5,el=(o.el&&o.el[i])??q*clamp((dx*q>=0?dy-abs(dx):dy+abs(dx))/50,-1,1);const nx=dy/D*b*el,ny=-dx/D*b*el,cx=(sx+h[0])/2+nx,cy=(sy+h[1])/2+ny,an=atan2(h[1]-cy,h[0]-cx),r=HR[i]!=null?HR[i]-lean:an+PI/2;
  const wx=h[0]-sin(r)*28,wy=h[1]+cos(r)*28;limb([sx,sy,cx,cy,wx,wy],l.aw,l.limb);if(l.body==='dress'&&!S)blob([sx-16,sy-14,sx+16,sy-14,sx+18+q*4,sy+16,sx-18+q*4,sy+16],g(l.col),5.5);
  if(o.hold&&o.hold[i])at(h[0],h[1],1,o.hold[i].r===0?-lean:r,()=>o.hold[i]());if(l.boxg&&o.boxg!==0)at(h[0],h[1],1,r,()=>{blob([-26,18,-38,-14,-24,-48,14,-52,38,-24,30,16],g(34),7);if(!S){blob([22,-20,42,-10,34,16,18,8],g(34),6);crv([-20,-30,-6,-40,10,-38],6,A2(255,.65))}rr(-26,14,50,20,7,WH,6)});else glove(h[0],h[1],r,HP[i]||(wk!=null?'mitt':'mitt'),q*(o.gf?.[i]??1),(l.gs||1)*(o.gs||1))};
 const front0=o.front0;if(o.back)o.back();if(!front0&&!o.noarm)arm(0);torso(l,o,fx*.5,T);if(o.chest)o.chest();
 // head
 const Hd=()=>{C().save();C().translate((o.hx||0)+fx*.12,-T+4+(o.hy||0));C().rotate(tilt);C().translate(0,-l.R*.84);const R=l.R,ha=HAIR[l.hair]||HAIR.bald,hc=()=>{C().save();C().scale(kR,kR)};
  hc();ha[0]();C().restore();if(l.ears!==0)for(const q of[-1,1])ell(q*R*.93-fx*.16,R*.10+fy*.3,R*.17*(l.ears||1),R*.23*(l.ears||1),l.skin||WH,6);if(S&&l.snose){ell(R*.98*l.snose+lk[0]*4,R*.16+fy,R*.20,R*.16,WH,6)}
  const P=HEAD[l.head].map((v,i)=>v*R*(i%2?1-(o.hsq||0):1+(o.hsq||0)*.7));blob(P,l.skin||WH,7);
  const f_=()=>{const ek=kR,sp=(l.es??25)*ek,rx=(l.erx??20)*ek*(m.wide||1),ry=(l.ery??33)*ek*(m.wide||1),y0=(l.ey??-14)*ek+fy,bl=!o.noblink&&!o.shut&&fr((t+sd*.77)/3.3)<.045;
   for(const q of[-1,1]){pie(fx+q*sp,y0,rx,ry,lk[0],lk[1],{shut:o.shut||bl,joy:o.joy,x:o.xx,lid:clamp((l.lid||0)+(m.l||0)+(o.lid||0),0,.95),la:q*(m.la||0),skin:l.skin||WH});if(l.lash&&!(S&&!S.eyes))for(const a of[.4,.85,1.3])raw(()=>ln([fx+q*(sp+rx*cos(a)*1.0),y0-ry*sin(a),fx+q*(sp+rx*cos(a)*1.55),y0-ry*sin(a)*1.34],4.5,S?WH:K));if(m.ba||m.br||l.brow)brow(fx+q*sp,y0-ry-13*ek-(m.br||0),19*ek,q*(m.ba||0),7)}
   if(l.mirror&&!S){cur([-R*.72,-R*.62,0,-R*.86,R*.72,-R*.62],8,g(60));ell(fx+34,-R*.70,28,30,g(205),6);ell(fx+34,-R*.70,8,9,g(30),0);crv([fx+16,-R*.80,fx+24,-R*.92,fx+38,-R*.94],5,'#fff')}
   if(!S){const nx=fx*1.42,ny=R*.22+fy;if(l.nose==='bulb')ell(nx,ny,21*ek,17*ek,WH,6);if(l.nose==='big')ell(nx,ny,27*ek,21*ek,WH,6);if(l.nose==='small')ell(nx,ny,12*ek,10*ek,WH,5.5);if(l.nose==='dot')cur([nx-7,ny-3,nx+7,ny-4,nx+4,ny+6],5);if(l.nose==='long')blob([nx-12,ny-20,nx+6,ny-16,nx+40,ny+8,nx+30,ny+22,nx-8,ny+16],WH,6);if(l.lips)0}
   const my=R*(l.my??.56)+fy,mx=fx*1.12;const op=max((m.o||0)*(tk>0?.4:1),tk*.85)*(l.mo||1);
   if(l.beard==='full'&&!S)blob([-R*.95,R*.12,-R*.92,R*.85,-R*.4,R*1.34,0,R*1.42,R*.4,R*1.34,R*.92,R*.85,R*.95,R*.12,mx+46,R*.40,mx,R*.34,mx-46,R*.40],g(l.bc||60),6.5);
   if(o.mouth)o.mouth(mx,my);else if(l.lips&&op<.07&&!S){blob([mx-19,my-1,mx-8,my-9,mx,my-5,mx+8,my-9,mx+19,my-1,mx,my+9],g(30),4);cur([mx-24,my-4-(m.k||0)*6,mx,my+3+(m.k||0)*4,mx+24,my-4-(m.k||0)*6],4)}else mouth(mx,my,(l.lips?23:30)*ek,m.k||0,op,{teeth:o.teeth});
   if(l.lips&&!S)for(const q of[-1,1])ell(fx+q*56,R*.36+fy,12,9,g(190),0);if(l.mark&&!S)ell(fx+34,my-14,4,4,K,0);
   if(!S){const yy=R*.40+fy;if(l.must==='brush')blob([mx-40,yy+12,mx-26,yy-6,mx,yy-2,mx+26,yy-6,mx+40,yy+12,mx+14,yy+10,mx,yy+7,mx-14,yy+10],g(l.mc?240:30),5);if(l.must==='thin')for(const q of[-1,1])crv([mx+q*3,yy+4,mx+q*18,yy+4,mx+q*36,yy+12],6.5,l.mc||K);if(l.must==='handle')for(const q of[-1,1])crv([mx+q*2,yy+3,mx+q*22,yy+12,mx+q*48,yy+4,mx+q*52,yy-14,mx+q*42,yy-14],8)}
   if(l.beard==='goat'){blob([mx-20,R*.84+fy,mx+20,R*.84+fy,mx+12,R*1.28+fy,mx+2,R*1.46+fy,mx-12,R*1.28+fy],WH,6)}};
  if(!o.noface)f_();hc();ha[1]();if(l.flower&&!S){for(let i=0;i<6;i++)ell(-66+cos(i*PI/3)*16,-58+sin(i*PI/3)*16,12,12,WH,4.5);ell(-66,-58,9,9,g(120),4)}const ht=o.hat===undefined?l.hat:o.hat;if(ht){C().translate(0,-(o.hatUp||0)-({bowler:24,top:24,peaked:20,cap:10,sailor:6,feather:10}[ht]||0));C().rotate(o.hatR||0);HAT[ht](l)}C().restore();if(o.onHead)o.onHead(R);C().restore()};
 if(l.bow){at(fx*.5,-T+33,1,0,()=>{for(const q of[-1,1])blob([0,0,q*27,-15,q*31,0,q*27,15],g(20),5);ell(0,0,7,8,g(20),4)})}
 if(front0&&!o.noarm)arm(0);if(o.armsBehindHead&&!o.noarm)arm(1);Hd();if(!o.armsBehindHead&&!o.noarm)arm(1);C().restore();if(o.over)o.over();C().restore()}
module.exports={pie,mouth,brow,face,glove,shoe,fig,star,LOOK,HAT,HAIR,MOOD,mood,mix,WH};
