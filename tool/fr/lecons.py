"""Leçons du cours reprises dans l'application, et leurs adaptations.

Le texte vient de 50ohm-fr. Tout ce qui s'en écarte est écrit ici :
- « remplacer » : [passage d'origine, nouveau texte]. Le passage doit être
  présent, sinon la construction échoue ;
- « couper » : débuts de paragraphe où commence une nouvelle étape, en plus des
  séparations « --- » d'origine ;
- « corriges » : corrections écrites pour l'application ; « corriges_suivants » :
  questions dont la correction est le texte qui les suit dans le livre ;
- « pastilles » : une pastille devant les noms de couleur des tableaux ;
- « ajouter » : étapes propres à l'application (DARCdown).
"""

# Passages d'origine déplacés ou retirés.
TABLEAU_PETITES_TENSIONS = r'''| l: Désignation | r: Abréviation | X: Valeur |
| 1 microvolt | $\qty{1}{\micro\volt}$ | $\qty{0,000001}{\volt}$ |
| 1 millivolt | $\qty{1}{\milli\volt}$ | $\qty{0,001}{\volt}$ |
| 1 volt | $\qty{1}{\volt}$ | $\qty{1}{\volt}$ |
[table:n_spannung_einheitenvorzeichen_2:Écritures abrégées des petites tensions]'''
PHOTO_RESISTANCES = ('[photo:203:n_stromkreis_widerstand:'
                     'Symbole électrique et formes de résistances]')
ENCART_VDE = '''<indepth>
Le VDE, c'est-à-dire le Verband der Elektrotechnik Elektronik und Informationstechnik e. V., est une organisation active dans le monde entier, regroupant des personnes et des entreprises travaillant dans les domaines de l'électrotechnique, de l'électronique ou des technologies de l'information. L'organisation poursuit l'objectif d'améliorer la prévention des accidents et de promouvoir le sens des responsabilités de ses membres. À cette fin, elle publie les normes VDE. Elle réalise aussi, par exemple, des certifications payantes.
</indepth>'''

CHAPITRES = [
    {
        'titre': 'Électricité de base',
        'icone': 'power',
        'lecons': ['spannung', 'strom', 'leiter_nichtleiter', 'halbleiter',
                   'stromkreis', 'gefahren', 'spannungsmessung',
                   'strommessung', 'ohmsches_gesetz', 'widerstandsfarbcode',
                   'leistung', 'leistung_2', 'ladung_energie'],
    },
]

