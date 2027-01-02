"""Corrigés des questions traduites : 50ohm-fr (DARCdown) -> application.

    python3 construire_corriges.py <50ohm-fr> <50ohm-contents-dl>

À lancer après construire_questions.py et construire_cours.py. Lit
traductions/<N|E|A>/corriges/<N°>.md, ne garde que les questions présentes dans
l'application, et écrit assets/questions/corriges.json ({numéro: blocs}, même
format que les leçons) avec les figures assets/svgs/cours-<n>.svg qui manquent.

Les fichiers de 50ohm-fr suivent l'original allemand, défauts compris. Ce qui
est propre à l'application se trouve ici : sigles français, renvois aux
documents de l'examen allemand retirés, erreurs de l'original corrigées. La
construction échoue si un de ces renvois reste ou si un passage à corriger a
changé.
"""
import json
import re
import sys
from pathlib import Path

import construire_cours as cours
from construire_cours import RACINE, blocs, questions_connues, renvois, sans_fond_blanc, zones_np

cours.UNITES.update({
    'baud': 'Bd', 'ppm': 'ppm', 'sps': 'éch/s', 'oszidiv': 'div', 'Ohm': 'Ω',
    'decibelmilliwatt': 'dBm', 'dezibel': 'dB', 'decibel': 'dB', 'minute': 'min',
    'symbole': 'symbole',
})
# Écrits en un mot : « dB » composé à partir de ces noms donnerait « d·B ».

PARTOUT = [
    # L'examen français ne fournit pas le recueil de formules allemand.
    (r" \(voir le recueil de formules[^()]*\)", ''),
    (r" \(formules du recueil de formules\)", ''),
    (r" du recueil de formules \([^()]*(?:\([^()]*\))?[^()]*\)", ''),
    (r"Dans le recueil de formules, il nous faut", 'Il nous faut'),
    (r"Dans le recueil de formules, nous utilisons", 'Nous utilisons'),
    (r"Nous avons besoin pour cela, dans le recueil de formules, de :", 'Nous avons besoin pour cela de :'),
    (r"D'après le recueil de formules :", 'Formule :'),
    (r"le tableau du recueil de formules", 'le tableau des rapports en décibels'),
    (r" du recueil de formules\b", ''),
    (r"le tableau des documents fournis à l'examen", 'les rapports en décibels usuels'),
    (r"Formules? à utiliser, tirées? des documents d'examen de la Bundesnetzagentur, pour",
     lambda m: m[0].split(',')[0] + ' pour'),
    # Sigles français, comme dans les leçons.
    (r"\bl'ERP\b", 'la PAR'), (r"\bd'ERP\b", 'de PAR'),
    (r"\bSWR\b", 'ROS'), (r"\bEIRP\b", 'PIRE'), (r"\bERP\b", 'PAR'),
    (r"U_\\mathrm\{V\}", r'U_\\mathrm{d}'), (r"P_\\mathrm\{V\}", r'P_\\mathrm{d}'),
    (r"U_\\mathrm\{R\}", r'U_\\mathrm{r}'), (r"P_\\mathrm\{R\}", r'P_\\mathrm{r}'),
    (r"\\mathrm\{OSC\}", r'\\mathrm{osc}'),
    (r"\\mathrm\{Sender\}", r'\\text{émetteur}'),
]

PUISSANCE_EMETTEUR = [
    ("et pour la relation entre les puissances PIRE et PAR :",
     "et pour le passage de la puissance de l'émetteur $P_\\mathrm{E}$ à la PIRE :"),
]

# L'entrée de l'émetteur commun est moyenne (quelques kilohms), pas élevée.
IMPEDANCES = [("| Impédance d'entrée | élevée | élevée |", "| Impédance d'entrée | moyenne | élevée |")]

