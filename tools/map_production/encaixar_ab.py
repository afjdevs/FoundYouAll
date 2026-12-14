from pathlib import Path
import json
import numpy as np
from PIL import Image
from scipy import signal, ndimage, interpolate

import argparse

parser = argparse.ArgumentParser(description="Reproduz a integração A+B da FYA-04.2.1.")
parser.add_argument("recursos", type=Path, help="Diretório privado que contém as pastas FYA")
parser.add_argument("saida", type=Path)
parser.add_argument("--plano", type=Path, required=True)
args = parser.parse_args()
out = args.saida
out.mkdir(parents=True, exist_ok=True)
plan=json.loads(args.plano.read_text())
bounds=[238,397,875,677]
full=Image.open(args.recursos/'FYA-04.1.1'/'01_Composicao_Expandida.png').convert('L')
original=full.crop(bounds)
tiles=[Image.open(args.recursos/'FYA-04.2.1'/name).convert('L') for name in ['02_Regiao_A_HD.png','03_Regiao_B_HD.png']]
W,H=original.size
l,r=455-238,658-238
boxes=[(0,0,r,H),(l,0,W,H)]
scale=min(min(img.width/(b[2]-b[0]),img.height/H) for img,b in zip(tiles,boxes))
out_h=int(H*scale)
out_w=round(W*out_h/H)
pos=[round(x*out_w/W) for x in (l,r)]
left_w,right_w=pos[1],out_w-pos[0]
overlap=pos[1]-pos[0]
coords=np.array(plan['guia'],dtype=float)-[bounds[0],bounds[1]]
target_control=np.interp(np.arange(out_h)*H/out_h,coords[:,1],coords[:,0])*out_w/W-pos[0]
record={}
def match(patch,search):
    patch=patch-patch.mean()
    ones=np.ones(patch.shape,np.float32)
    a=signal.fftconvolve(search,ones,mode='valid')
    b=signal.fftconvolve(search*search,ones,mode='valid')
    return signal.fftconvolve(search,patch[::-1,::-1],mode='valid')/(np.sqrt(np.maximum(1e-6,b-a*a/patch.size))*np.linalg.norm(patch)+1e-5)

def local_fit(image,base,key,w,h):
    # Keep deviations bounded and only modify the shared strip and a short margin.
    h2=420;w2=round(w*h2/h)
    work_size=(w2,h2)
    pattern=(255-np.asarray(base.resize(work_size,Image.Resampling.LANCZOS),dtype=np.float32))/255
    candidate=(255-np.asarray(image.resize(work_size,Image.Resampling.LANCZOS),dtype=np.float32))/255
    pattern=ndimage.gaussian_filter(pattern,1.35)
    candidate=ndimage.gaussian_filter(candidate,1.35)
    strip=round(overlap*w2/w)
    radius,span=24,12
    p0=np.pad(pattern,radius,mode='edge')
    p1=np.pad(candidate,radius+span,mode='edge')
    anchors=[]; shifts=[]
    columns=range(w2-strip+7,w2-4,19) if key==0 else range(7,strip-3,19)
    for y in range(12,h2,19):
        for x in columns:
            patch=p0[y:y+2*radius+1,x:x+2*radius+1]
            if patch.std()<.04: continue
            score=match(patch,p1[y:y+2*(radius+span)+1,x:x+2*(radius+span)+1])
            distance=np.linalg.norm(np.indices(score.shape)-span,axis=0)
            u,v=np.unravel_index((score-.17*(distance/span)**1.4).argmax(),score.shape)
            if score[u,v]>.48 and distance[u,v] < span*.90:
                anchors.append([y,x]); shifts.append([u-span,v-span])
    pixels=np.asarray(image.resize((w,h),Image.Resampling.LANCZOS),dtype=np.float32)
    pixels=np.clip((pixels-7)*(255/(249-7)),0,255)
    if key==0 or len(anchors)<8:return pixels.astype(np.uint8),len(anchors)
    gy,gx=np.indices((h,w),dtype=np.float32)
    py=gy*h2/h
    px=gx*w2/w
    collar=min(w,overlap+round(w*.12))
    bounds=slice(w-collar,w) if key==0 else slice(0,collar)
    shape=gy[:,bounds].shape
    vec=np.array(shifts,dtype=np.float32)
    points=np.array(anchors,dtype=np.float32)
    # Reject inconsistent matches rather than transferring geometry from the original.
    d=np.sum((points[:,None]-points[None,:])**2,axis=2)
    med=np.median(vec[np.argsort(d,axis=1)[:,1:5]],axis=1)
    accept=np.linalg.norm(med-vec,axis=1)<6.0
    if accept.sum()<8:return pixels.astype(np.uint8),int(accept.sum())
    yy,xx=py[:,bounds],px[:,bounds]
    nodes=np.stack([yy,xx],axis=-1).reshape(-1,2)
    record[str(key)]={'pontos_yx':points[accept].tolist(),'deslocamentos_yx':vec[accept].tolist(),'grade_px':[w2,h2],'faixa_saida_px':[bounds.start,bounds.stop],'suavizacao':165,'vizinhos':min(15,int(accept.sum()))}
    field=interpolate.RBFInterpolator(points[accept],vec[accept],neighbors=min(15,int(accept.sum())),smoothing=165)(nodes).reshape(*shape,2)
    field=np.clip(field,-span,span)
    taper=np.clip((np.arange(collar)-(collar-overlap))/max(1,collar-overlap)+1,0,1)
    if key==1:taper=taper[::-1]
    wy=gy[:,bounds]+field[:,:,0]*h/h2*taper
    wx=gx[:,bounds]+field[:,:,1]*w/w2*taper
    fixed=pixels.copy()
    fixed[:,bounds]=ndimage.map_coordinates(pixels,[wy,wx],order=1,mode='nearest')
    return np.clip(fixed,0,255).round().astype(np.uint8),int(accept.sum())

