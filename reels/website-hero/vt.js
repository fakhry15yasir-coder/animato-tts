const VT=()=>{let s=7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};
 let now=0,id=1;const T=new Map(),R=new Map(),D0=1798000000000;performance.now=()=>now;Date.now=()=>D0+now;
 window.__raf=window.requestAnimationFrame.bind(window);
 window.requestAnimationFrame=f=>{R.set(++id,f);return id};window.cancelAnimationFrame=i=>R.delete(i);
 window.setTimeout=(f,d=0,...a)=>{T.set(++id,{f,t:now+(+d||0),a});return id};window.setInterval=(f,d=0,...a)=>{T.set(++id,{f,t:now+Math.max(+d,4),a,i:Math.max(+d,4)});return id};
 window.clearTimeout=window.clearInterval=i=>T.delete(i);Element.prototype.setPointerCapture=()=>{};
 window.open=()=>null;
 window.__step=dt=>{now+=dt;for(const [i,x] of [...T])if(T.has(i)&&x.t<=now){if(x.i)x.t=now+x.i;else T.delete(i);try{typeof x.f=='function'&&x.f(...x.a)}catch(e){}}
  const r=[...R];R.clear();for(const[,f]of r)try{f(now)}catch(e){}
  for(const a of document.getAnimations()){try{if(a.playState!='paused')a.pause();const e=a.effect.getComputedTiming().endTime,n=(+a.currentTime||0)+dt;if(n>=e&&e!=Infinity)a.finish();else a.currentTime=n}catch(e){}}}};
module.exports=VT;