REMPLACER = {
    'AA112': [("figurent dans le recueil de formules, aux niveaux de puissance et de tension :", "sont :")],
    'AA116': [("\\qty{\\cancel{10^6}}{\\mega\\hertz}", "\\qty{\\cancel{10^6}}{\\hertz}")],
    'AB503': [("Courant : $R", "Résistance : $R")],
    'AA106': [("de la question d'examen", "de la question")],
    'AB101': [("\\frac{mm^2}{m}", "\\,\\frac{\\mathrm{\\Omega\\cdot mm^2}}{\\mathrm{m}}")],
    'AB404': [("$\\rightarrow$ $\\rightarrow$", "$\\rightarrow$")],
    'AC102': [("Il suffit de regarder le recueil de formules :", "Il suffit de regarder la formule :")],
    'AC204': [("La formule du recueil est :", "La formule est :")],
    'AC302': [("Le recueil de formules nous indique :", "On sait que :")],
    'AD306': [("$U_{\\mathrm{sec}} = \\frac{U_{\\mathrm{prim}}}{8} = \\frac{U_{\\mathrm{eff}} \\cdot \\sqrt{2}}{8}",
               "$\\hat{U} = \\frac{U_{\\mathrm{eff}} \\cdot \\sqrt{2}}{8}")],
    'AD402': IMPEDANCES,
    'AD403': IMPEDANCES,
    'AD405': IMPEDANCES,
    'AD503': [("présenté au chapitre « Démodulateur »", "vu dans la leçon sur les démodulateurs")],
    'AE202': [("Voici le croquis :", "Sur ce croquis, on reconnaît les deux amplitudes :")],
    'AF106': [("\nCette formule figure également dans le recueil de formules.\n", "")],
    'AF201': [("\nCette formule figure également dans le recueil de formules.\n", "")],
    'AF206': [("La réponse se trouve dans les plans de bande de l'IARU, dans les documents fournis à l'examen. "
               "Aux pages 9 et 10, la colonne « Max. » contient les valeurs suivantes :",
               "La réponse se trouve dans les plans de bande de l'IARU, dont la colonne « Max. » "
               "contient les valeurs suivantes :")],
    'AF417': [("de l'émetteur qui suit", "de l'étage qui suit")],
    'AF622': [(", qui figure aussi dans les documents fournis à l'examen :", " :"),
              ("doit toujours être inférieure à la fréquence d'échantillonnage.",
               "doit toujours être inférieure à la moitié de la fréquence d'échantillonnage.")],
    'AG108': [("le dipôle décrit dans la question suivante", "le dipôle de la question")],
    'AG404': [("= \\approx", "\\approx")],
    'AG503': [("L'[annexe 1 de l'AFUV](https://50ohm.de/a1) donne déjà une indication sur la bonne réponse à la "
               "question suivante. Elle fixe la puissance maximale",
               "La limite légale donne déjà une indication sur la bonne réponse. En France, "
               "elle fixe la puissance maximale"),
              ("à $\\qty{1}{\\watt}$ de PAR", "à $\\qty{1}{\\watt}$ de PIRE"),
              ("le tableau des rapports de puissance. Il indique", "les rapports de puissance usuels. On a")],
    'AI105': [("proportionnel à l'intensité du courant", "proportionnel au carré de l'intensité du courant")],
    'AJ113': [("En Allemagne, le DVB-T2 est diffusé", "La télévision terrestre (TNT) est diffusée")],
    'AK103': [("Le document « Erläuterung der Bewertungsverfahren nach BEMFV » (explication des méthodes "
               "d'évaluation selon la BEMFV) de la Bundesnetzagentur, d'août 2013, donne la réponse.",
               "La réponse se trouve dans un guide officiel allemand d'évaluation des champs, d'août 2013."),
              (" et dans les documents d'examen de la Bundesnetzagentur", "")],
    'EG221': [("Astuce : vous trouverez le gain du dipôle dans le recueil de formules.",
               "Astuce : retenez le gain du dipôle, $\\qty{2,15}{\\dBi}$.")],
    'EG308': [("Vous l'avez retenu, ou vous trouverez cette indication dans le recueil de formules, à la "
               "section des niveaux.", "C'est un rapport à retenir.")],
    'AK105': [("Le recueil de formules des documents d'examen de la Bundesnetzagentur indique, au chapitre "
               "« niveau », que $\\qty{-6}{\\dB}$ d'atténuation correspondent",
               "Une atténuation de $\\qty{6}{\\dB}$ correspond"),
              ("Le recueil de formules des documents d'examen de la Bundesnetzagentur donne, au chapitre "
               "« puissance rayonnée et gain » des antennes, la formule suivante :",
               "L'intensité du champ en champ lointain est donnée par :")],
}


def quantites(tex):
    """\\qty dont le premier argument n'est pas un nombre -> produit ordinaire."""
    def groupe(s, i):
        n = 0
        for k in range(i, len(s)):
            n += {'{': 1, '}': -1}.get(s[k], 0)
            if n == 0:
                return k + 1
        raise ValueError(f'accolades : {s!r}')
    sortie, i = '', 0
    for m in re.finditer(r'\\(qty|num)(?=\{)', tex):
        if m.start() < i:
            continue
        a = groupe(tex, m.end())
        b = groupe(tex, a) if m[1] == 'qty' else a
        valeur, u = tex[m.end() + 1:a - 1], tex[a + 1:b - 1]
        p = re.match(r'\s*(\\cdot\s*10\^\{-?\d+\})(.*)', u, re.S)
        if not p and re.fullmatch(r'\s*(?:\\pm)?\s*[+-]?[\d., ]+(?:e-?\d+)?\s*', valeur):
            continue
        if p:
            valeur, u = valeur + p[1], p[2]
        u = f'\\,\\unit{{{u}}}' if u.strip('{} ') else ''
        sortie += tex[i:m.start()] + quantites(valeur) + u
        i = b
    return sortie + tex[i:]


