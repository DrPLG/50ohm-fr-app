#!/usr/bin/env python3
"""Construit les questions de l'application : banque française + questions du DARC traduites.

Usage : python3 tool/fr/construire_questions.py <banque.json> <50ohm-fr> <50ohm-pocket d'origine>
  banque.json : sortie de tool/fr/importer_banque.mjs
"""
import json,re,sys,os,shutil,hashlib
sys.path.insert(0,os.path.dirname(__file__))
from carte import famille
from figures import franciser,LEG
BANQUE,TRAD,ORIG=sys.argv[1:4]
APP=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
SVG=APP+'/assets/svgs/'; QD=APP+'/assets/questions/'

# --- traductions et catalogue d'origine
T={}
for c in 'NEA': T.update(json.load(open(f'{TRAD}/traductions/{c}/questions.json')))
G={}
def parcourir(n):
    for x in n.get('sections') or []: parcourir(x)
    for q in n.get('questions') or []: G[q['number']]=q
parcourir(json.load(open(ORIG+'/assets/questions/Questions.json')))

# --- corrections propres à l'examen français (mentions allemandes)
CORR=[
 ("VB113","Il doit obtenir une autorisation spéciale de la BNetzA.","Il doit obtenir une autorisation spéciale de l'ANFR."),
 ("NG206","UHF et BNetzA","UHF et BNC"),
 ("NK201","Parce qu'une attestation de site de la Bundesnetzagentur n'y serait pas valable.","Parce que son certificat d'opérateur ne serait plus valable au bout d'un an."),
 ("EJ124","prier l'antenne régionale compétente de la Bundesnetzagentur d'examiner la situation.","demander à l'ANFR d'examiner la situation."),
 ("EJ124","envoyer l'émetteur à la Bundesnetzagentur.","envoyer l'émetteur à l'ANFR."),
 ("AJ116","par la Bundesnetzagentur","par l'ANFR"),
 ("AJ116","au responsable CEM du RTA","à une association de radioamateurs"),
 ("EK105","est acceptée, pour autant que la « déclaration des installations radioamateur fixes » à remettre avant la mise en service conformément au § 9 BEMFV ne soit pas contestée par la Bundesnetzagentur.","est acceptée tant que l'ANFR ne la conteste pas."),
 ("AE101","conformément au règlement allemand sur le service amateur","au sens du Règlement des radiocommunications"),
 ("EJ101"," (Einströmung)",""),("EJ102"," (Einstrahlung)",""),
 ("VA407","International Amateur Radio Union (IARU)","Union internationale des radioamateurs (IARU)"),
 ("AC303","Dans ce circuit,","Dans ce circuit, où n est le rapport de transformation,"),
 ("AC521","= 44 V$","= 44\\,\\textrm{V}$"),("AC521","R_1 = 10 k","R_1 = 10\\,k"),("AC521","R_2 = 1 k","R_2 = 1\\,k"),("AC521","R_3 = 2,2 k","R_3 = 2{,}2\\,k"),("AC521","$ ...","$"),
 ("AC522","}}$=44","}}$ = 44"),("AC522","R_1$=10","R_1$ = 10"),("AC522","R_3$=2","R_3$ = 2"),("AC522","kOhm ...","kOhm"),
 ("AE301","Comment la fréquence d'un signal de modulation sinusoïdal influence-t-elle la porteuse HF en modulation de fréquence ?","En modulation de fréquence, sur quoi la fréquence d'un signal de modulation sinusoïdal agit-elle ?"),
 ("AE301","Sur la fréquence à laquelle la porteuse HF change.","Sur le nombre de variations de la fréquence de la porteuse par seconde."),
 ("NG401","La puissance apparente rayonnée ERP (Effective Radiated Power) est","La puissance apparente rayonnée (PAR) est"),
 ("NG402","La puissance isotrope rayonnée équivalente EIRP (Equivalent Isotropic Radiated Power) est","La puissance isotrope rayonnée équivalente (PIRE) est"),
 ("AG502","l'ERP (Effective Radiated Power)","la PAR"),("AG501","(ERP) est …","(PAR) est…"),
 ("AK104","d'atténuation$ D$","d'atténuation $D$"),
 ("EH217","un radioamateur en Allemagne","un radioamateur en France"),
 ("EG405","la mesure du courant lors du SWR","mesurer le courant pendant la mesure du ROS"),
 ("AG218","entre un beam","entre une antenne directive"),("AG218","beam vers","antenne directive vers"),("AG218","pour le beam","pour l'antenne directive"),
 ("AA116","14,200.000","14,200000"),
 ("AC304","Dans ce circuit,","Dans ce circuit, où n est le rapport de transformation,"),
]
VU=set()
MOTS=[('\\textrm{Sender}','\\textrm{émetteur}'),('\\textrm{Verluste}','\\textrm{pertes}'),('\\textrm{Antenne}','\\textrm{antenne}'),("l'EIRP",'la PIRE'),('EIRP','PIRE'),
 ('Oszillator','Oscillator'),('Samples/s','échantillons/s'),('samples par seconde','échantillons par seconde'),
 ('Dynamic Compressor','Compresseur de dynamique'),('Noise Blanker','Suppresseur de parasites (noise blanker)'),('Notchfilter','Filtre notch'),
 ('ondes ultra-courtes (OUC)','ondes métriques'),('Un fréquencemètre à absorption','Un ondemètre à absorption'),('Fréquencemètre à absorption','Ondemètre à absorption'),(', Short Wave (SW) ou ondes courtes (OC)',' ou ondes courtes (décamétriques)'),('ondes moyennes (OM)','ondes moyennes (hectométriques)')]
