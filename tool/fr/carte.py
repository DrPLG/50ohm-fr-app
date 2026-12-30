# Correspondance questions du catalogue allemand traduites -> familles de l'examen français
# Questions écartées une à une : graphiques du recueil de formules allemand non fourni.
HORS={'EG312','EG313','EG314','EG315','EG316','AG308','AG309','AG310'}
def famille(k):
    if k in HORS: return None
    if k=='NK201': return 'R10'
    n=int(k[2:]); c=k[0]; s=k[1:3]; m=n%100
    I=lambda *a: any((x==m if isinstance(x,int) else x[0]<=m<=x[1]) for x in a)
    if k[:2]=='BA': return 'R9'
    if k[:3]=='BB2' or k in('BE107','BE115'): return 'R1'
    if k[:3]=='BC1': return 'R5'
    if k in('BD201','BD202','BD203','BD205','BD206','BD212','BD214') or (k[:3]=='BD3' and m not in(1,14)): return 'R6'
    if k in('BF101','BF104','BF105','BF106','BF107'): return 'R10'
    if k in('VA401','VA402','VA403','VA404','VA405'): return 'R7'
    if k in('VA101','VA102','VA103','VA104','VA201','VA202','VA301','VA302','VA303','VA304','VA407','VB109','VB113'): return 'R10'
    if c not in 'NEA': return None
    if s=='A1':
        if c=='N': return None
        if c=='E':
            if m in(1,3,15): return 'T3'
            if m in(2,4): return 'T3'
            if m==7: return 'R5'
            if m in(5,10,16): return 'T4'
            if m==6: return None
            return 'T6'
        if m in(1,2,3): return 'T6'
        if m==4: return None
        if m in(15,16): return 'T4'
        return 'R5'
    if s=='A2':
        if c=='E': return None
        return 'R3' if m==5 else 'T4' if m in(6,7,12,13) else 'T6'
    if s=='B1':
        if c=='N': return 'T6'
        if c=='A': return 'T6' if m<=3 else 'T5'
        return 'T1' if m==5 else 'T3'
    if s=='B2': return 'T6' if c!='E' else ('T1' if m==6 else 'T3')
    if s=='B3':
        if c=='A': return 'T4'
        if c=='E': return 'R3' if m>=11 else 'T1'
        return 'T1' if m==4 else 'R3'
    if s=='B4': return 'T8' if k in('AB408','AB409') else 'R3' if k in('NB402','NB403') else 'T4'
    if s in('B5','B6','B7'):
        return 'R5' if k in('EB501','EB502') else 'T4' if k in('EB503','EB513') else 'T6'
    if s=='C1':
        if c=='A': return 'T3'
        if k=='EC112' or k=='EC113' or (c=='N' and m>=2): return 'T2'
        if k in('EC114','EC115','EC116','EC117'): return None
        return 'T6'
    if s=='C2': return 'T3'
    if s=='C3': return 'T3' if c!='A' else 'T10'
    if s=='C4': return 'T10' if c=='E' else 'T5'
    if s=='C5': return 'T5'
    if s=='C6': return 'T5'
    if s=='D1':
        if c=='N': return None if m==9 else 'T6'
        if k in('AD104','AD105'): return 'T4'
        if k in('AD101','AD102','AD103') or (c=='E' and m>=17): return 'T3'
        return 'T7'
    if s=='D2': return 'T8' if c=='N' else 'T10'
    if s=='D3':
        if c=='A' and (m<=2 or m>=22): return None
        return 'T5'
    if s=='D4': return 'T5'
    if s in('D5','D6','D7'): return 'T8'
    if s=='D8': return 'T7' if m>=5 else 'R5'
    if s=='E1': return 'R8' if k=='AE101' else 'T9'
    if s in('E2','E3'): return 'T9'
    if s=='E4': return 'T9' if k in('AE401','EE406','EE407','EE408') else None
    if s=='F1':
        if c=='A': return 'R5' if m<=5 else 'T9'
        if c=='E': return 'T9'
        return 'T8' if m in(1,2,3,7,8,9,10,11) else None
    if s=='F2':
        if c=='N': return 'T9'
        if k in('EF219','AF230','AF231'): return None
        if k in('AF201','AF202','AF203','AF209','AF210','EF201','EF202','EF203','EF204','EF205'): return 'T9'
        return 'T8'
    if s=='F3':
        if c=='N': return 'T8'
        if k=='EF309': return None
        return 'T9' if k in('AF301','AF305','AF306','AF307','AF311','AF312','AF313','AF314','EF301','EF302','EF303','EF308') else 'T8'
    if s=='F4':
        if c=='N': return 'T9'
        if c=='A' and m>=20 and m!=28: return None
        return 'T8'
    if s=='F5': return 'T9' if k in('EF501','EF502','EF503','EF504') else None
    if s=='F6': return 'T8' if c=='E' or m in(5,6,7,8,9,15,16,17,18,19,22,24) else None
    if s=='F7': return None
    if s=='G1':
        if (c=='A' and m in(1,2,3,4,5,18)) or k in('EG109','EG110'): return 'R3'
        return 'T1'
    if s=='G2':
        if c=='A' and m>=26: return None
        return 'T1'
    if s=='G3': return 'R2' if (c=='N') or (c=='E' and m>=7) or k in('AG308','AG309','AG310') else 'R3' if k in('AG316','AG317') else 'T1'
    if s=='G4': return 'R2'
    if s=='G5': return None if k in('EG511',) else 'R5'
    if s in('H1','H3'): return 'T1'
    if s=='H2': return None if k in('AH201','AH217','AH218') else 'T1'
    if s=='I1': return 'T8' if k=='AI105' else 'T6'
    if s=='I2': return 'R2' if c=='N' else None
    if s=='I3': return 'T4'
    if s=='I4': return 'T4' if c=='N' else 'R2'
    if s=='I5': return 'T4'
    if s=='I6': return 'T8'
    if s=='J1': return 'R5'
    if s=='J2': return None if k in('AJ224','AJ225') else 'R8'
    if s=='K1': return None if k in('EK102','EK103','EK104') else ('R5' if c=='N' else 'R10')
    if s=='K2': return None if k in('EK209','EK210') else 'R5'
    if s=='K3': return None if k in('NK308',) else 'R5'
    raise Exception(k)