def formule_app(m):
    tex = m[0].strip('$').strip()
    tex = re.sub(r'\s*\n\s*', ' ', tex)
    tex = re.sub(r'\\begin\{align\}(.*)\\end\{align\}', r'\\begin{split}\1\\end{split}', tex, flags=re.S)
    tex = re.sub(r'\\numrange\{([^{}]*)\}\{([^{}]*)\}', r'\\num{\1}\\text{ à }\\num{\2}', tex)
    tex = re.sub(r'\\qty\{([\d.,]+)\}\{\^\\circ\}', r'\\qty{\1}{\\degree}', tex)
    tex = tex.replace('\\sqrt(\\frac{Z_0}{4 \\cdot \\pi})', '\\sqrt{\\frac{Z_0}{4 \\cdot \\pi}}')
    tex = re.sub(r'\\sqrt\\frac(\{(?:[^{}]|\{[^{}]*\})*\}\{(?:[^{}]|\{[^{}]*\})*\})', r'\\sqrt{\\frac\1}', tex)
    tex = tex.replace('\\textrm{', '\\text{').replace('\\lesssim', '\\le')
    tex = re.sub(r'= *\\approx', r'\\approx', tex)
    tex = re.sub(r'\\qty(\{[^{}]*\})\{\s*\}', r'\\num\1', tex.replace('{,}', ','))
    tex = quantites(tex)
    # Un espace fin entre une valeur et son unité écrite à part.
    tex = re.sub(r'(?<=[^\s,{(])\s*(?<!\\,)(?=\\unit)', r'\\,', tex)
    if '\\\\' in tex and '\\begin' not in tex:
        tex = f'\\begin{{split}}{tex}\\end{{split}}'
    return f'${tex}$'


def preparer(ident, texte):
    for motif, nouveau in PARTOUT:
        texte = re.sub(motif, nouveau, texte)
    for avant, apres in REMPLACER.get(ident, []) + (
            PUISSANCE_EMETTEUR if re.fullmatch('AK1(0[6-9]|1[0-3])', ident) else []):
        if avant not in texte:
            raise ValueError(f'{ident} : introuvable : {avant!r}')
        texte = texte.replace(avant, apres)
    if re.fullmatch('AK1(0[6-9]|1[0-2])', ident):
        # L'original appelle « ERP » la puissance de l'émetteur.
        texte = re.sub(r'P_(\\mathrm)?\{PAR\}', r'P_\\mathrm{E}', texte)
    if ident == 'AK113':
        texte = re.sub(r'P_\{S\}', r'P_\\mathrm{E}', texte)
    texte = re.sub(r'\b(dopage|dopages|côté) ([np])\b', lambda m: f'{m[1]} {m[2].upper()}', texte)
    texte = re.sub(r'(?m)^%.*\n?', '', texte)
    texte = re.sub(r'\$\$.*?\$\$|\$[^$]+\$', formule_app, texte, flags=re.S)
    texte = re.sub(r'(?m)^</?(?:margin|webmargin)>\s*$', '', texte)
    lignes = []
    for ligne in texte.split('\n'):
        nu = ligne.strip()
        titre = re.match(r'#+ +(.*)', nu)
        seule = re.fullmatch(r'\$[^$]+\$\.?', nu)
        if seule:
            nu = nu.rstrip('.')
            nu = re.sub(r'\.\$$', '$', nu)
        # Un retour à la ligne après une phrase complète est voulu ; au milieu
        # d'une phrase, c'est une simple coupure du fichier.
        if (lignes and nu and re.match(r'[*-] |\d+\. ', lignes[-1]) and ligne[:1] == ' '
                and not seule and not re.match(r'[*-] |\d+\. ', nu)):
            lignes[-1] += ' ' + nu
            continue
        nouvelle = (lignes and lignes[-1] and not lignes[-1].startswith('|')
                    and re.search(r'[.:!?$]$', lignes[-1])
                    and re.match(r'[A-ZÀÉÈÊ]|\$\\rightarrow', nu))
        if titre or seule or nouvelle:
            lignes.append('')
        lignes.append(nu if not titre else '\x03' + titre[1])
        if titre or seule:
            lignes.append('')
    return zones_np('\n'.join(lignes))


def tableaux(texte):
    """Un tableau DARCdown sans légende en reçoit une."""
    lignes = texte.split('\n')
    sortie = []
    for k, l in enumerate(lignes):
        sortie.append(l)
        suite = lignes[k + 1] if k + 1 < len(lignes) else ''
        if l.startswith('|') and not suite.startswith(('|', '[table:')):
            sortie.append('[table:corrige:Comparaison]')
    return '\n'.join(sortie)


