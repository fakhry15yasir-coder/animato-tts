import json,subprocess,os
S='/tmp/claude-0/s/032620650438/scratchpad/';P=S+'film/';T=60/122.01;fr=lambda b:round(b*T*30)/30;DUR=634/30
on=json.load(open(S+'sfx/on.json'))
def ff(*a):subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
bgm='/home/user/vincentwei1021/video-shotcraft/assets/audio/bgm/house-vibez.mp3'
t0=5.990;TB=.4918
cut=fr(32.75);res=fr(34.5);b0=t0+29*4*TB;b1=t0+37*4*TB
ff('-ss',f'{b0:.3f}','-t',f'{cut:.3f}','-i',bgm,'-af',f'afade=t=in:d=0.004,afade=t=out:st={cut-.03:.3f}:d=0.03,volume=-6.2dB','-ar','48000',P+'assets/audio/music-a.wav')
ff('-ss',f'{b1:.3f}','-t',f'{DUR-res:.3f}','-i',bgm,'-af',f'afade=t=in:d=0.004,afade=t=out:st={DUR-res-.9:.3f}:d=0.9,volume=-6.2dB','-ar','48000',P+'assets/audio/music-b.wav')
# (sound, beat of the hit, gain dB, rate, keep seconds after the hit)
K=['key-press','m2568','click-soft'];C=[]
def keys(b,n,d,g=-3,alt=0):
    for i in range(n):C.append((K[(i+alt)%3] if (i+alt)%3!=1 else 'key-press',b+i*d,g-(i%2)*1.5,[1,1.08,.95,1.12][i%4],.25))
keys(.36,3,.36,0);C+=[('impact-bass-1',1.85,-5,1,1.0),('whoosh-cinematic',2.05,-11,1,1.2),('m1490',2.75,-15,1,.7)]
C+=[('m1490',4.1,-8,.9,.9),('m2354',4.9,-9,1,.6)]
for i,b in enumerate((6.02,7.02,8.02)):C+=[('pop',b,-4,[1,1.12,.92][i],.4),('whoosh-short',b-.08,-15,[1,1.1,.9][i],.4)]
C+=[('m1493',9.2,-12,1.3,.5),('m1489',9.8,-12,1,.8)];keys(10.45,5,.1,-3,1)
keys(11.05,5,.2,-1);C+=[('impact-bass-2',12.1,-6,1,1.0),('m1311',12.35,-12,1,.9),('m1490',13.95,-9,1.05,.8),('m2354',14.4,-10,1.15,.5)]
C+=[('whoosh',14.95,-12,.85,.5)]+[('click',b,-5+i%2,[.8,.9,1,1.1][i],.3) for i,b in enumerate((15.95,16.4,16.95,17.45))]
C+=[('m1493',18.05,-12,1.3,.4),('m1490',18.6,-12,1.1,.6)];keys(19.1,5,.1,-3,2)
keys(19.75,4,.2,-1);C+=[('impact-bass-1',20.6,-5,1.08,1.0),('whoosh-cinematic',20.9,-13,1.1,1.0),('m1489',22.4,-11,1.05,.8),('m1493',24.2,-13,1,.7)]
C+=[('whoosh-short',26.05,-8,.8,.5),('m563',26.45,-9,1,1.2)]
for i,b in enumerate((28,29,29.5,30,30.5,31,31.5)):C+=[(['whoosh-short','m1490','whoosh'][i%3],b,[-10,-13,-11][i%3],1+.04*i,.35),('m2568' if i%2 else 'm2580',b+.04,-4,1,.2)]
C+=[('click-soft',32.0,0,.9,.3),('key-press',32.75,5,.82,.35)]
C+=[('m1490',34.55,-10,.8,1.0),('impact-bass-2',34.6,-5,1,1.2)];C+=[('pop',36.0,-6,1.05,.4)]
A=[]
for i,(n,b,g,r,k) in enumerate(C):
    st=b*T+1/30;lead=min(on[n]/r,st, .6 if n[0]=='m' or 'whoosh' in n else .09);o=f'fx{i:02d}.wav'
    ff('-i',S+f'sfx/{n}.mp3','-af',f'aresample=48000,asetrate={int(48000*r)},aresample=48000,atrim={max(0,on[n]/r-lead):.4f}:{on[n]/r+k:.4f},asetpts=N/SR/TB,afade=t=in:d=0.003,afade=t=out:st={lead+k*.45:.3f}:d={k*.55:.3f},volume={g-1.6}dB','-ac','2',P+'assets/audio/'+o)
    A.append(f'<audio id="fx{i:02d}" data-start="{st-lead:.4f}" data-duration="{lead+k:.4f}" data-track-index="{11+i%4}" src="assets/audio/{o}"></audio>')