def unites(s):
    s=re.sub(r'\\\[(.*?)\\\]',r'$\1$',s,flags=re.S)
    m=s.split('$')
    for i,p in enumerate(m):
        if i%2:
            p=re.sub(r'\\(kilo|milli|k|m)?Ohm\b',lambda x:{'kilo':'k','milli':'m','k':'k','m':'m',None:''}[x[1]]+r'\Omega',p)
            p=re.sub(r'(?<![A-Za-z\\])([kMm]?)Ohm\b',lambda x:(r'\,\text{'+x[1]+'}' if x[1] else r'\,')+r'\Omega',p)
        else:
            p=re.sub(r'\\(kilo|milli|k|m)?Ohm\b',lambda x:{'kilo':'k','milli':'m','k':'k','m':'m',None:''}[x[1]]+'Ω',p)
            p=re.sub(r"(?<![A-Za-z])(?<!d')([kMm]?)Ohm\b(?! ?\()",r'\1Ω',p)
        m[i]=p
    return '$'.join(m)
UNITE=r'(?:[kMGmµnp]?(?:V/m|A/m|Hz|Ω|Wh|Ah|V|A|W|F|H|J)|[kcmµ]?m|km/s|[mµn]?s|dB[midW]?|dBµV|%|°|ppm|ohms?|volts?|watts?)'
def insecables(s):
    """Espace insécable entre un nombre et son unité, hors formules."""
    m=s.split('$')
    return '$'.join(p if i%2 else re.sub(r'(?<=\d) (?='+UNITE+r'(?![\wÀ-ÿ/]))','\u00a0',p) for i,p in enumerate(m))
def texte(k,s):
    if s is None: return None
    for i,(id_,a,b) in enumerate(CORR):
        if id_==k and a in s: s=s.replace(a,b); VU.add(i)
    for a,b in MOTS: s=s.replace(a,b)
    s=s.replace('pont de mesure SWR','pont de ROS')
    s=re.sub(r'\bSWR\b','ROS',s)
    s=re.sub(r'\bERP\b','PAR',s)  # sigles français : PIRE et PAR
    s=re.sub(r'^Calcule ','Calculez ',s); s=re.sub(r'  +',' ',s).strip()
    s=re.sub(r' ?\.\.\.(?=$| )','…',s)
    # « λ/2 » en une seule formule, sans blanc ni coupure ; angles sans espace.
    s=re.sub(r'(?<![\d/])(\d/\d)\$ \\lambda\$',r'$\1\\,\\lambda$',s)
    s=re.sub(r'(?<![\d/])(\d/\d)[ -]\$\\lambda\$',r'$\1\\,\\lambda$',s)
    s=re.sub(r'\$\\lambda\$/(\d+)',r'$\\lambda/\1$',s)
    s=re.sub(r'(?<=\d)[ \u00a0]°(?!C)','°',s)
    s=s.replace(' et *pas* en ',' et <u>pas</u> en ')
    return insecables(unites(s))

FAM={}; EPR={'R':'Réglementation','T':'Technique'}
FR=[]; figs={}; PIEGES=set()  # questions pièges : une section à part
for q in json.load(open(BANQUE)):
    FAM[q['famille']]=q['titreFamille']
    e=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    r=q['reponses']; r=[r[q['bonne']]]+[x for i,x in enumerate(r) if i!=q['bonne']]
    n={'number':q['id'],'class':'1' if q['epreuve'][0]=='r' else '2','origin':'fr','question':e(q['enonce'])}
    for c,x in zip('abcd',r): n['answer_'+c]=e(x)
    n['explanation']=e(q['explication']); n['source']=e(q['source'])
    if 'figure' in q:
        nom=q['id']+'_q'; n['picture_question']=nom; n['picture_label']=q['figure']['description']; n['picture_width']=float(re.search(r'viewBox="([^"]*)"',q['figure']['svg'])[1].split()[2]); figs[nom]=q['figure']['svg']
    if 'piege' in q: PIEGES.add(q['id'])
    FR.append((q['famille'],n))
