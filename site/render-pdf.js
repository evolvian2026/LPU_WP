const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+require('path').resolve(__dirname,'index.html'),{waitUntil:'networkidle'});
await p.evaluate(()=>document.documentElement.dataset.theme='light');
await p.addStyleTag({content:`
@page{size:A4;margin:14mm 13mm 16mm}
nav{display:none}
header{padding-top:0}
section{padding:26px 0;border-bottom:0}
.w{padding:0}
h2{break-after:avoid}
h3{break-after:avoid}
tr,.st,.flaws div,.recs div,.adds article,.bar,.shift div,.steps li,.src li,.figs,.core{break-inside:avoid}
.ln{break-inside:avoid}
#verdicts,#fixes,#add,#mapping,#mix{break-before:page}
a{color:inherit;text-decoration:none}
.src a{color:#0a5cff}
.map{padding-top:14px}
`});
await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:require('path').resolve(__dirname,'../LPU_Track_Review.pdf'),format:'A4',printBackground:true,scale:0.8,
 displayHeaderFooter:true,headerTemplate:'<span></span>',
 footerTemplate:'<div style="font:8px Figtree,sans-serif;color:#777;width:100%;padding:0 13mm;display:flex;justify-content:space-between"><span>LPU technical training: track review · Hitbullseye · December 2026</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
 margin:{top:'14mm',bottom:'16mm',left:'13mm',right:'13mm'}});
await b.close();})();
