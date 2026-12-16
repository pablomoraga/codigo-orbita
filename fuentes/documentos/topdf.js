const {chromium}=require('playwright');
(async()=>{const [,,src,dst]=process.argv;const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
const p=await b.newPage();await p.goto('file://'+src,{waitUntil:'networkidle'});await p.waitForTimeout(500);
await p.pdf({path:dst,preferCSSPageSize:true,printBackground:true});await b.close();})();
