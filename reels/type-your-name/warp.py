import numpy as np,json
from scipy.interpolate import PchipInterpolator as P
S='/tmp/claude-0/s/032620650438/scratchpad/'
B=60/92.0;B0=26/30            # song beat; the first "Boom" lands on frame 26
K=[(0,-B0/B),(1.75,0),(3.4,1),(6.02,3),(7.02,4),(8.02,5),(10.45,6.9),(12,8),(13.3,9),(14.4,9.9),(15.95,11.5),(16.4,12),(16.95,12.5),(17.45,13),(17.8,13.45),(19.1,14.9),(20.5,16),(21.9,17),(23,17.9),(25.9,20),(28,22),(32,26),(32.75,26.5),(34.5,28),(42.5,34)]
f=P([a for a,_ in K],[B0+b*B for _,b in K]);W=lambda b:float(f(b))
DUR=round((B0+33.5*B)*30)/30
if __name__=='__main__':
    g=np.linspace(0,42.5,60000);t=np.arange(0,W(42.4),1/240);b=np.interp(t,f(g),g)
    json.dump({'hz':240,'b':[round(x,5) for x in b]},open(S+'sc/template/src/sn/warp.json','w'))
    print('dur',DUR,'worlds',W(28));print([(k,round((f(k+.05)-f(k-.05))/.1,2)) for k in np.arange(.5,28,1)])
