import {bundle} from '@remotion/bundler';
import {renderMedia, renderStill, selectComposition} from '@remotion/renderer';
import path from 'path';
const mode = process.argv[2];
const CH = '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';
const serveUrl = await bundle({entryPoint: path.resolve('src/index.jsx'), publicDir: path.resolve('public')});
const composition = await selectComposition({serveUrl, id: 'Lullaby', browserExecutable: CH});
if (mode === 'stills') {
  const ts = process.argv.slice(3).map(Number);
  for (const t of ts) await renderStill({composition, serveUrl, frame: Math.round(t * 60), output: `out/still_${t}.png`, scale: 0.5, browserExecutable: CH});
} else {
  const final = mode === 'final';
  await renderMedia({composition, serveUrl, codec: 'h264', outputLocation: path.resolve(final ? 'out/raw4k.mp4' : 'out/preview.mp4'), scale: final ? 2 : 0.5,
    crf: final ? 16 : 23, imageFormat: final ? 'png' : 'jpeg', browserExecutable: CH, concurrency: 4,
    onProgress: ({progress}) => { if (Math.round(progress * 100) % 10 === 0) process.stdout.write(Math.round(progress * 100) + '% '); }});
}
console.log('done', (await import('fs')).existsSync(path.resolve('out/raw4k.mp4')));
