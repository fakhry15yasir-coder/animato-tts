// Drop -> bottle. Ray-marched liquid, glass and metal. ./r f0 f1 scale samples outdir
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <thread>
#include <atomic>
#include <string>
#include <algorithm>
using namespace std;typedef float F;
struct V{F x,y,z;};
static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
static inline V operator*(V a,F s){return{a.x*s,a.y*s,a.z*s};}static inline V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
static inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline F len(V a){return sqrtf(dot(a,a));}static inline V nrm(V a){return a*(1/len(a));}
static inline F cl(F x,F a=0,F b=1){return x<a?a:x>b?b:x;}static inline F mix(F a,F b,F t){return a+(b-a)*t;}static inline V mix(V a,V b,F t){return a+(b-a)*t;}
static inline F ss(F a,F b,F x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}static inline F smin(F a,F b,F k){F h=max(k-fabsf(a-b),0.f)/k;return min(a,b)-h*h*k*.25f;}
static inline F eo(F x){x=cl(x);return 1-powf(1-x,3);}static inline F back(F x){x=cl(x);F c=1.4f;return 1+(c+1)*powf(x-1,3)+c*(x-1)*(x-1);}
const F PI=3.14159265f;
vector<unsigned char> wall,label;const int WW=1500,WH=1560,LW=630,LH=722;
static V tex(const vector<unsigned char>&t,int w,int h,F u,F v){u=cl(u)*(w-1.01f);v=cl(v)*(h-1.01f);int x=u,y=v;F a=u-x,b=v-y;auto g=[&](int i,int j){const unsigned char*p=&t[(j*w+i)*3];F k=1/255.f;V c={p[0]*k,p[1]*k,p[2]*k};return c*c;};return mix(mix(g(x,y),g(x+1,y),a),mix(g(x,y+1),g(x+1,y+1),a),b);}
struct P{int mode=0;F op=0,ps=1,by=0,br=0,bst=1,gh=0,lv=-9,slosh=0,m=0,tex=0,srot=0,hue=0,sat=0;V ice[3];F t;/*drop*/F dy,dr,st;bool drop;/*splash*/F tau,cr,ch,ct;bool crown;/*column to bottle*/bool body;F h,sq,wob,glass,rot;/*cap*/bool cap;F cy,cm,cr0,cblk;F collar,label,sweep;/*camera*/V ro,fw,rt,up;F foc;F wallk;F sc,ss_;};
const F HIT=.93f;
static F kf(F t,initializer_list<pair<F,F>> k){auto a=k.begin();if(t<=a->first)return a->second;for(auto b=a+1;b!=k.end();a=b,++b)if(t<b->first){F u=(t-a->first)/(b->first-a->first);return mix(a->second,b->second,u*u*u*(u*(6*u-15)+10));}return a->second;}
static P setup(F t){P p{};p.t=t;
 // slow float, then the ramp into the fall
 F u=cl((t)/HIT);p.dy=.62f+4.6f*(1-(.10f*u+.90f*powf(u,3.2f)));p.dr=.80f;p.st=.24f+.30f*powf(u,3);p.drop=t<HIT+.25f;if(t>HIT){F q=t-HIT;p.dy=.62f-9.f*q+9.f*q*q;p.st=.54f*(1-ss(0,.12f,q));p.dr=.80f+.9f*q;}p.wallk=1;
 F s=t-HIT;p.tau=s;p.crown=s>-.02f&&s<.72f;if(p.crown){F q=max(s,0.f);p.cr=.45f+2.0f*(1-expf(-q*3.0f));F e=q/.62f;p.ch=max(0.f,1.55f*4*e*(1-e)*(e<1))*1.f;p.ct=mix(.085f,.03f,cl(q/.6f));}
 p.body=s>.12f;F b=s-.12f;p.h=mix(.02f,3.05f,back(cl(b/.50f)));p.sq=ss(.26f,.80f,b);p.wob=expf(-max(b,0.f)*3.2f);p.glass=ss(.55f,1.02f,b);
 p.rot=(1-eo(cl((b-.05f)/1.02f)))*-4.4f;
 p.cap=s>.30f;F c=s-.30f;p.cy=kf(c,{{0,2.7f},{.27f,5.35f},{.62f,3.86f},{9,3.86f}});p.cm=ss(.24f,.60f,c);p.cr0=mix(.16f,.40f,ss(0,.3f,c));p.cblk=ss(.30f,.62f,c);
 p.collar=ss(.62f,.85f,s);p.label=eo((s-.72f)/.26f);p.sweep=(s-.80f)/.6f;
 // camera: rides the drop, hits the floor with it, then circles up and squares to the front
 F un=kf(t,{{0,500},{HIT-.12f,430},{HIT+.30f,205},{HIT+1.04f,194},{4,194}});F D=2828/un;F ty=t<HIT?mix(p.dy-.05f,1.9f,ss(.62f,HIT+.25f,t)):kf(t,{{HIT,mix(.6f,1.9f,ss(.62f,HIT+.25f,HIT))},{HIT+.35f,2.1f},{HIT+1.04f,1.72f},{4,1.72f}});
 if(t<HIT)ty=p.dy+(mix(.6f,1.9f,ss(.62f,HIT+.25f,HIT))-.62f)*ss(.25f,HIT,t);
 F pitch=kf(t,{{0,.02f},{HIT-.1f,.10f},{HIT+.35f,.34f},{HIT+1.04f,.0f},{4,0}}),yaw=kf(t,{{0,-.35f},{HIT,.15f},{HIT+1.04f,0},{4,0}}),roll=kf(t,{{0,.16f},{HIT,-.05f},{HIT+.9f,0},{4,0}});
 if(s>0&&s<.4f){ty+=.10f*sinf(s*55)*expf(-s*11);}
 V tg={0,ty,0};V d={sinf(yaw)*cosf(pitch),sinf(pitch),cosf(yaw)*cosf(pitch)};p.ro=tg+d*D;p.ro.y=max(p.ro.y,.12f);p.fw=nrm(tg-p.ro);V r=nrm(V{-p.fw.z,0,p.fw.x});V U={r.y*p.fw.z-r.z*p.fw.y,r.z*p.fw.x-r.x*p.fw.z,r.x*p.fw.y-r.y*p.fw.x};p.rt=r*cosf(roll)+U*sinf(roll);p.up=U*cosf(roll)-r*sinf(roll);p.foc=2828;return p;}
