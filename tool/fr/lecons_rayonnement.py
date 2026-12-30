"""Chapitre « Rayonnement et puissance » (options expliquées dans lecons.py)."""

BOUCLES = '''<indepth>
Pour un dipôle ou une Yagi-Uda, la polarisation se lit sur la direction des fils, car c'est dans cette direction que se forme le champ électrique. *Pour une boucle, il faut se méfier.* Une petite boucle magnétique posée à plat polarise horizontalement. Dressée, elle polarise verticalement. Mais pour un cadre onde entière dressé, par exemple une Delta-Loop, tout dépend de la position du point d'alimentation : la polarisation peut être horizontale ou verticale.
</indepth>'''

TABLEAU_DB = '''| l: dB | X: Facteur de puissance |
| 0 | 1 |
| 1 | 1,26 |
| 2,15 | 1,64 |
| 3 | 2 |
| 6 | 4 |
| 10 | 10 |
| 20 | 100 |
[table:facteurs_db:Quelques facteurs de puissance à connaître]'''

ISOTROPE_ALT = ("Un point, le radiateur isotrope, au centre d'une "
                "demi-sphère. Un petit carré de la surface est éclairé depuis "
                "le centre.")
CIRCULAIRE_ALT = ("Les flèches du champ électrique E et du champ magnétique H "
                  "tournent autour de la direction de propagation S, en "
                  "restant perpendiculaires entre elles.")

PIRE_CALCUL = r'''
Le radiateur isotrope n'est pas une antenne réelle. C'est un modèle, qui rayonne l'énergie uniformément dans toutes les directions de l'espace.

La *puissance isotrope rayonnée équivalente (PIRE)* compare la puissance rayonnée d'une antenne réelle à celle de ce radiateur. Seule compte l'énergie qui arrive effectivement à l'antenne. Le câble en perd une partie, qu'il faut retirer. Le gain de l'antenne, lui, fait partie du calcul :

$P_{\textrm{PIRE}} = (P_{\textrm{émetteur}} - P_{\textrm{pertes}}) \cdot G_{\textrm{antenne}}$

La PIRE est donc le produit de la puissance fournie directement à l'antenne par son gain dans une direction, rapporté au radiateur isotrope.

[question:EG501]

Dans la question suivante, faites attention aux signes. Les pertes sont *soustraites* de la puissance d'émission, puis le résultat est *multiplié* par le facteur de gain. Comme on cherche la PIRE, la référence est le radiateur isotrope.

[question:EG502]

---

Il est commode de calculer avec des valeurs en décibels, car les gains s'additionnent et les atténuations se soustraient. La figure [ref:e_verstaerkung_daempfung] montre une station avec plusieurs éléments :

$-2\,\textrm{dB} + 6\,\textrm{dB} - 3\,\textrm{dB} + 2\,\textrm{dB} = 3\,\textrm{dB}$

Le gain total est de 3 dB, ce qui correspond à un facteur de puissance de 2.

[picture:439:e_verstaerkung_daempfung:Gains et atténuations dans une station radio]

---

Pour trouver la PIRE, on peut appliquer une formule ou, avec un peu d'entraînement, tout faire de tête. La formule est :

$P_{\textrm{PIRE}} = P_{\textrm{émetteur}} \cdot 10^{\frac{g_i - a}{10}}$

Ici, $g_i$ est le gain de l'antenne en dBi et $a$ l'atténuation en dB, due au câble et aux appareils d'adaptation.

<indepth>
Cette formule vient de celle du gain :

$g_i - a = 10 \cdot \log_{10}\left(\frac{P_{\textrm{PIRE}}}{P_{\textrm{émetteur}}}\right)$

On divise par 10, puis on applique 10 puissance à chaque membre pour éliminer le logarithme. Il reste à multiplier par la puissance de l'émetteur.
</indepth>

De tête, on *décompose* les décibels. Les valeurs du tableau suffisent presque toujours.

''' + TABLEAU_DB + r'''

---

Dans la question suivante, il n'y a pas de pertes, donc $a = 0$.

[question:EG503]

La deuxième question se traite de la même façon.

[question:EG504]

Ici, le câble retire 1 dB :

[question:EG505]

[question:R3-023]
'''

