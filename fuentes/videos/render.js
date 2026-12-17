const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const [page,key,pref,lang]=process.argv.slice(2);const plan=JSON.parse(fs.readFileSync('plan.json'))[key];
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('http://localhost:8765/'+page+'?lang='+(lang||'es'));await p.waitForFunction(()=>window.ready);await p.evaluate(k=>window.KN=k,plan.kn);
const T=plan.kn[plan.kn.length-1][0];const cuts=[0,...plan.kn.slice(2,-1).filter((x,i)=>i%2==0).map(x=>x[0]),T];
const FPS=30;
for(let i=0;i<cuts.length-1;i++){const a=cuts[i],z=cuts[i+1];
 const tmp=`/home/claude/video/${pref}${i}.tmp.mp4`;
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-r','30',tmp]);
 for(let f=Math.round(a*FPS);f<Math.round(z*FPS);f++){await p.evaluate(t=>renderW(t),f/FPS);const buf=await p.screenshot({type:'jpeg',quality:92});
   if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();const code=await new Promise(r=>ff.on('close',r));
 if(code===0) fs.renameSync(tmp,`/home/claude/video/${pref}${i}.mp4`);console.log(pref,i,code,a,z);}
await b.close();})();