static inline F box2(F x,F y,F a,F b){x=fabsf(x)-a;y=fabsf(y)-b;F mx=max(x,0.f),my=max(y,0.f);return sqrtf(mx*mx+my*my)+min(max(x,y),0.f);}
// box with cut vertical corners, like the real bottle
static inline F prism(V p,F a,F b,F ch,F h,F r){F d2=box2(p.x,p.z,a-r,b-r);F c=(fabsf(p.x)+fabsf(p.z)-(a+b-ch-r*1.6f))*.70710678f;d2=max(d2,c);F dy=fabsf(p.y)-h+r;F mx=max(d2,0.f),my=max(dy,0.f);return sqrtf(mx*mx+my*my)+min(max(d2,dy),0.f)-r;}
static inline V rotY(V p,F c,F s){return{c*p.x-s*p.z,p.y,s*p.x+c*p.z};}
static F dropD(const P&p,V q){q.y-=p.dy;F st=p.st;F y=q.y;F w=1+st*.35f*sinf(y*2.2f+p.t*9)*.18f;// teardrop: tail pulls up
 F r=sqrtf(q.x*q.x+q.z*q.z);F k=y>0?y/(1+st*1.25f):y*(1+st*.12f);F taper=y>0?1+st*1.05f*y*y/(y+.35f)/p.dr:1;return (sqrtf(r*r*taper*taper*w+k*k)-p.dr*(1-st*.10f))*.62f;}
static F crownD(const P&p,V q){F r=sqrtf(q.x*q.x+q.z*q.z);F a=atan2f(q.z,q.x);F n=13;F f=.5f+.5f*cosf(a*n+1.5f*sinf(a*3+.6f)+.8f*sinf(a*2));F top=p.ch*(.40f+.60f*f*f*(.62f+.38f*sinf(a*5+2)))*(1+.26f*sinf(a*2+1));F y=cl(q.y,0,top);F rr=p.cr+y*.38f;F th=p.ct*(1-.35f*y/(top+.01f))+.06f*expf(-y*5)+.030f*expf(-(top-y)*7)*ss(0.f,.25f,top);F d=sqrtf((r-rr)*(r-rr)+(q.y-y)*(q.y-y))-th;
 // beads thrown from the tips
 F sa=2*PI/n;F id=roundf(a/sa);F aa=id*sa;F hs=.5f+.5f*sinf(id*12.99f);F T=max(p.tau-.05f,0.f);F br=p.cr+.35f+T*(1.6f+1.5f*hs),by=.5f+T*(4.2f+2.6f*hs)-T*T*8.5f;V b={cosf(aa)*br,by,sinf(aa)*br};F bd=len(q-b)-(.05f+.055f*hs);if(by>-.1f)d=smin(d,bd,.08f);return d*.42f;}
struct D3{F o,l,s;int m;};
static inline F liquidD(const P&p,V q){F hb=max(p.h,.05f);F y0=mix(0,.44f*ss(.3f,1,p.sq),1);F y1=min(hb,mix(hb,2.88f,p.sq));F r=sqrtf(q.x*q.x+q.z*q.z);
 F yy=cl(q.y,-.1f,max(y1-.30f,0.f));F ne=.40f+.55f*expf(-max(q.y,0.f)*2.6f)*(1-p.sq)+.045f*sinf(q.y*3.4f-p.t*17)*p.wob*2;F col=(sqrtf(r*r+(q.y-yy)*(q.y-yy))-ne)*.75f;if(p.sq<=0)return col;
 V c={q.x,q.y-(y0+y1)*.5f,q.z};F w=.035f*p.wob*sinf(q.y*5-p.t*15);F bx=prism(c,mix(.55f,.925f,p.sq)+w,mix(.5f,.52f,p.sq)+w,mix(.0f,.17f,p.sq),(y1-y0)*.5f,mix(.4f,.09f,p.sq));return mix(col,bx,p.sq);}
