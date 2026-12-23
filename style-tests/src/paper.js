// Look 2: cut paper. The night is a sheet of blue paper scenery; the flashlight is a round hole in it that shows the coloured world underneath.
const {createCanvas,GlobalFonts,Path2D}=require('@napi-rs/canvas');const CH=require('./chor.js'),G=require('./set2d.js'),{rig,place}=require('./puppet.js');const {sin,cos,PI,abs,min,max,hypot,floor,atan2}=Math,{rr,el,cr,lat,tube,mv,rot,scl,rnd}=G,{lerp,ss,pr,cl}=CH;
const FD=process.env.STYLE_FONTS;GlobalFonts.registerFromPath(FD+'/chango-400-normal.ttf','Chango');GlobalFonts.registerFromPath(FD+'/titan-one-400-normal.ttf','Titan');
const W=1920,H=1080,U=180,SC=1.42*U,X0=-3.2,X1=20.8,Y0=-1.45,Y1=5.7;
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),rgb=a=>`rgb(${a.map(v=>v|0).join(',')})`;
const NR=[[8,13,44],[20,30,84],[38,56,132],[70,96,178],[122,150,214]]; // the night sheet: five blues
const night=(h,k=.13)=>{const c=hex(h),l=(c[0]*.3+c[1]*.59+c[2]*.11)/255,q=cl(l*1.02)**1.15*3.7,i=min(3,q|0),f=q-i;return rgb([0,1,2].map(j=>lerp(lerp(NR[i][j],NR[i+1][j],f),c[j]*.55,k)))};
const day=h=>rgb(hex(h));
// ---- paper: grain and fibres
const TEX=(()=>{const n=1024,a=createCanvas(n,n),x=a.getContext('2d'),R=rnd(4),d=x.createImageData(n,n),B=new Float32Array(64*64).map(()=>R()-.5);for(let j=0;j<n;j++)for(let i=0;i<n;i++){const u=i/16,v=j/16,a0=u|0,b0=v|0,fu=u-a0,fv=v-b0,g=(p,q)=>B[((q+64)%64)*64+(p+64)%64],m=(g(a0,b0)*(1-fu)+g(a0+1,b0)*fu)*(1-fv)+(g(a0,b0+1)*(1-fu)+g(a0+1,b0+1)*fu)*fv,k=(j*n+i)*4,v0=128+m*30+(R()-.5)*30;d.data[k]=d.data[k+1]=d.data[k+2]=v0;d.data[k+3]=255}x.putImageData(d,0,0);
  for(let i=0;i<2600;i++){const X=R()*n,Y=R()*n,A=R()*7,L=8+R()*26,c=R()<.5?255:0;x.strokeStyle=`rgba(${c},${c},${c},${.05+R()*.13})`;x.lineWidth=.6+R()*.9;for(const[ox,oy]of[[0,0],[n,0],[0,n],[-n,0],[0,-n]]){x.beginPath();x.moveTo(X+ox,Y+oy);x.quadraticCurveTo(X+ox+cos(A)*L*.5+R()*4,Y+oy+sin(A)*L*.5+R()*4,X+ox+cos(A)*L,Y+oy+sin(A)*L);x.stroke()}}return a})();const GRAIN=createCanvas(8,8).getContext('2d').createPattern(TEX,'repeat');
