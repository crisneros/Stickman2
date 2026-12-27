// node render.js outDir worker workers [first] [last]   -> 24 pictures a second, in pieces of 10 seconds; each worker does every n-th piece
const {createCanvas}=require('@napi-rs/canvas'),{spawn}=require('child_process'),fs=require('fs');const {render,TL}=require('./src/film.js');
const [,,dir,w,n,a,b]=process.argv,F=24,CH=10*F,total=Math.round(TL.dur*F);
(async()=>{const cv=createCanvas(1920,1080),c=cv.getContext('2d');for(let k=+w;k*CH<total;k+=+n){if((a&&k<+a)||(b&&k>+b))continue;const o=`${dir}/c${String(k).padStart(3,'0')}.mp4`;if(fs.existsSync(o))continue;
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r',F,'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf',process.env.CRF||'20','-g','120','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-f','mp4',o+'.tmp'],{stdio:['pipe','inherit','inherit']});
 const done=new Promise((r,j)=>ff.on('close',x=>x?j(Error('ffmpeg '+x)):r()));
 for(let i=k*CH;i<Math.min(total,(k+1)*CH);i++){render(c,i);const d=cv.data();if(!ff.stdin.write(Buffer.from(d)))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await done;fs.renameSync(o+'.tmp',o);console.log(o,new Date().toISOString().slice(11,19))}})();