static inline F glassD(const P&p,V q){F g=p.glass;F top=mix(2.9f,3.05f,g);F bot=mix(.40f,0,g);return prism(V{q.x,q.y-(top+bot)*.5f,q.z},mix(.93f,1.0f,g),mix(.53f,.62f,g),.21f,(top-bot)*.5f,.05f);}
static inline F capD(const P&p,V q,F&co){V c={q.x,q.y-p.cy,q.z};F s=len(c)-p.cr0;co=1e3;if(p.cm<=0)return s;F ax=fabsf(c.x),az=fabsf(c.z);F o=max(max(ax,az)-.435f,(ax+az)*.70710678f-.445f);F dy=fabsf(c.y)-.515f;F b=sqrtf(max(o,0.f)*max(o,0.f)+max(dy,0.f)*max(dy,0.f))+min(max(o,dy),0.f)-.025f;return mix(s,b,p.cm);}
static inline F collarD(const P&p,V q){F r=sqrtf(q.x*q.x+q.z*q.z);F k=p.collar;F y=q.y-3.18f;F d=box2(r,y,.385f*k,.13f*k)-.015f;F r1=box2(r,fabsf(y)-.105f*k,.42f*k,.018f*k)-.014f;return min(d,r1);}
static const F CEIL=9.f;