const path=p=>{const q=new Path2D();p.forEach(([a,b],i)=>i?q.lineTo(a,b):q.moveTo(a,b));q.closePath();return q};
// scissors: long smooth curves become short straight snips
const snip=(p,seg,j,R)=>{const n=p.length,o=[];let per=0;for(let i=0;i<n;i++)per+=hypot(p[i][0]-p[(i+1)%n][0],p[i][1]-p[(i+1)%n][1]);seg=min(seg,per/10);j=min(j,per/70);let acc=0,last=p[0];const ang=i=>{const a=p[(i-1+n)%n],b=p[i],c=p[(i+1)%n];let d=atan2(c[1]-b[1],c[0]-b[0])-atan2(b[1]-a[1],b[0]-a[0]);while(d>PI)d-=2*PI;while(d<-PI)d+=2*PI;return abs(d)};let next=seg*(.6+R()*.9);for(let i=0;i<n;i++){acc+=hypot(p[i][0]-last[0],p[i][1]-last[1]);last=p[i];const k=ang(i)>.42;if(k||acc>=next||i===0){o.push([p[i][0]+(R()-.5)*j,p[i][1]+(R()-.5)*j]);acc=0;next=seg*(.6+R()*.9)}}return o.length>2?o:p};
function sheet(x,pts,col,lift=.5,k=1,o={}){ // one piece of paper: shadow, colour, fibres, cut edge
  const p=path(pts),a=o.alpha??1;x.save();x.globalAlpha=a;
  if(lift>.01){x.shadowColor=`rgba(${o.sh||'6,8,34'},${.5*min(1,.45+lift*.5)})`;x.shadowBlur=(3+lift*15)*k;x.shadowOffsetX=lift*5.5*k;x.shadowOffsetY=(1+lift*8)*k}x.fillStyle=col;x.fill(p);if(lift>.01){x.shadowColor=`rgba(${o.sh||'6,8,34'},.42)`;x.shadowBlur=3*k;x.shadowOffsetX=1*k;x.shadowOffsetY=1.6*k;x.fill(p)}x.restore();
  x.save();x.globalCompositeOperation='overlay';x.globalAlpha=(o.tex??.8)*a;x.fillStyle=GRAIN;x.fill(p);x.restore();
  if(!o.noedge){x.save();x.clip(p);x.lineJoin='round';x.lineWidth=2.2*k;x.strokeStyle=`rgba(255,255,255,${o.hi??.36})`;x.translate(1.1*k,1.3*k);x.stroke(p);x.translate(-2.2*k,-2.7*k);x.strokeStyle='rgba(0,0,20,.20)';x.stroke(p);x.restore()}
}
const crease=(x,l,k)=>{const d=()=>{x.beginPath();l.forEach(([a,b],i)=>i?x.lineTo(a,b):x.moveTo(a,b));x.stroke()};x.save();x.lineCap='round';x.lineWidth=2.6*k;x.strokeStyle='rgba(0,0,20,.20)';d();x.translate(1.8*k,1*k);x.lineWidth=1.8*k;x.strokeStyle='rgba(255,255,255,.22)';d();x.restore()};
// ---- the set, pasted up once in blue and once in colour
const HS=G.house();const strip=(g,pal,o={})=>{const a=createCanvas(Math.ceil((X1-X0)*SC),Math.ceil((Y1-Y0)*SC)),x=a.getContext('2d'),R=rnd(11),k=1.42,px=([a,b])=>[(a-X0)*SC,(Y1-b)*SC];x.lineJoin='round';
  for(const s of HS.S){if(!g.includes(s.g))continue;const big=s.flat||['cab','top','sky','pbg','frame','rail','skirt','ttop'].includes(s.n),P=s.p.map(px),q=snip(P,big?60:s.n==='chair'?52:19,big?2.2:2.2,R),v=1+(R()-.5)*.07,c0=hex(s.c).map(z=>cl(z*v,0,255)),c='#'+c0.map(z=>(z|0).toString(16).padStart(2,'0')).join('');
    if(o.sil){x.fillStyle='#000';x.fill(path(q));continue}
    let col=pal===night&&s.n==='petal'?'rgb(142,168,226)':pal===night&&s.n==='leaf'?'rgb(66,94,172)':pal(c,s.glow?.75:.13);if(s.glow&&pal===night)col=rgb(hex(s.c).map((z,i)=>z*[.92,.90,.86][i]));sheet(x,q,col,s.flat?.10:s.l*.75,k,{tex:s.flat?.9:.75,hi:s.flat?.16:.34});if(s.d)for(const l of s.d)crease(x,l.map(px),k);
    if(s.text){const xs=s.p.map(q=>q[0]),ys=s.p.map(q=>q[1]),m=px([(min(...xs)+max(...xs))/2,(min(...ys)+max(...ys))/2]);x.font=`${s.ts*SC}px Titan`;x.textAlign='center';x.textBaseline='middle';x.fillStyle=pal(s.tc);x.fillText(s.text,m[0],m[1]+2)}}return a};
