import json,io,uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from fontTools.pens.basePen import BasePen
def load(p,w):
    f=TTFont(p)
    if 'fvar' in f: f=inst(f,{'wght':w})
    f.flavor=None;b=io.BytesIO();f.save(b);b.seek(0);return TTFont(b),hb.Font(hb.Face(b.getvalue()))
class P(BasePen):
    def __init__(s,gs):super().__init__(gs);s.o=[]
    def _moveTo(s,p):s.o.append(['M',*p])
    def _lineTo(s,p):s.o.append(['L',*p])
    def _curveToOne(s,a,b,c):s.o.append(['C',*a,*b,*c])
    def _qCurveToOne(s,a,b):s.o.append(['Q',*a,*b])
    def _closePath(s):s.o.append(['Z'])
A=load('film/assets/Alexandria.woff2',900);L=load('film/assets/Alexandria-latin.woff2',900)
print([ (x['fvar'].axes[0].minValue if 'fvar' in x else None) for x in (TTFont('film/assets/Alexandria.woff2'),)])
def shape(t,F,rtl):
    f,h=F;b=hb.Buffer();b.add_str(t);b.guess_segment_properties();hb.shape(h,b);gs=f.getGlyphSet();u=f['head'].unitsPerEm;x=0;out=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        n=f.getGlyphName(i.codepoint)
        if n=='.notdef':print('MISSING',t)
        q=P(gs);gs[n].draw(q);c=[]
        for k,*v in q.o:c.append([k]+[round((v[j]+(x+p.x_offset if j%2==0 else p.y_offset))/u,4) for j in range(len(v))])
        if c:out.append({'cl':i.cluster,'c':c})
        x+=p.x_advance
    return {'w':x/u,'g':out}
D={t:shape(t,L,0) for t in '0123456789,'}
for t in ['بكم','هالموقع؟','من','درهم','؟']:D[t]=shape(t,A,1)
open('ex/film/glyphs.js','w').write('window.GL='+json.dumps(D,ensure_ascii=False))
