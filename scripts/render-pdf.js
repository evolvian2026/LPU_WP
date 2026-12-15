// Render a review page to an A4 PDF.
// Usage: node scripts/render-pdf.js <page.html> <out.pdf> "<footer text>" "<#ids that start a new page>" ["<extra print CSS>"]
// Footer text "-" renders no footer (same margins), for PDFs whose footer is stamped afterwards.
const {chromium}=require('playwright');
const path=require('path');
const [src,out,foot,breaks,extra]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+path.resolve(src),{waitUntil:'networkidle'});
await p.evaluate(()=>document.documentElement.dataset.theme='light');
await p.addStyleTag({content:`
@page{size:A4}
nav{display:none}
header{padding-top:0}
section{padding:26px 0;border-bottom:0}
.w{padding:0}
h2,h3{break-after:avoid}
tr,.st,.flaws>div,.recs>div,.adds article,.bar,.shift>div,.steps li,.src li,.figs,.core,.ln,.lr,.pl,.tpl,.changes,.mod,.t6 article,.box{break-inside:avoid}
${breaks?breaks+'{break-before:page}':''}
a{color:inherit;text-decoration:none}
.src a{color:#0a5cff}
.map{padding-top:14px}
${extra||''}
`});
await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:path.resolve(out),format:'A4',printBackground:true,scale:0.8,
 displayHeaderFooter:foot!=='-',headerTemplate:'<span></span>',
 footerTemplate:`<div style="font:8px Figtree,sans-serif;color:#777;width:100%;padding:0 13mm;display:flex;justify-content:space-between"><span>${foot||''}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`,
 margin:{top:'14mm',bottom:'16mm',left:'13mm',right:'13mm'}});
await b.close();})();
