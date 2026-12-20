"""GLI ALTRI NOVE EROI DELLA TORRE DI FERRO, nelle versioni scelte: dal modello di proposta (ferro_proposte/eroi_f.py) alla figura con le ossa del gioco.
L'arma qui è un pezzo unico con la mano e la posa è quella disegnata: servono per il piedistallo. Quando si costruisce la zona di un eroe, la sua arma diventa un oggetto vero.
python3 nove.py [nome ...]   scrive <nome>0-3.json e aggiorna pose_nove.json (poi strumenti/comprimi-modelli.mjs)"""
from esporta_eroe import *
import eroi_f, scelte
QUI=os.path.dirname(os.path.abspath(__file__))
def quat(M):
    from mathutils import Matrix
    q=Matrix(M[:3,:3].tolist()).to_quaternion(); return [round(q.x,4),round(q.y,4),round(q.z,4),round(q.w,4)]
def pose(G):
    L=[]
    for i in range(17): B=(G[PADRE[i]] if PADRE[i]>=0 else np.eye(4))@LOC[i]; L.append(quat(np.linalg.inv(B)@G[i]))
    return dict(giu=round(float(.95-G[0][1,3]),4),q=L)
if __name__=='__main__':
    f=QUI+'/pose_nove.json'; D=json.load(open(f)) if os.path.exists(f) else {}
    for n in sys.argv[1:] or [k for k in scelte.EROI if k!='filatrice']:
        P,pal,G=eroi_f.EROI[n](scelte.EROI[n][0]); eroi_f.piume_via(P); salva_eroe(P,n+'0',pal,int(os.environ.get('TRI','0')) or None); D[n]=pose(G)
    json.dump(D,open(f,'w'),separators=(',',':'))