const S={nw:strip(['wall','floor'],night),np:strip(['prop'],night),dw:strip(['wall','floor'],day),dp:strip(['prop'],day),sil:strip(['prop'],day,{sil:1}),fg:strip(['fg'],h=>night(h,.10))};
const draw=(x,s,cam,dx=0,dy=0,par=1,a=1,flt='')=>{const z=U*cam.z*par,X=960+(X0-cam.x)*z,Y=540-(Y1-cam.y)*z;x.save();x.globalAlpha=a;if(flt)x.filter=flt;x.drawImage(s,X+dx,Y+dy,(X1-X0)*z,(Y1-Y0)*z);x.restore()};
// ---- the puppet
const SK='#F8E0C2',HR='#4A2A1F',CO='#E2A02F',CO2='#C17F20',NV='#2C3D70',CR='#FBF4E2',BO='#A5492A',GR='#63A653',GR2='#458742',BR='#EDB63D',DK='#241B22',RD='#D24B3E',CH_='#F09C8C';
function wren(x,r,px,k,pal,J){
  const R=rnd(9),z=k*U,pc=(pts,col,l=.5,seg=17,o={})=>{const [a,b,c]=J(),m=pts.reduce((s,p)=>[s[0]+p[0]/pts.length,s[1]+p[1]/pts.length],[0,0]);sheet(x,snip(rot(pts,c*.010,m[0],m[1]).map(px),seg*k,1.8*k,R).map(q=>[q[0]+a*1.1*k,q[1]+b*1.1*k]),pal(col),l,k,o)};
  const brad=p=>pc(el(p[0],p[1],.034,.034,14),BR,.18,6),F=r.F,B=r.B,Bp=place(B(0,0),r.le),arm=(s,e,h,c)=>{pc(tube([s,e,h],[.115,.10,.095],8),c,.55);},hand=(h,f)=>{pc(el(h[0],h[1],.115,.105,20),SK,.4,14);pc(el(h[0]+.05*f,h[1]+.085,.045,.062,14),SK,.15,9)};
  const leg=(f,c)=>{pc(tube([f.hip,[(f.hip[0]+f.an[0])/2+.07+f.u*.06,(f.hip[1]+f.an[1])/2],f.an],[.085,.08,.085],6),c,.35);const M=place(f.p,-f.r);pc(M([[-.17,.02],[-.17,.40],[.10,.40],[.12,.24],[.30,.22],[.42,.13],[.42,.02]]),BO,.45,15);pc(M(rr(-.19,-.035,.63,.075,.02,2)),DK,.3,30);pc(M(rr(-.19,.345,.31,.085,.03,2)),'#7C3520',.2,20)};
  const torch=()=>{const q=r.torch,M=p=>p.map(([a,b])=>[q.p[0]+a*cos(q.a)-b*sin(q.a),q.p[1]+a*sin(q.a)+b*cos(q.a)]);pc(M([[-.26,-.065],[.16,-.065],[.26,-.13],[.36,-.13],[.36,.13],[.26,.13],[.16,.065],[-.26,.065]]),RD,.4,30);pc(M(rr(.34,-.145,.05,.29,.015,2)),BR,.2,30);pc(M(rr(-.02,.02,.10,.055,.02,2)),BR,.12,20);pc(M(rr(.385,-.115,.03,.23,.01,2)),'#FFF3C2',.05,30)};
  // behind
  if(r.rh<.02&&!r.run){arm(r.shF,r.eF,r.far,CO2);hand(r.far,1)}
  leg(r.feet[1],'#26325C');
  const bx=lerp(-.50,-.36,r.bt);if(r.pk>.5)torch();pc(Bp(rr(bx-.24,.60,.50,.66,.12,4)),GR,.6);pc(Bp(rr(bx-.26,.98,.54,.30,.10,4)),GR2,.35);pc(Bp(rr(bx-.17,.68,.30,.22,.05,3)),GR2,.3);const ro=B(bx-.02,1.36);pc(el(ro[0],ro[1],.125,.125,22),'#C0483E',.4,12);pc(el(ro[0],ro[1],.075,.075,16),CR,.12,9);pc(el(ro[0],ro[1],.04,.04,12),'#C0483E',.1,8);
  leg(r.feet[0],'#31407A');
  // coat over a striped shirt
  const bt=r.bt,sway=r.walk?.03*sin(2*PI*(r.t-.25)):0;pc(Bp(cr([[-.24,1.27],[-.36,1.02],[-.46,.70],[-.55+sway,.38],[-.20,.33],[.20,.33],[.55+sway,.38],[.46,.70],[.36,1.02],[.24,1.27]],5)),CO,.75,26);
  const ox=lerp(.25,.06,bt),ow=lerp(.12,.17,bt),wd=y=>ow*(1.15-.35*(y-.36)/.9);for(let i=0;i<9;i++){const y=.37+i*.099,w=wd(y),w2=wd(y+.1),sk=sway*(1-i/9);pc(Bp([[ox-w+sk,y],[ox+w+sk,y],[ox+w2+sk,y+.104],[ox-w2+sk,y+.104]]),i%2?CR:NV,.07,40,{hi:.2})}
  for(const s of[-1,1])pc(Bp([[ox+s*wd(.36)+sway,.355],[ox+s*(wd(.36)+.07)+sway,.355],[ox+s*(wd(1.2)+.075),1.24],[ox+s*wd(1.2)*.8,1.24]]),CO2,.22,40);
  const po=lerp(-.17,-.31,bt);pc(Bp(rr(po-.12,.54,.25,.20,.025,2)),CO2,.22,40);pc(Bp(rr(po-.135,.70,.28,.07,.02,2)),CO,.18,40);if(bt>.4){pc(Bp(rr(.29,.54,.20,.20,.025,2)),CO2,.22,40);pc(Bp(rr(.28,.70,.22,.07,.02,2)),CO,.18,40)}
  pc(Bp([[-.26,1.17],[-.20,1.30],[.22,1.30],[.28,1.17],[ox,1.09]]),CO2,.35,40);
  if(r.rh<.02&&!r.run){pc(Bp(tube([[-.22,1.22],[-.10,1.02],[-.16,.78],[-.34,.70]],.032,8)),GR2,.2,24)}
  const held=r.rh>=.02||r.run,carry=r.hold>.5||r.run;if(held)arm(r.shF,r.eF,r.far,r.bt>.4?CO:CO2);if(held&&!carry)hand(r.far,-1);
  // near arm, flashlight
  if(!held){arm(r.shN,r.eN,r.near,CO);if(r.pk<=.5)torch();hand(r.near,1);brad(r.shN)}else{arm(r.shN,r.eN,r.near,CO);brad(r.shN);if(!carry)hand(r.near,1)}
  // head
  const Hd=place(r.head,r.ht),f=r.fx,sq=1;const hp=(pts,c,l,seg,o)=>pc(Hd(pts),c,l,seg,o);
  hp([[-.64,.12],[-.70,-.30],[-.56,-.24],[-.50,-.47],[-.36,-.33],[-.20,-.50],[.10,-.40],[.40-f*.6,-.44],[.52-f*.4,-.24],[.64-f*.3,-.30],[.64,.12],[.40,.48],[0,.60],[-.40,.48]],HR,.6,60);
  hp(el(0,0,.585,.555,46),SK,.35,30);
  for(const s of[-1,1]){const cx=f*1.05+s*.335;if(abs(cx)<.54)hp(el(cx,-.17,.078,.06,16),CH_,.06,11,{hi:.15})}
  hp(el(f*1.62+.01,-.075,.056,.056,14),'#EDB392',.16,9);
  const eyes=[-1,1].map(s=>({s,cx:f*1.12+s*lerp(.185,.215,F.turn),w:s>0&&F.turn<.5?.84:1}));
  for(const e of eyes){if(F.joy)hp(tube(Array.from({length:7},(_,i)=>{const q=-1+i/3;return[e.cx+q*.115*e.w,-.02+.105*(1-q*q)]}),.024,3),DK,.1,12);else if(F.lid)hp(tube(Array.from({length:7},(_,i)=>{const q=-1+i/3;return[e.cx+q*.11*e.w,.0-.045*(1-q*q)]}),.018,3),DK,.06,12);else{const R1=.128*(1+.10*F.wide);hp(el(e.cx,.01,R1*e.w,R1*1.12,24),'#FFFFFF',.24,14);hp(el(e.cx+F.ex*.058*e.w,.01+F.ey*.045,.062*e.w,.070,18),DK,.06,10,{hi:.1});hp(el(e.cx+F.ex*.058*e.w+.02,.035+F.ey*.045,.018,.018,8),'#FFFFFF',.0,6,{noedge:1})}}
  const my=-.285,mx=f*1.22;if(F.joy||(F.smile>.75&&r.t<7.4&&r.t>6.4)){hp([[mx-.145,my+.055],[mx+.145,my+.055],[mx+.12,my-.03],[mx+.05,my-.10],[mx-.05,my-.10],[mx-.12,my-.03]],'#8E2430',.12,30);hp(el(mx+.01,my-.055,.07,.035,14),'#EE8A80',.05,10)}else if(F.smile>.42)hp(tube([[mx-.12,my+.045],[mx,my-.015],[mx+.12,my+.045]],.017,5),DK,.05,14);else if(F.wide>.65)hp(el(mx,my,.045,.058,14),'#8E2430',.05,9);else hp(tube([[mx-.055,my],[mx+.055,my+.004]],.016,0),DK,.05,30);
  // fringe with spikes, goggles
  const g=f*.62;hp([[-.62,-.06],[-.665,.10],[-.80,.20],[-.62,.27],[-.72,.46],[-.50,.46],[-.50,.70],[-.30,.60],[-.20,.84],[-.04,.64],[.12,.86],[.22,.62],[.42,.74],[.44,.50],[.66,.50],[.58,.30],[.74,.22],[.625,.10],[.60,-.04],[.52+g*.1,.14],[.44+g*.3,.02],[.34+g,.20],[.21+g,.07],[.09+g,.215],[-.05+g,.085],[-.17+g,.22],[-.31+g*.7,.06],[-.40+g*.4,.19],[-.50,-.02],[-.55,.10]],HR,.42,60);
  hp(cr([[-.615,.20],[-.30,.315],[.05,.345],[.40,.315],[.615,.20],[.60,.29],[.38,.405],[.05,.435],[-.32,.405],[-.605,.29]],5,1),'#8A4F2A',.22,24);
  for(const s of[-1,1]){const cx=f*1.0+s*.165;hp(el(cx,.375,.150*(s>0&&F.turn<.5?.86:1),.150,26),BR,.36,13);hp(el(cx,.375,.105*(s>0&&F.turn<.5?.84:1),.105,20),'#8FD5EA',.10,11);hp([[cx-.06,.36],[cx+.01,.45],[cx+.045,.44],[cx-.035,.33]],'#DFF6FC',.0,40,{noedge:1})}
  if(held&&carry){toaster(x,r,px,k,pal,J);hand(r.far,-1);hand(r.near,1)}
}
function toaster(x,r,px,k,pal,J){const R=rnd(5),T=p=>p.map(q=>r.TT(q[0],q[1])),pc=(pts,c,l,seg=24,o)=>{const[a,b]=J();sheet(x,snip(T(pts).map(px),seg*k,1.6*k,R).map(q=>[q[0]+a*.8*k,q[1]+b*.8*k]),pal(c),l,k,o)};
  if(r.spr>.02){const n=9,h=.80*r.spr,w=sin((r.t-9.5)*17)*Math.exp(-max(0,r.t-9.5)*1.6)*.16+.10,P=Array.from({length:n+1},(_,i)=>[.27+(i%2?.10:-.10)+w*(i/n)*(i/n)*2,.26+h*i/n]);for(let i=0;i<n;i++)pc(tube([P[i],P[i+1]],.026,0),i%2?'#F5C043':'#E8A92C',.18,40);pc(el(P[n][0],P[n][1]+.05,.085,.085,18),RD,.35,11)}
  if(r.hold>.3)pc(tube([[-.46,-.20],[-.62,-.26],[-.66,-.46],[-.56,-.62],[-.62,-.80]],.022,7),DK,.25,14),pc(rr(-.69,-.93,.13,.14,.03,2),DK,.3,20);
  pc(cr([[-.50,-.26],[-.49,.10],[-.40,.27],[-.22,.32],[.22,.32],[.40,.27],[.49,.10],[.50,-.26]],5),'#C9D2E0',.75,26);pc(cr([[-.42,-.18],[-.41,.08],[-.33,.21],[-.18,.25],[.18,.25],[.33,.21],[.41,.08],[.42,-.18]],5),'#DDE4EF',.12,26);pc(rr(-.54,-.34,1.08,.13,.04,3),DK,.35,40);pc(rr(-.30,.285,.60,.045,.015,2),DK,.08,40);pc(rr(.49,.0,.10,.075,.025,2),DK,.25,20);pc(el(.30,-.11,.05,.05,14),DK,.2,10);
  for(const a of[.62,-.62])pc(rot(rr(-.28,-.015,.36,.10,.02,2),a,-.10,.035),'#F6DFA8',.14,40);pc([[.06,.20],[.12,.12],[.17,.14],[.21,.03],[.29,.06],[.215,.005],[.165,.105],[.115,.085],[.045,.19]],DK,.0,60,{noedge:1})}
