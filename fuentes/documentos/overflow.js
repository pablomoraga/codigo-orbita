const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const p=await b.newPage();
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(400);
const r=await p.$$eval('.pg',els=>els.map((e,i)=>{const pr=e.getBoundingClientRect();let maxb=0;e.querySelectorAll('*').forEach(c=>{if(c.classList.contains('ftr')||c.closest('.ftr'))return;const q=c.getBoundingClientRect();if(q.height>0)maxb=Math.max(maxb,q.bottom-pr.top);});const f=e.querySelector('.ftr');const ft=f?f.getBoundingClientRect().top-pr.top:pr.height;return {i,content:Math.round(maxb),footer:Math.round(ft)};}));
const bad=r.filter(x=>x.content>x.footer-2);console.log('páginas:',r.length,'con solape:',JSON.stringify(bad));
const m=r.map(x=>x.footer-x.content);console.log('margen mínimo (px):',Math.min(...m));await b.close();})();
