// Uso: node render.js            -> renderiza _video_mudo.mp4 (60 s, 30 fps, 1080x1920)
//      node render.js 3 9 16     -> exporta cuadros de vista previa en esos segundos
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
const FPS = 30, DUR = 60, args = process.argv.slice(2);
process.on('unhandledRejection',e=>{console.error(e);process.exit(1)});
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const pg = await b.newPage({ viewport: { width: 540, height: 960 } });
  await pg.goto('file://' + path.join(__dirname, process.env.SRC || 'video.html'));
  await pg.evaluate('window.ready');
  const grab = async t => Buffer.from((await pg.evaluate(`window.frame(${t})`)).split(',')[1], 'base64');
  if (args.length) { for (const s of args) fs.writeFileSync(path.join(__dirname, `preview_${s}.jpg`), await grab(+s)); }
  else {
    const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-i','-',
      '-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p',path.join(__dirname,process.env.OUT || '_video_mudo.mp4')], { stdio: ['pipe','inherit','inherit'] });
    for (let i = 0; i < FPS*DUR; i++) { if (!ff.stdin.write(await grab(i/FPS))) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close();
})();