function lady(x,r,px,k,pal){const L=r.lady,[qx,qz]=HS.paint,R=rnd(6),c=[qx,qz+.06],a=[.05,-.02,.09][L.mood],M=place(c,a),pc=(p,c,l,s=12,o)=>sheet(x,snip(M(p).map(px),s*k,1.2*k,R),pal(c),l,k,o);pc(el(0,0,.315,.37,34),'#F6DDBE',.3,18);for(const s of[-1,1])pc(el(s*.19,-.125,.05,.035,12),CH_,.03,9,{hi:.1});
  for(const s of[-1,1]){const e=s*.125;pc(el(e,.05,.066,L.mood===1?.075:.058,18),'#FFFFFF',.1,10);pc(el(e+.030*L.ex,.045-.012*(L.mood?1:0),.030,.034,12),DK,.03,8,{hi:0});if(L.mood!==1){const y=L.mood?.095:.085-.012*L.smug;pc(rot(rr(e-.075,y,.15,.055,.02,2),L.mood?s*.28:0,e,y),'#EBC9A4',.08,20)}pc(rot(tube([[e-.065,0],[e,.012],[e+.065,0]],.013,4),L.mood===2?s*.42:L.mood?-s*.22:-s*.06,e,0).map(q=>[q[0],q[1]+(L.mood===2?.135:L.mood?.205:.175)]),HR,.06,16)}
  pc(rr(-.028,-.09,.056,.10,.026,3),'#EDC49E',.1,10);const m=-.205;if(L.mood===0)pc(tube([[-.075,m+.025],[0,m-.012],[.09,m+.045]],.013,5),'#B4404A',.05,14);else if(L.mood===1)pc(el(0,m-.01,.05,.07,14),'#8E2430',.05,9);else pc(tube([[-.08,m-.03],[0,m+.015],[.08,m-.03]],.013,5),'#B4404A',.05,14);
  pc([[-.34,-.06],[-.31,.24],[-.16,.39],[0,.43],[.16,.39],[.31,.24],[.34,-.06],[.27,.13],[.13,.25],[0,.20],[-.13,.25],[-.27,.13]],HR,.2,40)}
