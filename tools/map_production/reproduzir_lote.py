"""Render the HD regions in master coordinates and build the regional review."""
from pathlib import Path
import argparse,json,math
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from scipy import ndimage

parser = argparse.ArgumentParser(description="Reproduz a integração A–F e as pranchas.")
parser.add_argument("recursos", type=Path)
parser.add_argument("saida", type=Path)
parser.add_argument("--fontes", type=Path, default=Path("/usr/share/fonts/truetype/dejavu"))
args = parser.parse_args()
root=args.saida
root.mkdir(parents=True, exist_ok=True)
parent=args.recursos
master=Image.open(parent/'FYA-04.1.1'/'01_Composicao_Expandida.png').convert('L')
prior=parent/'FYA-04.2.2'
meta=json.loads((prior/'05_Coordenadas_Regionais_Atualizadas.json').read_text())
boxes={'AB':[238,397,875,677],'C':[835,397,1255,677],'D':[1220,397,1640,677],'E':[780,135,1200,415],'F':[805,0,1225,280]}
names={'C':'02_Regiao_C_HD.png','D':'03_Regiao_D_HD.png','E':'04_Regiao_E_HD.png','F':'05_Regiao_F_HD.png'}
raw={'AB':Image.open(prior/'01_Integracao_Corrigida.png').convert('L')}
raw.update({k:Image.open(parent/'FYA-04.2.3'/n).convert('L') for k,n in names.items()})
s=2330/637
X=lambda v: round(v*s)
Y=lambda v: round(v*1024/280)
sw,sh=X(master.width),Y(master.height)
offsets={k:(X(b[0]),Y(b[1])) for k,b in boxes.items()}
sizes={k:(X(b[2])-X(b[0]),Y(b[3])-Y(b[1])) for k,b in boxes.items()}
sizes['AB']=raw['AB'].size
canvas=np.full((sh,sw),255,np.uint8)
owner=np.zeros((sh,sw),np.uint8)
paths={}

def seam(a,b,guide):
    # One continuous cut per shared row. A low cost favors matched ink or white.
    p=a.astype(np.float32)/255
    q=b.astype(np.float32)/255
    w=a.shape[1]
    cost=ndimage.gaussian_filter(abs(p-q)+.27*(2-p-q),1.15)
    cost+=.28*((np.arange(w)-guide)/w)**2
    cost[:,:5]+=3;cost[:,-5:]+=3
    best=cost[0].copy();back=np.zeros(cost.shape,np.int8)
    for y,c in enumerate(cost[1:],1):
        opts=np.stack([np.r_[1e6,best[:-1]]+.025,best,np.r_[best[1:],1e6]+.025])
        back[y]=opts.argmin(axis=0)-1
        best=opts.min(axis=0)+c
    line=np.empty(len(back),np.int32);line[-1]=best.argmin()
    for y in range(len(back)-1,0,-1):line[y-1]=line[y]+back[y,line[y]]
    return line

def ink(k):
    a=np.asarray(raw[k].resize(sizes[k],Image.Resampling.LANCZOS))
    return np.clip((a.astype(np.float32)-7)*255/242,0,255).round().astype(np.uint8) if k!='AB' else a
for i,k in enumerate(['F','E','C','D','AB'],1):
    x,y=offsets[k];w,h=sizes[k];region=canvas[y:y+h,x:x+w];existing=owner[y:y+h,x:x+w]
    art=ink(k)
    take=np.ones(art.shape,bool)
    if k in {'E','D'}:
        prev='F' if k=='E' else 'C'
        xx,yy=map(max,zip(offsets[prev],(x,y)))
        ex=min(offsets[prev][0]+sizes[prev][0],x+w)
        ey=min(offsets[prev][1]+sizes[prev][1],y+h)
        old=canvas[yy:ey,xx:ex];new=art[yy-y:ey-y,xx-x:ex-x]
        if k=='E':
            line=seam(old.T,new.T,Y(208)-yy)
            take[yy-y:ey-y,xx-x:ex-x]=np.arange(ey-yy)[:,None]>=line[None,:]
            paths['F_E']={'eixo':'y','origem_lote_xy':[xx,yy],'linha_relativa_px':line.tolist()}
        else:
            line=seam(old,new,X(1240)-xx)
            take[yy-y:ey-y,xx-x:ex-x]=np.arange(ex-xx)[None,:]>=line[:,None]
            paths['C_D']={'eixo':'x','origem_lote_xy':[xx,yy],'linha_relativa_px':line.tolist()}
    if k=='C':
        # Keep the E cap and cut underneath it at a natural near-horizontal plane break.
        take[:Y(405)-y,:]&=existing[:Y(405)-y,:]==0
    region[take]=art[take]; existing[take]=i
rgba=Image.merge('LA',(Image.fromarray(canvas),Image.fromarray((owner>0).astype(np.uint8)*255)))
rgba.save(root/'06_Integracao_Parcial_HD.png')
x,y=offsets['AB'];w,h=sizes['AB']
assert np.array_equal(canvas[y:y+h,x:x+w],np.asarray(raw['AB']))
coverage=np.count_nonzero(owner)/(sw*sh)
G=[12288/master.width,6144/master.height]
g=lambda b:[round(x*G[i%2],5) for i,x in enumerate(b)]
pairs={}
for i,a in enumerate(boxes):
 for b in list(boxes)[i+1:]:
  u,v=boxes[a],boxes[b]
  k=[max(u[0],v[0]),max(u[1],v[1]),min(u[2],v[2]),min(u[3],v[3])]
  if k[0]<k[2] and k[1]<k[3]:pairs[a+'_'+b]={'fonte_px':k,'global_px':g(k)}