PIRE_DIPOLE = r'''
Le gain d'une antenne est parfois donné par rapport au dipôle demi-onde, en dBd. Pour trouver la PIRE, il faut alors ajouter les 2,15 dB du dipôle :

$P_{\textrm{PIRE}} = P_{\textrm{émetteur}} \cdot 10^{\frac{g_d - a + 2{,}15}{10}}$

En facteur, 2,15 dB correspondent à 1,64. D'où le lien entre les deux puissances rayonnées :

$P_{\textrm{PIRE}} = 1{,}64 \cdot P_{\textrm{PAR}}$

---

Dans les deux questions suivantes, l'antenne *est* un dipôle : son gain est de 2,15 dBi.

[question:EG506]

[question:EG507]

---

Ici, le gain est donné *par rapport au dipôle*. Additionnez les décibels, sans oublier les 2,15 dB.

[question:EG508]

[question:EG509]

Une antenne qui a 0 dB de gain par rapport au dipôle rayonne comme un dipôle.

[question:EG510]

---

On peut aussi faire le calcul dans l'autre sens. Dans la bande des 60 m, la limite française est de 15 W de PIRE. Quelle puissance peut-on envoyer dans un dipôle demi-onde, en négligeant les pertes du câble ?

On divise la PIRE par le facteur de gain du dipôle :

$P = \frac{15\,\textrm{W}}{1{,}64} \approx 9{,}1\,\textrm{W}$

Avec 9 W au plus à l'antenne, on reste sous la limite. Si le câble perd un peu de puissance, l'émetteur peut fournir un peu plus.
'''

