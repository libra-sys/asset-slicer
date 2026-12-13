from fontTools.ttLib import TTFont
from pathlib import Path
import os,json,sys
def inventory():
 for folder in [Path(os.environ['WINDIR'],'Fonts'),Path(os.environ['LOCALAPPDATA'],'Microsoft/Windows/Fonts')]:
  for path in folder.glob('*'):
   if path.suffix.lower() not in ('.ttc','.ttf','.otf','.otc'):continue
   for i in range(128 if path.suffix.lower().endswith('c') else 1):
    try:
     with TTFont(path,fontNumber=i,lazy=True) as f:
      names=sorted({r.toUnicode() for r in f['name'].names if r.nameID in (1,16)})
      yield dict(file=str(path),index=i,names=names,face=f['name'].getDebugName(6))
    except Exception:break
if __name__=='__main__':
 db=list(inventory())
 Path(sys.argv[1]).write_text(json.dumps(db,ensure_ascii=False,indent=2),encoding='utf8')
 for family in sys.argv[2:]:
  hits=[r for r in db if family in r['names']]
  if not hits:sys.exit('Missing family '+family)
  print(family,[r['face'] for r in hits])
