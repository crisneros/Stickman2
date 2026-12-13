// Renders scene.html to PNG frames, then a still + MP4.
// usage: node render.js [seconds=6] [fps=30]
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const { execSync } = require('child_process');

const SECS = +(process.argv[2] || 6), FPS = +(process.argv[3] || 30);
const root = __dirname, out = path.join(root, 'out'), frames = path.join(out, 'frames');
fs.rmSync(frames, { recursive: true, force: true });
fs.mkdirSync(frames, { recursive: true });

const types = { '.html': 'text/html', '.js': 'text/javascript' };
const server = http.createServer((req, res) => {
  const p = path.join(root, decodeURIComponent(req.url.split('?')[0]));
  if (!p.startsWith(root) || !fs.existsSync(p)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
}).listen(0);

(async () => {
  const port = server.address().port;
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  page.on('console', m => console.log('[page]', m.text()));
  page.on('pageerror', e => console.error('[pageerror]', e));
  await page.goto(`http://localhost:${port}/scene.html`);
  await page.waitForFunction(() => window.ready);
  const canvas = await page.$('canvas');
  const n = Math.round(SECS * FPS);
  for (let i = 0; i < n; i++) {
    await page.evaluate(t => window.renderAt(t), i / FPS);
    await canvas.screenshot({ path: path.join(frames, `f${String(i).padStart(4, '0')}.png`) });
  }
  await browser.close(); server.close();
  execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${frames}/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 ${out}/stickman.mp4`);
  const pick = Math.min(n - 1, Math.round(n * 0.4));
  fs.copyFileSync(path.join(frames, `f${String(pick).padStart(4, '0')}.png`), path.join(out, 'frame.png'));
  console.log(`done: ${n} frames, still = frame ${pick}`);
})();
