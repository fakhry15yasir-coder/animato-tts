
const PH=location.pathname.endsWith('phone.html'),IN=90,N=510,$=i=>document.getElementById(i),F=$('f'),W=()=>F.contentWindow,D=()=>F.contentDocument;
const cl=x=>Math.max(0,Math.min(1,x)),ez=x=>x<.5?8*x**4:1-(-2*x+2)**4/2,sm=x=>x*x*(3-2*x);window.N=N;
const step=n=>{for(let i=0;i<n;i++)W().__step(1000/60)};window.step=step;
let C,Y;const T=[[32,'#nextS'],[64,'#nextS'],[96,'#nextS'],[168,'[data-quick=matcha]'],[192,'#hgrid [data-cust=latte] .ph'],[216,'[data-k=L]'],[232,'[data-k=oat]'],[270,'#custAdd']];
const rect=s=>D().querySelector(s).getBoundingClientRect(),top_=s=>rect(s).top+W().scrollY;
window.prep=async()=>{C=await(await fetch('code.json')).json();const d=D(),st=d.createElement('style');st.textContent='.demo,.prog{display:none!important}html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}*:focus,*:focus-visible{outline:none!important}'+(PH?'.sheet{padding-bottom:34px!important}':'');d.head.append(st);[...d.images].forEach(i=>i.loading='eager');await d.fonts.ready};
window.warm=()=>{Y=PH?{menu:top_('#htabs')-84,loy:top_('#hr')-100}:{menu:top_('#htabs')-150,loy:top_('.lcard')-300};D().getElementById('prevS').click();step(120)};
let P=[620,420];
const M=[];window.film=i=>{const k=i-IN;
 if(k<0){if(PH){document.body.style.opacity=0;if(k==-10)D().getElementById('nextS').click();if(k>=-10)step(2);return [620,420]}
  const p=30+i*.8,n=Math.floor(p),fr=p-n;let h='';const y0=570;h+=`<div id=ln style="left:0;top:${y0}px"></div>`;for(let j=n-24;j<=n;j++){if(j<0)continue;const y=y0+(j-n)*25;h+=`<i style="top:${y}px">${j+1}</i><div style="top:${y}px;${j==n?`clip-path:inset(0 ${100-Math.max(.18,fr)*100}% 0 0)`:''}">${C[j%C.length]}</div>`}
  $('code').innerHTML=h;$('bar').textContent='Fakhry Studio';$('cur').style.display='none';if(k==-10)D().getElementById('nextS').click();if(k>=-10)step(2);return [620+30*Math.sin(i*.05),420]}
 document.body.style.opacity=1;if(!PH){$('ed').style.display='none';$('cur').style.display=''}
 const s=D().getElementById('cust');if(!D().body.classList.contains('lock')){let y=k<124?0:k<154?Y.menu*ez((k-124)/30):k<290?Y.menu:k<324?Y.menu+(Y.loy-Y.menu)*ez((k-290)/34):Y.loy+(k-324)*.06;W().scrollTo(0,y)}
 if(k>=238&&k<=252)s.scrollTop=(s.scrollHeight-s.clientHeight)*sm((k-238)/14);
 if(k==185||k==288)D().getElementById('toast').classList.remove('show');
 for(const[f,q]of T){if(k>=f-14&&k<=f){if(k==f-14)M[0]=[...P];const r=rect(q),a=[r.left+r.width/2+4,r.top+r.height/2+4],e=sm((k-f+14)/14);P=[M[0][0]+(a[0]-M[0][0])*e,M[0][1]+(a[1]-M[0][1])*e]}
  if(k==f)D().querySelector(q).click()}
 step(2);
 if(PH){const o=+getComputedStyle(D().getElementById('ov')).opacity,hc=(getComputedStyle(D().getElementById('hd')).backgroundColor.match(/[\d.]+/g)||[]).map(Number),ha=Math.min(1,(hc.length>3?hc[3]:1)/.9),bc=getComputedStyle(D().body).backgroundColor.match(/[\d.]+/g).map(Number);$('sb').style.background=`rgb(${[251,243,232].map((v,j)=>v*ha+bc[j]*(1-ha)).join()})`;$('dim').style.opacity=o*.45}
 else{const c=T.some(([f])=>k>=f-1&&k<f+4);$('cur').style.cssText+=`;left:${P[0]}px;top:${P[1]}px;transform:${c?'scale(.82)':'none'}`}
 let rp=$('rp');if(!rp){rp=document.createElement('div');rp.id='rp';document.body.append(rp)}const h=T.filter(([f])=>k>=f-1&&k<f+11)[0];if(h){const q=(k-h[0]+1)/12;if(k==h[0]-1){const r=rect(h[1]);rp.dataset.x=r.left+r.width/2;rp.dataset.y=r.top+r.height/2+(PH?59:0)}const z=(PH?34:44)*(.5+q);rp.style.cssText=`position:absolute;z-index:8;border-radius:50%;left:${rp.dataset.x-z}px;top:${rp.dataset.y-z}px;width:${2*z}px;height:${2*z}px;background:rgba(255,255,255,${.45*(1-q)});border:3px solid rgba(255,255,255,${1-q});box-shadow:0 0 0 2px rgba(42,26,18,${.35*(1-q)})`}else rp.style.cssText='display:none';
 return P}