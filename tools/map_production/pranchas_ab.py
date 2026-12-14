from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,math
import argparse
parser = argparse.ArgumentParser(description="Reproduz as pranchas da FYA-04.2.1.")
parser.add_argument("recursos", type=Path)
parser.add_argument("saida", type=Path)
parser.add_argument("--fontes", type=Path, default=Path("/usr/share/fonts/truetype/dejavu"))
parser.add_argument("--plano", type=Path, required=True)
args = parser.parse_args()
entrada=args.recursos/'FYA-04.2.1'
p=args.saida
p.mkdir(parents=True, exist_ok=True)
orig=Image.open(args.recursos/'FYA-04.1.1'/'01_Composicao_Expandida.png').convert('RGB')
plan=json.loads(args.plano.read_text())
meta=json.loads((entrada/'07_Coordenadas_Regionais.json').read_text())
hd=Image.open(entrada/'04_Integracao_HD.png')
ink='#18332e'; quiet='#506a64'; blue='#2874ac'; orange='#b45934'
def txt(d,x,y,s,n=20,b=False,c=ink):
 f='DejaVuSans-Bold' if b else 'DejaVuSans'
 d.text((x,y),s,font=ImageFont.truetype(str(args.fontes/(f+'.ttf')),n),fill=c)
def board(w,h,t,sub):
 a=Image.new('RGB',(w,h),'white');d=ImageDraw.Draw(a)
 txt(d,35,21,t,33,True);txt(d,35,69,sub,19,c=quiet)
 return a,d
im,d=board(1844,1100,'Cats in London · Planejamento regional','A e B delimitam as duas áreas produzidas. As demais divisões indicam limites de trabalho possíveis.')
im.paste(orig,(35,118))
overlay=Image.new('RGBA',im.size)
od=ImageDraw.Draw(overlay)
for k,c,a in [('A',blue,(41,114,174,32)),('B',orange,(187,88,41,29))]:
 x0,y0,x1,y1=plan[k]
 od.rectangle((35+x0,118+y0,35+x1,118+y1),outline=c,fill=a,width=4)
 cx=x0+32 if k=='A' else x1-51
 od.rectangle((35+cx,118+y0+7,35+cx+34,118+y0+43),fill=c)
 txt(od,35+cx+8,118+y0+7,k,26,True,'white')
for curve in [[(194,0),(198,112),(291,194),(332,253),(345,302),(326,329),(245,374),(238,397),(236,553),(238,677),(240,701),(251,887)],
 [(877,0),(883,39),(899,124),(873,198),(893,267),(878,302),(876,372),(875,677),(869,715),(862,887)],
 [(1390,0),(1424,116),(1411,210),(1399,256),(1458,319),(1440,393),(1381,422),(1367,686),(1380,735),(1370,887)],
 [(0,396),(218,395),(238,397),(875,397),(1016,381),(1300,376),(1774,373)],
 [(0,677),(238,677),(875,677),(1025,675),(1340,675),(1774,669)]]:
 for a,b in zip(curve,curve[1:]):
  dx=b[0]-a[0];dy=b[1]-a[1];n=math.hypot(dx,dy)
  for i in range(0,int(n),15):
   j=min(i+8,n)
   od.line((35+a[0]+i*dx/n,118+a[1]+i*dy/n,35+a[0]+j*dx/n,118+a[1]+j*dy/n),fill='#138258',width=2)
od.line([(35+x,118+y) for x,y in plan['guia']],fill='#8a435a',width=2)
im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB');d=ImageDraw.Draw(im)
txt(d,35,1028,'A · Jardim, guarita e livraria',22,True,blue)
txt(d,465,1028,'B · Livraria, fachadas e comércio',22,True,orange)
txt(d,965,1028,'Verde · possíveis divisões        Roxo · guia de emenda',21,True,'#207250')
txt(d,35,1064,'Referência experimental de 12288 × 6144 px. Divisões artísticas para produção.',18,c=quiet)
im.save(p/'01_Planejamento_Regional.png')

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
 if integrated:
  rect=(max(x0,bounds[0]),max(y0,bounds[1]),min(x1,bounds[2]),min(y1,bounds[3]))
  if rect[2]>rect[0] and rect[3]>rect[1]: draw_from(hd,region_to_box(rect),rect)
 return out
im,d=board(2659,3260,'Cats in London · Nitidez em escala de mapa','Tela de referência 1280 × 720. Na coluna direita, apenas a área A+B foi substituída pela integração.')
for i,z in enumerate([1,2,3.5,4]):
 y=115+i*780
 for x,right in [(35,False),(1344,True)]:
  txt(d,x,y,f'{z:g}×  ·  '+('Reconstrução em contexto' if right else 'Composição homologada'),23,True)
  im.paste(render(orig,z,right),(x,y+32))
im.save(p/'05_Comparacao_Nitidez.png')
rect=(431,418,560,676)
view=region_to_box(rect)
w,h=round(view[2]-view[0]),round(view[3]-view[1])
im,d=board(w*3+110,h+178,'Cats in London · Detalhe da união','Mesmo recorte na composição de referência e na reconstrução. A terceira vista marca o corte real em laranja.')
for j,(src,bb,title) in enumerate([(orig,rect,'Referência'),(hd,view,'Integração'),(hd,view,'Trajeto da emenda')]):
 x=34+(w+21)*j
 txt(d,x,111,title,21,True)
 im.paste(src.resize((w,h),Image.Resampling.LANCZOS,box=bb),(x,146))
 if j==2:
  line=meta['emenda']['x_integracao_por_linha']
  pts=[(x+line[y]-view[0],146+y-view[1]) for y in range(math.ceil(view[1]),min(math.floor(view[3]),len(line)-1),2)]
  for i in range(0,len(pts)-1,9):d.line(pts[i:i+6],fill=orange,width=2)
im.save(p/'06_Detalhe_Emenda.png')
