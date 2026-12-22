// node frame.js out.png t1 t2 ...  -> contact sheet
const {createCanvas}=require('@napi-rs/canvas'),fs=require('fs');const {render}=require('./src/film.js');
const [,,o,...ts]=process.argv;const T=ts.map(Number),cols=T.length>4?3:T.length>1?2:1,z=cols==1?1:cols==2?.5:.42;const a=createCanvas(1920,1080),x=a.getContext('2d'),w=Math.round(1920*z),h=Math.round(1080*z),r=Math.ceil(T.length/cols);const s=createCanvas(w*cols,h*r),y=s.getContext('2d');
T.forEach((t,i)=>{render(x,t);y.drawImage(a,i%cols*w,Math.floor(i/cols)*h,w,h);y.font='20px Fred700';y.fillStyle='#f0f';y.fillText(t.toFixed(1),i%cols*w+6,Math.floor(i/cols)*h+22)});fs.writeFileSync(o,s.toBuffer('image/jpeg',86));
