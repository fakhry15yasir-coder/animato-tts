const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:340}});
const H=(body,css='')=>`<html><head><link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@500;700;800&display=swap" rel="stylesheet"><style>html,body{margin:0;background:transparent}div{width:1080px;height:340px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;direction:rtl;font:800 70px/1.3 Alexandria;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.5)}${css}</style></head><body><div>${body}</div></body></html>`;
const shots=[['t_without.png',H('<p style="margin:0">موقعك <span style="color:#ff5a4e">بدون</span><br>فخري ستوديو</p>')],
['t_with.png',H('<p style="margin:0">موقعك <span style="color:#f3c56b">مع</span><br>فخري ستوديو</p>')],
['t_end.png',H('<span style="font-size:84px;letter-spacing:.5px">فخري ستوديو</span><span style="font:600 40px/1.6 Alexandria;color:#e9dccb;margin-top:10px">علّق "موقع" وأرسل لك التفاصيل</span>')]];
for(const [f,h] of shots){await p.setContent(h);await p.waitForTimeout(2000);await p.screenshot({path:f,omitBackground:true});}
await b.close()})();
