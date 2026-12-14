from PIL import Image,ImageDraw
import numpy as np,json
from pathlib import Path
import sys
base=Path(sys.argv[1])
output=Path(sys.argv[2])
orig=np.array(Image.open(base/'04_Integracao_HD.png'))
a=np.rint(np.clip((np.asarray(Image.open(base/'02_Regiao_A_HD.png').convert('L'),dtype=np.float32)-7)*255/242,0,255)).astype(np.uint8)
old=np.array(json.loads((base/'07_Coordenadas_Regionais.json').read_text())['emenda']['x_integracao_por_linha'])
ys=np.arange(orig.shape[0])
bounds=np.array([[0,0],[510,0],[545,1],[1023,1]])
t=np.interp(ys,bounds[:,0],bounds[:,1])
r=np.interp(ys,[0,510,545,570,610,645,689,715,878,896,914,942,952,962,968,975,985,995,1005,1023],
 [850,840,860,884,914,922,929,932,932,927,932,932,931,923,925,921,921,901,896,893])
x=np.arange(1536)[None,:]
# Left boundary returns to the identical source A, with a one-pixel antialias at the right.
mask=np.clip(r[:,None]+.5-x,0,1)*np.clip(x-(old[:,None]-4),0,1)*t[:,None]
out=orig.copy()
out[:,:1536]=np.round(out[:,:1536]*(1-mask)+a*mask).astype(np.uint8)
raw=Image.fromarray(out)
# Hand-edited narrow corridor beside the left jamb. Keep the original right storefront.
d=ImageDraw.Draw(raw)
d.polygon([(930,732),(957,732),(957,898),(952,900),(952,909),(957,911),(957,942),(933,950),(930,946)],fill=255)
# Extend the A rails to the jamb at the same elevation, with the A line weight.
for y,w in [(733.5,3),(747.2,3),(860.1,3),(911,2),(925.2,2),(945,3)]:
 d.line((926,round(y),958,round(y)),fill=20,width=w)
# Reserve the curved curb patch for a narrow path, preserving adjacent paving.
# Small drawn patch for the two walkway lines and the last fence ring.
part=(908,909,966,999)
maskart=Image.new('RGBA',((part[2]-part[0])*4,(part[3]-part[1])*4))
pen=ImageDraw.Draw(maskart)
def xy(points):
 return [((x-part[0])*4,(y-part[1])*4) for x,y in points]
def line(points,w=2):
 pen.line(xy(points),fill=(19,19,19,255),width=round(w*4),joint='curve')
pen.polygon(xy([(930,910),(958,910),(958,928),(922,928),(922,919)]),fill='white')
line([(922,911),(959,911)],1.7)
line([(925,925),(959,925)],1.5)
pen.ellipse(xy([(928,911),(941,925)]),outline=(22,22,22,255),width=6)
pen.polygon(xy([(914,951),(957,951),(959,966),(964,969),(964,980),(961,986),(957,995),(915,995),(910,987),(912,970)]),fill='white')
line([(911,953),(933,953),(949,955),(960,966)],1.8)
line([(912,987),(928,987),(944,986),(960,985),(964,985)],2.4)
line([(919,954),(925,966),(932,985)],.8)
alpha=maskart.resize((part[2]-part[0],part[3]-part[1]),Image.Resampling.LANCZOS)
raw.paste(alpha.convert('L'),part[:2],alpha.getchannel('A'))
raw.save(output)