// ---------- shoe: silhouette of the real product photo, inflated, with its own relief
const int SW=1080,SH=980;vector<unsigned char> shoe,shoeh;vector<F> sdfm;const F SU=200;
static F SX0,SY0,SSC; // image px -> world
static void edt(vector<F>&f,int w,int h){auto one=[](F*d,int n,int st){vector<F> g(n),z(n+1);vector<int> v(n);for(int i=0;i<n;i++)g[i]=d[i*st];int k=0;v[0]=0;z[0]=-1e20f;z[1]=1e20f;for(int q=1;q<n;q++){F s;for(;;){s=((g[q]+(F)q*q)-(g[v[k]]+(F)v[k]*v[k]))/(2.f*q-2.f*v[k]);if(s<=z[k]&&k>0)k--;else break;}k++;v[k]=q;z[k]=s;z[k+1]=1e20f;}k=0;for(int q=0;q<n;q++){while(z[k+1]<q)k++;d[q*st]=(F)(q-v[k])*(q-v[k])+g[v[k]];}};for(int x=0;x<w;x++)one(&f[x],h,w);for(int y=0;y<h;y++)one(&f[y*w],w,1);}
static void shoeInit(){int n=SW*SH;vector<F> a(n),b(n);for(int i=0;i<n;i++){bool in=shoe[i*4+3]>128;a[i]=in?0:1e9f;b[i]=in?1e9f:0;}edt(a,SW,SH);edt(b,SW,SH);sdfm.resize(n);for(int i=0;i<n;i++)sdfm[i]=sqrtf(a[i])-sqrtf(b[i]);}
static inline F bil(F x,F y,int which){F ex=0;F cx=cl(x,0,SW-1.01f),cy=cl(y,0,SH-1.01f);if(!which){ex=sqrtf((x-cx)*(x-cx)+(y-cy)*(y-cy));}int i=cx,j=cy;F a=cx-i,b=cy-j;int k=j*SW+i;auto g=[&](int q){return which?shoeh[q]/255.f:sdfm[q];};return mix(mix(g(k),g(k+1),a),mix(g(k+SW),g(k+SW+1),a),b)+ex;}
static inline V sq2(const P&p,V w){F c=cosf(p.srot),s=sinf(p.srot);return{c*w.x-s*w.z,w.y,s*w.x+c*w.z};}
static inline F shoeD(const P&p,V w){V q=sq2(p,w);F ix=(q.x-SX0)/SSC,iy=(SY0-q.y)/SSC;F s=bil(ix,iy,0)*SSC;F R=.42f;F T=.55f+(s<0?.16f*(bil(ix,iy,1)-.5f):0);F u=max(s+R,0.f),z=max(fabsf(q.z)-(T-R),0.f);return (sqrtf(u*u+z*z)-R)*.8f;}
static const F G2H=5.58f;
static inline F gR(F y){return 1.112f+.140f*cl(y/G2H);}
static inline F glass2(const P&p,V q){F r=sqrtf(q.x*q.x+q.z*q.z);F h=G2H*p.gh;F y=q.y-h*.5f;F o=box2(r,y,gR(q.y)-.03f,h*.5f-.03f>.01f?h*.5f-.03f:.01f)-.03f;F in=max(r-(gR(q.y)-.075f),.50f-q.y);return max(o,-in)*.95f;}
static inline F blobD(const P&p,V w){if(p.br<=.01f)return 1e3;V c={w.x,(w.y-p.by)/p.bst,w.z};F k=1/sqrtf(p.bst);c.x/=k;c.z/=k;F wb=.05f*sinf(w.x*4+p.t*13)*sinf(w.y*3.4f-p.t*11)*sinf(w.z*3.7f+p.t*7);return (len(c)-p.br)*min(k,1.f)*.72f+wb*.6f;}
static inline F fill2(const P&p,V w){if(p.lv<.52f)return 1e3;F r=sqrtf(w.x*w.x+w.z*w.z);F top=p.lv+p.slosh*(.30f*w.x*sinf(p.t*15)+.10f*sinf(r*7-p.t*24))+.03f*cl((r-.9f)*4);return max(max(r-(gR(w.y)-.070f)*(p.mode==2?p.ps:1.f),(w.y-top)*.8f),.49f-w.y);}
static inline F drops2(const P&p,V w){F d=1e3;if(p.sat<=0||p.sat>=1)return d;for(int i=0;i<9;i++){F k=cl(p.sat*1.35f-i*.035f);F a=i*2.399f+p.t*5.5f,R=(1-k)*(1-k)*(2.3f+.5f*sinf(i*5.1f))+.5f;V c={cosf(a)*R,2.1f+(1-k)*2.0f*sinf(i*1.9f),sinf(a)*R*.7f};F rr=(.10f+.07f*(i%3))*ss(0,.12f,p.sat);d=min(d,len(w-c)-rr);}return d*.9f;}
static F fluid2(const P&p,V q,V w){F d=1e3;if(p.mode==1&&p.body&&p.ps>.16f){V e=q;e.x/=p.ps;e.z/=p.ps;d=liquidD(p,e)*p.ps;}F b=blobD(p,w);if(p.m>0){F s=shoeD(p,w);b=mix(b,s,p.m);}d=smin(d,b,.45f*(1-p.m*.7f)+.02f);d=smin(d,fill2(p,w),.25f*(1-ss(.0f,.4f,(p.lv>4.5f&&p.br<.02f)?1.f:0.f))+.01f);if(p.sat>0)d=smin(d,drops2(p,w),.30f);if(p.crown)d=smin(d,crownD(p,w),.10f);return d;}
static inline F iceD(const P&p,V w){F d=1e3;for(int i=0;i<3;i++){V c=w-p.ice[i];if(p.ice[i].y>8.4f)continue;F a=.5f+i*1.3f+p.ice[i].z*.6f,b=.35f+i*.5f;c=rotY(c,cosf(a),sinf(a));F y=c.y*cosf(b)-c.z*sinf(b),z=c.y*sinf(b)+c.z*cosf(b);c.y=y;c.z=z;V u={max(fabsf(c.x)-.33f,0.f),max(fabsf(c.y)-.30f,0.f),max(fabsf(c.z)-.33f,0.f)};d=min(d,len(u)-.09f);}return d;}
static V coffeeC(const P&p,V w){F a=atan2f(w.z,w.x);F n=sinf(w.y*2.3f+2.3f*sinf(w.x*2.7f+w.y*1.4f+p.t*2.2f)+1.9f*sinf(a*3+w.y*2.1f-p.t*1.7f)+1.1f*sinf(w.x*5.3f-w.y*3.1f+p.t));F n2=sinf(w.y*3.7f+2.5f*n+w.x*2.3f+a);F k=ss(-.9f,1.f,n*.7f+n2*.3f);F up=p.lv>0?ss(.35f,.95f,w.y/max(p.lv,.6f)):.45f;k=cl(k*(.35f+.95f*up)+.25f*up);return mix(V{.84f,.57f,.30f},V{.21f,.062f,.012f},k);}
static P setup2(int mode,F t){P p{};p.mode=mode;p.t=HIT+2+t;p.st=0;p.tau=9;p.wallk=0;p.glass=1;p.rot=0;p.sweep=9;for(auto&i:p.ice)i={0,99,0};
 auto cam=[&](F un,F ty,F pitch,F yaw,F tx){F D=2828/un;V tg={tx,ty,0};V d={sinf(yaw)*cosf(pitch),sinf(pitch),cosf(yaw)*cosf(pitch)};p.ro=tg+d*D;p.ro.y=max(p.ro.y,.12f);p.fw=nrm(tg-p.ro);p.rt=nrm(V{-p.fw.z,0,p.fw.x});V r=p.rt;p.up={r.y*p.fw.z-r.z*p.fw.y,r.z*p.fw.x-r.x*p.fw.z,r.x*p.fw.y-r.y*p.fw.x};p.foc=2828;};
 if(mode==1){// bottle lets go, the perfume leaps and lands as coffee in a glass that draws itself
  F a=ss(.16f,.42f,t);p.body=t<.80f;p.glass=t<.40f?1-ss(.14f,.38f,t):0;p.sq=1-ss(.22f,.50f,t);p.h=mix(3.05f,.12f,ss(.30f,.66f,t));p.wob=ss(.2f,.4f,t)*.8f;p.ps=1-.86f*ss(.52f,.74f,t);
  p.cap=t<.62f;p.cy=3.86f+ (t>.10f?14.f*(t-.10f)*(t-.10f)+1.2f*(t-.10f):0);p.cm=1;p.cr0=.4f;p.cblk=1;p.collar=1-ss(.12f,.30f,t);p.label=1-eo((t-.10f)/.20f);
  F j=t-.46f;p.br=j>0?1.10f*ss(0,.20f,j)*(1-ss(.52f,.74f,j)):0;F e=cl(j/.70f);p.by=.35f+4.4f*4*e*(1-e)*.98f+.5f*e;p.bst=1+.34f*fabsf(1-2*e)*ss(0,.08f,j);p.op=ss(.56f,.86f,t);
  p.gh=t>.62f?back((t-.62f)/.42f)*.999f:0;F f=t-1.04f;p.lv=f>0?.5f+4.10f*back(f/.36f):-9;p.slosh=f>0?expf(-f*4.6f):0;p.tau=t>.58f?t-.58f:9;p.crown=false;
  const F xs[3]={-.45f,.42f,.0f},zs[3]={.35f,.18f,-.45f};for(int i=0;i<3;i++){F u=t-1.06f-i*.075f;F y=u<0?99:9.f-5.f*u-46.f*u*u;F fl=4.42f+.12f*i;if(u>0&&y<fl){F s=u-.262f;y=fl-.42f*sinf(cl(s*9,0,3.14159f))*expf(-s*3);}p.ice[i]={xs[i],y,zs[i]};}
  F c=ss(.42f,1.12f,t);cam(mix(194,240,c),mix(1.72f,3.253f,c)+(t>1.04f&&t<1.4f?.05f*sinf((t-1.04f)*50)*expf(-(t-1.04f)*10):0),.20f*sinf(PI*cl((t-.2f)/1.25f)),-.5f*sinf(PI*cl((t-.2f)/1.25f)),-.0604f*c);if(getenv("PLATE")){p.gh=0;p.lv=-9;p.br=0;p.cap=false;p.body=false;p.tau=9;for(auto&i:p.ice)i={0,99,0};}}
 else{// the glass drops away, coffee gathers in the air and takes the shape of the shoe
  p.glass=1;p.gh=1-ss(.16f,.44f,t);if(p.gh<.02f)p.gh=0;p.op=1;p.lv=mix(4.6f,.3f,ss(.26f,.58f,t));p.ps=1-.45f*ss(.2f,.5f,t);p.slosh=ss(.16f,.3f,t)*.7f;
  p.br=1.42f*ss(.20f,.50f,t);p.by=mix(3.3f,2.1f,ss(.25f,.75f,t))+.35f*sinf(PI*cl((t-.3f)/.5f));p.bst=1+.25f*sinf(PI*cl((t-.2f)/.45f));
  p.m=back((t-.60f)/.46f);if(t<.60f)p.m=0;p.srot=(1-eo((t-.55f)/.85f))*2.2f;if(p.m>=1&&t>1.06f)p.m=1;p.hue=ss(.50f,.90f,t);p.tex=ss(.88f,1.26f,t);p.sat=cl((t-.28f)/.62f);
  F s=t-.30f;p.tau=s>0?s:9;p.crown=s>.0f&&s<.62f;if(p.crown){F q=s;p.cr=.6f+2.0f*(1-expf(-q*3));F e=q/.60f;p.ch=max(0.f,1.35f*4*e*(1-e));p.ct=mix(.085f,.03f,cl(q/.6f));}
  if(t<.62f)for(int i=0;i<3;i++){const F xs[3]={-.45f,.42f,.0f},zs[3]={.35f,.18f,-.45f};F u=max(t-.18f,0.f);p.ice[i]={xs[i]*(1+u*5),4.42f+.12f*i+12.5f*u,zs[i]*(1+u*4)};}
  F c=ss(.30f,1.05f,t);F o=sinf(PI*cl((t-.2f)/1.1f));cam(mix(240,SU,c),mix(3.253f,1.925f,c),.17f*o,.35f*o,-.0604f*(1-c));}
 return p;}
