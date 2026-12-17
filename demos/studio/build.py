import sys,json,os
here=os.path.dirname(os.path.abspath(__file__))
ab=os.environ.get('AB') or 'https://cdn.jsdelivr.net/gh/fakhry15yasir-coder/animato-tts@%s/demos/'%sys.argv[1]
cfg=json.load(open(os.path.join(here,'cfg.json')))
t=open(os.path.join(here,'index.tpl.html'),encoding='utf-8').read()
t=t.replace('__AB__',ab).replace('__CFG__',json.dumps(cfg))
open(os.environ.get('OUT') or os.path.join(here,'index.html'),'w',encoding='utf-8').write(t)
print('ok',ab)
