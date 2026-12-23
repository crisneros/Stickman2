// node render2d.js <paper|water|hose> <outdir> [workers] [first second] [file name]
// Draws the 12-second scene and writes <outdir>/<name>.mkv (H.264, near lossless). Each worker draws its own stretch.
const {createCanvas}=require('@napi-rs/canvas'),{spawn,fork}=require('child_process'),fs=require('fs');
const [,,s,o,n='2',from='0',name=s,w]=process.argv,{render,fps}=require('./src/'+s+'.js'),F=Math.round(+from*fps),N=12*fps-F;
if(w===undefined){
  fs.mkdirSync(o,{recursive:true});const t0=Date.now();let k=0,bad=0;
  for(let i=0;i<+n;i++)fork(__filename,[s,o,n,from,name,String(i)]).on('exit',c=>{if(c)bad=1;if(++k<+n)return;if(bad){console.error('a worker failed');process.exit(1)}
    fs.writeFileSync(`${o}/${name}.txt`,Array.from({length:+n},(_,i)=>`file '${name}_${i}.mkv'`).join('\n'));
    spawn('ffmpeg',['-loglevel','error','-y','-f','concat','-i',`${o}/${name}.txt`,'-c','copy',`${o}/${name}.mkv`],{stdio:'inherit'}).on('exit',c=>{console.log(name,N,'frames',((Date.now()-t0)/1000|0)+' s');process.exit(c)})})
}else{
  const a=F+Math.floor(N*w/n),b=F+Math.floor(N*(+w+1)/n),c=createCanvas(1920,1080),x=c.getContext('2d'),f=spawn('ffmpeg',['-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r',String(fps),'-i','-','-c:v','libx264','-preset','veryfast','-qp','6','-pix_fmt','yuv444p',`${o}/${name}_${w}.mkv`],{stdio:['pipe','inherit','inherit']});
  (async()=>{for(let k=a;k<b;k++){render(x,k/fps);if(!f.stdin.write(Buffer.from(c.data())))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();f.on('exit',c=>process.exit(c))})()
}
