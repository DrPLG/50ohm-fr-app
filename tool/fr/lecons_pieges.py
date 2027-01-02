"""Les pièges de l'examen : une leçon par famille, une étape par piège.

Tout vient de pieges.json, écrit avec la banque de questions (build.py) :
titre du piège, règle à retenir, questions nouvelles, questions plus anciennes
qui couvrent déjà le même piège. Ces dernières restent dans leur leçon.
"""
import json
from pathlib import Path

PIEGES = json.loads(Path(__file__).with_name('pieges.json').read_text('utf-8'))
LECONS = {}
for _f in dict.fromkeys(p['famille'] for p in PIEGES):
    _p = [p for p in PIEGES if p['famille'] == _f and p['nouvelles']]
    _n = sum(len(p['nouvelles']) for p in _p)
    LECONS[f'pieges_{_f.lower()}'] = {
        'niveau': 'N',
        'duree': max(5, round(_n * .7)),
        'titre': f'{_f} · {_p[0]["titre_famille"]}',
        'objectif': 'Déjouer les pièges classiques de cette famille de questions.',
        'etapes': [p['titre'] for p in _p],
        'texte': '\n---\n'.join(
            p['regle'] + '\n\n' + '\n\n'.join(f'[question:{q}]' for q in p['nouvelles']) + '\n'
            for p in _p),
        'essentiel': [p['regle'] for p in _p],
    }
CHAPITRE = {'titre': "Les pièges de l'examen", 'icone': 'flag', 'lecons': sorted(
    LECONS, key=lambda i: (i[7], int(i[8:])))}