meta['lote_FYA_04_2_3']={
 'canvas_lote_px':[sw,sh],'origem':'superior esquerda, coincide com o mapa global','referencia_global_px':[12288,6144], 'transformacao_lote_para_global_xy':[12288/sw,6144/sh],
 'ordem_montagem':['F','E','C','D','AB'],'cobertura_uniao_fracao':coverage,
 'regioes':{k:{'caixa_fonte_px':b,'caixa_global_px':g(b),'nativo_px':list(raw[k].size),'deslocamento_lote_px':offsets[k],'dimensao_lote_px':sizes[k],
 'fator_reamostragem_xy':[sizes[k][j]/raw[k].size[j] for j in range(2)],
 'densidade_nativa_px_por_px_global_xy':[round(raw[k].size[0]/((b[2]-b[0])*G[0]),6),round(raw[k].size[1]/((b[3]-b[1])*G[1]),6)]} for k,b in boxes.items()},
 'sobreposicoes':pairs,'cortes':paths,'corte_E_C_y_fonte':405,
 'mascaras':'Cortes binários, com as prioridades do script. AB sobrepõe os novos recortes com pixels idênticos. Alfa 0 marca área pendente.',
 'normalizacao_novos':'clip((pixel - 7) * 255 / 242, 0, 255)',
 'zoom':{'tela_px':[1280,720],'escalas':[1,2,3.5,4],'fator_1x':1280/12288,'centros_fonte_xy':{'primeiro':[1080,548],'intermediario':[973,330],'distante':[1005,142]}}
}
(root/'09_Coordenadas_Regionais_Atualizadas.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')

def txt(draw,x,y,msg,n=19,b=False,color='#193630'):
    face='DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'
    draw.text((x,y),msg,font=ImageFont.truetype(str(args.fontes/face),n),fill=color)
def board(w,h,title,sub):
    img=Image.new('RGB',(w,h),'white');d=ImageDraw.Draw(img)
    txt(d,35,21,title,34,True);txt(d,35,72,sub)
    return img,d
img,d=board(1844,1120,'Cats in London · Reconstrução regional','A+B aprovado em verde. C–F deste lote em azul. As áreas sem marcação seguem pendentes.')
img.paste(master,(35,118))
over=Image.new('RGBA',img.size);d=ImageDraw.Draw(over)
for k,b in [('A',[238,397,658,677]),('B',[455,397,875,677]),*[(k,boxes[k]) for k in names]]:
    x,y,r,t=b; color='#16734d' if k in 'AB' else '#205893'
    d.rectangle((35+x,118+y,35+r,118+t),outline=color,fill=(45,130,160,23),width=4)
    label_y=y+14 if k!='E' else 285
    d.rectangle((x+42,118+label_y,x+84,151+label_y),fill=color)
    txt(d,x+53,118+label_y,k,21,True,'white')
img=Image.alpha_composite(img.convert('RGBA'),over).convert('RGB');d=ImageDraw.Draw(img)
txt(d,35,1030,f'Área reconstruída sem duplicar sobreposições: {coverage*100:.1f}% do quadro.',23,True)
txt(d,35,1072,'Os limites servem à produção artística. Referência global experimental de 12.288 × 6.144 px.')
img.save(root/'01_Planejamento_Regional_Atualizado.png')

def frame(z,center,composite):
    scale=1280/master.width*z
    fw,fh=1280/scale,720/scale
    cx=min(max(center[0],fw/2),master.width-fw/2) if fw<master.width else master.width/2
    cy=min(max(center[1],fh/2),master.height-fh/2) if fh<master.height else master.height/2
    px,py=cx-fw/2,cy-fh/2
    lim=(max(0,px),max(0,py),min(master.width,px+fw),min(master.height,py+fh))
    dx,dy=round((lim[0]-px)*scale),round((lim[1]-py)*scale)
    dw=round((lim[2]-px)*scale)-dx;dh=round((lim[3]-py)*scale)-dy
    view=Image.new('RGB',(1280,720),'#edf0ef')
    patch=master.resize((dw,dh),Image.Resampling.LANCZOS,box=lim).convert('RGB')
    if composite:
        bb=tuple(v*([sw/master.width,sh/master.height][i%2]) for i,v in enumerate(lim))
        edit=rgba.resize((dw,dh),Image.Resampling.LANCZOS,box=bb)
        patch.paste(edit.convert('RGB'),(0,0),edit.getchannel('A'))
    view.paste(patch,(dx,dy))
    return view
img,d=board(2655,3230,'Cats in London · Validação de zoom global','Tela 1280 × 720. A coluna direita mantém a composição de referência nas áreas pendentes.')
for i,z in enumerate([1,2,3.5,4]):
    y=114+i*775
    for j,t in enumerate(['Composição homologada','Lote reconstruído em contexto']):
        x=35+j*1310;txt(d,x,y,f'{z:g}×  ·  {t}',23,True);img.paste(frame(z,(1000,415),j==1),(x,y+34))
img.save(root/'07_Validacao_Zoom_Global.png')
img,d=board(2655,2470,'Cats in London · Nitidez entre planos a 4×','Câmeras deslocadas pelo mapa, com o mesmo zoom e sem renormalizar os tamanhos.')
for i,(name,center) in enumerate([('Primeiro plano · comércio',(1080,548)),('Plano intermediário · cais e margem',(973,330)),('Plano distante · Westminster',(1005,142))]):
    y=118+i*770
    for j,t in enumerate(['Referência','Lote em contexto']):
        x=35+j*1310;txt(d,x,y,name+' · '+t,22,True)
        img.paste(frame(4,center,j==1),(x,y+33))
img.save(root/'08_Comparacao_Nitidez_Entre_Planos.png')
print(sw,sh,coverage,sizes)
