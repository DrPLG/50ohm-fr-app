"""Convertit des sections du cours 50ohm-fr (DARCdown) en leçons pour l'application.

    python3 construire_cours.py <50ohm-fr> <50ohm-contents-dl>

Écrit assets/cours/cours.json et les figures assets/svgs/cours-<n>.svg.
La construction échoue si une commande n'est pas reconnue, plutôt que de
laisser passer du code dans le texte.
"""
import json
import re
import shutil
import sys
from pathlib import Path

from lecons import CHAPITRES, LECONS

RACINE = Path(__file__).resolve().parents[2]
NBSP, FINE = '\u00a0', '\u202f'

PREFIXES = {'pico': 'p', 'nano': 'n', 'micro': 'µ', 'milli': 'm', 'centi': 'c',
            'kilo': 'k', 'mega': 'M', 'giga': 'G'}
UNITES = {'volt': 'V', 'V': 'V', 'ampere': 'A', 'A': 'A', 'ohm': 'Ω',
          'watt': 'W', 'hertz': 'Hz', 'meter': 'm', 'farad': 'F', 'henry': 'H',
          'second': 's', 'hour': 'h', 'percent': '%', 'dB': 'dB', 'joule': 'J',
          'coulomb': 'C', 'degree': '°'}


def nombre(texte):
    """10000 -> 10 000 ; la virgule décimale est conservée."""
    m = re.fullmatch(r'([-+]?)(\d+)(?:[.,](\d+))?', texte.strip())
    if not m:
        raise ValueError(f'nombre non reconnu : {texte!r}')
    signe, entier, decimales = m.groups()
    if len(entier) > 3:
        entier = re.sub(r'(?<=\d)(?=(\d{3})+$)', FINE, entier)
    return signe.replace('-', '−') + entier + (f',{decimales}' if decimales else '')


def unite(texte):
    sortie, reste = '', texte.strip()
    while reste:
        m = re.match(r'\\([a-zA-Z]+)\s*|([a-zA-Z]+)\s*', reste)
        if not m:
            raise ValueError(f'unité non reconnue : {texte!r}')
        mot = m.group(1) or m.group(2)
        if mot == 'per':
            sortie += '/'
        elif mot in PREFIXES:
            sortie += PREFIXES[mot]
        elif mot in UNITES:
            sortie += UNITES[mot]
        else:
            raise ValueError(f'unité non reconnue : {mot!r}')
        reste = reste[m.end():]
    return sortie


def en_tex(texte):
    """Nombre et unité déjà mis en forme -> LaTeX compris par flutter_math."""
    return (texte.replace(',', '{,}').replace(FINE, r'\,')
            .replace(NBSP, r'\ ').replace('Ω', r'\Omega ').replace('µ', r'\mu '))


def formule(source):
    """('i', lettre) pour une grandeur seule, ('t', texte) pour des valeurs simples,
    sinon ('m', tex)."""
    valeur = {
        'qty': lambda n, u: nombre(n) + NBSP + unite(u),
        'unit': unite,
        'num': nombre,
    }
    motif = re.compile(r'\\(?:(qty)\{([^{}]*)\}\{([^{}]*)\}|(unit|num)\{([^{}]*)\})')

    def valeurs(m):
        if m.group(1):
            return valeur['qty'](m.group(2), m.group(3))
        return valeur[m.group(4)](m.group(5))

    source = source.strip()
    simple = motif.sub(valeurs, source)
    simple = re.sub(r'(?<![\w,.])\d{4,}(?![\w,.])', lambda m: nombre(m.group()), simple)
    if re.fullmatch(r'[A-Za-z]', source):
        return 'i', source
    if not re.search(r'[A-Za-z\\{}^_]', motif.sub('', source)):
        return 't', simple.replace(' = ', f'{NBSP}= ')
    tex = motif.sub(lambda m: r'\mathrm{' + en_tex(valeurs(m)) + '}'
                    if m.group(1) or m.group(4) == 'unit'
                    else en_tex(valeurs(m)), source)
    tex = re.sub(r'(?<![\w,.}])\d{4,}(?![\w,.{])',
                 lambda m: en_tex(nombre(m.group())), tex)
    tex = re.sub(r'(?<=\d),(?=\d)', '{,}', tex)
    reste = re.findall(r'\\(qty|unit|num|per|volt|ampere|ohm)\b', tex)
    if reste:
        raise ValueError(f'formule non convertie : {source!r}')
    return 'm', tex