DE=[]
for k in T:
    f=famille(k)
    if not f: continue
    t,g=T[k],G[k]; img=bool(g.get('picture_a'))
    n={'number':k,'class':'1' if f[0]=='R' else '2','origin':'50ohm','level':k[0] if k[0] in 'NEA' else 'N','question':texte(k,t['question'])}
    for c in 'abcd':
        a=t.get('answer_'+c) or g.get('answer_'+c)
        if img: n['picture_'+c]=g['picture_'+c]
        n['answer_'+c]=texte(k,a) if a else ''
        assert a or img,k
    if g.get('picture_question'): n['picture_question']=g['picture_question']
    DE.append((f,n))
assert len(VU)==len(CORR),[CORR[i][:2] for i in range(len(CORR)) if i not in VU]

# --- contrôles
ids=[q['number'] for _,q in FR+DE]; assert len(ids)==len(set(ids))
for _,q in FR+DE:
    v=[q.get('picture_'+c) or q['answer_'+c] for c in 'abcd']
    assert len(set(v))==4,(q['number'],v)
    tout=json.dumps(q,ensure_ascii=False)
    assert not re.search(r"BNetz|Bundes|[ÄäÖöÜß]\w|(?<!d')Ohm\b(?!-| ?\()",re.sub('50Ohm|Mögel|Schröder','',tout)),(q['number'],tout[:400])
    assert tout.count('$')%2==0,q['number']

# --- assemblage : épreuve > famille > leçon
NIV={'N':'50ohm traduit : bases','E':'50ohm traduit : intermédiaire','A':'50ohm traduit : avancé'}
def lecons(f):
    L=[{'title':t,'questions':[q for g,q in FR if g==f and (q['number'] in PIEGES)==p]}
       for t,p in (('Questions françaises',False),('Questions pièges',True))]
    L=[s for s in L if s['questions']]
    for v in 'NEA':
        qs=sorted((q for g,q in DE if g==f and q['level']==v),key=lambda q:(q['number'][1:3],q['number']))
        if qs: L.append({'title':NIV[v],'questions':qs})
    return L
cle=lambda f:int(f[1:])
def epreuve(e): return [{'title':f'{f} · {FAM[f]}','family':f,'sections':lecons(f)} for f in sorted((f for f in FAM if f[0]==e),key=cle)]
R,Te=epreuve('R'),epreuve('T')
meta={'title':"Questions de l'examen radioamateur français",'metadata':{'sources':'Voir NOTICE.md'}}
def ecrire(n,o):
    json.dump(o,open(QD+n,'w'),ensure_ascii=False,separators=(',',':'))
shutil.rmtree(QD); os.makedirs(QD); shutil.rmtree(SVG); os.makedirs(SVG)
ecrire('Questions.json',{**meta,'sections':[{'title':EPR['R'],'sections':R},{'title':EPR['T'],'sections':Te}]})
ecrire('R.json',{'title':EPR['R'],'sections':R}); ecrire('T.json',{'title':EPR['T'],'sections':Te})
ecrire('RT.json',{'title':'Examen complet','sections':R+Te})
retenues={q['number'] for _,q in DE}
sol=json.load(open(ORIG+'/assets/questions/solutions.json'))
ecrire('solutions.json',{'question_ids':[i for i in sol['question_ids'] if i in retenues]})

# --- figures
for n,s in figs.items(): open(SVG+n+'.svg','w').write(s)
O=ORIG+'/assets/svgs/'; md=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest()
patch={md(O+n+'.svg'):n for n in LEG}
nb=0
for _,q in DE:
    for f in ['picture_question']+['picture_'+c for c in 'abcd']:
        p=q.get(f)
        if not p: continue
        for ext in('.svg','.png'):
            if not os.path.exists(O+p+ext): continue
            if ext=='.svg' and md(O+p+ext) in patch:
                open(SVG+p+ext,'w').write(franciser(patch[md(O+p+ext)],open(O+p+ext,encoding='utf8').read())); nb+=1
            else: shutil.copy(O+p+ext,SVG+p+ext)
from collections import Counter
c1,c2=Counter(f for f,_ in FR),Counter(f for f,_ in DE)
print(len(FR),'françaises +',len(DE),'traduites =',len(FR)+len(DE),'|',nb,'figures francisées |',len(os.listdir(SVG)),'fichiers de figure')
print({f:(c1[f],c2[f]) for f in sorted(FAM,key=lambda f:(f[0],cle(f)))})

# --- figures redessinées pour l'application (remplacent celles d'origine)
FQ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'figures_questions')
for f in os.listdir(FQ):
    assert os.path.exists(SVG+f),f; shutil.copy(os.path.join(FQ,f),SVG+f)
