// Joins the reel: 4 x (title card + scene), then all four side by side in step, then the question.
// node reel.js workDir audio.wav out.mp4        (out.jpg = only the picture with the four names; HERO=seconds picks another moment)
//   workDir holds  <style>/<style>.mkv (scenes), hose/hose_open.mkv (1930s from 6.25 s, without the closing iris), cards/<style>_card.mkv
//   env: STYLE_FONTS, CLAY_FRAMES (Blender frames), CLAY_CAP (clay caption sheets), CLAY_SIGN (sign pass)
const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas'),{execFileSync:run}=require('child_process'),fs=require('fs');
const [,,D,AU,OUT]=process.argv,FD=process.env.STYLE_FONTS;GlobalFonts.registerFromPath(FD+'/fredoka-700-normal.ttf','Fred');
const S=['clay','paper','water','hose'],NAME=['Clay','Cut paper','Watercolor','1930s cartoon'];
const DISC=[[961,373,126],[960,372,140],[960,356,146],[960,378,178]];                         // where the number sits on each title card
const G0=6.25,GRID=5.75,HOLD=3.25,HERO=+process.env.HERO||10.17,qw=948,qh=533,PX=[8,964],PY=[4,543];             // grid start in the scene, lengths, picture for the question
const scene=s=>`${D}/${s}/${s}.mkv`,card=s=>`${D}/cards/${s}_card.mkv`,ff=a=>run('ffmpeg',['-loglevel','error','-y',...a],{stdio:'inherit'});
(async()=>{
  const T=D+'/tmp/';fs.mkdirSync(T,{recursive:true});
  const badge=[];
  for(let i=0;i<4;i++){const s=S[i];
    ff(['-ss',i===3?'1.5':'1.7','-i',card(s),'-frames:v','1','-vf','scale=in_color_matrix=bt601:in_range=tv,format=rgb24',`${T}c${i}.png`]);
    // the same moment of each scene, drawn again without its caption
    if(i===0)run('node',[__dirname+'/src/claypost.js',process.env.CLAY_FRAMES,process.env.CLAY_CAP,T+'h0.jpg',String(Math.round(HERO*12))],{stdio:'inherit',env:{...process.env,NOCAP:'1'}});
    else{const c=createCanvas(1920,1080);require('./src/chor.js').lineAt=()=>null;require(`./src/${s}.js`).render(c.getContext('2d'),HERO);fs.writeFileSync(`${T}h${i}.jpg`,c.toBuffer('image/jpeg',96))}
    // number badge, cut out of the title card
    const im=await loadImage(`${T}c${i}.png`),[cx,cy,r]=DISC[i],c=createCanvas(300,300),x=c.getContext('2d');x.beginPath();x.arc(150,150,140,0,7);x.clip();x.drawImage(im,cx-r,cy-r,2*r,2*r,10,10,280,280);badge.push(c)}
  const over=createCanvas(1920,1080),o=over.getContext('2d'),end=createCanvas(1920,1080),e=end.getContext('2d'),pic=[];
  const put=(x,i,bx,by,r)=>{x.shadowColor='rgba(0,0,10,.7)';x.shadowBlur=16;x.shadowOffsetY=5;x.drawImage(badge[i],bx,by,r,r);x.shadowColor='transparent';x.shadowOffsetY=0};
  for(let i=0;i<4;i++){put(o,i,PX[i%2]+18,PY[i>>1]+16,92);pic.push(await loadImage(`${T}h${i}.jpg`))}
  // the question: the names pop in one after another (src/sound.py has a pop for each), t = seconds
  const question=t=>{e.globalAlpha=1;e.fillStyle='#0b0b16';e.fillRect(0,0,1920,1080);e.imageSmoothingQuality='high';
    for(let i=0;i<4;i++){const X=PX[i%2],Y=PY[i>>1],u=Math.max(0,Math.min(1,(t-.04-.15*i)/.22)),s=1+2.6*(u-1)**3+1.6*(u-1)**2;e.globalAlpha=1;e.drawImage(pic[i],X,Y,qw,qh);if(u<=0)continue;
      e.globalAlpha=Math.min(1,u*2);const g=e.createLinearGradient(0,Y+qh-190,0,Y+qh);g.addColorStop(0,'rgba(5,5,20,0)');g.addColorStop(.55,'rgba(5,5,20,.78)');g.addColorStop(1,'rgba(5,5,20,.92)');e.fillStyle=g;e.fillRect(X,Y+qh-190,qw,190);
      e.save();e.translate(X+90,Y+qh-82);e.scale(s,s);put(e,i,-64,-64,128);e.font='78px Fred';e.textBaseline='middle';e.fillStyle='#fff';e.shadowColor='rgba(0,0,10,.8)';e.shadowBlur=14;e.fillText(NAME[i],86,4);e.restore()}};
  if(OUT.endsWith('.jpg')){question(9);fs.writeFileSync(OUT,end.toBuffer('image/jpeg',93));return}
  fs.writeFileSync(T+'over.png',over.toBuffer('image/png'));for(let k=0;k<24;k++){question(k/24);fs.writeFileSync(`${T}end${String(k).padStart(2,'0')}.png`,end.toBuffer('image/png'))}
  // the clips are bt601 (what ffmpeg makes from RGB); the film is bt709
  const M='in_color_matrix=bt601:out_color_matrix=bt709:in_range=tv:out_range=tv',inp=[],f=[];
  S.forEach((s,i)=>{inp.push('-i',card(s),'-i',scene(s));f.push(`[${2*i}:v]fps=24,trim=duration=2,setpts=PTS-STARTPTS,scale=${M},format=yuv420p,setsar=1[a${i}]`,`[${2*i+1}:v]fps=24,trim=duration=12,setpts=PTS-STARTPTS,scale=${M},format=yuv420p,setsar=1[b${i}]`)});
  S.forEach((s,i)=>{inp.push(...(i===3?['-i',`${D}/hose/hose_open.mkv`]:['-ss',String(G0),'-i',scene(s)]));f.push(`[${8+i}:v]fps=24,trim=duration=${GRID},setpts=PTS-STARTPTS,scale=${qw}:${qh}:flags=lanczos:${M},format=yuv444p,setsar=1[q${i}]`)});
  inp.push('-loop','1','-framerate','24','-t',String(GRID),'-i',T+'over.png','-framerate','24','-i',T+'end%02d.png','-i',AU);
  f.push(`color=0x0b0b16:s=1920x1080:r=24:d=${GRID},format=yuv444p[bg]`,`[bg][q0]overlay=${PX[0]}:${PY[0]}[g0]`,`[g0][q1]overlay=${PX[1]}:${PY[0]}[g1]`,`[g1][q2]overlay=${PX[0]}:${PY[1]}[g2]`,`[g2][q3]overlay=${PX[1]}:${PY[1]}[g3]`,
    '[12:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva444p[ov]',`[g3][ov]overlay=0:0,format=yuv420p,setsar=1,trim=duration=${GRID},setpts=PTS-STARTPTS[g]`,`[13:v]tpad=stop_mode=clone:stop_duration=${HOLD},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1,trim=duration=${HOLD},setpts=PTS-STARTPTS[e]`,
    '[a0][b0][a1][b1][a2][b2][a3][b3][g][e]concat=n=10:v=1[out]');
  ff([...inp,'-filter_complex',f.join(';'),'-map','[out]','-map','14:a','-c:v','libx264','-preset',process.env.PRESET||'slow','-crf','18','-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-t',String(56+GRID+HOLD),OUT]);
  console.log('done')})();