def espaces(texte):
    """Espaces insécables de la typographie française."""
    texte = re.sub(r' ([;!?»])', FINE + r'\1', texte)
    texte = re.sub(r' :', NBSP + ':', texte)
    texte = re.sub(r'(?<![\w,.])\d{5,}(?!\w|[,.]\d)', lambda m: nombre(m.group()), texte)
    return texte.replace('« ', '«' + NBSP)


def en_ligne(texte):
    """Texte DARCdown -> suite de morceaux {t|m, b?, i?}."""
    texte = re.sub(r' ?\[index:[^\]]*\]', '', texte)
    texte = re.sub(r' ?\[ref:[^\]]*\]', ' ci-dessous', texte)
    morceaux, gras = [], False
    for i, partie in enumerate(re.split(r'\$', texte)):
        if i % 2:
            genre, valeur = formule(partie)
            morceau = {'t': valeur, 'i': True} if genre == 'i' else {genre: valeur}
            if gras:
                morceau['b'] = True
            morceaux.append(morceau)
            continue
        for j, bout in enumerate(partie.split('*')):
            if j:
                gras = not gras
            if bout:
                morceaux.append({'t': espaces(bout), **({'b': True} if gras else {})})
    if gras:
        raise ValueError(f'mise en gras non fermée : {texte[:60]!r}')
    fusion = []
    for m in morceaux:
        if fusion and 't' in m and 't' in fusion[-1] and all(
                m.get(k) == fusion[-1].get(k) for k in 'bi'):
            fusion[-1]['t'] += m['t']
        else:
            fusion.append(m)
    for m in fusion:
        if 't' in m and re.search(r'[\[\]\\<>$]|https?:', m['t']):
            raise ValueError(f'commande non reconnue : {m["t"]!r}')
    return fusion


BOITES = {'indepth', 'tip', 'attention', 'danger', 'warning', 'unit', 'person',
          'wordorigin', 'france', 'exemple'}
TRANSPARENTES = {'margin', 'webmargin', 'webonly'}


def blocs(source, lecon, figures):
    sortie, lignes, i = [], source.split('\n'), 0

    def paragraphe(tampon):
        texte = ' '.join(tampon).strip()
        if not texte:
            return
        seule = re.fullmatch(r'\$([^$]+)\$', texte)
        if seule:
            genre, valeur = formule(seule.group(1))
            sortie.append({'type': 'formule',
                           'tex': valeur if genre == 'm' else r'\mathrm{' + en_tex(valeur) + '}'})
        else:
            sortie.append({'type': 'texte', 'contenu': en_ligne(texte)})

    tampon = []
    while i < len(lignes):
        ligne = lignes[i].strip()
        i += 1
        balise = re.fullmatch(r'<([a-z]+)>', ligne)
        question = re.fullmatch(r'\[question:([^\]]+)\]', ligne)
        image = re.fullmatch(r'\[picture:(\d+):([^:\]]*):([^\]]*)\]', ligne)
        puce = re.match(r'(?:[*-]|(\d+)\.)\s+(.*)', ligne)
        if ligne.startswith('%'):
            continue
        if not ligne or balise or question or image or puce:
            paragraphe(tampon)
            tampon = []
        if not ligne:
            continue
        if balise:
            nom = balise.group(1)
            fin = next(k for k in range(i, len(lignes))
                       if lignes[k].strip() == f'</{nom}>')
            dedans = blocs('\n'.join(lignes[i:fin]), lecon, figures)
            i = fin + 1
            if nom in TRANSPARENTES:
                sortie.extend(dedans)
            elif nom in BOITES:
                sortie.append({'type': 'encart', 'genre': nom, 'blocs': dedans})
            elif nom != 'latexonly':
                raise ValueError(f'balise non reconnue : {nom}')
        elif question:
            bloc = {'type': 'question', 'id': question.group(1)}
            if bloc['id'] in lecon.get('corriges', {}):
                bloc['corrige'] = en_ligne(lecon['corriges'][bloc['id']])
            sortie.append(bloc)
        elif image:
            numero = image.group(1)
            figures.add(numero)
            sortie.append({'type': 'figure', 'id': f'cours-{numero}',
                           'legende': image.group(3),
                           'description': lecon['figures'][numero]})
        elif puce:
            genre = 'numeros' if puce.group(1) else 'puces'
            if not (sortie and sortie[-1]['type'] == genre and lignes[i - 2].strip()):
                sortie.append({'type': genre, 'elements': []})
            sortie[-1]['elements'].append(en_ligne(puce.group(2)))
        else:
            tampon.append(ligne)
    paragraphe(tampon)
    return sortie


