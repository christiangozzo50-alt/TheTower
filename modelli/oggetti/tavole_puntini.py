from PIL import Image,ImageEnhance
import io,base64
L=[]
for i in range(6):
    m=Image.open(f'tavola{i}.png').convert('RGBA'); a=m.getchannel('A'); 
    # premoltiplica, riduce, soglia netta sul bordo: puntini puliti come nel gioco
    import numpy as np
    A=np.asarray(m).astype(float); k=A[...,3:]/255; P=A[...,:3]*k; P=P.reshape(200,3,164,3,3).mean((1,3)); k=k.reshape(200,3,164,3,1).mean((1,3)); C=np.where(k>0,P/np.maximum(k,1e-6),0); al=np.where(k[...,0]>.5,255,0)
    im=Image.fromarray(np.clip(C,0,255).astype('uint8')); im=ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.12)).enhance(1.12); q=im.quantize(40,dither=Image.Dither.NONE).convert('RGB'); q.putalpha(Image.fromarray(al.astype('uint8'))); q.save(f'p{i}.png'); b=io.BytesIO(); q.save(b,'WEBP',lossless=True,quality=100,method=6); L.append(base64.b64encode(b.getvalue()).decode()); print(i,len(b.getvalue()))
open('/home/claude/TheTower/src/js/98p-tavole.js','w').write("/* Lastre dei potenziamenti, una per rarità (l'ultima è l'evoluzione): disegnate in Blender con modelli/oggetti/tavole_rune.py e ridotte a puntini. File generato. */\nconst TV_IMG=["+','.join(f"'data:image/webp;base64,{x}'" for x in L)+"];\n")
o=Image.new('RGB',(164*6,200),(22,20,28))
for i in range(6): m=Image.open(f'p{i}.png'); o.paste(m,(164*i,0),m)
o.resize((164*12,400),0).save('t2.png')
