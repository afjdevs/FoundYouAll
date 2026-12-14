from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,math
import argparse
parser = argparse.ArgumentParser(description="Reproduz as pranchas da FYA-04.2.2.")
parser.add_argument("recursos", type=Path)
parser.add_argument("saida", type=Path)
parser.add_argument("--fontes", type=Path, default=Path("/usr/share/fonts/truetype/dejavu"))

args = parser.parse_args()
entrada=args.recursos/'FYA-04.2.2'
p=args.saida
p.mkdir(parents=True, exist_ok=True)
orig=Image.open(args.recursos/'FYA-04.1.1'/'01_Composicao_Expandida.png').convert('RGB')

meta=json.loads((entrada/'05_Coordenadas_Regionais_Atualizadas.json').read_text())
hd=Image.open(entrada/'01_Integracao_Corrigida.png')
before=Image.open(args.recursos/'FYA-04.2.1'/'04_Integracao_HD.png')
ink='#18332e'; quiet='#506a64'; blue='#2874ac'; orange='#b45934'
def txt(d,x,y,s,n=20,b=False,c=ink):
 f='DejaVuSans-Bold' if b else 'DejaVuSans'
 d.text((x,y),s,font=ImageFont.truetype(str(args.fontes/(f+'.ttf')),n),fill=c)
def board(w,h,t,sub):
 a=Image.new('RGB',(w,h),'white');d=ImageDraw.Draw(a)
 txt(d,35,21,t,33,True);txt(d,35,69,sub,19,c=quiet)
 return a,d
x0,y0,x1,y1=meta['integracao']['caixa_fonte_px']
def region_to_box(box):
 a,b,c,d=box
 return ((a-x0)*hd.width/(x1-x0),(b-y0)*hd.height/(y1-y0),(c-x0)*hd.width/(x1-x0),(d-y0)*hd.height/(y1-y0))
def render(a,z,integrated):
 w,h=a.size
 scale=1280/w*z
 fw,fh=1280/scale,720/scale
 cx=min(max(551,fw/2),w-fw/2) if fw<w else w/2
 cy=min(max(537,fh/2),h-fh/2) if fh<h else h/2
 fx,fy=cx-fw/2,cy-fh/2
 bounds=(max(fx,0),max(fy,0),min(fx+fw,w),min(fy+fh,h))
 at=lambda x,y:(round((x-fx)*scale),round((y-fy)*scale))
 out=Image.new('RGB',(1280,720),'#ebefee')
 def draw_from(img,source,box):
  tx,ty=at(*box[:2]); rx,ry=at(*box[2:])
  if rx>tx and ry>ty:
   out.paste(img.resize((rx-tx,ry-ty),Image.Resampling.LANCZOS,box=source),(tx,ty))
 draw_from(a,bounds,bounds)
 if True:
  rect=(max(x0,bounds[0]),max(y0,bounds[1]),min(x1,bounds[2]),min(y1,bounds[3]))
  if rect[2]>rect[0] and rect[3]>rect[1]: draw_from(hd if integrated else before,region_to_box(rect),rect)
 return out
im,d=board(2659,3260,'Cats in London · Nitidez em escala de mapa','Tela de referência 1280 × 720. As duas colunas usam a mesma câmera e as mesmas coordenadas globais.')
for i,z in enumerate([1,2,3.5,4]):
 y=115+i*780
 for x,right in [(35,False),(1344,True)]:
  txt(d,x,y,f'{z:g}×  ·  '+('Integração corrigida' if right else 'Integração anterior'),23,True)
  im.paste(render(orig,z,right),(x,y+32))
im.save(p/'04_Validacao_Zoom.png')

im,d=board(2410,695,'Cats in London · Antes e depois','Mesma escala. A intervenção fica junto ao pilar, gradil e passeio.')
for x,a,t in [(35,before,'Antes'),(1220,hd,'Depois')]:
 txt(d,x,110,t,22,True);im.paste(a.resize((1155,508),Image.Resampling.LANCZOS),(x,150))
im.save(p/'02_Comparacao_Antes_Depois.png')
im,d=board(1200,1230,'Cats in London · Detalhe da emenda','Recortes em 2× da resolução da integração para inspecionar os contornos.')
for x,a,t in [(35,before,'Antes'),(615,hd,'Depois')]:
 txt(d,x,110,t,22,True);im.paste(a.crop((790,500,1065,1024)).resize((550,1048),Image.Resampling.NEAREST),(x,151))
im.save(p/'03_Detalhe_Emenda_Corrigida.png')