def questions_connues():
    donnees = json.loads((RACINE / 'assets/questions/Questions.json').read_text('utf-8'))

    def parcourir(section):
        for s in section.get('sections', []):
            yield from parcourir(s)
        yield from (q['number'] for q in section.get('questions', []))
    return set(parcourir(donnees))


def construire(ident, traductions, connues, figures):
    lecon = LECONS[ident]
    dossier = traductions / lecon['niveau']
    texte = (dossier / 'sections' / f'{ident}.md').read_text('utf-8')
    titre = json.loads((dossier / 'titles.json').read_text('utf-8'))['sections'][ident]
    for avant, apres in lecon.get('remplacer', []):
        if texte.count(avant) != 1:
            raise ValueError(f'{ident} : passage à remplacer introuvable : {avant[:50]!r}')
        texte = texte.replace(avant, apres)
    for debut in lecon.get('couper', []):
        if texte.count('\n' + debut) != 1:
            raise ValueError(f'{ident} : coupure introuvable : {debut!r}')
        texte = texte.replace('\n' + debut, '\n---\n' + debut)
    parties = re.split(r'(?m)^---\s*$', texte)
    if len(parties) != len(lecon['etapes']):
        raise ValueError(f'{ident} : {len(parties)} étapes, {len(lecon["etapes"])} titres')
    etapes = list(zip(lecon['etapes'], parties)) + lecon.get('ajouter', [])
    resultat = {
        'id': ident,
        'titre': titre,
        'niveau': lecon['niveau'],
        'duree': lecon['duree'],
        'objectif': en_ligne(lecon['objectif']),
        'etapes': [{'titre': t, 'blocs': blocs(p, lecon, figures)} for t, p in etapes],
        'essentiel': [en_ligne(e) for e in lecon['essentiel']],
    }
    # Une question écartée du programme français disparaît aussi du cours.
    for etape in resultat['etapes']:
        for b in etape['blocs']:
            if b['type'] == 'question' and b['id'] not in connues:
                print(f'{ident} : question {b["id"]} hors programme, retirée')
        etape['blocs'] = [b for b in etape['blocs']
                          if b['type'] != 'question' or b['id'] in connues]
    return resultat


def main():
    traductions = Path(sys.argv[1]) / 'traductions'
    dessins = Path(sys.argv[2]) / 'contents' / 'drawings'
    connues, figures = questions_connues(), set()
    chapitres = [{**c, 'lecons': [construire(i, traductions, connues, figures)
                                  for i in c['lecons']]} for c in CHAPITRES]
    for numero in figures:
        # Une figure traduite dans 50ohm-fr n'a pas encore de SVG français.
        if list(traductions.glob(f'*/dessins/{numero}.tex')):
            raise ValueError(f'figure {numero} : compiler la version française')
        shutil.copy(dessins / f'{numero}.svg', RACINE / f'assets/svgs/cours-{numero}.svg')
    (RACINE / 'assets/cours').mkdir(exist_ok=True)
    (RACINE / 'assets/cours/cours.json').write_text(
        json.dumps({'chapitres': chapitres}, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(f'{sum(len(c["lecons"]) for c in chapitres)} leçon(s), {len(figures)} figure(s)')


if __name__ == '__main__':
    main()
