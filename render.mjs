import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition} from '@remotion/renderer';
import path from 'path';
const scale = Number(process.argv[2] || 1);
const out = process.argv[3];
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')});
const browserExecutable = '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';
const composition = await selectComposition({serveUrl, id: 'Tomorrow', browserExecutable});
let last = 0;
await renderMedia({composition, serveUrl, codec: 'h264', outputLocation: out, scale, crf: scale > 1 ? 16 : 20,
  imageFormat: scale > 1 ? 'png' : 'jpeg', concurrency: 4, browserExecutable, audioCodec: 'aac', audioBitrate: '320k',
  onProgress: ({progress}) => { if (progress - last > 0.1) { last = progress; console.log((progress*100).toFixed(0)+'%'); } }});
console.log('done');