struct Ctx{const P&p;F c,s;};
static inline F solid(const Ctx&C,V q,int&m){const P&p=C.p;F d=1e3;m=0;if(p.mode){F e=iceD(p,q);if(e<d){d=e;m=4;}}if(p.cap){F co;d=capD(p,q,co);m=1;}if(p.collar>0.01f){F c=collarD(p,q);if(c<d){d=c;m=2;}}if(p.label>0.01f){F e=p.label;F l=max(box2(q.x,q.y-1.887f,.545f*e,.625f*e),fabsf(q.z-.632f)-.013f);if(l<d){d=l;m=3;}}return d;}
static inline F fluid(const Ctx&C,V q,V w){const P&p=C.p;if(p.mode)return fluid2(p,q,w);F d=1e3;if(p.body)d=liquidD(p,q);if(p.drop)d=smin(d,dropD(p,w),.05f);if(p.crown)d=smin(d,crownD(p,w),.10f);return d;}
static inline F outer(const Ctx&C,V q,F l){if(C.p.mode){if(C.p.mode==1&&C.p.glass>.001f)l=min(l,glassD(C.p,q));if(C.p.gh>0)l=min(l,glass2(C.p,q));return l;}if(C.p.glass<=0.001f)return l;return min(l,glassD(C.p,q));}
static F soft(F x,F a,F b){return ss(a,b,x);}
// studio: strip lights left and right, an overhead box, a warm glow behind. r: seen through the liquid
static V env(const P&p,V d,bool r,V o){V c={.012f,.010f,.009f};F az=atan2f(d.x,d.z),el=asinf(cl(d.y,-1,1));
 auto strip=[&](F a,F w,F e0,F e1,V col){F da=fabsf(remainderf(az-a,2*PI));F k=(1-ss(w*.75f,w,da))*ss(e0-.08f,e0+.05f,el)*(1-ss(e1-.05f,e1+.08f,el));c=c+col*k;};
 strip(-1.02f,.17f,-.5f,1.1f,V{2.7f,2.5f,2.25f});strip(1.18f,.10f,-.4f,1.0f,V{3.1f,2.4f,1.6f});strip(2.35f,.22f,-.5f,1.0f,V{2.2f,1.75f,1.25f});strip(-2.45f,.12f,-.5f,1.0f,V{2.6f,2.3f,1.9f});strip(.30f,.05f,.1f,.9f,V{.9f,.85f,.8f});
 c=c+V{2.1f,2.0f,1.85f}*(ss(.80f,.98f,d.y));
 if(!p.mode&&p.t>HIT+.75f){F s=(p.sweep*2.6f-1.6f);strip(s,.16f,-.9f,.9f,V{2.4f,2.1f,1.6f});}
 if(r){F bk=max(-d.z,0.f);V g=V{2.9f,1.8f,.9f}*(powf(bk,7)*(.16f+1.05f*expf(-powf((d.y+.035f)*9.f,2)-powf(d.x*7.f,2))));if(p.glass>0){F yy=(o.y-1.0f)/.95f,xx=o.x/.72f;V g2=V{3.4f,2.0f,.9f}*((.05f+.95f*expf(-yy*yy-xx*xx))*ss(0.f,.5f,bk));g=mix(g,g2,p.glass);}c=c+g;
  F df=dot(d,p.fw);if(p.t<HIT+.05f&&df>.02f){V oo=o-V{0,p.dy,0};F k=5.2f/df;F x=dot(oo,p.rt)+dot(d,p.rt)*k,y=dot(oo,p.up)+dot(d,p.up)*k;F u=.5f-x/19.f+.02f*(p.t-.3f),v=.5f+y/19.7f;F fx=1-ss(.40f,.5f,fabsf(u-.5f)),fy=1-ss(.42f,.5f,fabsf(v-.5f));c=mix(c,tex(wall,WW,WH,u,v)*1.15f,fx*fy*.94f);}}
 return c;}
