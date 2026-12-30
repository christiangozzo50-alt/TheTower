"""Prova privata: python3 strumenti/prova/mkprova.py <cartella di uscita>
Prende index.html appena costruito e ne fa la versione di prova (niente accesso, tutto sbloccato, pannello per saltare ai piani).
Le forme .bin non si possono caricare: vanno nei pacchetti .json. Qui si scrive solo il pacchetto della Torre di Ferro; gli altri sono già nella prova."""
import sys,os,re,json,base64
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));Q=os.path.dirname(os.path.abspath(__file__));D=sys.argv[1];os.makedirs(D+'/eroi',exist_ok=True)
s=open(R+'/index.html').read()
def r(a,b):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b,1)
M=json.load(open(Q+'/pacchetti.json'))
# modelli rifatti: vale il numero più alto (EV_NUOVI in 54-eroi-veri.js); arene in un pacchetto loro
RIF=sorted(f[:-6] for f in os.listdir(R+'/eroi') if f.endswith('-5.bin'))
nuovi=sorted(f[:-6] for f in os.listdir(R+'/eroi') if f.endswith('-4.bin') and f[:-6] not in M)
pac={}
NOVE={'pistolero0','minatrice0','palombaro0','speziale0','galvanista0','orologiaia0','illusionista0','corazziera0'}   # eroi da guardare al piedistallo
for n in nuovi: m=re.match(r'(?:elmo|fregio|corazza|guanti)(\d)_1\d$',n); q='arene' if n.startswith('c_ar_') or n=='c_ruota' else 'ferroP'+m[1] if m else 'ferroB' if n in NOVE else 'ferroA'; pac.setdefault(q,{})[n]=base64.b64encode(open(f'{R}/eroi/{n}-4.bin','rb').read()).decode(); M[n]=q
for n in RIF: pac.setdefault('eroiN',{})[n]=base64.b64encode(open(f'{R}/eroi/{n}-5.bin','rb').read()).decode(); M[n]='eroiN'
for n in ('fx_eroi','fx_fuoco','fx_finali'): pac.setdefault('mosse',{})[n]=base64.b64encode(open(f'{R}/eroi/{n}-1.bin','rb').read()).decode(); M[n]='mosse'   # effetti delle mosse
for f in sorted(os.listdir(R+'/eroi')):
    if f.startswith('anim_'): n=f[:-6];pac.setdefault('anim',{})[n]=base64.b64encode(open(f'{R}/eroi/{f}','rb').read()).decode();M[n]='anim'   # animazioni a pose chiave
import shutil
for n in ('icon-ferro-192.png','icon-ferro-180.png','icon-192.png','icon-180.png'): shutil.copy(R+'/'+n,D+'/'+n)
for k,v in pac.items(): json.dump(v,open(f'{D}/eroi/pacco_{k}-4.json','w')); print(k,list(v),os.path.getsize(f'{D}/eroi/pacco_{k}-4.json')//1024,'KB')
r('<title>The Tower</title>','<title>The Tower · prova aggiornamento</title>\n<meta name="claude:search" content="Anteprima giocabile di The Tower, gioco d\'azione a piani in pixel art 3D: ruota della fortuna e taglie nel seminterrato, sfide in arena contro il computer con barre vita, round e mosse supreme, eroi e skin rifiniti, la seconda torre, la Torre di Ferro, con la Filanda, la Fonderia, il Capofficina, l\'Altoforno, la Filatrice e il Fuochista. Versione di prova senza accesso, classifica e co-op.">')
car='<script>window.TORRE_FERRO=true;/* solo nella prova: le forme arrivano in pacchetti */(()=>{const M='+json.dumps(M)+''',C={},f0=window.fetch.bind(window);window.fetch=(u,o)=>{const m=typeof u==='string'&&u.match(/^eroi\\/(.+)-\\d\\.bin$/);if(!m)return f0(u,o);const k=M[m[1]],p=C[k]||(C[k]=f0('eroi/pacco_'+k+'-4.json').then(r=>{if(!r.ok)throw new Error(r.status);return r.json();}).catch(e=>{delete C[k];throw e;}));return p.then(j=>{const s=atob(j[m[1]]),a=new Uint8Array(s.length);for(let i=0;i<a.length;i++)a[i]=s.charCodeAt(i);return new Response(a);});};})();</script>\n'''
i=s.index('<script',s.index('</style>')); i=s.rfind('\n',0,i)+1; s=s[:i]+car+s[i:]
r("if(!mobile||standalone||/[?&]noapp/.test(location.search))return;","return;")
r("setTimeout(async()=>{if(!store.get('mpname',''))openNameGate(false);","setTimeout(async()=>{if(1)return;if(!store.get('mpname',''))openNameGate(false);")
r("if(me&&!me.querySelector('#frAcc')){","if(false){")
r("function accountServe(){","function accountServe(){return;")   # qui l'account non serve
k=s.rindex('requestAnimationFrame(frame);'); s=s[:k]+'/* SOLO PROVA PRIVATA */\n'+open(Q+'/pannello.js').read()+'\n'+open(Q+'/allenamento.js').read()+'\n'+s[k:]
open(D+'/index.html','w').write(s); print(len(s)//1024,'KB')
