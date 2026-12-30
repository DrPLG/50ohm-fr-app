"""Convertit des sections du cours 50ohm-fr (DARCdown) en leçons pour l'application.

    python3 construire_cours.py <50ohm-fr> <50ohm-contents-dl>

Écrit assets/cours/cours.json et les figures assets/svgs/cours-<n>.svg. Les
photos (assets/cours/photo-<n>.jpg) viennent de photos_cours.py. Une figure dont
50ohm-fr traduit le dessin est prise, déjà compilée, dans figures_cours/.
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
          'coulomb': 'C', 'degree': '°', 'liter': 'L', 'gram': 'g', 'kelvin': 'K',
          'bel': 'B', 'dBm': 'dBm', 'dBW': 'dBW', 'dBu': 'dBu', 'dBuV': 'dBµV',
          'dBi': 'dBi', 'dBd': 'dBd', 'bit': 'bit'}
COULEURS = {'Argent': '#BDBDBD', 'Or': '#C9A227', 'Noir': '#000000', 'Marron': '#7B4A24',
            'Rouge': '#D62828', 'Orange': '#F57C00', 'Jaune': '#FFEB3B', 'Vert': '#2E9E44',
            'Bleu': '#1E5BD6', 'Violet': '#7B2FBE', 'Gris': '#808080', 'Blanc': '#FFFFFF'}


def nombre(texte):
    """10000 -> 10 000 ; la virgule décimale est conservée."""
    texte = re.sub(r'10\^\{?(\d+)\}?', lambda m: '1' + '0' * int(m[1]), texte.strip())
    puissance = re.fullmatch(r'(.+)e(-?\d+)', texte)
    if puissance:
        return f'{nombre(puissance[1])}·10^{{{puissance[2]}}}'
    texte = re.sub(r'\\pm\s*', '±', texte)
    m = re.fullmatch(r'([-+±]?)(\d+)(?:[.,](\d+))?', texte)
    if not m:
        raise ValueError(f'nombre non reconnu : {texte!r}')
    signe, entier, decimales = m.groups()
    if len(entier) > 3:
        entier = re.sub(r'(?<=\d)(?=(\d{3})+$)', FINE, entier)
    signe = {'-': '−', '±': '±' + NBSP}.get(signe, signe)
    return signe + entier + (f',{decimales}' if decimales else '')


def unite(texte):
    sortie, reste = '', texte.strip()
    while reste:
        m = re.match(r'\\([a-zA-Z]+)\s*|([a-zA-Z]+)\s*', reste)
        if not m:
            raise ValueError(f'unité non reconnue : {texte!r}')
        mot = m.group(1) or m.group(2)
        if mot == 'per':
            sortie += '/'
        elif mot == 'squared':
            sortie += '²'
        elif mot in PREFIXES:
            sortie += PREFIXES[mot]
        elif mot in UNITES:
            # « V·A·s », mais « Wh » et « mAh ».
            if sortie and sortie[-1] in 'VAWJ' and mot != 'hour':
                sortie += '·'
            sortie += UNITES[mot]
        else:
            raise ValueError(f'unité non reconnue : {mot!r}')
        reste = reste[m.end():]
    return sortie


def en_tex(texte):
    """Nombre et unité déjà mis en forme -> LaTeX compris par flutter_math."""
    return (texte.replace(',', '{,}').replace(FINE, r'\,')
            .replace(NBSP, r'\ ').replace('Ω', r'\Omega ').replace('±', r'\pm ')
            .replace('·', r'\cdot ').replace('%', r'\%').replace('µ', r'\mu '))


def formule(source):
    """('i', lettre) pour une grandeur seule, ('t', texte) pour des valeurs simples,
    sinon ('m', tex)."""
    valeur = {
        'qty': lambda n, u: nombre(n) + ('' if unite(u) == '°' else NBSP) + unite(u),
        'unit': unite,
        'num': nombre,
    }
    motif = re.compile(r'\\(?:(qty)\{([^{}]*)\}\{([^{}]*)\}|(unit|num)\{([^{}]*)\})')

    def valeurs(m):
        if m.group(1):
            return valeur['qty'](m.group(2), m.group(3))
        return valeur[m.group(4)](m.group(5))

    # « de 80 à 87 % »
    source = re.sub(r'\\qtyrange\{([^{}]*)\}\{([^{}]*)\}\{([^{}]*)\}',
                    r'\\num{\1} à \\qty{\2}{\3}', source.strip())
    simple = motif.sub(valeurs, source)
    simple = re.sub(r'(?<![\w,.])\d{4,}(?![\w,.])', lambda m: nombre(m.group()), simple)
    if re.fullmatch(r'[A-Za-z]', source):
        return 'i', source
    if '^' not in simple and not re.search(r'[A-Za-z\\{}^_]', motif.sub('', source)):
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


def formule_tex(source):
    genre, valeur = formule(source)
    if genre == 'm':
        return valeur
    # Un « = » pris dans \\mathrm fausserait le passage à la ligne.
    return ' = '.join(r'\mathrm{' + en_tex(v.strip()) + '}' for v in valeur.split('='))


def espaces(texte):
    """Espaces insécables de la typographie française."""
    texte = re.sub(r' ([;!?»])', FINE + r'\1', texte)
    texte = re.sub(r' :', NBSP + ':', texte)
    texte = re.sub(r'(?<![\w,.])\d{5,}(?!\w|[,.]\d)', lambda m: nombre(m.group()), texte)
    # « 10 000 » et un nombre avec son unité restent sur la même ligne.
    texte = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', FINE, texte)
    texte = re.sub(r'(?<=\d) (?=(?:[pnµmkMG]?(?:V|A|W|Ω|Hz|F|H|Ah|Wh)|mm|cm|m|km|dBm|dB|ms|µs|ns|s|%|°C)(?!\w))',
                   NBSP, texte)
    texte = texte.replace('± ', '±' + NBSP)
    return texte.replace('« ', '«' + NBSP)


def en_ligne(texte):
    """Texte DARCdown -> suite de morceaux {t|m, b?, i?}."""
    texte = re.sub(r' ?\[index:[^\]]*\]', '', texte)
    texte = re.sub(r' ?\[ref:([^\]]*)\]', '\x01\\1\x02', texte)
    texte = texte.replace('$±$', '±')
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


def lignes_de_calcul(source):
    """Un calcul sur plusieurs lignes (align, split) -> une formule par ligne."""
    m = re.fullmatch(r'\s*\\begin\{(align\*|split)\}(.*)\\end\{\1\}\s*', source, re.S)
    if not m:
        return None
    lignes = []
    for ligne in re.split(r'\\\\(?:\[[^\]]*\])?', m.group(2)):
        ligne = re.split(r'&?(?:\\quad)+\s*&\|', ligne)[0]
        ligne = re.sub(r'\\cancel\{([^{}]*)\}', r'\1', ligne.replace('&', ''))
        lignes.append(ligne.strip().rstrip('.'))
    return [x for x in lignes if x]


def tableau(rangees, ident, legende, pastilles):
    """Tableau DARCdown. « 10 µV | = | 0,00001 V » devient une seule colonne."""
    rangees = [[c.strip() for c in l.strip().strip('|').split('|')] for l in rangees]
    entete = [re.sub(r'^[lcrX]\s*:\s*', '', c) for c in rangees[0]]
    if any(len(l) != len(entete) for l in rangees):
        raise ValueError(f'tableau irrégulier : {ident}')
    corps = [list(l) for l in rangees[1:]]
    for k in range(len(entete) - 2, 0, -1):
        if all(l[k] == '=' for l in corps):
            for l in corps:
                l[k - 1:k + 2] = [f'{l[k - 1]}{NBSP}={NBSP}{l[k + 1]}'
                                  if l[k - 1] != l[k + 1] else l[k - 1]]
            entete[k - 1:k + 2] = ['Valeur']
    lignes = [[en_ligne(c) for c in l] for l in corps]
    if pastilles:
        for l, brut in zip(lignes, corps):
            if brut[0] in COULEURS:
                l[0].insert(0, {'c': COULEURS[brut[0]]})
    return {'type': 'tableau', 'ref': ident, 'legende': legende.strip(),
            'entete': [en_ligne(c) for c in entete], 'lignes': lignes}


BOITES = {'indepth', 'tip', 'attention', 'danger', 'warning', 'unit', 'person',
          'wordorigin', 'france', 'exemple'}
# Mise en page du livre ou du site, sans effet sur un téléphone.
TRANSPARENTES = 'margin|webmargin|webonly|webtip|webindepth'


def blocs(source, lecon, figures):
    sortie, lignes, i = [], source.split('\n'), 0

    def paragraphe(tampon):
        texte = ' '.join(tampon).strip()
        if not texte:
            return
        seule = re.fullmatch(r'\$([^$]+)\$', texte)
        calcul = seule and lignes_de_calcul(seule.group(1))
        if calcul:
            sortie.append({'type': 'formule',
                           'lignes': [formule_tex(x) for x in calcul]})
        elif seule:
            sortie.append({'type': 'formule', 'lignes': [formule_tex(seule.group(1))]})
        else:
            sortie.append({'type': 'texte', 'contenu': en_ligne(texte)})

    tampon = []
    while i < len(lignes):
        ligne = lignes[i].strip()
        i += 1
        balise = re.fullmatch(r'<([a-z]+)>', ligne)
        question = re.fullmatch(r'\[question:([^\]]+)\]', ligne)
        image = re.fullmatch(r'\[(picture|photo):(\d+):([^:\]]*):([^\]]*)\]', ligne)
        table = ligne.startswith('|')
        puce = re.match(r'(?:[*-]|(\d+)\.)\s+(.*)', ligne)
        if ligne.startswith('%'):
            continue
        if not ligne or balise or question or image or puce or table:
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
            if nom in BOITES:
                sortie.append({'type': 'encart', 'genre': nom, 'blocs': dedans})
            else:
                raise ValueError(f'balise non reconnue : {nom}')
        elif question:
            bloc = {'type': 'question', 'id': question.group(1)}
            if bloc['id'] in lecon.get('corriges', {}):
                bloc['corrige'] = blocs(lecon['corriges'][bloc['id']], lecon, figures)
            sortie.append(bloc)
        elif image:
            genre, numero, ref, legende = image.groups()
            photo = genre == 'photo'
            figures.add((genre, numero))
            sortie.append({'type': 'figure', 'ref': ref,
                           'id': f'photo-{numero}' if photo else f'cours-{numero}',
                           **({'photo': True} if photo else {}),
                           'legende': en_ligne(legende.strip()),
                           'description': lecon['figures'][numero]})
        elif table:
            debut = i - 1
            while lignes[i].strip().startswith('|'):
                i += 1
            fin = re.fullmatch(r'\[table:([^:]*):(.*)\]', lignes[i].strip())
            if not fin:
                raise ValueError(f'tableau sans légende : {ligne}')
            sortie.append(tableau(lignes[debut:i], *fin.groups(),
                                  lecon.get('pastilles')))
            i += 1
        elif puce:
            genre = 'numeros' if puce.group(1) else 'puces'
            if not (sortie and sortie[-1]['type'] == genre and lignes[i - 2].strip()):
                sortie.append({'type': genre, 'elements': []})
            sortie[-1]['elements'].append(en_ligne(puce.group(2)))
        else:
            tampon.append(ligne)
    paragraphe(tampon)
    return sortie


def corriges_du_texte(suite, lecon):
    """Le texte qui résout une question passe dans son corrigé, montré après."""
    sortie, question = [], None
    for b in suite:
        if b['type'] == 'question':
            question = b if b['id'] in lecon.get('corriges_suivants', []) else None
            sortie.append(b)
        elif question:
            question.setdefault('corrige', []).append(b)
        else:
            sortie.append(b)
    return sortie


def renvois(etape, titre):
    """« figure [ref] » -> ci-dessus ou ci-dessous, selon la place de la figure."""
    ordre = []

    def lire(noeud, action):
        if isinstance(noeud, list):
            for x in noeud:
                lire(x, action)
        elif isinstance(noeud, dict):
            action(noeud)
            for x in noeud.values():
                lire(x, action)
    lire(etape, lambda n: ordre.append(n))
    places = {n['ref']: k for k, n in enumerate(ordre) if n.get('ref')}
    for k, n in enumerate(ordre):
        if '\x01' in str(n.get('t', '')):
            def lieu(m):
                if m[1] not in places:
                    raise ValueError(f'{titre} : renvoi vers une autre étape : {m[1]}')
                return ' ci-dessous' if places[m[1]] > k else ' ci-dessus'
            n['t'] = re.sub('\x01(.*?)\x02', lieu, n['t'])
    for n in ordre:
        n.pop('ref', None)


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
    texte = lecon.get('texte') or (
        dossier / 'sections' / f'{lecon.get("section", ident)}.md').read_text('utf-8')
    texte = re.sub(r' ?\[index:[^\]]*\]', '', texte)
    texte = re.sub(r'(?ms)^<latexonly>.*?^</latexonly>\n', '', texte)
    texte = re.sub(rf'(?m)^</?(?:{TRANSPARENTES})>\s*$', '', texte)
    texte = re.sub(r'(?m)^%.*\n', '', texte)
    if not lecon.get('texte'):
        texte = re.sub(r'\bSWR\b', 'ROS', texte)  # sigle français
    if lecon.get('sans_separateurs'):
        texte = re.sub(r'(?m)^---\s*$', '', texte)
    titre = lecon.get('titre') or json.loads((dossier / 'titles.json').read_text('utf-8'))['sections'][lecon.get('section', ident)]
    for debut, fin, nouveau in lecon.get('retirer', []):
        a = texte.find(debut)
        b = texte.find(fin, a + len(debut)) if fin else len(texte)
        if texte.count(debut) != 1 or b < 0:
            raise ValueError(f'{ident} : passage à retirer introuvable : {debut[:50]!r}')
        texte = texte[:a] + nouveau + texte[b:]
    for avant, apres in lecon.get('partout', []):
        if avant not in texte:
            raise ValueError(f'{ident} : introuvable : {avant!r}')
        texte = texte.replace(avant, apres)
    for avant, apres in lecon.get('remplacer', []):
        if texte.count(avant) != 1:
            raise ValueError(f'{ident} : passage à remplacer introuvable : {avant[:50]!r}')
        texte = texte.replace(avant, apres)
    for debut in lecon.get('couper', []):
        if texte.count('\n' + debut) != 1:
            raise ValueError(f'{ident} : coupure introuvable : {debut!r}')
        texte = texte.replace('\n' + debut, '\n---\n' + debut)
    texte = zones_np(texte)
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
        'etapes': [{'titre': t, 'blocs': corriges_du_texte(blocs(p, lecon, figures), lecon)}
                   for t, p in etapes],
        'essentiel': [en_ligne(e) for e in lecon['essentiel']],
    }
    for etape in resultat['etapes']:
        renvois(etape, f'{ident}, {etape["titre"]}')
    # Une question écartée du programme français disparaît aussi du cours.
    for etape in resultat['etapes']:
        for b in etape['blocs']:
            if b['type'] == 'question' and b['id'] not in connues:
                print(f'{ident} : question {b["id"]} hors programme, retirée')
        etape['blocs'] = [b for b in etape['blocs']
                          if b['type'] != 'question' or b['id'] in connues]
    return resultat


def zones_np(texte):
    """« zone n », « diode pn » : lettres capitales, comme dans les questions."""
    texte = re.sub(r"\b(pn|npn|pnp)\b", lambda m: m[1].upper(), texte)
    texte = re.sub(r"\b(zones?|dopée?s?) ([np])\b(?!')", lambda m: f'{m[1]} {m[2].upper()}', texte)
    texte = re.sub(r"\b(zones|dopées) ([NP]) et ([np])\b", lambda m: f'{m[1]} {m[2]} et {m[3].upper()}', texte)
    texte = texte.replace('entre le n et le p ', 'entre le N et le P ')
    return texte.replace("électrons libres (n)", "électrons libres (N)").replace("trous (p)", "trous (P)")


def sans_fond_blanc(svg):
    """Retire le rectangle blanc qui couvre tout le dessin (noir en mode sombre)."""
    return re.sub(r'<path style="\s*stroke:none;fill-rule:nonzero;fill:rgb\(100%,100%,100%\);'
                  r'fill-opacity:1;" d="M (\S+) (\S+) L \1 0 L (\S+) 0 L \3 \2 Z M \1 \2 "/>',
                  '', svg, count=1)


def main():
    traductions = Path(sys.argv[1]) / 'traductions'
    dessins = Path(sys.argv[2]) / 'contents' / 'drawings'
    connues, figures = questions_connues(), set()
    chapitres = [{**c, 'lecons': [construire(i, traductions, connues, figures)
                                  for i in c['lecons']]} for c in CHAPITRES]
    francaises = Path(__file__).with_name('figures_cours')
    for genre, numero in figures:
        if genre == 'photo':
            if not (RACINE / f'assets/cours/photo-{numero}.jpg').exists():
                raise ValueError(f'photo {numero} : lancer photos_cours.py')
            continue
        source = dessins / f'{numero}.svg'
        if ((francaises / f'{numero}.svg').exists()
                or list(traductions.glob(f'*/dessins/{numero}.tex'))):
            source = francaises / f'{numero}.svg'
        (RACINE / f'assets/svgs/cours-{numero}.svg').write_text(
            sans_fond_blanc(source.read_text('utf-8')), 'utf-8')
    (RACINE / 'assets/cours').mkdir(exist_ok=True)
    (RACINE / 'assets/cours/cours.json').write_text(
        json.dumps({'chapitres': chapitres}, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(f'{sum(len(c["lecons"]) for c in chapitres)} leçon(s), {len(figures)} figure(s)')


if __name__ == '__main__':
    main()