M=[('shahda','شهدة',28,'#E9C48F','#4A2606'),('khatwa','خطوة',29,'#E9834F','#FFF6EC'),('salsal','صلصال',29.5,'#B4C2A2','#3B2417'),('hadaya','هدايا',30,'#F2EEE4','#0E4A33'),('qahwa-house','قهوة هاوس',30.5,'#CF8F5C','#33190A'),('bait-al-majlis','بيت المجلس',31,'#16261E','#EBCB86'),('sadu-home','سدو هوم',31.5,'#F3EEE8','#7A1D22')]
SB={'bait-al-majlis':'#14211A','qahwa-house':'#C98B5A','sadu-home':'#F3EEE9','khatwa':'#E78159','hadaya':'#F3EFE6'}
V='';J=''
for i,(d,n,b,bg,c) in enumerate(M):
    e=M[i+1][2] if i<len(M)-1 else 32.75;a=fr(b);z=fr(e)-a;s=1 if i%2 else -1
    fs=250 if len(n)<7 else 158
    V+=f'<section class="clip pan" id="p{i}" data-start="{a:.4f}" data-duration="{z:.4f}" data-track-index="2" style="background:{bg}"><div class="glow"></div><div class="nm" id="n{i}" style="color:{c};font-size:{fs}px"><span id="t{i}">{n[:2 if i==0 else (len(n)+1)//2]}</span><i style="background:{c}"></i></div><div class="st"><div class="ph" id="h{i}"><u style="left:-24px;top:350px;height:62px"></u><u style="left:-24px;top:470px;height:116px"></u><u style="left:-24px;top:612px;height:116px"></u><u style="right:-24px;top:520px;height:190px"></u><div class="sc" style="background:{SB.get(d,bg)}"><img src="assets/sites/{d}.jpg" alt="" style="margin-top:{104 if d in SB else 0}px"></div><s></s></div></div></section>\n'
    x=max(z,.3)
    J+=f'tl.fromTo("#h{i}",{{y:{520 if i%3==0 else 90},x:{0 if i%3==0 else s*560},scale:{1.0 if i%3==0 else 1.18},rotationY:{s*34},rotationZ:{s*5},rotationX:8}},{{y:0,x:{s*26},scale:1,rotationY:{s*13},rotationZ:{s*-2},rotationX:4,duration:{min(.42,x):.3f},ease:"expo.out"}},{a:.4f});\n'
    if z>.4:J+=f'tl.to("#h{i}",{{rotationY:{s*6},scale:1.035,duration:{z-.42:.3f},ease:"none"}},{a+.42:.4f});\n'
    L=len(n)
    if 1:
        st=2 if i==0 else (L+1)//2;d=2 if i==0 else 1;ks=list(range(st,L+1,2 if L>7 else 1));ks[-1]=L
        for u,k in enumerate(ks):J+=f'tl.set("#t{i}",{{textContent:{json.dumps(n[:k],ensure_ascii=False)}}},{max(0,a+u*d/30-.008):.4f});'
        J+='\n'
q=fr(3.35);sel=fr(32.0);dl=fr(32.75);r=fr(34.5);pill=fr(35.9)
bl=''
b=33.25
while b<42.9:
    bl+=f'tl.set("#cur",{{opacity:{0 if round((b-33.25)*2)%2==0 else 1}}},{fr(b):.4f});' if not 34.2<b<35.8 else f'tl.set("#cur",{{opacity:1}},{fr(b):.4f});'
    b+=.5