function pendulum(x,r,px,k,pal){const [a,b]=HS.clock,R=rnd(3),q=.30*r.pend,o=[a,b-.40],M=place(o,-q);sheet(x,M(rr(-.014,-.56,.028,.58,.01,2)).map(px),pal('#E8AE35'),.2,k);sheet(x,snip(M(el(0,-.60,.10,.10,20)).map(px),11*k,1.4*k,R),pal('#E8AE35'),.45,k)}
// ---- captions: letters cut from paper
const FONTPX=74;function caption(x,t){const l=CH.lineAt(t);if(!l)return;const i=CH.wordAt(l,t),R=rnd(l.w[0][1]*100|0),out=pr(t,l.t1-.13,.13);x.font=`${FONTPX}px Chango`;x.textBaseline='alphabetic';x.textAlign='left';const sp=30,ws=l.w.map(w=>[...w[0]].map(c=>x.measureText(c).width+1.5)),tw=ws.reduce((s,a)=>s+a.reduce((p,q)=>p+q,0),0)+sp*(l.w.length-1),sc=min(1,1560/tw);let X=960-tw*sc/2,Y=1000;
  l.w.forEach((w,j)=>{const up=pr(t,w[1]-.05,.12),on=j===i;[...w[0]].forEach((c,m)=>{const a=(R()-.5)*.13,dy=(R()-.5)*9,wd=ws[j][m]*sc;if(up>0&&out<1){x.save();x.translate(X+wd/2,Y+dy-22*sc+(1-CH.back(up))*46+out*70);x.rotate(a*(1+.6*(1-up)));x.scale(sc,sc);x.globalAlpha=min(1,up*3)*(1-out);const col=on?'#FFC93C':'#FFF9EA';x.textAlign='center';x.shadowColor='rgba(4,6,30,.65)';x.shadowBlur=14;x.shadowOffsetX=5;x.shadowOffsetY=8;x.fillStyle=col;x.fillText(c,0,24);x.shadowBlur=3;x.shadowOffsetX=1;x.shadowOffsetY=2;x.fillText(c,0,24);x.shadowColor='transparent';x.globalCompositeOperation='overlay';x.globalAlpha*=.75;x.fillStyle=GRAIN;x.fillText(c,0,24);x.restore()}X+=wd});X+=sp*sc})}