static inline V refl(V d,V n){return d-n*(2*dot(d,n));}
static bool refr(V d,V n,F e,V&o){F c=-dot(d,n);F k=1-e*e*(1-c*c);if(k<0)return false;o=nrm(d*e+n*(e*c-sqrtf(k)));return true;}
static F fres(F c,F n1,F n2){F r=(n1-n2)/(n1+n2);r*=r;return r+(1-r)*powf(1-cl(c),5);}
static V floorN(const P&p,V q){F s=p.tau;if(s<0)return{0,1,0};F r=sqrtf(q.x*q.x+q.z*q.z)+1e-4f;F a=0;for(int i=0;i<2;i++){F q0=s-i*.16f;if(q0<=0)continue;F x=r-3.6f*q0;a+=cosf(x*7.5f)*expf(-x*x*1.3f)*expf(-q0*1.5f)*.34f;}return nrm(V{-a*q.x/r,1,-a*q.z/r});}
static V bg(const P&p,V d){F yy=(d.y-p.fw.y),xx=dot(d,p.rt);return V{.007f,.0062f,.0056f}+V{.050f,.027f,.010f}*expf(-(xx*xx*26+yy*yy*10));}
static V trace(const P&p,V o,V d,F&alpha){Ctx C{p,cosf(p.rot),sinf(p.rot)};V T={1,1,1},L={0,0,0};int med=0;bool thru=false,first=true;alpha=0;F bias=.0025f;V absL={.13f,1.02f,4.2f};if(p.t<HIT+.1f)absL=absL*mix(.10f,1.f,ss(HIT-.15f,HIT+.1f,p.t));else{}
 V absB=absL*(p.mode==1?mix(2.5f,1.2f,ss(.2f,.45f,p.t-HIT-2)):2.5f);const F nG=1.5f,nL=1.36f;
 for(int ev=0;ev<11;ev++){F tm=0;int hit=0,sm=0;bool lens=thru&&p.t<HIT-.03f;F tf=(med==0&&!lens&&d.y<-1e-4f)?(0-o.y)/d.y:1e9;if(tf<0)tf=1e9;
  // skip empty space
  F R2=p.crown?p.cr+2.4f:p.mode?2.75f:1.35f;F far=40;if(med==0){F a=d.x*d.x+d.z*d.z,b=o.x*d.x+o.z*d.z,c=o.x*o.x+o.z*o.z-R2*R2;F q=b*b-a*c;if(q<0)far=0;else{q=sqrtf(q);F t0=(-b-q)/a,t1=(-b+q)/a;if(t1<0)far=0;else{tm=max(t0,0.f);far=t1;}}}
  F lim=min(far,tf);int n=0;V q,w;for(;n<230&&tm<lim;n++){w=o+d*tm;if(med==0&&w.y>CEIL&&d.y>0){n=999;break;}q=rotY(w,C.c,C.s);F s=solid(C,q,sm);F l=fluid(C,q,w);F g=outer(C,q,l);F st;if(med==0)st=min(g,s);else if(med==1)st=min(min(-g,l),s);else st=min(-l,s);if(st<.0012f){hit=(s<=.0013f)?2:1;break;}tm+=st*.92f;}
  if(med==0&&!hit){if(tf<1e8f){if(thru&&p.glass>0){L=L+T*env(p,d,true,o)*p.glass;T=T*(1-p.glass);if(p.glass>.99f)break;}V f=o+d*tf;V nn=floorN(p,f);F c=max(-dot(d,nn),0.f);F fr=.045f+.80f*powf(1-c,4);F r=sqrtf(f.x*f.x+f.z*f.z);F lit=p.t>HIT?ss(0,.8f,p.tau):0;V gl=V{.55f,.20f,.035f}*(expf(-r*r*.42f)*lit*.55f)+V{.05f,.034f,.02f}*expf(-r*r*.07f);if(p.t<HIT){F k=1/(1+p.dy*p.dy);gl=gl+V{.5f,.22f,.05f}*expf(-r*r*1.2f)*k;}F fog=1-expf(-max(r-3.f,0.f)*.16f);L=L+T*(gl*(1-fog)+bg(p,d)*(first?fog:0));T=T*(fr*(thru?.8f:1.f)*(1-fog*.92f));if(first)T=T*ss(3.4f,1.6f,p.dy);if(first)first=false;o=f+nn*.004f;d=refl(d,nn);if(d.y<.01f){d.y=.01f;d=nrm(d);}if(max(T.x,max(T.y,T.z))<.012f)break;thru=thru;
     continue;}
    V e=env(p,d,thru,o);if(first){// open background: near black with a warm breath behind the subject
      F yy=(d.y-p.fw.y),xx=dot(d,p.rt);(void)yy;(void)xx;e=bg(p,d);}else if(!thru&&p.mode)e=V{0,0,0};
    L=L+T*e;break;}
  if(!hit){// lost inside: treat as leaving
    L=L+T*env(p,d,true,o);break;}
  if(first){alpha=1;first=false;}
  V h=o+d*tm;q=rotY(h,C.c,C.s);F e=.0015f;
  auto grad=[&](auto f){V g={0,0,0};const V k[4]={{1,-1,-1},{-1,-1,1},{-1,1,-1},{1,1,1}};for(auto&v:k){V w2=h+v*e;g=g+v*f(w2);}return nrm(g);};
  if(med==2){F a=tm;V B=p.drop&&!p.body?absL:absB;T=T*V{expf(-B.x*a),expf(-B.y*a),expf(-B.z*a)};}
  if(hit==2&&sm==4){auto ig=[&](V x){V g={0,0,0};const V k[4]={{1,-1,-1},{-1,-1,1},{-1,1,-1},{1,1,1}};for(auto&v:k)g=g+v*iceD(p,x+v*.002f);return nrm(g);};
   V n1=ig(h);if(dot(n1,d)>0)n1=n1*-1;F c=max(-dot(d,n1),0.f);V r=refl(d,n1);V ee=env(p,r,false,h);if(r.y<0)ee=ee*.35f;F f=.035f+.75f*powf(1-c,4);V in=d;refr(d,n1,med==2?1.02f:.78f,in);
   F s=.012f;for(int i=0;i<40;i++){F dd=-iceD(p,h+in*s);if(dd<.0015f&&s>.03f)break;s+=max(dd,.004f);}V x=h+in*s;V n2=ig(x);if(dot(n2,in)<0)n2=n2*-1;F edge=powf(1-fabsf(dot(n2,in)),2.f);
   L=L+T*(ee*f*1.1f+env(p,in,false,h)*.10f+V{.80f,.70f,.56f}*(.09f+.42f*edge)*(.5f+.5f*max(n1.y,0.f)));T=T*(1-f);T=T*V{.90f,.88f,.84f}*(1-.25f*edge);V out=in;if(!refr(in,n2*-1,med==2?.98f:1.28f,out))out=in;d=out;o=x+n2*.008f;thru=thru||med==2;if(med==0&&!thru)first=true;continue;}
  if(hit==2){V nn=grad([&](V v){int m;return solid(C,rotY(v,C.c,C.s),m);});int m;solid(C,q,m);F c=max(-dot(d,nn),0.f);V r=refl(d,nn);V ee=env(p,r,false,h);if(r.y<0)ee=mix(ee,V{.03f,.02f,.01f},.7f);V col;
   if(m==4){F di=.35f+.65f*max(nn.y*.7f+nn.z*.3f+nn.x*-.3f,0.f);V rd;refr(d,nn,.76f,rd);V bh=env(p,rd,false,h)*.35f+V{.10f,.055f,.028f};col=bh+V{.30f,.24f,.18f}*di*.55f+ee*(.10f+.8f*powf(1-c,4));}else if(m==2)col=ee*V{1.0f,.70f,.32f}*.85f+V{.16f,.09f,.03f};else if(m==3){V lq=q;F u=(lq.x/(.545f)+1)*.5f,v=.5f-(lq.y-1.887f)/(1.25f);if(q.z>.63f)col=tex(label,LW,LH,u,v)*.95f+ee*(.018f+.3f*powf(1-c,5));else col={.01f,.008f,.006f};}
   else{V blk=ee*(.055f+.6f*powf(1-c,5))+V{.006f,.006f,.006f};if(q.y>p.cy+.535f)blk=ee*V{1.f,.72f,.35f}*.8f+V{.12f,.07f,.02f};V gold=ee*V{1.f,.60f,.20f}*.8f+V{.20f,.08f,.012f};col=mix(gold,blk,ss(-.1f,.1f,p.cblk*1.5f-.25f-(q.y-p.cy)*.35f));}
   L=L+T*col;break;}
  F l0=fluid(C,q,h);F g0=outer(C,q,l0);int nx;V nn;F n1=med==0?1:med==1?nG:nL,n2;
  if(med==0){bool gl=(p.glass>.001f||p.gh>0)&&g0<l0-.0008f;nx=gl?1:2;}else if(med==1)nx=(l0<-g0)?2:0;else nx=((p.gh>0||p.glass>.02f)&&g0<l0-.004f)?1:0;
  n2=nx==0?1:nx==1?nG:nL;bool useL=(med==2)||(nx==2);if(useL)nn=grad([&](V v){V vv=rotY(v,C.c,C.s);return fluid(C,vv,v);});else nn=grad([&](V v){V vv=rotY(v,C.c,C.s);return outer(C,vv,fluid(C,vv,v));});
  if(dot(nn,d)>0)nn=nn*-1;F c=-dot(d,nn);F f=fres(c,n1,n2);V nd;
  if(p.op>0&&nx==2){V base=coffeeC(p,h);F spec=1;if(p.mode==2){V org=mix(V{.50f,.085f,.014f},V{.82f,.26f,.045f},.5f+.5f*sinf(h.y*2.4f+h.x*1.3f+p.t*3));base=mix(base,org,p.hue);if(p.tex>0){V sq=sq2(p,h);F ix=(sq.x-SX0)/SSC,iy=(SY0-sq.y)/SSC;F e2=(ix/SW*.75f+(1-iy/SH)*.25f)-(-.12f+1.3f*p.tex)+.025f*sinf(iy*.03f);F k=1-ss(-.02f,.02f,e2);int X=cl(ix,2,SW-3),Y=cl(iy,2,SH-3);const unsigned char*px=&shoe[(Y*SW+X)*4];V tc={px[0]/255.f,px[1]/255.f,px[2]/255.f};tc=tc*tc;base=mix(base,tc*1.15f,k);spec=mix(1.f,.12f,k);F eg=expf(-e2*e2*900);L=L+T*V{2.6f,1.5f,.5f}*eg*(p.tex<1?1.f:0.f);}}
   F dl=.30f+.55f*max(dot(nn,nrm(V{-.55f,.6f,.6f})),0.f)+.28f*max(dot(nn,nrm(V{.8f,.1f,.35f})),0.f)+.18f*max(nn.y,0.f);if(p.mode==2&&p.tex>0)dl=mix(dl,.80f,p.tex*.85f);V r=refl(d,nn);V rr=env(p,r,false,h);if(r.y<0)rr=rr*.35f;L=L+T*(base*dl+rr*((p.mode==2?mix(.045f,.13f,p.hue):.05f)+.6f*powf(1-c,5))*spec)*p.op;T=T*(1-p.op);if(p.op>.97f)break;}
  if(!refr(d,nn,n1/n2,nd)){d=refl(d,nn);o=h+nn*bias*1.6f;continue;}
  if(med==0){V r=refl(d,nn);V rr=env(p,r,false,h);if(r.y<0)rr=rr*.35f;L=L+T*rr*(f*1.15f);T=T*(1-f);}else T=T*(1-f*.8f);
  d=nd;o=h-nn*bias*1.6f;med=nx;thru=true;if(max(T.x,max(T.y,T.z))<.01f)break;}
 return L;}
