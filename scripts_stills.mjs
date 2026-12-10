import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import path from 'path';
const times = process.argv.slice(2).map(Number);
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')});
const browserExecutable = '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';
const composition = await selectComposition({serveUrl, id: 'Tomorrow', browserExecutable});
for (const t of times) {
  const f = Math.round(t * 30);
  await renderStill({composition, serveUrl, frame: f, output: `${process.env.OUT}/s_${String(t).padStart(5,'0')}.png`, scale: 0.5, browserExecutable});
}
console.log('done');
