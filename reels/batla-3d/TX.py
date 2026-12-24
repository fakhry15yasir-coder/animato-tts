# 3D headlines, rendered on their own with a transparent background: python txt.py KEY still|anim|draft ...
from lib import *
PX=7.2/1920
#      words, px size, centre y, colour, in, out, exit, frames(local)
# words, px, centre y, colour, in, out, exit, on a hanging board?
H=[('منتجاتك معروضة',92,330,'c',2.6,4.1,'up',1),('أسعارك واضحة',100,330,'c',4.75,6.35,'up',1),('أصمم لك محل',112,322,'w',10.6,14.2,'cam',0),('ما يسكّر',124,526,'y',10.95,14.2,'cam',0),('علّق بـ موقع',132,345,'w',14.5,99,'',0),('وأرسل لك التفاصيل',84,492,'y',14.85,99,'',0)]
FR=522;s=reset(frames=FR,samples=12);s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
MT={'y':mat(hx('#ffd24a'),rough=.35,coat=.3,emit=.1),'c':mat(hx('#fffaf0'),rough=.35,coat=.3,emit=.1),'d':mat(hx('#1b2614'),rough=.28,coat=.5,spec=.5),'w':mat(hx('#ffffff'),rough=.3,coat=.35,emit=.12),'p':mat(hx('#e0144f'),rough=.3,coat=.4)}
W=[];BR=[]
for ln,(tx,px,cy,col,a,b,ex,bd) in enumerate(H):
    sz=px*PX;ws=tx.split();wd=[(GL[w]['b'][2]-GL[w]['b'][0])*sz for w in ws];gap=.26*sz;tot=sum(wd)+gap*(len(ws)-1);x=tot/2
    for i,(w,d) in enumerate(zip(ws,wd)):
        root=empty('r');o=text(w,sz,.30*sz,.022*sz,MT[col],root,thin=True);g=GL[w]['b'];o.location=(0,0,((g[1]+g[3])/2-.2)*sz);W.append((root,x-d/2,(960-cy)*PX,i,a,b,ex,len(ws),ln));x-=d+gap
    if bd:
        e=empty('b');gm=mat(hx('#1f2e17'),rough=.4,coat=.25);q=card(tot+.62*sz*1.6,sz*2.0,.30*sz,.12,gm,gm,gm,e);q.location=(0,.13,.10*sz)
        for sx in(-1,1):tube([(sx*tot*.36,.13,sz),(sx*tot*.36,.13,6)],.013,mat(hx('#fffaf0'),rough=.6),e)
        BR.append((e,(960-cy)*PX,a,b,[w[0] for w in W[-len(ws):]]))
    print('WIDTH',tx,round(tot/PX))
c=cam(50);look(c,(0,-10,0),(0,0,0));area((-4,-6,5),(0,0,1),3,560,(1,.98,.95));area((5,-5,-2),(0,0,1),2.5,150,(1,.85,.8));area((0,-3,7),(0,0,2),2,160);world((1,1,1),(.95,.9,.88),.75)
BO={o.name for B in BR for o in B[4]}
def f(t):
    R=[]
    for o,x,z,i,a,b,ex,n,ln in W:
        if o.name in BO:continue
        u=t-a-.06*i;k=el(cl(u/.62),1,.46) if u>0 else 0;q=i3(seg(t,b+.025*i,b+.27+.025*i));y=0;rx=(1-k)*-1.5;rz=.13*math.sin((t-a)*3.1+.5*i)+(1-eo(cl(u/.7)))*.5;dx=dz=0;sc=max(.001,min(1.25,mix(.35,1,k))) if u>0 else .001
        if ex=='cam':y=-q*10.6;dx=x*q*.7;dz+=z*q*-.35
        o.location=(x+dx,y,z+dz+.012*math.sin(t*4+i));sc*=1+.13*math.sin(math.pi*seg(t,16.2+.07*i,16.6+.07*i))*(a==14.5);o.rotation_euler=(rx+.10,0,rz);o.scale=(sc,)*3
        if (t>b+.36+.025*i) or u<=0:o.location=(0,-60,0)
        R.append(o)
    for e,z,a,b,_ in BR:
        u=t-a;k=el(cl(u/.8),1,.5) if u>0 else 0;q=i3(seg(t,b,b+.24));e.location=(0,0,z+3.2*(1-k)+3.4*q) if u>0 and q<1 else (0,-60,0);e.rotation_euler=(.10*math.sin(u*5)*math.exp(-max(0,u)*1.6)+.05,.035*math.sin(u*4.4)*math.exp(-max(0,u)*1.1),.05*math.sin(t*2.4));R.append(e)
    return R
for e,z,a,b,O in BR:
    for o in O:
        w=[q for q in W if q[0] is o][0];o.parent=e;o.location=(w[1],-.02,0)
bake(f,FR);run('T')