def exposants(noeud):
    """« mm² » en mathématiques : la police des formules n'a pas le signe ²."""
    if isinstance(noeud, list):
        return [exposants(x) for x in noeud]
    if isinstance(noeud, dict):
        return {k: re.sub('Omega mm', r'Omega {\\cdot}mm', v).replace('²', '^{2}').replace('−', '-') if k == 'm'
                else [re.sub('Omega mm', r'Omega {\\cdot}mm', x).replace('²', '^{2}').replace('−', '-') for x in v] if k == 'lignes' and noeud.get('type') == 'formule'
                else exposants(v) for k, v in noeud.items()}
    return noeud


def titres(suite):
    numero = 0
    for b in suite:
        if b['type'] == 'numeros':
            # Une formule coupe la liste : la numérotation continue après elle.
            if numero:
                b['debut'] = numero + 1
            numero += len(b['elements'])
        contenu = b.get('contenu')
        if contenu and str(contenu[0].get('t', '')).startswith('\x03'):
            contenu[0]['t'] = contenu[0]['t'][1:]
            b['type'] = 'titre'
            numero = 0
    return suite


INTERDIT = re.compile(r"recueil|documents (?:fournis|d'examen)|Bundesnetz|BNetzA|SWR|EIRP|\bERP\b|AFUV|"
                      r"question suivante|qty|\\unit|ensuremath")


class Descriptions(dict):
    def __missing__(self, numero):
        raise ValueError(f'figure {numero} sans description')


FIGURES = {
    '260': "Antenne alimentée en extrémité, adaptée par un transformateur.",
    '328': "Signal modulé en amplitude. Une flèche mesure l'amplitude de la porteuse, une autre celle de la modulation.",
    '806': "Axe des fréquences : deux fréquences de réception, de part et d'autre de celle de l'oscillateur, à la même distance.",
    '855': "Réseau d'atomes de silicium avec un atome de phosphore au centre et un électron libre.",
    '856': "Réseau d'atomes de silicium avec un atome de bore au centre et un trou.",
    '878': "Sinusoïde graduée en temps, en degrés et en radians, avec les vecteurs correspondants.",
    '940': "Spectre de la BF, puis signal mélangé dont le filtre à quartz ne laisse passer que la bande latérale inférieure.",
    '941': "Spectre de la BF, puis signal mélangé dont le filtre à quartz ne laisse passer que la bande latérale supérieure.",
    '943': "Courbes de la tension, du courant et de la puissance d'un condensateur : le courant est en avance de 90 degrés.",
    '957': "Jonction PN polarisée en inverse : la zone d'appauvrissement s'élargit.",
    '1065': "Résistance d'isolement en parallèle avec la capacité, puis résistance série et inductance série.",
    '1071': "Transistor NPN entre deux piles : émetteur N, base P, collecteur N, avec une lampe.",
}


def main():
    traductions = Path(sys.argv[1]) / 'traductions'
    dessins = Path(sys.argv[2]) / 'contents' / 'drawings'
    connues, figures, sortie, erreurs = questions_connues(), set(), {}, []
    for f in sorted(traductions.glob('[NEA]/corriges/*.md')):
        ident = f.stem
        if ident not in connues:
            continue
        try:
            texte = tableaux(preparer(ident, f.read_text('utf-8')))
            suite = titres(blocs(texte, {'figures': Descriptions(FIGURES)}, figures))
            renvois(suite, ident)
            reste = INTERDIT.search(json.dumps(suite, ensure_ascii=False))
            if reste:
                raise ValueError(f'reste : {json.dumps(suite, ensure_ascii=False)[max(0, reste.start() - 80):reste.end() + 60]}')
            sortie[ident] = exposants(suite)
        except ValueError as e:
            erreurs.append(f'{ident} : {e}')
    if erreurs:
        sys.exit('\n'.join(erreurs))
    francaises = Path(__file__).with_name('figures_cours')
    for _, numero in sorted(figures):
        cible = RACINE / f'assets/svgs/cours-{numero}.svg'
        if cible.exists():
            continue
        source = dessins / f'{numero}.svg'
        if (francaises / f'{numero}.svg').exists() or list(traductions.glob(f'*/dessins/{numero}.tex')):
            source = francaises / f'{numero}.svg'
        cible.write_text(sans_fond_blanc(source.read_text('utf-8')), 'utf-8')
        print(f'figure {numero} ajoutée')
    (RACINE / 'assets/questions/corriges.json').write_text(
        json.dumps(sortie, ensure_ascii=False, separators=(',', ':')) + '\n', 'utf-8')
    print(f'{len(sortie)} corrigés, {len(figures)} figures')


if __name__ == '__main__':
    main()
