const {createCanvas}=require('@napi-rs/canvas'),fs=require('fs');const e=require('./src/engine.js');const cv=createCanvas(1920,1080),c=cv.getContext('2d');e.setCtx(c);e.setTime(1,0);
e.rect(0,0,1920,1080,'#9BD0EE');
['milo','june','pim','lad','bar','boss','gary','farm'].forEach((w,i)=>e.man({who:w,x:120+i*240,y:520,s:.95,mood:['happy','big','soft','flat','worry','angry','meh','smug'][i],thumb:i==0?1:null,hands:i==0?[[-92,-104],[110,-240]]:null}));
['band','groom','bride','teach','pet1','pet2','miloK','juneK'].forEach((w,i)=>e.man({who:w,x:120+i*180,y:1000,s:.65,walk:i<2?1:null,sit:i==6?'floor':null,mood:['shock','sad','cry','tired'][i%4]}));
e.goat({x:1600,y:760,s:.9});e.tuba(1780,960,.8);e.cake(1500,1040,.9);e.cat(1650,1030,.6,'#E9963A');e.cat(1400,860,.6,'#5B5B66',{sleep:1});
fs.writeFileSync(process.argv[2],cv.toBuffer('image/png'));
