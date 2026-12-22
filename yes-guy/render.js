// node render.js outDir fps scale worker workers  -> each worker renders its own chunks
const {createCanvas}=require('@napi-rs/canvas'),{spawn}=require('child_process'),fs=require('fs');const {render,TL}=require('./src/film.js');
const [,,dir,fps,sc,w,n,lim]=process.argv;const F=+fps,Z=+sc,W=1920*Z,H=1080*Z,total=lim?+lim:Math.round(TL.dur*F),CH=20*F;
(async()=>{const cv=createCanvas(W,H),c=cv.getContext('2d');for(let k=+w;k*CH<total;k+=+n){const o=`${dir}/c${String(k).padStart(3,'0')}.mp4`;if(fs.existsSync(o))continue;
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',`${W}x${H}`,'-r',fps,'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-tune','animation','-crf','20','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-f','mp4',o+'.tmp'],{stdio:['pipe','inherit','inherit']});
 const done=new Promise((r,j)=>ff.on('close',x=>x?j(Error('ffmpeg '+x)):r()));
 for(let i=k*CH;i<Math.min(total,(k+1)*CH);i++){c.setTransform(Z,0,0,Z,0,0);render(c,i/F);const b=cv.data();if(!ff.stdin.write(Buffer.from(b)))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await done;fs.renameSync(o+'.tmp',o);console.log(o)}})();
