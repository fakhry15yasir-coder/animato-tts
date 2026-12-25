const L=(a,b,x)=>a+(b-a)*x;
module.exports={
'dar-al-oud':{vid:1,css:'.fab{display:none!important}',pre:120,tap:[[43,'#next']]},
'dakin':{pre:300,tap:[[24,'#play'],[66,'#play']]},
'salsal':{pre:120,css:'.rq,[class*=rq]{display:none!important}',tap:[[14,'.sw button:nth-child(2)'],[34,'.sw button:nth-child(3)'],[54,'.sw button:nth-child(4)']]},
'palm-key':{pre:150,y:(i,ez)=>1500*ez((i-4)/80)},
'sada':{pre:60,y:(i,ez)=>820*ez((i-10)/36)+(i>46?(i-46)*3:0)},
'shahda':{pre:60,css:'.rq{display:none!important}',y:(i,ez)=>960*ez((i-14)/36)},
'qahwa-house':{pre:60,tap:[[23,'#nextS'],[45,'#nextS']]},
'milaqa':{pre:60},'miqat':{pre:60},'batla':{pre:60,y:(i,ez)=>{const c=x=>Math.max(0,Math.min(1,x)),q=x=>{x=c(x);return x*x*(3-2*x)};return Math.round(2640*(.35*c((i-14)/56)+.65*q((i-14)/56))+1120*q((i-120)/30))}},'khatwa':{pre:60},'volt':{pre:120},'orvante':{pre:60},'hibr':{pre:60},'nafah':{pre:60},'jamra':{pre:60},'tibr':{pre:60}};