a,ka=local_fit(tiles[0],original.crop(boxes[0]),0,left_w,out_h)
b,kb=local_fit(tiles[1],original.crop(boxes[1]),1,right_w,out_h)
aa=1-a[:,-overlap:].astype(np.float32)/255
bb=1-b[:,:overlap].astype(np.float32)/255
indices=np.arange(overlap)[None,:]
distance=abs(indices-target_control[:,None])/overlap
cost=ndimage.gaussian_filter(abs(aa-bb)+.55*(aa+bb),1.5)+1.7*distance**1.7
cost[:,0:4]+=10;cost[:,-4:]+=10
prev=cost[0].copy()
moves=np.arange(-2,3)
back=np.zeros(cost.shape,dtype=np.int8)
for y,row in enumerate(cost[1:],1):
    candidates=np.stack([np.roll(prev,-s)+.024*abs(s) for s in moves])
    candidates[0,:2]=1e6;candidates[1,:1]=1e6
    candidates[-2,-1:]=1e6;candidates[-1,-2:]=1e6
    back[y]=moves[candidates.argmin(axis=0)]
    prev=candidates.min(axis=0)+row
path=np.empty(out_h,dtype=np.int32)
path[-1]=prev.argmin()
for y in range(out_h-1,0,-1):
    path[y-1]=path[y]+back[y,path[y]]
w=np.clip((indices-path[:,None]+1.75)/3.5,0,1)
seam=np.round((1-w)*a[:,-overlap:]+w*b[:,:overlap]).astype(np.uint8)
result=Image.fromarray(np.concatenate([a[:,:-overlap],seam,b[:,overlap:]],axis=1))
result.save(out/'04_Integracao_HD.png')
np.save(out/'path.npy',path+pos[0])
print(json.dumps({'original':original.size,'tiles':[x.size for x in tiles],'montagem':result.size,'matches':[ka,kb],'overlap':overlap},ensure_ascii=False))

sx=12288/full.width; sy=6144/full.height
def glob(rect):
 return [round(rect[0]*sx,4),round(rect[1]*sy,4),round(rect[2]*sx,4),round(rect[3]*sy,4)]
data={
 'origem':'canto superior esquerdo, x à direita e y para baixo; caixas [x0,y0,x1,y1), contorno contínuo',
 'fonte':'FYA-04.1.1/01_Composicao_Expandida.png','fonte_px':list(full.size),'referencia_global_px':[12288,6144],
 'fonte_para_global_xy':[sx,sy],
 'regioes':{k:{'caixa_fonte_px':plan[k],'caixa_global_px':glob(plan[k]),'nativo_px':list(im.size),'colocacao_local_px':[0 if j==0 else pos[0],0],'saida_ajustada_px':[left_w if j==0 else right_w,out_h]} for j,(k,im) in enumerate(zip(('A','B'),tiles))},
 'sobreposicao':{'caixa_fonte_px':[455,397,658,677],'caixa_global_px':glob([455,397,658,677]),'largura_local_px':overlap},
 'integracao':{'caixa_fonte_px':bounds,'caixa_global_px':glob(bounds),'dimensoes_px':[out_w,out_h],'pixels_globais_por_px_integrado_xy':[W*sx/out_w,H*sy/out_h]},
 'registro_local':{'metodo':'Correlação de janelas na sobreposição, RBF por vizinhos e reamostragem bilinear. Fora da faixa prevalece a colocação nominal. Pontos e deslocamentos expressos na grade, por região. x/y limitados a 12 amostras da grade. O peso cai linearmente na margem além da sobreposição.','ancoras':record,'faixa_extra_fracao_largura':0.12},
 'emenda':{'guia_fonte_xy':plan['guia'],'x_integracao_por_linha':(path+pos[0]).tolist(),'transicao_px':3.5},
 'normalizacao_luminancia':'clip((pixel - 7) * 255 / 242, 0, 255) antes do encaixe',
 'simulacao':{'tela_px':[1280,720],'zoom':[1,2,3.5,4],'fator_1x':1280/12288,'centro_fonte_desejado_xy':[551,537],'regra':'Ajustar centro às bordas. 1× mostra todo o mapa 2:1 centralizado na vertical.'}
}
data['registro_local']['aplicacao'] = {
    'A': 'Somente colocação nominal. O ajuste local foi descartado por introduzir rupturas no gradil.',
    'B': 'Ajuste local na faixa de sobreposição e na margem indicada.',
}
data['registro_local']['identificadores_ancoras'] = {'0': 'A', '1': 'B'}
centro_x, centro_y = data['simulacao']['centro_fonte_desejado_xy']
data['simulacao']['centro_global_desejado_xy'] = [centro_x*sx, centro_y*sy]
(out/'07_Coordenadas_Regionais.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
