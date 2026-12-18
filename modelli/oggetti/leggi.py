import json,base64,struct,numpy as np
SLOT=['pelle','capelli','stoffa','stoffa2','stoffa3','cuoio','cuoio2','acciaio','acciaio2','oro','scuro','bianco','iride','bocca','pelo','gemma','lana','osso']
def dec(m,skin):
    b=base64.b64decode(m);n,ni,no,w=struct.unpack('<4I',b[:16]);o=16
    P=np.frombuffer(b,'<i2',n*3,o).reshape(-1,3)/12000;o+=n*6
    N=np.frombuffer(b,'i1',n*3,o).reshape(-1,3)/127;o+=n*3
    S=np.frombuffer(b,'u1',n,o);o+=n;H=np.frombuffer(b,'u1',n,o);o+=n
    B=W=None
    if skin:B=np.frombuffer(b,'u1',n*3,o).reshape(-1,3);o+=n*3;W=np.frombuffer(b,'u1',n*3,o).reshape(-1,3);o+=n*3
    o+=-o%4;I=np.frombuffer(b,'<u4' if w else '<u2',ni,o).reshape(-1,3)
    return dict(n=n,ni=ni,no=no,P=P,N=N,S=S,H=H,B=B,W=W,I=I)
def load(f):
    j=json.load(open('/home/claude/t/www/eroi/'+f+'-3.json'))
    if 'r' in j:return {k:dec(v['m'],False) for k,v in j['r'].items()}
    return dec(j['m'],True)