function render(x,t){const r=rig(t),cam=r.cam,z=U*cam.z,k=cam.z,fr=Math.round(t*12),jr=rnd(fr*7+3),J=()=>[jr()-.5,jr()-.5,jr()-.5],px=([a,b])=>[960+(a-cam.x)*z,540-(b-cam.y)*z];x.globalAlpha=1;x.globalCompositeOperation='source-over';x.fillStyle='#0A0F2E';x.fillRect(0,0,W,H);
  const still=!r.run&&r.hold<=.5;draw(x,S.nw,cam);draw(x,S.np,cam);pendulum(x,r,px,k,night);lady(x,r,px,k,night);if(still)toaster(x,r,px,k,night,J);
  // the hole in the night
  const L=r.L,[hx,hy]=px([L.x,L.y]),hr=L.r*z,R=rnd(21),hole=snip(el(hx,hy,hr,hr,90),44*k,2.6,R),hp=path(hole),src=px(r.torch.held?[r.torch.p[0]+.40*cos(r.torch.a),r.torch.p[1]+.40*sin(r.torch.a)]:r.torch.p),v=[hx-src[0],hy-src[1]],vl=hypot(...v)||1,off=[v[0]/vl*15*k,v[1]/vl*15*k+4*k];
  x.save();x.clip(hp);draw(x,S.dw,cam);draw(x,S.sil,cam,off[0],off[1],1,.30,`blur(${3*k}px)`);draw(x,S.dp,cam);pendulum(x,r,px,k,day);lady(x,r,px,k,day);if(still)toaster(x,r,px,k,day,J);x.fillStyle='rgba(255,226,150,.13)';x.fillRect(0,0,W,H);
  x.shadowColor='rgba(6,8,40,.80)';x.shadowBlur=30*k;x.shadowOffsetX=9*k;x.shadowOffsetY=13*k;x.fillStyle='#24367c';const inv=new Path2D();inv.rect(-400,-400,W+800,H+800);hole.slice().forEach(([a,b],i)=>i?inv.lineTo(a,b):inv.moveTo(a,b));inv.closePath();x.fill(inv,'evenodd');x.shadowBlur=5*k;x.shadowOffsetX=2*k;x.shadowOffsetY=4*k;x.fill(inv,'evenodd');x.restore();
  x.save();x.lineJoin='round';x.lineWidth=5*k;x.strokeStyle='#8FA8E6';x.stroke(hp);x.lineWidth=1.6*k;x.strokeStyle='#C6D4FA';x.translate(-1*k,-1*k);x.stroke(hp);x.restore();
  if(r.torch.held&&r.pk<.35){const a0=atan2(v[1],v[0]),b=Math.asin(min(.98,hr/vl)),tl=Math.sqrt(max(0,vl*vl-hr*hr)),A=[src[0]+cos(a0-b)*tl,src[1]+sin(a0-b)*tl],D=[src[0]+cos(a0+b)*tl,src[1]+sin(a0+b)*tl],n=[-v[1]/vl*19*k,v[0]/vl*19*k],w=[[src[0]-n[0],src[1]-n[1]],A,D,[src[0]+n[0],src[1]+n[1]]];x.save();const clipo=new Path2D();clipo.rect(0,0,W,H);hole.forEach(([a,b],i)=>i?clipo.lineTo(a,b):clipo.moveTo(a,b));clipo.closePath();x.clip(clipo,'evenodd');x.globalAlpha=1-r.pk/.35;sheet(x,w,'rgba(255,222,120,.26)',.25,k,{tex:.5,hi:.5});x.restore()}
  wren(x,r,px,k,day,J);
  const fc={x:cam.x+(cam.x-9.15)*.0,y:cam.y,z:cam.z*1.28};draw(x,S.fg,fc,0,-52,1,1,'blur(4px)');
  const g=x.createRadialGradient(960,470,520,960,540,1180);g.addColorStop(0,'rgba(4,6,30,0)');g.addColorStop(1,'rgba(4,6,30,.42)');x.fillStyle=g;x.fillRect(0,0,W,H);caption(x,t)}
module.exports={render,fps:12,sheet,snip,path,day,night,GRAIN};
