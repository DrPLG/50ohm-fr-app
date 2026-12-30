"""Remplace les légendes allemandes des figures (texte tracé en glyphes) par du texte français."""
import re
def uses(s):
    r=[]
    for m in re.finditer(r'<use\b[^>]*?/>',s):
        t=m.group(0)
        g=lambda a:(re.search(r'\b'+a+r'="([^"]*)"',t) or [None,'0'])[1]
        r.append((m.start(),m.end(),float(g('x')),float(g('y'))))
    return r
def suites(s):
    R=[];c=None;oc=None
    for u in uses(s):
        if c:
            l=c[-1]; dx=u[2]-l[2]; dy=u[3]-l[3]
            o='h' if abs(dy)<.3 and 0<dx<13 else 'v' if abs(dx)<.3 and 0<abs(dy)<13 else None
            if o and (len(c)==1 or oc==o): c.append(u); oc=o; continue
        c=[u]; oc=None; R.append(c)
    return R
# figure -> {n° de suite: texte}, '' pour effacer
P={1:'Puissance'}
T=dict
LEG={
 'EB103_q':{0:'Diélectrique',1:'Armatures',2:'Enroulement'},
 'EB105_q':{1:'Terre'},'EB206_q':{1:'Terre'},'EB306_q':{0:'Terre'},'EB307_q':{0:'Terre'},'EB308_q':{0:'Terre'},
 'NB402_q':{0:'Lieu',1:'Champ'},
 'AC303_q':{3:'n'},
 'AD203_q':{5:'BF in',4:'',21:'out',20:'BF',22:'Ampli audio'},
 'ED201_q':P,'ED202_q':P,'ED203_q':P,'ED204_q':P,'NE206_q':P,
 'EJ207_a':P,'EJ207_b':P,'EJ207_c':P,'EJ207_d':P,'EJ208_c':P,'EJ208_d':P,
 'AD308_q':{0:'Sortie'},'AD507_q':{6:'Sortie'},'AD702_q':{3:'Sortie'},
 'AD501_q':{0:'FI',2:'BF'},'AD502_q':{2:'FI'},'AD503_q':{0:'FI'},
 'AD504_q':{0:'FI=10,7 MHz',1:'BF',4:'≠ FI'},
 'AD506_q':{1:'Ampli FI',3:'BF'},'AD508_q':{2:'BF'},'AD509_q':{2:'oscillateur',3:'vers'},
 'AD620_q':{5:'Horloge',6:'Compteur',7:'Table de sinus',8:'Registre',9:'Conv. N/A'},
 'AD803_q':{12:'Atténuateur'},'AD804_q':{11:'Atténuateur'},'AD805_q':{12:'Atténuateur'},'AD806_q':{11:'Atténuateur'},
 'AF107_q':{1:'Mélangeur',2:'FI',3:'Démodulateur',4:'BF'},
 'AF117_q':{1:'1re FI',2:'2e FI',3:'BF'},'AF118_q':{1:'1re FI',2:'2e FI',3:'BF'},'AF209_q':{1:'1re FI',2:'2e FI',3:'BF'},
 'AF120_q':{1:'1re FI',2:'2e FI',3:'BF'},'AF210_q':{1:'1re FI',2:'2e FI',3:'BF'},
 'AF201_q':{1:'Mélangeur',5:'FI'},
 'AF223_a':{1:'Accordé sur',2:'le signal',3:'perturbateur'},'AF223_b':{1:'Accordé sur',2:'le signal',3:'perturbateur'},
 'AF223_c':{1:'Longueur électr. :',2:"1/2 onde de la",3:'fréq. perturbatrice'},
 'AF223_d':{1:'Longueur électr. :',2:"1/4 d'onde de la",3:'fréq. perturbatrice'},
 'AF308_q':{2:'Séparateur'},'AF309_q':{6:'Séparateur'},
 'AF310_q':{1:'BF',2:"vers l'oscillateur"},
 'EF601_q':{2:'Traitement num.',3:'du signal'},
 'AG213_q':{0:'Ant. directive',1:'Dipôle'},
 'NG107_q':{0:'Boîte',1:"d'accord"},
 'EG307_q':{1:'Câble 1',3:'de perte',4:'Gain 6 dB',6:'Câble 2',8:'de perte',9:'Antenne',11:'de gain'},
 'AG428_q':{4:'Brin 1',7:'Brin 2'},
 'AI101_q':{5:"vers l'alim.",6:'vers TX'},
 'EI405_q':{2:'Boîte',3:"d'accord"},
 'AF305_q':{3:'BF',7:'Driver',8:'Mélang.',9:'équilibré',10:'Modulateur'},
 'AG117_q':{0:'l = 43,18 m pour 7,1 MHz'},'AG123_q':{5:'n = 1 : 7'},'AG124_q':{5:'n = 1 : 7'},
 'AI613_q':{1:'Diode HF'},
}
def franciser(nom,s):
    m=LEG.get(nom)
    if not m: return s
    R=suites(s); coupes=[];ajout=''
    for i,t in m.items():
        r=R[i]; a,b=r[0],r[-1]; n=len(r)
        coupes+=[(u[0],u[1]) for u in r]
        if not t: continue
        v=n>1 and abs(b[2]-a[2])<.3
        L=(abs(b[3]-a[3]) if v else abs(b[2]-a[2])); pas=L/(n-1) if n>1 else 5
        cor=min(10.5,max(7.5,pas*1.95)); L+=pas
        if v:
            haut=b[3]<a[3]                       # lecture de bas en haut
            cx=a[2]; cy=(a[3]+b[3])/2+(-pas/2 if haut else pas/2); ang=-90 if haut else 90
            ajout+=f'<text x="{cx:.1f}" y="{cy:.1f}" transform="rotate({ang} {cx:.1f} {cy:.1f})" text-anchor="middle" font-family="sans-serif" font-size="{cor:.1f}">{t}</text>'
        else:
            cx=(a[2]+b[2]+pas)/2
            ajout+=f'<text x="{cx:.1f}" y="{a[3]:.1f}" text-anchor="middle" font-family="sans-serif" font-size="{cor:.1f}">{t}</text>'
    for d,f in sorted(coupes,reverse=True): s=s[:d]+s[f:]
    return s.replace('</svg>',ajout+'</svg>')