LECONS = {
    'polarisation': {
        'niveau': 'N', 'duree': 3,
        'titre': 'La polarisation',
        'objectif': "Reconnaître une antenne à polarisation verticale ou "
                    "horizontale.",
        'etapes': ['Verticale ou horizontale', 'La même des deux côtés'],
        'couper': ['En trafic sur VHF, UHF'],
        'remplacer': [
            ["(figure [ref:n_vpol_antenne])", "(première figure)"],
            ["(figure [ref:n_hpol_antenne])", "(deuxième figure)"],
            [" Les détails sont traités dans les cours pour les classes E et "
             "A.", ""],
            ["— p. ex. une station en horizontal, l'autre en vertical —, la "
             "liaison", "(par exemple une station en horizontal, l'autre en "
             "vertical), la liaison"],
        ],
        'corriges': {
            'NB304': "Retenez horizontale, verticale, circulaire gauche et "
                     "circulaire droite. Il faut la même polarisation des "
                     "deux côtés.",
        },
        'figures': {
            '51': "Une antenne Yagi-Uda sur un pylône. Tous ses éléments sont "
                  "verticaux.",
            '326': "Une antenne Yagi-Uda sur un pylône. Tous ses éléments "
                   "sont horizontaux.",
        },
        'essentiel': [
            "La polarisation se lit en général sur la direction des éléments "
            "de l'antenne.",
            "Il existe des polarisations horizontale, verticale, circulaire "
            "gauche et circulaire droite.",
            "Les deux stations doivent employer la même.",
        ],
    },
    'polarisation_2': {
        'niveau': 'E', 'duree': 8,
        'titre': 'Polarisation et champ électrique',
        'objectif': "Trouver la polarisation d'une onde à partir de son champ "
                    "électrique.",
        'etapes': ["Lire la polarisation d'une antenne",
                   'Le champ électrique décide', 'Une onde horizontale',
                   'Une onde verticale', 'La polarisation circulaire'],
        'retirer': [
            ["Dans la classe N, nous avons appris qu'une antenne",
             "[question:EB309]",
             "Une antenne peut être polarisée verticalement ou "
             "horizontalement. Pour la plupart des antennes, on le reconnaît "
             "à ses éléments : ils sont perpendiculaires au sol "
             "(verticalement) ou parallèles au sol (horizontalement).\n\n"],
            ["<indepth>\nLa règle mnémotechnique", "[question:EG222]",
             BOUCLES + "\n\n"],
        ],
        'remplacer': [
            ["Le vecteur de Poynting qui apparaît ici est un vecteur",
             "Le vecteur de Poynting cité dans la question est un vecteur"],
            ["alimentés en phase, la composante", "alimentés en phase, la "
             "composante"],
        ],
        'corriges_suivants': ['EB309', 'EB310', 'EB306', 'EB307'],
        'corriges': {
            'EG222': "On regarde le champ électrique, par rapport à la "
                     "surface de la Terre.",
            'EB305': "C'est toujours le champ électrique E qui donne la "
                     "polarisation.",
            'EB308': "Le champ électrique tourne au fil du temps : la "
                     "polarisation est circulaire.",
        },
        'figures': {
            '886': "Le champ électrique E oscille parallèlement au sol, le "
                   "champ magnétique H verticalement. S montre la direction "
                   "de propagation.",
            '936': "Le champ électrique E oscille verticalement, le champ "
                   "magnétique H parallèlement au sol. S montre la direction "
                   "de propagation.",
            '935': CIRCULAIRE_ALT,
        },
        'essentiel': [
            "La polarisation est celle du *champ électrique*, par rapport au "
            "sol.",
            "Champ E parallèle au sol : horizontale. Perpendiculaire : "
            "verticale.",
            "Champ E qui tourne : circulaire.",
        ],
    },
    'polarisation_3': {
        'niveau': 'A', 'duree': 2,
        'titre': 'Quelle polarisation choisir',
        'objectif': "Savoir où l'on emploie la polarisation circulaire.",
        'etapes': ['Selon la bande'],
        'remplacer': [["s'avère plutôt peu pratique", "est peu pratique"]],
        'corriges': {
            'AG201': "Une antenne décamétrique à polarisation circulaire "
                     "serait trop encombrante.",
        },
        'figures': {'935': CIRCULAIRE_ALT},
        'essentiel': [
            "Ondes décamétriques : horizontale ou verticale.",
            "Circulaire : à partir de la VHF, surtout avec les satellites.",
        ],
    },
    'antennengewinn': {
        'niveau': 'E', 'duree': 7,
        'titre': "Le gain d'une antenne",
        'objectif': "Passer d'un gain en dBd à un gain en dBi.",
        'etapes': ['Une antenne de référence', 'Le gain du dipôle',
                   'De dBd à dBi'],
        'couper': ['Même un simple dipôle demi-onde',
                   'Comparons encore une fois'],
        'remplacer': [
            ["Dans le chapitre sur le décibel, il a déjà été évoqué que les "
             "suffixes $\\unit{\\dBd}$ et $\\unit{\\dBi}$ sont utilisés dans "
             "l'indication des gains d'antenne. Dans ce cas,",
             "Les gains d'antenne s'indiquent avec les suffixes "
             "$\\unit{\\dBd}$ et $\\unit{\\dBi}$. Dans ce cas,"],
            ["[question:EG220]", "[question:R3-030]\n\n[question:EG220]\n\n"
             "[question:R3-020]"],
            ["le $\\text{d}$ signifiant dipôle", "le « d » signifiant "
             "dipôle"],
            ["Cela figure aussi dans le recueil de formules :",
             "En formule :"],
            ["$g_i = g_d + \\qty{2,15}{\\dB}$",
             "$g_i = g_d + 2{,}15\\,\\textrm{dB}$"],
            ["[question:EG221]", "[question:EG221]\n\n[question:R3-021]"],
        ],
        'corriges': {
            'EG220': "Le « i » de dBi est celui d'« isotrope ».",
            'EG221': "De dBd à dBi, on ajoute 2,15 : 5 + 2,15 = 7,15 dBi.",
        },
        'figures': {'751': ISOTROPE_ALT},
        'essentiel': [
            "dBi : par rapport au radiateur isotrope, qui est théorique.",
            "dBd : par rapport au dipôle demi-onde.",
            "Gain en dBi = gain en dBd + 2,15.",
        ],
    },
    'halbwertsbreite': {
        'niveau': 'A', 'duree': 7,
        'titre': "L'angle d'ouverture",
        'objectif': "Lire la largeur à mi-puissance sur un diagramme.",
        'etapes': ['Plus de gain, moins de largeur',
                   'La largeur à mi-puissance', 'La lire sur un diagramme'],
        'couper': ["Par *angle d'ouverture*"],
        'remplacer': [
            ["En vertu de la conservation de l'énergie : plus le gain",
             "Une antenne ne crée pas d'énergie. Plus le gain"],
            ["direction principale de rayonnement.\n\nPar",
             "direction principale de rayonnement.\n\n[question:R3-015]\n\n"
             "Par"],
            ["[question:AG219]\n[question:AG220]\n[question:AG221]",
             "[question:AG219]\n\n---\n\nSur le diagramme, l'échelle donne "
             "l'intensité de champ relative : 1 au maximum. La limite est "
             "donc à 0,707. On trace un arc de cercle à cette valeur. Il "
             "coupe le lobe en deux points. L'angle entre ces deux points, vu "
             "de l'antenne, est la largeur à mi-puissance.\n\n"
             "[question:AG220]\n\n[question:AG221]"],
        ],
        'corriges': {
            'AG219': "La moitié de la puissance correspond à 0,707 fois "
                     "l'intensité de champ. Attention : « la moitié de "
                     "l'intensité de champ » serait un quart de la puissance.",
            'AG220': "Le point c est à 0,7 environ sur l'échelle.",
            'AG221': "À 0,7, le cercle coupe le lobe à environ 27° de chaque "
                     "côté de l'axe. L'angle total est donc d'environ 55°. "
                     "Le piège : 27° n'est que la moitié.",
        },
        'figures': {
            '266': "Diagramme d'une antenne directive avec un grand lobe vers "
                   "la droite. L'échelle va jusqu'à 1. Les points a, b, c et "
                   "d y sont marqués, de 1 à 0,5. Des angles sont indiqués de "
                   "320° à 40°.",
        },
        'essentiel': [
            "Plus de gain : un lobe plus étroit.",
            "Largeur à mi-puissance : là où le gain baisse de 3 dB au plus.",
            "Cela fait la moitié de la puissance, ou 0,707 fois l'intensité "
            "de champ.",
        ],
    },
    'vor_rueck_verhaeltnis': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Le rapport avant/arrière',
        'objectif': "Calculer un rapport avant/arrière en décibels.",
        'etapes': ["Vers l'avant et vers l'arrière",
                   'En décibels, avec des puissances',
                   'En décibels, avec des champs'],
        'couper': ['Le rapport avant/arrière est souvent'],
        'remplacer': [
            ["Pour résoudre les questions suivantes, nous pouvons utiliser "
             "les formules connues du recueil de formules.",
             "Avec des puissances, on calcule :\n\n"
             "$g = 10 \\cdot \\log_{10}\\left(\\frac{P_{\\textrm{V}}}"
             "{P_{\\textrm{R}}}\\right)$"],
            ["[question:AG216]\n[question:AG218]",
             "[question:AG216]\n\n---\n\nUn mesureur de champ donne des "
             "intensités de champ, en V/m. La puissance varie comme le carré "
             "du champ. Il faut alors multiplier le logarithme par *20* :\n\n"
             "$g = 20 \\cdot \\log_{10}\\left(\\frac{E_1}{E_2}\\right)$\n\n"
             "[question:AG218]"],
            ["comme le rapport de $P_\\mathrm{V}$ à $P_\\mathrm{D}$.",
             "comme le rapport de $P_\\mathrm{V}$ à $P_\\mathrm{D}$. Sur les "
             "figures, V désigne l'avant (*vorwärts* en allemand), R "
             "l'arrière (*rückwärts*) et D le dipôle."],
        ],
        'corriges': {
            'AG214': "L'avant ($P_{\\textrm{V}}$) comparé à l'arrière "
                     "($P_{\\textrm{R}}$), pour la même antenne.",
            'AG213': "L'avant de l'antenne directive ($P_{\\textrm{V}}$) "
                     "comparé au dipôle ($P_{\\textrm{D}}$).",
            'AG217': "L'avant est en b : 15 W / 0,6 W = 25. En décibels : "
                     "10 · log(25) ≈ 14 dB. Le piège : 25 est un facteur, "
                     "pas des décibels.",
            'AG215': "Vers l'arrière, il reste 10 − 20 = −10 dB, soit un "
                     "dixième de la puissance : 100 W / 10 = 10 W.",
            'AG216': "Vers l'arrière, il reste 15 − 25 = −10 dB, soit un "
                     "dixième de la puissance : 6 W / 10 = 0,6 W.",
            'AG218': "Gain : 20 · log(300 / 128) ≈ 7,4 dBd. Rapport "
                     "avant/arrière : 20 · log(300 / 20) ≈ 23,5 dB.",
        },
        'figures': {
            '1106': "Deux diagrammes superposés. Celui du dipôle : deux "
                    "cercles de largeur PD. Celui de l'antenne directive : un "
                    "grand lobe vers l'avant, PV, et un petit vers l'arrière, "
                    "PR.",
        },
        'essentiel': [
            "Rapport avant/arrière : puissance vers l'avant sur puissance "
            "vers l'arrière.",
            "Avec des puissances : 10 · log. Avec des champs : 20 · log.",
            "Vers l'arrière, le gain est le gain avant moins ce rapport.",
        ],
    },
    'effektive_strahlungsleistung_erp_1': {
        'niveau': 'N', 'duree': 6,
        'titre': 'La puissance apparente rayonnée (PAR)',
        'objectif': "Calculer la PAR et savoir à quoi elle sert en France.",
        'etapes': ['La direction principale', 'Le facteur de gain',
                   'La PAR', 'La déclaration en France'],
        'retirer': [
            ["Au début de ce chapitre, nous avons étudié",
             "Le dipôle demi-onde rayonne",
             "Le dipôle est la forme fondamentale de toutes les antennes. "],
            ["Les valeurs limites imposées", "C'est pourquoi la direction",
             "Les limites qui protègent les personnes des champs "
             "électromagnétiques doivent être respectées dans chaque "
             "direction. Si elles le sont, à une certaine distance, dans la "
             "direction où l'antenne rayonne le plus fort, elles le seront "
             "aussi partout ailleurs à la même distance. "],
            ["<indepth>", "---\n\nPour indiquer combien",
             "<indepth>\nAu lieu du facteur de gain, on indique souvent le "
             "gain en décibels. Un facteur de 2 correspond à 3 dB.\n"
             "</indepth>\n\n"],
            ["<france>", "",
             "---\n\nLa PAR a une grande importance en France. C'est elle qui "
             "fixe le *seuil de déclaration* des stations : au-delà de 5 W de "
             "PAR, une station doit être déclarée à l'ANFR.\n\n"
             "Un radioamateur doit donc savoir calculer sa PAR. Ce n'est pas "
             "pour vérifier un droit d'émettre, mais pour savoir s'il doit "
             "faire cette déclaration.\n\n[question:R8-021]\n"],
        ],
        'remplacer': [
            ["le plus souvent abrégée ERP (de l'anglais « effective radiated "
             "power »)", "abrégée *PAR*. En anglais, on dit ERP, pour "
             "« effective radiated power »"],
            ["est de $\\qty{10}{\\watt}$ ERP.", "est de $\\qty{10}{\\watt}$ "
             "PAR."],
            ["la puissance apparente rayonnée (ERP) ainsi", "la PAR ainsi"],
            ["Si l'on injecte p. ex.", "Si l'on injecte par exemple"],
            ["$\\qty{1000}{\\watt}$ ERP ou plus !", "$\\qty{1000}{\\watt}$ "
             "PAR ou plus !"],
        ],
        'corriges': {
            'NG401': "La PAR se rapporte au dipôle demi-onde. La PIRE, elle, "
                     "se rapporte à l'antenne isotrope.",
        },
        'figures': {},
        'essentiel': [
            "PAR = puissance reçue par l'antenne × facteur de gain par "
            "rapport au dipôle demi-onde.",
            "On la calcule dans la direction principale de rayonnement.",
            "Au-delà de 5 W de PAR, la station doit être déclarée à l'ANFR.",
        ],
    },
    'aequivalente_isotrope_strahlungsleistung_eirp_1': {
        'niveau': 'N', 'duree': 6,
        'titre': 'La puissance isotrope (PIRE)',
        'objectif': "Distinguer la PIRE de la PAR.",
        'etapes': ["L'antenne isotrope", 'Le calcul de la PIRE',
                   'Les limites en France'],
        'retirer': [
            ["<france>", "",
             "---\n\nEn France, la limite de puissance porte presque toujours "
             "sur la *puissance en crête à la sortie de l'émetteur*. Le gain "
             "de l'antenne n'entre pas dans le calcul.\n\n"
             "[question:R7-023]\n\nTrois bandes font exception. La limite y "
             "est une PIRE, et le gain de l'antenne compte donc "
             "directement :\n\n"
             "| l: Bande | r: PIRE maximale |\n"
             "| 135,7 à 137,8 kHz | 1 W |\n"
             "| 472 à 479 kHz | 1 W |\n"
             "| 5 351,5 à 5 366,5 kHz | 15 W |\n"
             "[table:limites_pire:Les trois bandes limitées en PIRE]\n\n"
             "[question:R7-024]\n\n[question:R7-025]\n"],
        ],
        'remplacer': [
            ["n'existe qu'en théorie. Elle est infiniment petite — plus "
             "petite qu'une tête d'épingle.",
             "n'existe qu'en théorie. Elle est infiniment petite, plus petite "
             "qu'une tête d'épingle."],
            ["Elle s'abrège EIRP, d'après l'anglais « equivalent isotropic "
             "radiated power » (en français, on trouve aussi PIRE).",
             "Elle s'abrège *PIRE*. En anglais, on dit EIRP, pour "
             "« equivalent isotropic radiated power »."],
            ["Le calcul de l'EIRP suit le même principe que celui de l'ERP :",
             "Le calcul de la PIRE suit le même principe que celui de la "
             "PAR :"],
            ["est de $\\qty{15}{\\watt}$ EIRP.",
             "est de $\\qty{15}{\\watt}$ PIRE."],
            ["a d'ailleurs un facteur de gain", "a un facteur de gain"],
        ],
        'corriges': {
            'NG402': "Le « I » de PIRE est celui d'« isotrope ».",
        },
        'figures': {'751': ISOTROPE_ALT},
        'essentiel': [
            "PIRE : puissance rayonnée, rapportée à l'antenne isotrope.",
            "Par rapport à l'isotrope, le dipôle demi-onde a un facteur de "
            "gain de 1,64.",
            "En France, trois bandes sont limitées en PIRE. Ailleurs, la "
            "limite porte sur la puissance de crête de l'émetteur.",
        ],
    },
    'aequivalente_isotrope_strahlungsleistung_eirp_2': {
        'niveau': 'E', 'duree': 11,
        'titre': 'Calculer une PIRE',
        'objectif': "Calculer une PIRE à partir d'un gain en dBi.",
        'etapes': ['Retirer les pertes, ajouter le gain',
                   'Additionner les décibels', 'La formule et le calcul de '
                   'tête', 'À vous de calculer'],
        'texte': PIRE_CALCUL,
        'corriges': {
            'EG501': "Puissance reçue par l'antenne, multipliée par le gain "
                     "rapporté au radiateur isotrope.",
            'EG502': "On soustrait les pertes, puis on multiplie par le "
                     "facteur de gain.",
            'EG503': "26 dB = 20 dB + 6 dB, soit un facteur 100 × 4 = 400. "
                     "250 mW × 400 = 100 W.",
            'EG504': "36 dB = 10 + 20 + 6, soit un facteur 10 × 100 × 4 = "
                     "4 000. 5 W × 4 000 = 20 000 W.",
            'EG505': "11 dB − 1 dB = 10 dB, soit un facteur 10. "
                     "100 W × 10 = 1 000 W.",
        },
        'figures': {
            '439': "Un émetteur, un câble qui atténue de 2 dB, un "
                   "amplificateur de 6 dB, un deuxième câble qui atténue de "
                   "3 dB, puis une antenne de 2 dB de gain.",
        },
        'essentiel': [
            "PIRE = (puissance de l'émetteur − pertes) × facteur de gain "
            "isotrope.",
            "En décibels, on ajoute les gains et on retire les atténuations.",
            "Repères : 3 dB = × 2, 6 dB = × 4, 10 dB = × 10, 20 dB = × 100.",
        ],
    },
    'eirp_dipole': {
        'niveau': 'E', 'duree': 10,
        'section': 'aequivalente_isotrope_strahlungsleistung_eirp_2',
        'titre': 'PIRE et gain par rapport au dipôle',
        'objectif': "Calculer une PIRE à partir d'un gain donné par rapport "
                    "au dipôle.",
        'etapes': ['Ajouter 2,15 dB', "L'antenne est un dipôle",
                   "L'antenne est directive", 'Respecter une limite'],
        'texte': PIRE_DIPOLE,
        'corriges': {
            'EG506': "Le gain du dipôle (2,15 dBi) compense exactement les "
                     "pertes du câble (2,15 dB). La PIRE reste de 75 W.",
            'EG507': "Le câble retire 10 dB : il reste 10 W à l'antenne. Le "
                     "dipôle multiplie par 1,64 : 16,4 W.",
            'EG508': "−2 + 5 + 2,15 = 3 + 2,15 dB. "
                     "5 W × 2 × 1,64 = 16,4 W.",
            'EG509': "−1 + 11 + 2,15 = 10 + 2,15 dB. "
                     "0,6 W × 10 × 1,64 ≈ 9,8 W.",
            'EG510': "−1,5 + 0 + 2,15 = 0,65 dB. C'est moins que 1 dB, donc "
                     "moins d'un facteur 1,26 : entre 8,5 W et 10,7 W. Seule "
                     "la réponse 9,9 W convient.",
        },
        'figures': {},
        'essentiel': [
            "Gain donné par rapport au dipôle : ajoutez 2,15 dB pour trouver "
            "la PIRE.",
            "PIRE = 1,64 × PAR.",
        ],
    },
    'effektive_strahlungsleistung_erp_2': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Calculer une PAR',
        'objectif': "Calculer une PAR à partir de la puissance de l'émetteur.",
        'etapes': ['La puissance et le gain', "La puissance à l'antenne",
                   'Le calcul complet'],
        'couper': ["La puissance au point d'alimentation",
                   'Pour la question suivante, il faut'],
        'retirer': [
            ["Dans la classe N, nous avons déjà rencontré",
             "Pour le calcul, seule compte",
             "La *puissance apparente rayonnée* (PAR) ne se rapporte pas au "
             "radiateur isotrope, comme la PIRE, mais à un dipôle "
             "demi-onde. "],
            ["Une indication sur la bonne solution", "Un dipôle demi-onde "
             "pour cette fréquence",
             "La question suivante porte sur la bande des 630 m. "],
            ["Pour résoudre cette question, on peut", "", "[question:R3-022]"
             "\n"],
        ],
        'remplacer': [
            ["$P_\\mathrm{ERP}=P_\\mathrm{Ant}\\cdot G_\\mathrm{d}$",
             "$P_{\\textrm{PAR}} = P_{\\textrm{Ant}} \\cdot G_{\\textrm{d}}$"],
            ["$P_\\mathrm{Ant}=D\\cdot P_\\mathrm{TX}$",
             "$P_{\\textrm{Ant}} = D \\cdot P_{\\textrm{émetteur}}$"],
            ["pour calculer l'ERP", "pour calculer la PAR"],
            [" ($G_\\mathrm{Antenne}$)", ""],
            ["Comme c'est l'ERP qui doit être calculée",
             "Comme c'est la PAR qui doit être calculée"],
            ["Essaie maintenant de résoudre la question suivante.", ""],
        ],
        'corriges': {
            'AG501': "La PAR se rapporte au dipôle demi-onde. Avec le "
                     "radiateur isotrope, ce serait la PIRE.",
            'AK104': "On retire les pertes du câble, sous la forme d'un "
                     "facteur D inférieur à 1.",
            'AG502': "On soustrait les pertes, puis on multiplie par le "
                     "facteur de gain. La référence est le dipôle demi-onde.",
            'AG503': "−20 dB correspondent à un facteur 0,01 : "
                     "50 W × 0,01 = 0,5 W.",
        },
        'figures': {},
        'essentiel': [
            "PAR = puissance à l'antenne × facteur de gain par rapport au "
            "dipôle.",
            "La puissance à l'antenne est celle de l'émetteur, moins les "
            "pertes du câble.",
            "−10 dB : facteur 0,1. −20 dB : facteur 0,01.",
        ],
    },
    'nahfeld': {
        'niveau': 'A', 'duree': 10,
        'titre': 'Champ proche et champ lointain',
        'objectif': "Distinguer les trois zones autour d'une antenne.",
        'etapes': ["Trois zones autour de l'antenne",
                   'Le champ proche réactif', 'Plus loin de l\'antenne',
                   "L'impédance d'onde"],
        'couper': ["Dans le *champ proche rayonnant*"],
        'retirer': [
            ["<tip>", "[picture:1113", ""],
            ["Selon la définition de la Bundesnetzagentur", "$d \\le",
             "Le champ proche réactif s'étend, selon la définition retenue "
             "ici, jusqu'à une distance de\n\n"],
            ["Si l'on observe l'évolution", "Dans le champ proche réactif en "
             "particulier",
             "La figure [ref:a_dipol_feld_e_h] montre les deux champs d'une "
             "petite antenne dipôle. Tout près de l'antenne, le champ "
             "électrique domine nettement. Plus loin, les deux courbes se "
             "rejoignent. Pour une petite boucle magnétique, c'est exactement "
             "l'inverse : le champ magnétique domine près de l'antenne.\n\n"
             "[picture:1114:a_dipol_feld_e_h:Champs électrique et magnétique "
             "autour d'un petit dipôle. Chaque graduation vaut dix fois la "
             "précédente.]\n\n"],
            ["Cette valeur est à retenir", "Résumons", ""],
        ],
        'remplacer': [
            ["selon la Bundesnetzagentur (BNetzA).]",
             "(dessin sans échelle)]"],
            ["présentent entre elles aucune relation de phase constante. Ce "
             "que cela signifie exactement est expliqué plus en détail dans "
             "l'approfondissement ci-contre.",
             "présentent entre elles aucune relation de phase constante. On "
             "ne peut donc pas déduire simplement l'une de l'autre."],
            ["restituée à l'antenne avec un déphasage — ce va-et-vient",
             "restituée à l'antenne avec un déphasage. Ce va-et-vient"],
            [" Nous y reviendrons plus en détail.", ""],
            ["$\\frac{\\lambda}{2\\pi} < d < 4\\cdot\\lambda$",
             "$\\frac{\\lambda}{2\\pi} < d < 4\\,\\lambda$"],
            ["$d \\ge 4\\cdot\\lambda$", "$d \\ge 4\\,\\lambda$"],
            ["une distance d'environ $4\\cdot\\lambda$",
             "une distance d'environ $4\\,\\lambda$"],
            ["\\qty{120\\pi}{\\ohm}", "120\\pi\\,\\Omega"],
            [" (échelle logarithmique).]",
             ". Chaque graduation vaut dix fois la précédente.]"],
        ],
        'corriges': {
            'AK101': "Près de l'antenne, E et H n'ont pas de relation de "
                     "phase constante. Connaître l'un ne donne pas l'autre.",
            'AK102': "Le rapport de E à H est l'impédance d'onde. Dans "
                     "l'espace libre, elle vaut environ 377 Ω.",
        },
        'figures': {
            '1113': "À partir de l'antenne : champ proche réactif jusqu'à "
                    "λ/2π, champ proche rayonnant de λ/2π à 4 λ, puis champ "
                    "lointain.",
            '1114': "Deux courbes en fonction de la distance. Jusqu'à λ/2π, "
                    "le champ électrique, en 1/d³, est au-dessus du champ "
                    "magnétique, en 1/d². Ensuite les courbes se confondent "
                    "et descendent en 1/d.",
            '1116': "Impédance d'onde en fonction de la distance. Près de "
                    "l'antenne, elle est très grande pour un dipôle et très "
                    "petite pour une boucle magnétique. Au loin, les deux "
                    "courbes se rejoignent à 377 Ω.",
        },
        'essentiel': [
            "Champ proche réactif : jusqu'à λ/2π. Champ lointain : à partir "
            "de 4 λ environ.",
            "Dans le champ proche réactif, E et H n'ont pas de relation de "
            "phase constante.",
            "Dans le champ lointain, le rapport de E à H est constant, "
            "environ 377 Ω. Les deux champs diminuent en 1/d.",
        ],
    },
}
