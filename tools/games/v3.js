// Batch v3 renderer.  node v3.js stills <mode> <ar|en> f1 f2 ...   |   node v3.js full <mode> <ar|en>
// Needs next to it: node_modules/@fontsource/{cairo,bebas-neue}, assets/logo_k.png (real logo), out/
const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{const [cmd,mode,lang,...fr]=process.argv.slice(2);
const b=await chromium.launch({args:['--allow-file-access-from-files','--disable-web-security']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>{console.error(e.message);process.exit(1)});
await p.goto(`file://${__dirname}/v3.html?m=${mode}&lang=${lang}`);await p.waitForFunction(()=>document.title==='ready',null,{timeout:20000});
const info=await p.evaluate(()=>info());
if(cmd==='stills'){for(const f of fr.map(Number)){const d=await p.evaluate(i=>draw(i),f);fs.writeFileSync(`${__dirname}/out/${mode}_${lang}_${f}.jpg`,Buffer.from(d.split(',')[1],'base64'));}
 console.log(mode,'N='+info.N,'perfect='+info.perfect.join(','),'answer='+info.answer);}
else{const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-g','15',`${__dirname}/out/${mode}_${lang}_v.mp4`]);
 for(let i=0;i<info.N;i++){const d=await p.evaluate(i=>draw(i),i);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));fs.writeFileSync(`${__dirname}/out/${mode}_${lang}.json`,JSON.stringify(info));console.log(mode,lang,'frames',info.N);}
await b.close();})();
