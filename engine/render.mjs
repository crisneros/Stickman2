// node engine/render.mjs <episode> sheet [times...]   -> out/sheet_*.jpg (one still per shot, or given times)
// node engine/render.mjs <episode> video [workers=4]  -> out/picture.mp4
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { spawn, execFileSync } from 'child_process';
const { chromium } = createRequire(import.meta.url)('playwright'); const ROOT = path.resolve(import.meta.dirname, '..'), OUT = ROOT + '/out'; fs.mkdirSync(OUT, { recursive: true });
const [ep, mode, ...rest] = process.argv.slice(2), TY = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(new URL(q.url, 'http://x').pathname)); if (!f.startsWith(ROOT) || !fs.existsSync(f)) return r.writeHead(404).end(); r.writeHead(200, { 'content-type': TY[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1'); await new Promise(r => srv.once('listening', r));
const open = async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.on('console', m => m.type() === 'error' && console.log('PAGE', m.text())); p.on('pageerror', e => console.log('ERR', e.stack)); await p.goto(`http://127.0.0.1:${srv.address().port}/engine/page.html?ep=${ep}`); await p.waitForFunction('window.ready', null, { timeout: 60000 }); return { b, p }; };
const shoot = async (p, t) => Buffer.from(await p.evaluate(t => grab(t), t), 'base64');
if (mode === 'sheet') {
  const { b, p } = await open(), info = await p.evaluate('info'), ts = rest.length ? rest.map(Number) : info.cuts.map(([s, e]) => s + (e - s) * .72);
  fs.rmSync(OUT + '/st', { recursive: true, force: true }); fs.mkdirSync(OUT + '/st'); const t0 = Date.now(); for (const [i, t] of ts.entries()) fs.writeFileSync(`${OUT}/st/${String(i).padStart(3, '0')}.jpg`, await shoot(p, t)); console.log(ts.length, 'stills', Date.now() - t0, 'ms', info.frames, 'frames'); await b.close();
} else {
  const W = +(rest[0] || 4), probe = await open(), { frames } = await probe.p.evaluate('info'); await probe.b.close(); const n = Math.ceil(frames / W), t0 = Date.now();
  await Promise.all([...Array(W).keys()].map(async w => { const { b, p } = await open(), f = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-vf', 'scale=in_range=full:out_range=tv', '-threads', '1', `${OUT}/part${w}.mp4`], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = w * n; i < Math.min(frames, (w + 1) * n); i++) { if (!f.stdin.write(await shoot(p, (i + .5) / 30))) await new Promise(r => f.stdin.once('drain', r)); if (w === 0 && i % 60 === 0) console.log(i, '/', n, ((Date.now() - t0) / 1000).toFixed(0) + 's'); } f.stdin.end(); await new Promise(r => f.on('close', r)); await b.close(); }));
  fs.writeFileSync(OUT + '/parts.txt', [...Array(W).keys()].map(w => `file 'part${w}.mp4'`).join('\n')); execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', OUT + '/parts.txt', '-c', 'copy', OUT + '/picture.mp4']); console.log('done', frames, ((Date.now() - t0) / 1000).toFixed(0) + 's');
}
srv.close();