int main(int c,char**v){int mode=c>8?atoi(v[8]):0;auto rd=[](const char*f,vector<unsigned char>&b,size_t n){b.resize(n);FILE*h=fopen(f,"rb");if(!h||fread(b.data(),1,n,h)!=n)exit(1);fclose(h);};rd("wall2.raw",wall,WW*WH*3);rd("label.raw",label,LW*LH*3);if(mode){rd("shoe.raw",shoe,SW*SH*4);rd("shoeh.raw",shoeh,SW*SH);shoeInit();FILE*g=fopen("shoe.txt","r");F x0,y0,k;if(fscanf(g,"%f %f %f",&x0,&y0,&k)!=3)return 1;fclose(g);SSC=k/SU;SX0=(x0-540)/SU;SY0=1.925f+(960-y0)/SU;}
 int f0=atoi(v[1]),f1=atoi(v[2]);F sc=atof(v[3]);int S=atoi(v[4]);string out=v[5];int st=c>6?atoi(v[6]):1;int W=1080*sc,H=1920*sc;
 for(int f=f0;f<f1;f+=st){vector<F> B(W*H*4,0.f);vector<P> ps;const int J=8;for(int s=0;s<S*J;s++){F tt=(f+(s+.5f)/(S*J)*.55f)/30.f;ps.push_back(mode?setup2(mode,tt):setup(tt));};atomic<int> row{0};vector<thread> th;int nt=c>7?atoi(v[7]):4;for(int k=0;k<nt;k++)th.emplace_back([&]{int y;while((y=row++)<H)for(int x=0;x<W;x++){F*o=&B[(y*W+x)*4];for(int s=0;s<S;s++){unsigned hh=(x*73856093u)^(y*19349663u);hh^=hh>>13;hh*=1274126177u;hh^=hh>>16;const P&p=ps[s*8+(hh+s*3)%8];F jx=fmodf((s+.5f)*.7548777f+.13f,1),jy=fmodf((s+.5f)*.5698403f+.31f,1);F px=((x+jx)/sc-540),py=(960-(y+jy)/sc)+80*0;V d=nrm(p.fw*p.foc+p.rt*px+p.up*py);F a;V q=trace(p,p.ro,d,a);// filmic
     auto tm=[](F z){z=max(z,0.f);return cl(z*(2.51f*z+.03f)/(z*(2.43f*z+.59f)+.14f));};o[0]+=tm(q.x);o[1]+=tm(q.y);o[2]+=tm(q.z);o[3]+=a;}}});for(auto&t:th)t.join();
  vector<unsigned char> I(W*H*4);for(int i=0;i<W*H;i++){for(int k=0;k<3;k++)I[i*4+k]=(unsigned char)(255*powf(cl(B[i*4+k]/S),1/2.2f)+.5f);I[i*4+3]=(unsigned char)(255*B[i*4+3]/S+.5f);}
  char n[200];snprintf(n,200,"%s/%03d.raw",out.c_str(),f);FILE*h=fopen(n,"wb");fwrite(I.data(),1,I.size(),h);fclose(h);}
}
