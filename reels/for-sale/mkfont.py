# text -> clean merged outlines (json) for Blender curves
import json,uharfbuzz as hb,pathops,io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.transformPen import TransformPen
def inst(src,w):
    f=TTFont(src);f.flavor=None
    if 'fvar' in f:f=instancer.instantiateVariableFont(f,{'wght':w})
    b=io.BytesIO();f.save(b);return f,b.getvalue()
F={'a900':inst('fonts/Alexandria.woff2',900),'a800':inst('fonts/Alexandria.woff2',800),'l800':inst('fonts/Alexandria-latin.woff2',800),'br':inst('fonts/bric.woff2',800),'l900':inst('fonts/Alexandria-latin.woff2',900)}
def segs(p):
    """one glyph -> list of contours, overlaps inside the glyph resolved"""
    p2=pathops.Path();q=TransformPen(p2.getPen(),(1000,0,0,1000,0,0));p.draw(q);p2.simplify(fix_winding=True);p2.convertConicsToQuads();cs=[];cur=None;S=[]
    for v,pts in p2.segments:
        if v=='qCurveTo' and pts[-1] is None:
            O=[(a/1000,b/1000) for a,b in pts[:-1]];M=[((O[i-1][0]+o[0])/2,(O[i-1][1]+o[1])/2) for i,o in enumerate(O)];S=[('Q',M[i],O[i],M[(i+1)%len(O)]) for i in range(len(O))];cur=[M[0]];continue
        P=[(a/1000,b/1000) for a,b in pts]
        if v=='moveTo':cur=[P[0]];S=[]
        elif v=='lineTo':S.append(('L',cur[-1],P[0]));cur.append(P[0])
        elif v=='qCurveTo':
            off=P[:-1];end=P[-1]
            for k,o in enumerate(off):
                e=end if k==len(off)-1 else ((o[0]+off[k+1][0])/2,(o[1]+off[k+1][1])/2);S.append(('Q',cur[-1],o,e));cur.append(e)
        elif v=='curveTo':S.append(('C',cur[-1],*P));cur.append(P[-1])
        elif v in('closePath','endPath'):cs.append(S)
    return cs,(p2.bounds if cs else None)
def shape(text,font,tr=0):
    tt,data=F[font];face=hb.Face(data);hf=hb.Font(face);buf=hb.Buffer();buf.add_str(text);buf.guess_segment_properties();hb.shape(hf,buf);gs=tt.getGlyphSet();order=tt.getGlyphOrder();x=0;u=tt['head'].unitsPerEm;GG=[];B=[]
    for i,ps in zip(buf.glyph_infos,buf.glyph_positions):
        assert i.codepoint!=0,(text,font);p=pathops.Path();gs[order[i.codepoint]].draw(TransformPen(p.getPen(glyphSet=gs),(1/u,0,0,1/u,(x+ps.x_offset)/u,ps.y_offset/u)));x+=ps.x_advance+(tr[i.cluster] if isinstance(tr,tuple) else tr)*u;c,b=segs(p)
        if c:GG.append(c);B.append(b)
    return{'c':GG,'b':[min(b[0] for b in B)/1000,min(b[1] for b in B)/1000,max(b[2] for b in B)/1000,max(b[3] for b in B)/1000]}
T={'w1a':('اطلب','a800'),'w1b':('موقعك','a900'),'w2a':('أبيع','a800'),'w2b':('مواقع','a900'),'w3a':('تبا موقع','a800'),'w3b':('مثله؟','a900'),'hal':('هالموقع','a800'),'bay':('للبيع','a900'),'e1':('أصمم موقعك','a900'),'e2':('وأبيعه لك جاهز','a900'),'mn':('من','a800'),'300':('300','l900'),'dh':('درهم','a800'),'fs':('Fakhry Studio','l800'),**{'g'+c:(c,'br') for c in 'SPANIH'}}
json.dump({k:shape(*v) for k,v in T.items()},open('glyphs.json','w'));print({k:len(v['c']) for k,v in json.load(open('glyphs.json')).items()})
