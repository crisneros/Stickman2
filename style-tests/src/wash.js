// Watercolour in code: every shape is a wash (light through pigment on white paper) with a wet edge, uneven pigment and paper grain, plus a hand-held ink line.
const {createCanvas,Path2D}=require('@napi-rs/canvas');const {rnd}=require('./set2d.js');const {exp,log,abs,min,max,floor,PI,sin,cos,hypot}=Math;
const N=1024,M=N-1;
const fbm=(cells,oct,seed,g=.55)=>{const o=new Float32Array(N*N);let amp=1,tot=0;for(let k=0;k<oct;k++){const c=cells<<k,R=rnd(seed+k*17),L=new Float32Array(c*c).map(()=>R()),s=c/N;for(let y=0;y<N;y++){const v=y*s,b=v|0,fv=v-b,sv=fv*fv*(3-2*fv),b0=b%c*c,b1=(b+1)%c*c;for(let x=0;x<N;x++){const u=x*s,a=u|0,fu=u-a,su=fu*fu*(3-2*fu),a0=a%c,a1=(a+1)%c;o[y*N+x]+=amp*((L[b0+a0]*(1-su)+L[b0+a1]*su)*(1-sv)+(L[b1+a0]*(1-su)+L[b1+a1]*su)*sv)}}tot+=amp;amp*=g}for(let i=0;i<o.length;i++)o[i]/=tot;let m=0,q=0;for(const v of o)m+=v;m/=o.length;for(const v of o)q+=(v-m)**2;q=Math.sqrt(q/o.length);for(let i=0;i<o.length;i++)o[i]=min(1,max(0,.5+(o[i]-m)/(q*5)));return o};
const TURB=fbm(5,5,3),TURB2=fbm(9,4,31),GRAN=(()=>{const a=fbm(256,2,7,.7),b=fbm(90,2,9),o=new Float32Array(N*N);for(let i=0;i<o.length;i++)o[i]=a[i]*.62+b[i]*.38;return o})();
const at=(F,x,y)=>F[((y|0)&M)*N+((x|0)&M)];
// scratch sheets by size, so that a small shape never copies a big canvas
const POOL=new Map(),scratch=(w,h)=>{const q=v=>{let s=64;while(s<v)s*=1.5;return Math.ceil(s)},a=q(w),b=q(h),key=a+'x'+b;if(!POOL.has(key)){const S1=createCanvas(a,b),S2=createCanvas(a,b);POOL.set(key,[S1,S1.getContext('2d',{willReadFrequently:true}),S2,S2.getContext('2d',{willReadFrequently:true})])}return POOL.get(key)};
const sheet=(w,h)=>{const ic=createCanvas(w,h);return{w,h,c:new Float32Array(w*h*3).fill(1),a:new Float32Array(w*h),ic,ink:ic.getContext('2d')}};
const wobble=(p,k,s,amp=1.5)=>p.map(([x,y])=>[x+(at(TURB2,x*1.7/k+s*131,y*1.7/k+s*57)-.5)*amp*4*k,y+(at(TURB2,x*1.7/k+s*71+400,y*1.7/k+s*37)-.5)*amp*4*k]);
const lin=h=>[1,3,5].map(i=>max(.012,parseInt(h.slice(i,i+2),16)/255));
// o: d density, edge wet-edge strength, g gradient [dx,dy], s seed, k scale, over: glaze on top instead of covering, soft: blur of the outline
function wash(D,pts,col,o={}){
  const k=o.k||1,s=o.s||0,d=o.d??1,ed=o.edge??1,p=wobble(pts,k,s,o.wob??1.2),mg=(o.soft||0)*2+8*k;let a=1e9,b=1e9,c=-1e9,e=-1e9;for(const[x,y]of p){a=min(a,x);b=min(b,y);c=max(c,x);e=max(e,y)}a=max(0,floor(a-mg));b=max(0,floor(b-mg));c=min(D.w,Math.ceil(c+mg));e=min(D.h,Math.ceil(e+mg));const w=c-a,h=e-b;if(w<1||h<1)return;
  const [S1,x1,S2,x2]=scratch(w,h);x1.clearRect(0,0,S1.width,S1.height);x2.clearRect(0,0,S2.width,S2.height);x1.fillStyle='#000';x1.filter=o.soft?`blur(${o.soft}px)`:'none';x1.beginPath();p.forEach(([x,y],i)=>i?x1.lineTo(x-a,y-b):x1.moveTo(x-a,y-b));x1.closePath();x1.fill();x1.filter='none';x2.filter=`blur(${(o.eb||4.2)*k}px)`;x2.drawImage(S1,0,0);x2.filter='none';
  const A=x1.getImageData(0,0,w,h).data,B=x2.getImageData(0,0,w,h).data,L=lin(col).map(log),ox=s*211+a,oy=s*97+b,gx=(o.g||[0,.25])[0]/w,gy=(o.g||[0,.25])[1]/h,over=o.over,C=D.c,AL=D.a,ts=(o.ts||1)/k,gs=1/max(.8,k*.9),gr=o.gran??1;
  for(let y=0;y<h;y++){let i=y*w,j=((y+b)*D.w+a);for(let x=0;x<w;x++,i++,j++){const m=A[i*4+3];if(!m)continue;const cv=m/255,bl=B[i*4+3]/255,t=at(TURB,(x+ox)*ts,(y+oy)*ts),g=at(GRAN,(x+a)*gs,(y+b)*gs),r=max(0,cv-bl);
    let q=d*((.55+.85*t)*(1+(g-.5)*.85*gr)+gx*(x-w/2)+gy*(y-h/2)+ed*1.75*r*(.6+.8*at(TURB2,(x+ox)*1.3/k,(y+oy)*1.3/k)));if(g>.74&&q<1.0*d)q*=1-(g-.74)*2.1*gr;if(q<0)q=0;const n=j*3,z=cv;
    if(over){const f=z;C[n]*=1-f+f*exp(L[0]*q);C[n+1]*=1-f+f*exp(L[1]*q);C[n+2]*=1-f+f*exp(L[2]*q)}else{C[n]=C[n]*(1-z)+z*exp(L[0]*q);C[n+1]=C[n+1]*(1-z)+z*exp(L[1]*q);C[n+2]=C[n+2]*(1-z)+z*exp(L[2]*q)}AL[j]=max(AL[j],z)}}
}
// lift the paper back to white under a shape (and rub out ink there)
function clear(D,pts,k=1,s=0){const x=D.ink;x.save();x.globalCompositeOperation='destination-out';x.beginPath();pts.forEach(([a,b],i)=>i?x.lineTo(a,b):x.moveTo(a,b));x.closePath();x.fill();x.restore()}
const INK='38,28,44';
function ink(x,pts,closed,w=1.6,s=0,k=1,col=INK,o={}){const P=closed?pts.concat([pts[0]]):pts,Q=[];const st=4.6*k;for(let i=0;i<P.length-1;i++){const[a,b]=P[i],[c,d]=P[i+1],l=hypot(c-a,d-b),n=max(1,Math.round(l/st));for(let j=0;j<n;j++)Q.push([a+(c-a)*j/n,b+(d-b)*j/n])}Q.push(P[P.length-1]);const n=Q.length;if(n<2)return;x.save();x.lineCap='round';x.lineJoin='round';const W=wobble(Q,k,s+3,o.wob??.8);let u=s*37;
  for(let i=0;i<n-1;i++){u+=1;const a=at(TURB2,u*9+s*53,s*211+17),gap=at(TURB,u*14+s*91,s*77+300);if(!o.solid&&gap>.80)continue;const t=i/(n-1),pr=o.taper?sin(PI*min(1,max(0,t*.92+.06)))**.6:1;x.lineWidth=max(.35,w*k*(.45+1.15*a)*pr);x.strokeStyle=`rgba(${col},${(.72+.28*a)*(o.a??1)})`;x.beginPath();x.moveTo(W[i][0],W[i][1]);x.lineTo(W[i+1][0],W[i+1][1]);x.stroke()}x.restore()}
// the finished sheet as a canvas: colour (opaque where painted) and ink on top
function finish(D,o={}){const c=createCanvas(D.w,D.h),x=c.getContext('2d'),I=x.createImageData(D.w,D.h),d=I.data;for(let i=0,n=D.w*D.h;i<n;i++){d[i*4]=D.c[i*3]*255;d[i*4+1]=D.c[i*3+1]*255;d[i*4+2]=D.c[i*3+2]*255;d[i*4+3]=o.opaque?255:D.a[i]*255}x.putImageData(I,0,0);x.drawImage(D.ic,0,0);return c}
module.exports={wash,clear,ink,sheet,finish,wobble,at,TURB,TURB2,GRAN,N,lin,fbm};
