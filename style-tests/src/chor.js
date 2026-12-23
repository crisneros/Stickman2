// One performance, shared by all four styles, so that only the look changes. From 6.9 s the flashlight rides in the backpack, so the light leaves with the thief.
// Units: Wren is about 2.5 tall, floor at y 0, x to the right. Times are seconds from the start of the test. Steps land on the music's beat (120 bpm).
(function(g){
const {sin,cos,PI,abs,min,max,exp}=Math;
const cl=(x,a=0,b=1)=>min(b,max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,ss=t=>{t=cl(t);return t*t*(3-2*t)},pr=(t,a,d)=>cl((t-a)/d),back=u=>{u=cl(u)-1;return 1+2.7*u*u*u+1.7*u*u};
const DUR=12,B0=.25,V=2.2,STAND=13.95,GO=10.5,STOP=6.6,RUN=1/6;
const P={silver:3.85,cash:7.3,window:7.3,paint:11.2,clock:13.05,toaster:15.12,counter:[14.05,18.3]};
// narration: words [text, start, end], shifted from the film
const W=[['The',5.273,5.348],['thief',5.423,5.648],['walked',5.698,5.923],['past',5.973,6.223],['the',6.248,6.298],['silver.',6.348,6.765],['Past',7.176,7.426],['the',7.451,7.501],['cash.',7.551,8.007],['Past',8.465,8.715],['a',8.74,8.765],['painting',8.815,9.34],['worth',9.39,9.615],['more',9.665,9.79],['than',9.815,9.89],['the',9.915,9.965],['house.',10.015,10.446],['And',11.234,11.334],['stole',11.384,11.659],['the',11.684,11.734],['toaster.',11.784,12.343],['It',13.761,13.836],["didn't",13.886,14.061],['even',14.086,14.311],['work.',14.361,14.761]].map(w=>[w[0],w[1]-4.6,w[2]-4.6]);
const LINES=[[0,6],[6,9],[9,17],[17,21],[21,25]].map(([a,b])=>({w:W.slice(a,b),t0:W[a][1]-.12,t1:W[b-1][2]+.35}));
const herm=(u,p0,m0,p1,m1)=>(2*u*u*u-3*u*u+1)*p0+(u*u*u-2*u*u+u)*m0+(-2*u*u*u+3*u*u)*p1+(u*u*u-u*u)*m1;
const x=t=>t<6?V*t:t<STOP?herm((t-6)/.6,V*6,V*.6,STAND,0):t<GO?STAND-.16*ss(pr(t,GO-.3,.26)):STAND-.16+5.6*(t-GO)-.55*(1-exp(-(t-GO)*5));
// feet: [landing time, x]
const F=[[],[]];for(let n=-3;n<=12;n++){const T=B0+.5*n;F[((n%2)+2)%2].push([T,n==12?STAND+.2:x(T)+.56])}F[1].push([6.7,STAND-.2]);
for(let k=0;k<9;k++){const T=GO+.08+RUN*k;F[(k+1)%2].push([T,x(T)+.5])}
const foot=(i,t)=>{const L=F[i];let k=0;while(k<L.length-1&&L[k+1][0]<=t+1e-6)k++;const a=L[k],b=L[k+1];if(!b)return{x:a[1],y:0,r:0,u:0};const run=b[0]-a[0]<.6,d=run?.2:.44,u=(t-(b[0]-d))/d;
  if(u<=0){const be=cl((x(t)-a[1]-.12)/.6);return{x:a[1]+.1*be*be,y:.16*be*be,r:-.7*be*be,u:0}} // the heel peels off while the leg trails
  const e=ss(u);return{x:lerp(a[1]+.1,b[1],e),y:lerp(.16,0,u)+sin(PI*u)*(run?.36:.42),r:lerp(-.7,.35,ss(u*1.2))*(1-ss((u-.8)*5)),u}};
const bob=t=>t<6.35?abs(sin(PI*(t-B0)/.5))*.13:t<GO?sin(t*2.2)*.012-.1*sin(PI*pr(t,6.55,.3))-.16*ss(pr(t,GO-.3,.2))+hop(t):-.1+abs(sin(PI*(t-GO-.08)/RUN))*.16;
const hop=t=>t>10.02&&t<10.2?.0:0;
const lean=t=>t<6.2?.05+.09*sin(PI*2*(t-B0)/.5-.9)*.6:t<GO?key(t,[[6.2,.05],[6.55,-.1],[6.8,.16],[7.0,.16],[7.4,-.08],[7.7,0],[9.55,0],[9.75,.05],[10.2,-.06],[10.42,-.2],[10.5,.05]])[0]:lerp(.05,.3,ss(pr(t,GO,.15)));
const key=(t,K)=>{if(t<=K[0][0])return K[0].slice(1);for(let i=1;i<K.length;i++)if(t<K[i][0]){const u=ss((t-K[i-1][0])/(K[i][0]-K[i-1][0]));return K[i].slice(1).map((v,j)=>lerp(K[i-1][j+1],v,u))}return K[K.length-1].slice(1)};
// what the flashlight points at; from 6.9 on it sits in the coat pocket and shines up
const beam=t=>key(t,[[0,2.9,1.6],[.5,3.75,2.05],[1.75,4.05,2.05],[2.15,7.25,1.95],[3.2,7.5,1.9],[3.62,11.1,3.0],[5.0,11.35,3.0],[5.5,15.05,1.75],[6.62,15.1,1.75],[6.95,14.5,4.9]]);
const pocket=t=>ss(pr(t,6.6,.3));
const cam=t=>{const f=u=>x(u)+2.45+.85*(1-ss(u/1.2));const cx=t<4.9?f(t):t<6.1?herm((t-4.9)/1.2,f(4.9),V*1.2,14.1,0):14.1,q=ss(pr(t,5.6,1.3)),q2=ss(pr(t,7.4,1.6));const z=lerp(1,1.22,q)+.06*q2;return{x:cx,y:2.15/z,z}};
// the pool of light, for the flat styles: a circle on the wall, wide behind Wren while the flashlight sits in the backpack
const pool=t=>{const b=beam(t),q=pocket(t);return{x:lerp(b[0],x(t)+.36,q),y:lerp(b[1],2.02,q),r:lerp(1.14,1.80,q)}};
const G0=6.95,G1=7.35; // hands on the toaster; toaster in the arms
const toaster=t=>{const h={x:x(t)+.6+lean(t)*.5,y:1.0+bob(t)};if(t<G0)return{x:P.toaster,y:1.6,held:0,r:0};const u=ss(pr(t,G0,G1-G0));return{x:lerp(P.toaster,h.x,u),y:lerp(1.6,h.y,u)+sin(PI*u)*.35,held:u,r:sin(PI*u)*-.22+(t>GO?sin(t*37)*.05:0)}};
const reach=t=>ss(pr(t,6.66,.27));
// the face: turn to the camera 0..1, eyes x and y, lid 0 open..1 shut, wide 0..1, joy 0..1 (happy shut eyes)
const face=t=>{const k=key(t,[[0,0,.8,.0,.42,0],[6.1,0,.8,0,.42,0],[6.35,.12,.8,-.1,0,1],[7.3,.25,.6,.4,0,.9],[7.62,.78,0,0,.25,0],[7.9,.78,-.95,0,.5,0],[8.25,.78,-.95,0,.5,0],[8.4,.78,.95,0,.5,0],[8.8,.78,.95,0,.5,0],[8.95,.78,0,0,.15,.1],[9.42,.78,0,0,.15,.1],[9.55,.5,.5,.9,.9,0],[9.9,.5,.4,.9,.3,.5],[10.05,.62,0,.2,0,1],[10.38,.7,0,0,0,1],[10.5,.2,.6,0,.2,.6],[10.7,0,.9,0,.2,.6]]);const bl=[1.42,3.08,4.83,8.98].some(b=>t>=b&&t<b+.12);return{turn:k[0],ex:k[1],ey:k[2],lid:bl?1:0,wide:k[3],smile:k[4],joy:t>=9.98&&t<10.42?1:0}};
// the lady in the painting: 0 smug, 1 shocked, 2 cross
const lady=t=>({ex:cl((x(t)-P.paint)/3,-1,1),ey:t<3.6?-.2:.5,mood:t<5.55?0:t<8.6?1:2,smug:ss(pr(t,3.7,.4))});
const SPR=9.5,spring=t=>t<SPR?0:t<SPR+.12?ss(pr(t,SPR,.12))*1.15:.92+.24*exp(-(t-SPR-.12)*4.5)*cos((t-SPR-.12)*26); // the broken toaster gives up
const pend=t=>sin(PI*(t-B0)/.5);
const lineAt=t=>LINES.find(l=>t>=l.t0&&t<l.t1),wordAt=(l,t)=>{let i=-1;l.w.forEach((w,k)=>{if(t>=w[1]-.02)i=k});return i};
// drum and sound events, for the music and effects
const EV={steps:F[0].concat(F[1]).filter(f=>f[0]>=0&&f[0]<DUR).map(f=>[+f[0].toFixed(3),f[0]>GO?1:0]).sort((a,b)=>a[0]-b[0]),grab:G0,lift:G1,look:[7.9,8.4,8.95],spring:SPR,joy:9.98,go:GO,swing:[2.0,3.5,5.35],stop:STOP,shock:5.55,huff:8.6};
g.CH={DUR,B0,P,W,LINES,x,foot,bob,lean,beam,pocket,pool,cam,toaster,reach,face,lady,spring,pend,lineAt,wordAt,SPR,G0,G1,GO,STAND,EV,cl,lerp,ss,pr,key,back};
if(typeof module!=='undefined'){module.exports=g.CH;
if(require.main===module){const fps=+process.argv[2]||12,N=DUR*fps,o=[];for(let k=0;k<N;k++){const t=k/fps;o.push({t,x:x(t),f0:foot(0,t),f1:foot(1,t),bob:bob(t),lean:lean(t),beam:beam(t),pocket:pocket(t),cam:cam(t),toaster:toaster(t),reach:reach(t),face:face(t),lady:lady(t),spring:spring(t),pend:pend(t),run:t>GO?1:0})}console.log(JSON.stringify({fps,P,LINES,EV,frames:o}))}}
})(globalThis);
