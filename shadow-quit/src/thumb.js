// The thumbnail, drawn with the film's own characters.  node src/thumb.js out.jpg [colour: gold|red|grey] [layout: letter|leave]
const fs=require('fs'),e=require('./ink.js'),P=require('./people.js');const{TL,K,W,H,sin,cos,PI,g,A2,at,ell,rr,poly,ln,crv,blob,limb,txt,tw,glow,shade,clip,rect,createCanvas}=e,{fig,glove}=P,C=e.ctx;
const PAL={gold:['#FFC629','#F7A60B','#FFE58A','#C76F00'],red:['#E8412F','#CF2A1E','#FF8A6B','#8E140C'],grey:['#c9c4b8','#aca79b','#f2eee4','#6e6a60']};
const rays=(x,y,pal,n=16,r0=.09)=>{rect(0,0,W,H,pal[0]);const c=C();c.fillStyle=pal[1];for(let i=0;i<n;i++){const a=i/n*2*PI+r0;c.beginPath();c.moveTo(x,y);c.lineTo(x+cos(a)*2600,y+sin(a)*2600);c.lineTo(x+cos(a+PI/n)*2600,y+sin(a+PI/n)*2600);c.fill()}
 const q=c.createRadialGradient(x,y,60,x,y,1050);q.addColorStop(0,pal[2]);q.addColorStop(.35,pal[2]+'b0');q.addColorStop(1,pal[2]+'00');c.fillStyle=q;c.fillRect(0,0,W,H)};
const corners=pal=>{const c=C(),q=c.createRadialGradient(W/2,H/2,700,W/2,H/2,1220);q.addColorStop(0,pal[3]+'00');q.addColorStop(1,pal[3]+'c0');c.fillStyle=q;c.fillRect(0,0,W,H)};
const big=(s,x,y,z,o={})=>{const f={f:'Chango',r:o.r||0};if(o.drop)txt(s,x+o.drop,y+o.drop,z,K,{...f,st:z*.2,sc:K});txt(s,x,y,z,K,{...f,st:z*.2,sc:K});txt(s,x,y,z,o.fill||'#fff',f)};
const Lay={
 letter(pal){const X=1352,s=2.30,cy=426,FY=cy+s*357.6,PX=1352,PY=858,w=1010,h=404,r=-.040,c=C();rays(X,cy,pal);corners(pal);
  const S_=fn=>shade(fn,{c:'#0d0d0d',rim:'#7a7a7a',rw:5,eyes:1,a:1,q:1}),on=(x,y)=>[PX+x*cos(r)-y*sin(r),PY+x*sin(r)+y*cos(r)],hl=on(-w/2-6,-h/2+84),hr=on(w/2+6,-h/2+84),lo=q=>[(X-q[0])/s,(q[1]-FY)/s];
  // the shadow, as big as the wall
  S_(()=>fig({who:'norman',hat:'bowler',seed:3.3,x:X,y:FY,s,f:-1,still:1,noblink:1,mood:{k:1.2,o:.52,br:8,l:.27,wide:1.14},look:[.8,.22],turn:15,tilt:-.06,hands:[lo(hr),lo(hl)],hp:['fist','fist']}));
  // its letter of resignation
  at(PX,PY,1,r,()=>{c.save();c.globalAlpha=.38;poly([-w/2+20,-h/2+26,w/2+22,-h/2+22,w/2+24,h/2+26,-w/2+16,h/2+24],'#000',0);c.restore();poly([-w/2,-h/2+4,w/2-4,-h/2,w/2,h/2,-w/2+8,h/2-4],'#FFFCF3',13);
   txt('Dear Norman,',-w/2+112,-h/2+82,92,'#1c1c1c',{f:'Hand',al:'left'});const z=236*930/tw('I QUIT!',236,'Chango');txt('I QUIT!',0,66,z,K,{f:'Chango'})});
  S_(()=>{at(hl[0],hl[1],s,r,()=>glove(0,0,1.25,'hold',1));at(hr[0],hr[1],s,r,()=>glove(0,0,1.25,'hold',-1))});
  // Norman, who did not see this coming
  const nx=392,ny=520,ns=2.46;for(let i=0;i<9;i++){const a=-PI*.93+i/8*PI*.62,q=i%2?.86:1;c.save();c.translate(nx,ny);c.rotate(a);poly([300,-9,300+128*q,-15,300+128*q,15,300,9],'#fff',9);c.restore()}
  fig({who:'norman',x:nx,y:ny+ns*357.6,s:ns,still:1,noblink:1,as:{my:.50,mo:.86},mood:{k:-.35,o:.9,br:3,ba:.30,wide:1.22},look:[.80,-.22],turn:10,tilt:-.05,hsq:-.10,front0:1,armsBehindHead:1,hands:[[-140,-342],[146,-330]],hp:['wave','wave'],hr:[-.30,.30]})},
};
module.exports={Lay,PAL};
if(require.main===module){const [,,out,pal='gold',lay='letter']=process.argv,cv=createCanvas(W,H),c=cv.getContext('2d');e.setCtx(c);c.lineJoin=c.lineCap='round';e.setTime(1.1,TL.scenes[0]);Lay[lay](PAL[pal]);fs.writeFileSync(out,/png$/.test(out)?cv.toBuffer('image/png'):cv.toBuffer('image/jpeg',92));console.log(out,(fs.statSync(out).size/1e6).toFixed(2)+' MB')}
