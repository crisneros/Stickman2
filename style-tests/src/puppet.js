// Where Wren's joints are at time t, in world units, for the flat styles.
const C=require('./chor.js');const {sin,cos,PI,atan2,hypot,min,max}=Math;const {lerp,ss,pr,cl}=C;
function rig(t){
  const x=C.x(t),bob=C.bob(t),le=C.lean(t),F=C.face(t),T=C.toaster(t),rh=C.reach(t),pk=C.pocket(t),run=t>C.GO,hold=T.held,walk=t<6.4,L=C.pool(t);
  const B=(a,b)=>[x+a*cos(le)+(b-.45)*sin(le),bob+.45-a*sin(le)+(b-.45)*cos(le)];
  const bt=run?lerp(.8,.15,ss(pr(t,C.GO,.3))):lerp(lerp(0,-.1,rh),.85,ss(pr(t,C.G0+.1,.5))); // 0 side-on, 1 front
  const neck=B(.02+.04*(1-bt),1.22),ht=le*.45+(walk?.05*sin(2*PI*(t-.25)/.5):0)+(F.joy?.10*sin((t-10)*9):0),head=[neck[0]+.45*sin(ht)+.05*(1-F.turn),neck[1]+.45*cos(ht)],fx=lerp(.27,.03,F.turn);
  const sw=walk?.05*sin(2*PI*(t-.25)):0,h0=[x+.68+sw,1.02+bob*1.1],ang=atan2(L.y-h0[1],L.x-h0[0]);
  const hx=.16*hold,hy=-.09*hold,TT=(a,b)=>[T.x+hx+a*cos(-T.r-le*.6*hold)-b*sin(-T.r-le*.6*hold),T.y+hy+a*sin(-T.r-le*.6*hold)+b*cos(-T.r-le*.6*hold)];
  const near0=h0,far0=[x+.40+.10*sin(2*PI*(t-.25)/.5),1.20+bob+.07*cos(2*PI*(t-.25)/.5)],nT=TT(-.43,-.12),fT=TT(.44,-.10),mix=(a,b,u)=>[lerp(a[0],b[0],u),lerp(a[1],b[1],u)];
  const near=mix(near0,nT,run?1:rh),far=mix(far0,fT,run?1:rh);
  const elbow=(s,h,side,len)=>{const d=hypot(h[0]-s[0],h[1]-s[1])||1,k=Math.sqrt(max(0,(len*len-d*d)))/2,nx=(h[1]-s[1])/d,ny=-(h[0]-s[0])/d;return[(s[0]+h[0])/2+nx*k*side,(s[1]+h[1])/2+ny*k*side]};
  const shN=B(-.04-.16*bt,1.08),shF=B(.16+.10*bt,1.08);
  const feet=[C.foot(0,t),C.foot(1,t)].map((f,i)=>{const p=[f.x-.10,f.y],r=f.r;return{p,r,an:[p[0]-.30*sin(r),p[1]+.32*cos(r)],hip:B(i?.10:-.08,.55),u:f.u}});
  const torch=pk<.5?{p:[h0[0],h0[1]],a:ang,held:1}:{p:B(-.40+.10*bt,1.36),a:PI/2+.18-le,held:0};
  return{t,x,bob,le,B,F,T,TT,hold,rh,pk,run,walk,bt,neck,head,ht,fx,near,far,eN:elbow(shN,near,1,.92),eF:elbow(shF,far,1,.92),shN,shF,feet,torch,L,spr:C.spring(t),lady:C.lady(t),pend:C.pend(t),cam:C.cam(t)};
}
// placing a local shape: H(rig) head space, y up
const place=(c,a,s=1)=>p=>p.map(([x,y])=>[c[0]+(x*cos(a)+y*sin(a))*s,c[1]+(-x*sin(a)+y*cos(a))*s]);
module.exports={rig,place};