html=f'''<!DOCTYPE html>
<html lang="ar"><head><meta charset="utf-8"><title>اكتب اسم محلك</title><script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:"Baloo Ar";src:url("assets/fonts/balooar.woff2") format("woff2");font-weight:400 800;unicode-range:U+0600-06FF}}
@font-face{{font-family:"Baloo Ar";src:url("assets/fonts/baloo.woff2") format("woff2");font-weight:400 800;unicode-range:U+0020-007E}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#F5F0E8}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Baloo Ar",sans-serif}}
#bg,#worlds,.pan,#end,#sel{{position:absolute;inset:0;width:1080px;height:1920px}}
#bg{{background:#F5F0E8}}
#ask{{position:absolute;left:0;width:1080px;top:380px;text-align:center;direction:rtl;font-size:128px;font-weight:700;line-height:1.2;color:#2A1118;z-index:5}}
.pan{{overflow:hidden}}
.glow{{position:absolute;inset:0;background:radial-gradient(80% 50% at 50% 30%,rgba(255,255,255,.26),rgba(255,255,255,0) 70%),radial-gradient(120% 90% at 50% 45%,rgba(0,0,0,0) 50%,rgba(0,0,0,.2) 100%)}}
.nm{{position:absolute;left:0;width:1080px;top:270px;height:330px;display:flex;align-items:center;justify-content:center;direction:rtl;font-weight:800;line-height:1;white-space:nowrap}}
.nm i{{flex:none;width:.075em;height:.92em;margin-right:.1em;border-radius:6px}}
.st{{position:absolute;left:0;top:660px;width:1080px;height:1500px;perspective:2200px;perspective-origin:50% 20%}}
.ph{{position:absolute;left:150px;top:0;width:780px;height:1688px;border-radius:104px;border:18px solid #0c0c0e;background:#0c0c0e;box-shadow:0 0 0 5px #a39e95,0 0 0 6px #5e5a54,0 60px 110px rgba(0,0,0,.38)}}
.sc{{position:absolute;inset:0;border-radius:86px;overflow:hidden}}.sc img{{display:block;width:100%}}
.ph u,#sk u{{position:absolute;width:7px;border-radius:4px;background:linear-gradient(90deg,#6d6963,#aaa59c,#6d6963)}}.ph s,#sk s{{position:absolute;left:50%;top:20px;width:218px;height:64px;margin-left:-109px;border-radius:32px;background:#000}}.ph s::after,#sk s::after{{content:'';position:absolute;right:20px;top:20px;width:24px;height:24px;border-radius:12px;background:radial-gradient(circle at 42% 38%,#2b3a63 0,#0d1226 45%,#05060a 75%)}}
#sel{{background:rgba(38,112,255,.42);z-index:6}}
#line{{position:absolute;left:90px;width:900px;top:290px;text-align:center;direction:rtl;color:#2A1118;font-weight:800;line-height:1.16}}
#l1,#l2,#l3{{display:block}}#l1{{font-size:132px;white-space:nowrap}}#l2{{font-size:98px;font-weight:700;color:#6E0F2B}}#l3{{font-size:104px;margin-top:20px}}
#pill{{position:absolute;left:300px;width:480px;top:738px;height:118px;border-radius:60px;background:#6E0F2B;color:#FFF3EC;font-size:66px;font-weight:700;text-align:center;line-height:126px;direction:rtl}}
#sk{{position:absolute;left:140px;top:930px;width:800px;height:1720px;border-radius:106px;border:18px solid #0c0c0e;background:#fff;box-shadow:0 0 0 5px #a39e95,0 0 0 6px #5e5a54,0 50px 100px rgba(70,40,20,.24)}}
#gh{{position:absolute;right:78px;top:114px;font-size:92px;font-weight:800;line-height:1.2;color:#CFC6BB;direction:rtl;white-space:nowrap}}
#sk b{{position:absolute;background:#EFE9E0;display:block}}
#cur{{position:absolute;left:530px;top:790px;width:20px;height:240px;border-radius:8px;background:#6E0F2B;z-index:4}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.4f}" data-width="1080" data-height="1920">
<div id="bg"></div>
<video id="worlds" class="clip" data-start="0" data-duration="{fr(28):.4f}" data-track-index="0" src="assets/worlds.mp4" muted playsinline></video>
<div id="ask" class="clip" data-start="0" data-duration="{q+.3:.4f}" data-track-index="1">شو اسم محلك؟</div>
{V}<div id="sel" class="clip" data-start="{sel:.4f}" data-duration="{dl-sel:.4f}" data-track-index="3"></div>
<section id="end" class="clip" data-start="{dl:.4f}" data-duration="{DUR-dl:.4f}" data-track-index="2">
<div id="line"><span id="l1">اكتب اسم محلك</span><span id="l2">في التعليقات</span><span id="l3">ونوريك شكل موقعك</span></div>
<div id="pill">لأول 10 محلات</div>
<div id="sk"><u style="left:-24px;top:350px;height:62px"></u><u style="left:-24px;top:470px;height:116px"></u><u style="left:-24px;top:612px;height:116px"></u><u style="right:-24px;top:520px;height:190px"></u><s></s><span id="gh">اسم محلك</span><b style="left:52px;top:146px;width:64px;height:12px;border-radius:6px"></b><b style="left:52px;top:170px;width:44px;height:12px;border-radius:6px"></b><b style="left:112px;top:270px;width:540px;height:540px;border-radius:270px"></b><b style="left:232px;top:860px;width:300px;height:60px;border-radius:30px"></b></div>
<div id="cur"></div></section>
<audio id="ma" data-start="0" data-duration="{cut:.4f}" data-track-index="10" src="assets/audio/music-a.wav"></audio>
<audio id="mb" data-start="{res:.4f}" data-duration="{DUR-res:.4f}" data-track-index="10" src="assets/audio/music-b.wav"></audio>
{chr(10).join(A)}
</div><script>
const tl=gsap.timeline({{paused:true}});
tl.to("#ask",{{y:-340,opacity:0,duration:.28,ease:"power3.in"}},{q:.4f});
{J}
tl.set("#cur",{{opacity:1}},{dl:.4f});{bl}
tl.fromTo("#sk",{{y:1100,rotationX:0}},{{y:0,duration:.7,ease:"expo.out"}},{r:.4f});
tl.fromTo("#cur",{{x:0,y:0,scaleX:1,scaleY:1}},{{x:324,y:211,scaleX:.42,scaleY:.4,duration:.62,ease:"expo.inOut"}},{r+.02:.4f});
tl.fromTo("#l1",{{y:90,opacity:0,scale:.94}},{{y:0,opacity:1,scale:1,duration:.4,ease:"expo.out"}},{r:.4f});
tl.fromTo("#l2",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"expo.out"}},{fr(34.9):.4f});
tl.fromTo("#l3",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"expo.out"}},{fr(35.3):.4f});
tl.fromTo("#pill",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(1.8)"}},{pill:.4f});
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;
</script></body></html>'''
open(P+'index.html','w').write(html);print('sfx',len(C),'dur',DUR,'cut',cut,'res',res)
