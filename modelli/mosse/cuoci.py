"""Senza finestra: costruisce tutti i pezzi di un gruppo e scrive eroi/fx_<gruppo>-N.bin per il gioco.
Uso: python3 cuoci.py fuoco ../../eroi/fx_fuoco-1.bin
Formato (lo legge mdApri in 51-modelli-compatti.js): deflate di [lunghezza intestazione 3 byte][0][json {r:{pezzo:{o,l}}}][pezzi]
Ogni pezzo: n, triangoli*3, scala (float), punti int16 x3, fuv uint8 x2, calore uint8, (allineamento), indici uint16."""
import sys,os,json,importlib,base64,zlib; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy
g=importlib.import_module(sys.argv[1]); R={}; B=b''
for k in g.PEZZI:
    e=g.esporta(g.costruisci(k)); b=base64.b64decode(e['b']); R[k]={'o':len(B),'l':len(b)}; B+=b; print(k,e['n'],'punti',e['t'],'triangoli')
h=json.dumps({'r':R},separators=(',',':')).encode(); raw=len(h).to_bytes(3,'little')+b'\0'+h+B
c=zlib.compressobj(9,zlib.DEFLATED,-15); out=c.compress(raw)+c.flush(); open(sys.argv[2],'wb').write(out); print('scritto',sys.argv[2],len(out)//1024,'KB')