LECONS = {
    'ohmsches_gesetz': {
        'niveau': 'N',
        'duree': 8,
        'objectif': 'Calculer une tension, une intensité ou une résistance '
                    'quand on connaît les deux autres.',
        'etapes': [
            'Trois grandeurs à connaître',
            'Que se passe-t-il si la tension double ?',
            'La résistance, lien entre tension et courant',
            "La loi d'Ohm",
            'Trouver le courant ou la tension',
            'Reconnaître la bonne formule',
        ],
        'couper': [
            "Mais si l'on ne connaît que la résistance et la tension",
            'Il suffit de retenir une seule formule',
        ],
        'remplacer': [
            # Règles de l'examen allemand (formulaire fourni).
            ["Il n'est pas indispensable de mémoriser ces formules. Elles "
             "figurent aussi dans le formulaire mis à disposition comme "
             "document d'aide lors de l'examen. Pour les calculs, on peut "
             "utiliser une calculatrice à l'examen.",
             "Il suffit de retenir une seule formule, $U = R \\cdot I$. En "
             "divisant par $R$ on trouve $I$, en divisant par $I$ on trouve "
             "$R$."],
        ],
        'figures': {
            '664': "Une pile de 10 V alimente une résistance. Le courant "
                   "dans le circuit est de 1 mA.",
        },
        'corriges': {
            'NA203': "Le volt mesure la tension, l'ampère l'intensité et le "
                     "watt la puissance.",
            'NB505': "$R = \\dfrac{U}{I} = \\dfrac{12}{0,3} = 40$, soit "
                     "$\\qty{40}{\\ohm}$. Les zéros après la virgule n'y "
                     "changent rien : 40,000 ohms, c'est 40 ohms.",
            'NB504': "On convertit d'abord : $\\qty{90}{\\milli\\ampere} = "
                     "\\qty{0,09}{\\ampere}$. Puis "
                     "$U = R \\cdot I = 100 \\cdot 0,09 = 9$, soit "
                     "$\\qty{9}{\\volt}$.",
            'NB501': "La tension est le produit de la résistance par le "
                     "courant.",
            'NB502': "On part de $U = R \\cdot I$ et on divise par $R$.",
            'NB503': "On part de $U = R \\cdot I$ et on divise par $I$.",
        },
        'ajouter': [
            ("S'entraîner pour l'examen français", '''
Avant de calculer, mettez toutes les valeurs dans les *unités de base* : volts, ampères et ohms.

* $\\qty{1}{\\kilo\\ohm} = \\qty{1000}{\\ohm}$
* $\\qty{1}{\\milli\\ampere} = \\qty{0,001}{\\ampere}$

<exemple>
Quel courant traverse une résistance de $\\qty{1,5}{\\kilo\\ohm}$ sous $\\qty{12}{\\volt}$ ?

1. Convertir : $\\qty{1,5}{\\kilo\\ohm} = \\qty{1500}{\\ohm}$
2. Choisir la formule : $I = \\dfrac{U}{R}$
3. Calculer : $I = \\dfrac{12}{1500} = \\qty{0,008}{\\ampere}$, soit $\\qty{8}{\\milli\\ampere}$

</exemple>

À vous :

[question:T6-002]
[question:T6-003]
'''),
        ],
        'essentiel': [
            'La tension $U$ se mesure en volts, le courant $I$ en ampères, la '
            'résistance $R$ en ohms.',
            "Loi d'Ohm : $U = R \\cdot I$, donc $I = \\dfrac{U}{R}$ et "
            "$R = \\dfrac{U}{I}$.",
            'À résistance égale, doubler la tension double le courant.',
            'Convertir les kΩ en Ω et les mA en A avant de calculer.',
        ],
    },
    'spannung': {
        'niveau': 'N', 'duree': 7,
        'objectif': 'Savoir ce qu\'est une tension et passer des volts aux '
                    'millivolts ou aux kilovolts.',
        'etapes': ["Qu'est-ce qu'une tension ?", 'Les grandes tensions',
                   'Les petites tensions', 'De l\'antenne à la ligne électrique'],
        'couper': ['| l: Source de tension'],
        'remplacer': [
            ["Nous avons déjà fait connaissance avec la tension électrique. "
             "Résumons encore une fois : si l'on sépare",
             "Si l'on sépare"],
            [r"Comme pour la fréquence, les préfixes d'unités nous aident à "
             r"exprimer les grandes valeurs. $\qty{1}{\kilo\hertz}$ correspond "
             r"à $\qty{1000}{\hertz}$. Il en va de même pour les tensions : "
             r"$\qty{1}{\kilo\volt}$",
             r"Les préfixes d'unités nous aident à exprimer les grandes "
             r"valeurs : $\qty{1}{\kilo\volt}$"],
            # Le tableau des petites tensions rejoint le texte qui l'explique.
            [TABLEAU_PETITES_TENSIONS, ''],
            ["\n| l: Source de tension",
             TABLEAU_PETITES_TENSIONS + "\n\n| l: Source de tension"],
        ],
        'corriges': {
            'NA201': "L'ampère mesure l'intensité, l'ohm la résistance et "
                     "l'ampère-heure la quantité d'électricité d'une batterie.",
            'NA208': r"$\qty{1}{\volt} = \qty{1000}{\milli\volt}$, donc "
                     r"$\qty{4,2}{\volt} = \qty{4200}{\milli\volt}$.",
        },
        'essentiel': [
            r'Une tension $U$ existe entre deux points. Elle se mesure en volts '
            r'($\unit{\volt}$).',
            r'$\qty{1}{\kilo\volt} = \qty{1000}{\volt}$ et '
            r'$\qty{1}{\mega\volt} = \qty{1000000}{\volt}$.',
            r'$\qty{1}{\volt} = \qty{1000}{\milli\volt}$ et '
            r'$\qty{1}{\milli\volt} = \qty{1000}{\micro\volt}$.',
        ],
    },
    'strom': {
        'niveau': 'N', 'duree': 5,
        'objectif': 'Savoir ce qu\'est l\'intensité d\'un courant et convertir '
                    'des milliampères en ampères.',
        'etapes': ["Qu'est-ce qu'un courant ?", 'Petits et grands courants'],
        'remplacer': [
            ["Nous avons aussi déjà appris ceci : dès que", "Dès que"],
        ],
        'corriges': {
            'NA202': "Le volt mesure la tension, l'ohm la résistance et "
                     "l'ampère-heure la quantité d'électricité d'une batterie.",
            'NA209': r"On divise par 1000, donc la virgule recule de trois "
                     r"rangs : $\qty{42}{\milli\ampere} = \qty{0,042}{\ampere}$.",
        },
        'essentiel': [
            r"L'intensité $I$ du courant se mesure en ampères ($\unit{\ampere}$).",
            'Le courant ne circule que dans un circuit fermé.',
            r'$\qty{1}{\ampere} = \qty{1000}{\milli\ampere}$, donc '
            r'$\qty{1}{\milli\ampere} = \qty{0,001}{\ampere}$.',
        ],
    },
    'leiter_nichtleiter': {
        'niveau': 'N', 'duree': 7,
        'objectif': 'Distinguer conducteurs, isolants et semi-conducteurs, et '
                    'retenir les matériaux à connaître.',
        'etapes': ['Trois groupes de matériaux', 'Les bons conducteurs',
                   'Les isolants'],
        'couper': ["Examinons d'abord les conducteurs"],
        'remplacer': [
            ["présente tous les matériaux conducteurs figurant dans les "
             "questions d'examen, classés",
             "présente les matériaux conducteurs les plus courants, classés"],
            ["matériaux qu'il convient de retenir pour l'examen. Si",
             "matériaux à retenir en priorité. Si"],
            ["on peut résoudre toutes les questions d'examen sur les "
             "conducteurs.",
             "on peut répondre aux trois questions suivantes."],
            ["présente tous les isolants figurant dans les questions "
             "d'examen. Nous avons de nouveau mis en évidence les entrées à "
             "retenir pour l'examen.",
             "présente des isolants courants. Nous avons de nouveau mis en "
             "évidence les entrées à retenir en priorité."],
        ],
        'corriges': {
            'NB101': "Dans le tableau, le cuivre est au deuxième rang, juste "
                     "après l'argent, qui n'est pas proposé ici.",
            'NB102': "L'argent est le meilleur conducteur du tableau, devant "
                     "le cuivre et l'or.",
            'NB103': "L'étain est au dernier rang du tableau. On l'utilise "
                     "pour souder parce qu'il fond facilement.",
            'NB104': "Dans les autres réponses se cache un métal : tungstène, "
                     "laiton ou bronze.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
Retenez aussi les deux semi-conducteurs les plus connus : le *silicium* et le *germanium*. La leçon suivante leur est consacrée.

[question:T6-013]
''')],
        'essentiel': [
            'Un conducteur laisse passer le courant, un isolant ne le laisse '
            'pas passer.',
            'Du meilleur au moins bon conducteur : argent, cuivre, étain.',
            'Isolants à connaître : porcelaine, polyéthylène (PE), '
            'polystyrène (PS).',
            'Semi-conducteurs : silicium et germanium.',
        ],
    },
    'halbleiter': {
        'niveau': 'N', 'duree': 7,
        'objectif': 'Reconnaître une diode et une LED, et savoir dans quel '
                    'sens elles laissent passer le courant.',
        'etapes': ['La diode', 'Anode et cathode', 'La LED'],
        'remplacer': [
            [" Le fonctionnement précis est étudié dans le matériel de "
             "formation des classes E et A.", ""],
        ],
        'figures': {
            '204': "Symbole de la diode, repéré D, et photo de plusieurs "
                   "diodes de tailles différentes.",
            '666': "Le triangle de la diode prolongé en un A rouge couché, "
                   "pour l'anode, et la barre prolongée en un K bleu, pour la "
                   "cathode.",
            '205': "Symbole de la LED, avec deux flèches vers l'extérieur, et "
                   "photo de quatre LED : une CMS, une verte, une jaune et une "
                   "rouge.",
        },
        'corriges': {
            'NC401': "Le triangle montre le sens dans lequel le courant peut "
                     "passer, la barre représente la cathode.",
            'NC403': "Le courant entre par l'anode, du côté du triangle, et "
                     "sort par la cathode, du côté de la barre.",
            'NC404': "Suivez le circuit depuis le pôle plus, le trait long de "
                     "la pile : le courant doit arriver sur le triangle de la "
                     "diode et ressortir par la barre.",
            'NB703': "Il faut deux conditions : la LED est dans le bon sens et "
                     "l'interrupteur est fermé.",
            'NC402': "Les deux flèches qui sortent du symbole représentent la "
                     "lumière émise.",
        },
        'essentiel': [
            'Une diode ne laisse passer le courant que dans un sens : de '
            "l'anode (A) vers la cathode (K).",
            'Elle conduit si le pôle plus est du côté de l\'anode.',
            "Une LED est une diode qui s'allume quand le courant la traverse.",
        ],
    },
    'stromkreis': {
        'niveau': 'N', 'duree': 9,
        'objectif': 'Lire un circuit simple et savoir si le courant y circule.',
        'etapes': ["Une image : le circuit d'eau", 'Le circuit électrique',
                   "L'interrupteur", 'La résistance et le sens du courant',
                   'Attention au court-circuit'],
        'remplacer': [
            [" Dans le principe, nous avons déjà fait connaissance avec le "
             "circuit électrique.", ""],
            [PHOTO_RESISTANCES + "\n", ""],
            ["[question:NC101]", PHOTO_RESISTANCES + "\n\n[question:NC101]"],
            ["sont visibles dans la figure [ref:n_stromkreis_schalter].",
             "sont visibles sur la photo."],
            ["est indiqué par des flèches dans la figure "
             "[ref:n_stromkreis_geschlossen].",
             "est indiqué par des flèches sur les schémas."],
        ],
        'figures': {
            '667': "Une pompe fait monter l'eau. L'eau passe par une vanne, "
                   "fait tourner une roue, puis revient à la pompe.",
            '662': "Une pile, un interrupteur fermé et une résistance forment "
                   "une boucle. Des flèches montrent le courant I.",
            '663': "Le même circuit avec l'interrupteur ouvert : la boucle est "
                   "coupée.",
            '202': "Photo d'un interrupteur à bascule et d'un interrupteur à "
                   "glissière, avec les symboles fermé et ouvert.",
            '203': "Symbole de la résistance, un rectangle repéré R, et photo "
                   "de plusieurs résistances.",
        },
        'corriges': {
            'NB701': "Le trait oblique est le contact mobile. Ici il est "
                     "ouvert : le courant ne passe pas.",
            'NC101': "La résistance se dessine comme un simple rectangle.",
            'NB702': "À l'extérieur de la pile, le courant va du pôle plus, "
                     "le trait long, vers le pôle moins, le trait court.",
            'NB207': "Les deux piles ne sont reliées que par un seul côté. Il "
                     "n'y a pas de boucle complète, donc pas de courant.",
        },
        'essentiel': [
            'Le courant ne circule que dans un circuit fermé.',
            'Sens conventionnel : du pôle plus vers le pôle moins, à '
            "l'extérieur de la pile.",
            'Un interrupteur ouvert coupe le courant, un interrupteur fermé '
            'le laisse passer.',
            'Sans résistance ni consommateur dans la boucle, c\'est le '
            'court-circuit.',
        ],
    },
    'gefahren': {
        'niveau': 'N', 'duree': 9,
        'objectif': 'Connaître les tensions dangereuses, les effets du courant '
                    'sur le corps et les bons réflexes.',
        'etapes': ["À partir de quand est-ce dangereux ?",
                   'Les effets sur le corps', "L'arc électrique",
                   'Après un accident'],
        'remplacer': [
            ["Comme nous l'avons déjà appris à propos de la protection contre "
             "la foudre et de la liaison équipotentielle, la fédération "
             "allemande de l'électrotechnique, de l'électronique et des "
             "technologies de l'information (Verband der Elektrotechnik "
             "Elektronik und Informationstechnik e. V.), en abrégé VDE, publie "
             "des normes qui documentent l'état actuel de la technique et sont "
             "considérées comme reconnues. Ces règles",
             "En France, la norme NF C 15-100 fixe celles des installations "
             "électriques des bâtiments. Ces règles"],
            [ENCART_VDE, ""],
            ["[question:VE601]\n\n---\n", ""],
            ["Comme nous l'avons déjà appris à propos de l'installation "
             "d'équipements radioamateur dans des véhicules automobiles, il "
             "peut aussi arriver, en lien avec le courant électrique, qu'un "
             "courant circule à travers l'air, pourtant non conducteur, et "
             "qu'un arc électrique se produise, avec des températures élevées "
             "et une lumière très vive. On parle alors aussi d'arc de défaut.",
             ""],
            ["un arc électrique peut rapidement se produire et provoquer des "
             "incendies.",
             "un arc électrique peut rapidement se produire et provoquer des "
             "incendies. On parle alors aussi d'arc de défaut."],
            ["Les mesures de premiers secours",
             "<france>\nCoupez le courant avant de toucher la victime. "
             "Appelez ensuite le 15 (SAMU) ou le 112.\n</france>\n\n"
             "Les mesures de premiers secours"],
        ],
        'figures': {
            '681': "Une personne touche un conducteur sous tension. Le courant "
                   "traverse son corps jusqu'au sol.",
        },
        'corriges': {
            'NK301': r"En alternatif le danger commence plus tôt : "
                     r"$\qty{50}{\volt}$, contre $\qty{120}{\volt}$ en continu.",
            'NK303': "Le courant chauffe les tissus, contracte les muscles et "
                     "dérègle le cœur.",
            'NK302': "Trois dangers à retenir : le courant dans le corps, "
                     "l'arc électrique et l'accident secondaire, une chute par "
                     "exemple.",
            'NK304': "Même si la victime se sent bien, un trouble du rythme "
                     "cardiaque peut apparaître plusieurs heures après.",
        },
        'essentiel': [
            r'Tension dangereuse : plus de $\qty{50}{\volt}$ en alternatif, '
            r'plus de $\qty{120}{\volt}$ en continu.',
            r'Un courant de plus de $\qty{30}{\milli\ampere}$ dans le corps '
            r'peut tuer.',
            'Un appareil éteint et débranché peut rester dangereux à cause de '
            'ses condensateurs.',
            'Après une électrocution, toujours consulter un médecin.',
        ],
    },
    'spannungsmessung': {
        'niveau': 'N', 'duree': 9,
        'objectif': 'Brancher un voltmètre au bon endroit et prévoir ce qu\'il '
                    'affiche.',
        'etapes': ['Le voltmètre', 'Le brancher en parallèle',
                   'En pratique : le multimètre', 'Mesurer des piles en série'],
        'couper': ['[photo:11:', 'On peut monter plusieurs piles'],
        'remplacer': [
            ["[question:NI101] \n", ""],
            ["\n---\n\nUne tension se mesure",
             "\n[question:NI101]\n\n---\n\nUne tension se mesure"],
            ["[question:NI103]\n", ""],
            ["\n[photo:11:", "\n[question:NI103]\n\n[photo:11:"],
            ["Avant la mesure, il faut aussi penser à ce que nous avons appris "
             "sur les dangers",
             "Avant la mesure, il faut aussi penser aux dangers"],
            ["Comme nous l'avons déjà appris dans le chapitre sur "
             "l'alimentation en courant et en tension, on peut",
             "On peut"],
        ],
        'figures': {
            '625': "Symbole du voltmètre : un cercle contenant la lettre V.",
            '620': "Un voltmètre est relié aux deux bornes de la pile. La pile "
                   "alimente aussi une résistance et une LED.",
            '11': "Photo d'un multimètre numérique avec son sélecteur rotatif "
                  "et ses bornes.",
        },
        'corriges': {
            'NI101': "V comme volt : c'est un voltmètre.",
            'NI103': "Le voltmètre se branche en parallèle, directement sur "
                     "les deux pôles de la pile.",
            'NB205': r"Le plus d'une pile est relié au moins de l'autre : les "
                     r"tensions s'additionnent, "
                     r"$\qty{1,5}{\volt} + \qty{1,5}{\volt} = \qty{3}{\volt}$.",
            'NB206': r"Deux pôles identiques sont reliés : les tensions se "
                     r"soustraient, "
                     r"$\qty{1,5}{\volt} − \qty{1,5}{\volt} = \qty{0}{\volt}$.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
Un bon voltmètre ne doit pas modifier le circuit qu'il mesure. Placé en parallèle, il ne doit donc presque pas laisser passer de courant.

[question:T6-024]
''')],
        'essentiel': [
            'Le voltmètre se branche en parallèle, aux deux bornes du '
            'composant.',
            'Sa résistance interne est très élevée.',
            'Commencer par le plus grand calibre.',
            'Piles en série : les tensions s\'ajoutent, ou se soustraient si '
            'une pile est à l\'envers.',
        ],
    },
    'strommessung': {
        'niveau': 'N', 'duree': 6,
        'objectif': 'Brancher un ampèremètre sans provoquer de court-circuit.',
        'etapes': ["L'ampèremètre", 'Le brancher en série',
                   'En pratique : le multimètre'],
        'couper': ['[picture:616:', 'Le courant se mesure — comme la tension'],
        'remplacer': [
            ["[question:NI102] \n", ""],
            ["\n[picture:616:", "\n[question:NI102]\n\n[picture:616:"],
            ["[question:NI104]\n", ""],
            ["\nLe courant se mesure — comme",
             "\n[question:NI104]\n\nLe courant se mesure — comme"],
        ],
        'figures': {
            '624': "Symbole de l'ampèremètre : un cercle contenant la "
                   "lettre A.",
            '616': "Un ampèremètre est placé dans la boucle, en série avec la "
                   "pile, la résistance et la LED.",
        },
        'corriges': {
            'NI102': "A comme ampère : c'est un ampèremètre.",
            'NI104': "L'ampèremètre doit être dans la boucle, en série : le "
                     "même courant traverse la résistance, la LED et "
                     "l'appareil.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
Retenez l'opposition : *voltmètre en parallèle*, *ampèremètre en série*.

[question:T6-023]
''')],
        'essentiel': [
            "L'ampèremètre se branche en série : on coupe le circuit pour "
            "l'intercaler.",
            'Sa résistance interne est très faible.',
            "Ne jamais brancher un ampèremètre directement sur une pile : "
            "c'est un court-circuit.",
        ],
    },
    'widerstandsfarbcode': {
        'niveau': 'N', 'duree': 12,
        'objectif': "Lire la valeur et la tolérance d'une résistance à partir "
                    'de ses anneaux de couleur.',
        'etapes': ['Lire les trois premiers anneaux',
                   "Le quatrième anneau : la tolérance",
                   "Retenir l'ordre des couleurs"],
        'pastilles': True,
        'remplacer': [
            ["\nPlus de détails à ce sujet suivront dans la classe E.", ""],
            ["*Approfondissement :* dans notre", "Dans notre"],
            ["*Approfondissement :* il existe aussi des résistances avec plus "
             "de quatre anneaux de couleur. Celles-ci ne sont toutefois pas "
             "pertinentes pour l'examen. D'autres",
             "Il existe aussi des résistances à cinq anneaux : les trois "
             "premiers donnent alors trois chiffres, le quatrième le "
             "multiplicateur et le cinquième la tolérance. D'autres"],
            ["Il n'est pas nécessaire d'apprendre par cœur le tableau des "
             "codes couleur. Il est fourni, en tant que partie du formulaire, "
             "comme document d'aide lors de l'examen. Il faut toutefois "
             "retenir la disposition des anneaux et leur signification. Pour "
             "s'exercer, les questions suivantes peuvent être résolues à "
             "l'aide du code couleur, afin d'acquérir de la routine.",
             "Pour l'examen français, apprenez l'ordre des couleurs, de 0 à "
             "9 : noir, marron, rouge, orange, jaune, vert, bleu, violet, "
             "gris, blanc.\n\n<tip>\nUne phrase aide à les retenir : « *N*e "
             "*M*angez *R*ien *O*u *J*e *V*ous *B*attrai *VIO*lemment, *G*rand "
             "*B*OA ».\n</tip>\n\nLe multiplicateur suit le même ordre : c'est "
             "le nombre de zéros à ajouter. Rouge vaut 2, donc deux zéros. "
             "Orange vaut 3, donc trois zéros."],
        ],
        'figures': {
            '665': "Une résistance avec quatre anneaux : jaune, violet, orange "
                   "et argent.",
        },
        'corriges': {
            'NC107': r"Jaune 4, violet 7, orange trois zéros : "
                     r"$\qty{47000}{\ohm} = \qty{47}{\kilo\ohm}$.",
            'NC105': r"Jaune 4, violet 7, rouge deux zéros : "
                     r"$\qty{4700}{\ohm} = \qty{4,7}{\kilo\ohm}$.",
            'NC106': r"Rouge 2, violet 7, orange trois zéros : "
                     r"$\qty{27000}{\ohm} = \qty{27}{\kilo\ohm}$.",
            'NC104': r"Rouge 2, violet 7, rouge deux zéros : "
                     r"$\qty{2700}{\ohm} = \qty{2,7}{\kilo\ohm}$.",
            'NC103': r"$\qty{1,2}{\kilo\ohm} = \qty{1200}{\ohm}$ : 1 marron, "
                     r"2 rouge, puis deux zéros, donc rouge.",
            'NC102': "Vert vaut 5, donc cinq zéros : 100000.",
            'NC108': "Argent 10 %, or 5 %, marron 1 %.",
            'NC109': "Or 5 %, argent 10 %, marron 1 %.",
            'NC110': "Marron vaut 1, et sa tolérance est de 1 %.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
Sur un dessin, placez l'anneau de tolérance (or ou argent) à droite, puis lisez de gauche à droite.

[question:T2-002]
[question:T2-004]
[question:T2-012]
[question:T2-023]
[question:T2-025]
''')],
        'essentiel': [
            '0 noir, 1 marron, 2 rouge, 3 orange, 4 jaune, 5 vert, 6 bleu, '
            '7 violet, 8 gris, 9 blanc.',
            'Anneaux 1 et 2 : les chiffres. Anneau 3 : le nombre de zéros. '
            'Anneau 4 : la tolérance.',
            'Tolérance : or 5 %, argent 10 %, marron 1 %.',
        ],
    },
    'leistung': {
        'niveau': 'N', 'duree': 9,
        'objectif': 'Calculer une puissance, ou le courant consommé par un '
                    'appareil.',
        'etapes': ["Qu'est-ce que la puissance ?", 'Calculer la puissance',
                   'Trouver le courant ou la tension'],
        'couper': ['La puissance électrique dépend à la fois',
                   'Si la puissance et le courant sont connus'],
        'remplacer': [
            ["plus de chaleur est cédée à l'environnement",
             "plus il cède de chaleur à l'environnement"],
            ["Cette formule et les réarrangements ci-dessous ne doivent pas "
             "non plus nécessairement être appris par cœur, car ils font "
             "partie du formulaire disponible comme document d'aide lors de "
             "l'examen. Le calcul est là aussi possible avec la calculatrice.",
             "Retenez cette formule : les autres s'en déduisent. Pour "
             "l'utiliser, mettez la tension en volts et le courant en ampères."],
            ["par le réarrangement suivant, qui n'est toutefois pas nécessaire "
             "pour l'examen de la classe N :",
             "par le réarrangement suivant :"],
        ],
        'corriges': {
            'NA204': "Le joule et le kilowattheure mesurent une énergie, "
                     "l'ampère-heure une quantité d'électricité.",
            'NA211': r"$\qty{1}{\watt} = \qty{1000}{\milli\watt}$, donc "
                     r"$\qty{0,010}{\watt} = \qty{10}{\milli\watt}$.",
            'NA210': "« Milli » signifie un millième : il faut mille "
                     "milliwatts pour faire un watt.",
            'NB601': r"$P = U \cdot I = 13,8 \cdot 1,5 = 20,7$, soit "
                     r"$\qty{20,7}{\watt}$.",
            'NB602': r"$\qty{50}{\milli\ampere} = \qty{0,05}{\ampere}$, puis "
                     r"$P = 50 \cdot 0,05 = 2,5$, soit $\qty{2,5}{\watt}$.",
            'NB603': r"$\qty{20}{\milli\ampere} = \qty{0,02}{\ampere}$, puis "
                     r"$P = 3,2 \cdot 0,02 = 0,064$, soit "
                     r"$\qty{64}{\milli\watt}$.",
            'NB606': r"$I = \dfrac{P}{U} = \dfrac{48}{12} = 4$, soit "
                     r"$\qty{4}{\ampere}$.",
            'NB604': r"$I = \dfrac{P}{U} = \dfrac{100}{12} \approx 8,33$, soit "
                     r"$\qty{8,33}{\ampere}$.",
            'NB605': r"$I = \dfrac{P}{U} = \dfrac{3}{12} = 0,25$, soit "
                     r"$\qty{250}{\milli\ampere}$.",
        },
        'ajouter': [("S'entraîner pour l'examen français",
                     '\n[question:T6-004]\n')],
        'essentiel': [
            r'La puissance $P$ se mesure en watts ($\unit{\watt}$).',
            r'$P = U \cdot I$, donc $I = \dfrac{P}{U}$ et '
            r'$U = \dfrac{P}{I}$.',
            r'$\qty{1}{\watt} = \qty{1000}{\milli\watt}$.',
        ],
    },
    'leistung_2': {
        'niveau': 'E', 'duree': 16,
        'titre': 'Puissance dans une résistance',
        'objectif': 'Relier la puissance à la résistance, avec la tension ou '
                    'avec le courant.',
        'etapes': ['Une résistance qui chauffe', 'Trouver la tension',
                   'Trouver le courant', 'Trouver la résistance',
                   'Et en courant alternatif ?', 'Calculer une puissance',
                   'Ne pas dépasser les limites',
                   'Deux calculs plus complets'],
        'sans_separateurs': True,
        'couper': ['Pour commencer, transformons', 'Pour le courant $I$ aussi',
                   "Si l'on connaît la puissance $P$",
                   'Toutes les relations présentées',
                   'Avec les formules des étapes',
                   '[question:EB510]', '[question:EB513]'],
        'corriges_suivants': ['EB507', 'EB508', 'EB509', 'EB510', 'EB511',
                              'EB512', 'EB513', 'EB514'],
        'remplacer': [
            [r"En classe N, nous avons déjà découvert la notion de puissance "
             r"comme produit du courant et de la tension ($P = U \cdot I$). En "
             r"classe E, nous approfondissons ce sujet, notamment en nous "
             r"intéressant à la transformation de formules.",
             r"Nous avons déjà découvert la puissance comme produit de la "
             r"tension et du courant ($P = U \cdot I$). Approfondissons ce "
             r"sujet, en apprenant à transformer les formules."],
            ["<tip>\nLes formules établies figurent aussi, de façon claire, "
             "dans le [formulaire](https://50ohm.de/hm).\n</tip>", ""],
            ["Dans certaines questions d'examen, il est important de "
             "reconnaître les bonnes relations. À l'aide du formulaire, on "
             "peut toujours retrouver la solution correcte.", ""],
            ["Dans un chapitre précédent, nous avons déjà découvert comment "
             "calculer la valeur efficace à partir de la valeur de crête :",
             "Pour une tension sinusoïdale, la valeur efficace se calcule à "
             "partir de la valeur de crête :"],
            ["(démonstration plus haut)", "(formule établie à l'étape 2)"],
            ["Cela signifie qu'avec toutes les formules établies "
             "précédemment, nous pouvons maintenant aussi calculer les "
             "exercices suivants issus",
             "Avec les formules des étapes précédentes, nous pouvons "
             "maintenant résoudre des exercices issus"],
            [r"$U_\text{SS} = ", r"$U_\text{cc} = "],
        ],
        'figures': {
            '1013': "Une source de tension U alimente une résistance R. La "
                    "puissance P s'en échappe sous forme de chaleur.",
            '1014': "Onze résistances identiques montées en parallèle.",
        },
        'corriges': {
            'EB504': r"En remplaçant $I$ par $\frac{U}{R}$ dans "
                     r"$P = U \cdot I$, on trouve $U^2 = P \cdot R$.",
            'EB505': r"Les deux relations viennent de $P = I^2 \cdot R$ et de "
                     r"$P = \frac{U^2}{R}$.",
            'EB506': r"On part encore de $P = \frac{U^2}{R}$ et de "
                     r"$P = I^2 \cdot R$.",
            'EB503': "Les formules du courant continu restent valables, à "
                     "condition d'utiliser les valeurs efficaces.",
        },
        'ajouter': [("S'entraîner pour l'examen français", r'''
Tout part de deux formules : $P = U \cdot I$ et $U = R \cdot I$.

[question:T6-007]
[question:T6-005]
[question:T6-006]
[question:T6-030]
''')],
        'essentiel': [
            r'$P = \dfrac{U^2}{R}$ et $P = I^2 \cdot R$.',
            r'$U = \sqrt{P \cdot R}$ et $I = \sqrt{\dfrac{P}{R}}$.',
            r'Si la tension double, la puissance est multipliée par quatre.',
            r'En alternatif, on calcule avec les valeurs efficaces : '
            r'$U_\text{eff} = \dfrac{\hat{U}}{\sqrt{2}}$.',
        ],
    },
    'ladung_energie': {
        'niveau': 'A', 'duree': 9,
        'objectif': "Calculer l'énergie consommée par un appareil ou stockée "
                    'dans une batterie.',
        'etapes': ['La charge électrique', "L'énergie",
                   'Joules et wattheures'],
        'couper': ['En pratique, on utilise le plus souvent le joule'],
        'corriges_suivants': ['AB503'],
        'remplacer': [
            ["Tu as sûrement déjà lu", "Vous avez sûrement déjà lu"],
            [r" = \qty{1}{\newton\meter} = "
             r"\qty{1}{\kilogram\cdot\meter\squared\per\second\squared}$", "$"],
            ["Les deux questions d'examen suivantes considèrent exactement ce "
             "scénario.", "Les deux questions suivantes portent sur ce "
                          "calcul."],
            [r"Voici encore une autre formulation de la question : quelle "
             r"quantité d'énergie est convertie en chaleur en une heure dans "
             r"une résistance (résistance $R=\qty{100}{\ohm}$) à laquelle une "
             r"tension de $U=\qty{10}{\volt}$ est appliquée ?",
             r"Avec $U=\qty{10}{\volt}$ et $R=\qty{100}{\ohm}$, la puissance "
             r"est de $\qty{1}{\watt}$. En une heure :"],
            ["\n[question:AB502]",
             "\nUne heure compte 3600 secondes, donc $\\qty{1}{\\watt\\hour} = "
             "\\qty{3600}{\\joule}$.\n\n[question:AB502]"],
        ],
        'corriges': {
            'AA102': r"Un courant de $\qty{1}{\ampere}$ pendant une seconde "
                     r"transporte un ampère-seconde, c'est-à-dire un coulomb.",
            'AA103': "Le watt mesure une puissance. L'énergie est une "
                     "puissance multipliée par un temps.",
            'AB502': r"$P = 230 \cdot 0,63 \approx 145$, soit environ "
                     r"$\qty{145}{\watt}$. En 7 heures : "
                     r"$145 \cdot 7 \approx 1015$, soit environ "
                     r"$\qty{1,01}{\kilo\watt\hour}$.",
        },
        'ajouter': [("S'entraîner pour l'examen français", r'''
Pour trouver des *joules*, comptez le temps en secondes. Pour trouver des *wattheures*, comptez-le en heures.

[question:T6-008]
[question:T6-010]
[question:T6-009]
''')],
        'essentiel': [
            r'Charge : $Q = I \cdot t$, en coulombs ou en ampères-heures.',
            r'Énergie : $W = P \cdot t$ et $W = U \cdot Q$, en joules ou en '
            r'wattheures.',
            r'$\qty{1}{\watt\hour} = \qty{3600}{\joule}$.',
        ],
    },
}
