import sys,urllib.parse
src=open('index.tpl.html',encoding='utf-8').read()
local=len(sys.argv)>1 and sys.argv[1]=='local'
TH='../gallery/assets/' if local else 'https://cdn.jsdelivr.net/gh/fakhry15yasir-coder/animato-tts@7613dffe9ac7f84e958063bd775c76cf999720a6/demos/gallery/assets/'
REC='../studio/rec/' if local else 'https://cdn.jsdelivr.net/gh/fakhry15yasir-coder/animato-tts@254dc568e6914a31ec1a464ec7918b8e95054f0e/demos/studio/rec/'
WA='https://wa.me/971588563303?text='+urllib.parse.quote('السلام عليكم، شفت موقع Fakhry Studio وأبي موقع')
out=src.replace('__TH__',TH).replace('__REC__',REC).replace('__DEMO__','/d/example-').replace('__WA__',WA)
assert '__' not in out.replace('__proto__','')
open('local.html' if local else 'index.html','w',encoding='utf-8').write(out)
