const {CH}=require('./src/film.js'),fs=require('fs');const f=t=>{const m=Math.round(t*1000),p=(x,n=2)=>String(x).padStart(n,'0');return `${p(Math.floor(m/36e5))}:${p(Math.floor(m/6e4)%60)}:${p(Math.floor(m/1e3)%60)},${p(m%1000,3)}`};
fs.writeFileSync(process.argv[2],CH.map((c,i)=>`${i+1}\n${f(c.t0)} --> ${f(c.end)}\n${c.w.map(x=>x[0]).join(' ')}\n`).join('\n'));
