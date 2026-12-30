"""Chapitre « Diodes et transistors » (voir lecons.py)."""

LECONS = {
    'halbleiter_2': {
        'niveau': 'A', 'duree': 10,
        'titre': 'La jonction PN',
        'objectif': "Comprendre le dopage et ce qui se passe à l'intérieur "
                    "d'une diode.",
        'etapes': ['La bande interdite', 'Le dopage N', 'Le dopage P',
                   'La jonction PN', 'Dans le sens direct',
                   'Dans le sens inverse'],
        'partout': [["opage n", "opage N"], ["opage p", "opage P"],
                    ["dopée n", "dopée N"], ["dopée p", "dopée P"],
                    ["dopées p et dopées n", "dopées P et dopées N"]],
        'remplacer': [
            ["\n\n---\n\nIl existe une *bande interdite* (Energiebandlücke), qui",
             " une *bande interdite* et la possibilité d'être *dopés*.\n\n"
             "La *bande interdite*"],
            ["\nL'énergie de la bande interdite est déterminée",
             "\n<indepth>\nL'énergie de la bande interdite est déterminée"],
            ["Comparé au Si, le Ge a une énergie de bande interdite nettement "
             "plus petite, le GaAs et l'InP une un peu plus grande et le GaN "
             "une beaucoup plus grande.\n",
             "Celle du germanium est plus petite que celle du silicium. Celles "
             "de l'arséniure de gallium et du phosphure d'indium sont un peu "
             "plus grandes, celle du nitrure de gallium beaucoup plus "
             "grande.\n</indepth>\n"],
            [" (Verarmungszone)", ""],
            [" (Sperrschicht)", ""],
            ["à l'échantillon semi-conducteur", "au semi-conducteur"],
            [" — ils se situent dans", ". Ils se situent dans"],
            ["Ainsi, l'arsenic (As) a, comparé", "Ainsi, l'arsenic (As) ou le "
             "phosphore (P) a, comparé"],
            ["un électron de moins dans la couche électronique externe ?",
             "un électron de moins dans la couche électronique externe, comme "
             "le bore (B) ?"],
            ["[picture:957:a_pn_uebergang_mit_spannung:Jonction PN avec tension "
             "externe]",
             "[picture:957:a_pn_inverse:La même jonction, tension inversée]"],
            ["[picture:956:a_pn_uebergang_mit_spannung:Jonction PN avec tension "
             "externe]",
             "[picture:956:a_pn_direct:Jonction PN dans le sens direct]"],
            ["L'électrode positive attire des électrons par-dessus la zone "
             "d'appauvrissement, et l'électrode négative des trous.",
             "Les électrons traversent alors la jonction vers l'électrode "
             "positive, et les trous vers l'électrode négative."],
        ],
        'corriges': {
            'AB104': "Un semi-conducteur pur isole bien à basse température. "
                     "Il conduit de mieux en mieux quand la température monte.",
            'AB106': "Dopage N comme « négatif » : un excès d'électrons.",
            'AB107': "Dopage P comme « positif » : un excès de trous.",
            'AB108': "Ce sont les électrons qui migrent, de N vers P. Ils "
                     "laissent derrière eux une couche sans charges libres, "
                     "donc isolante.",
            'AC402': "Les électrons vont de la zone N, où ils sont en excès, "
                     "vers la zone P. Le courant conventionnel va en sens "
                     "contraire.",
            'AB109': "L'anode est à 0 V et la cathode à +5 V : la diode est en "
                     "sens inverse. La zone d'appauvrissement s'élargit.",
        },
        'figures': {
            '854': "Réseau régulier d'atomes de silicium, reliés entre eux par "
                   "leurs électrons externes.",
            '855': "Le même réseau, où un atome de phosphore (P) apporte un électron de plus.",
            '856': "Le même réseau, où un atome de bore (B) laisse une place vide : un "
                   "trou.",
            '857': "Zone P à gauche avec des trous, zone N à droite avec des "
                   "électrons. Entre les deux, une zone grise sans charges "
                   "libres. Dessous, le symbole de la diode.",
            '956': "Pôle plus relié à la zone P, pôle moins à la zone N. La "
                   "zone d'appauvrissement a disparu et un courant circule.",
            '957': "Pôle plus relié à la zone N. La zone d'appauvrissement "
                   "occupe presque tout le cristal, aucun courant ne circule.",
        },
        'essentiel': [
            'Dopage N : excès d\'électrons. Dopage P : excès de trous.',
            'À la jonction se forme une zone sans charges libres, isolante.',
            'Sens direct, plus sur P : la zone disparaît, le courant passe.',
            'Sens inverse, plus sur N : la zone s\'élargit, le courant est '
            'bloqué.',
        ],
    },
    'diode_1': {
        'niveau': 'E', 'duree': 16,
        'titre': 'La diode et ses variantes',
        'objectif': "Savoir quand une diode conduit, calculer la résistance "
                    "d'une LED et utiliser une diode Zener.",
        'etapes': ['Un seul sens', 'La tension de seuil',
                   'Reconnaître les courbes', 'Alimenter une LED',
                   'Le claquage inverse', 'La diode Zener',
                   'La diode Schottky', 'En résumé'],
        'sans_separateurs': True,
        'retirer': [
            ["La fonction de base de la diode", "$U_d = U_a",
             "Une diode ne laisse passer le courant que dans un seul sens, de "
             "l'*anode* vers la *cathode*. Il faut pour cela que la tension "
             "appliquée à l'anode ($U_a$) soit supérieure à la tension à la "
             "cathode ($U_k$), cf. figure [ref:e_diode_u_i].\n\n"
             "[picture:859:e_diode_u_i:Tensions et courant sur une diode avec "
             "résistance série]\n\n"
             "Mathématiquement, nous pouvons écrire cette condition ainsi :\n\n"],
            ["Toutefois, si $U_d$ n'est", "Comme repères pour la tension",
             r"""Dans l'autre sens, la diode est *bloquée* : seul un très faible courant la traverse. Elle se comporte alors comme une très grande résistance.

[question:EC501]
[question:T5-002]

Si $U_d$ n'est que très légèrement supérieure à 0, aucun courant notable ne circule encore. La figure [ref:e_diode_kennlinie_iu] montre que le courant croît fortement à partir d'une certaine tension. C'est la *tension de seuil* $U_{th}$.

[picture:861:e_diode_kennlinie_iu:Caractéristique d'une diode]

<indepth>
La caractéristique d'une diode est exponentielle. Le courant vaut en effet :

$I_d = I_S \left(e^{\frac{U_d}{U_T}}-1\right)$

$e$ est le nombre d'Euler ($e\approx 2,718$), $U_T$ une constante qui vaut environ $\qty{26}{\milli\volt}$ à température ambiante.

$I_S$ est le *courant de saturation inverse*, c'est-à-dire le très faible courant qui circule dans la diode sous des tensions négatives. Il dépend surtout du matériau semi-conducteur : plus la bande interdite est large, plus $I_S$ est petit et plus la tension de seuil est élevée.
</indepth>

"""],
            ["Comme repères pour la tension", "Les *diodes électro",
             "Comme repères, nous pouvons retenir 0,2 à 0,4 V pour le germanium "
             "(Ge) et 0,6 à 0,8 V pour le silicium (Si).\n\n"
             "[question:EC513]\n[question:EC510]\n[question:EC509]\n"
             "[question:EC511]\n[question:EC512]\n[question:EC503]\n"
             "[question:T5-003]\n\n"],
            ["Les différentes caractéristiques sont représentées", "[question:EC506]",
             "Les différentes caractéristiques sont représentées sur la figure "
             "[ref:e_diode_kennlinien].\n\n"
             "[picture:858:e_diode_kennlinien:Caractéristiques de différentes "
             "diodes]\n\n"],
            ["Dans notre modèle simple", "À un certain point",
             "Sous une tension inverse modérée, la diode ne laisse passer qu'un "
             "courant infime. Cela n'est toutefois pas vrai pour des tensions "
             "inverses élevées. "],
            ["Résumons :", "Les diodes ne laissent",
             "Résumons.\n\n"],
            ["Par ailleurs, en sens inverse, elles", "[question:EC502]",
             "Par ailleurs, en sens inverse, elles peuvent aussi servir de "
             "capacités commandées en tension : ce sont les *diodes varicap*, "
             "vues à la leçon suivante.\n\n"],
        ],
        'remplacer': [
            [" — pas avec le Si ni le Ge", ", pas avec le silicium ni le "
             "germanium"],
            ["[question:EC508]", "[question:EC508]\n[question:EC505]"],
            ["[question:EC504]\n[question:EC505]", "[question:EC504]"],
            ["zone de déplétion entre le n et le p", "zone isolante entre N "
             "et P"],
            [r"prolongement supplémentaire à $\qty{90}{\degree}$",
             "petit trait supplémentaire à angle droit"],
            ["[question:EC516]", "[question:EC516]\n[question:T5-007]"],
            ["[question:EC522]", "[question:EC522]\n[question:T5-008]\n"
             "[question:T5-009]"],
            ["\nLes diodes métal", "\n<indepth>\nLes diodes métal"],
            ["expliquer son observation.\n",
             "expliquer son observation.\n</indepth>\n"],
            ["Sa tension de seuil est environ deux fois plus faible",
             "Sur les courbes vues plus haut, c'est la première à conduire. Sa "
             "tension de seuil est environ deux fois plus faible"],
            ["[question:EC519]", "[question:EC519]\n[question:T5-004]"],
            [" ($U_d < U_z$)", ""],
        ],
        'couper': ["Si $U_d$ n'est que", "Les *diodes électroluminescentes*",
                   "Comme les LED fonctionnent", "Sous une tension inverse mod",
                   "Le symbole d'une diode Zener", "Les diodes traitées",
                   "Résumons."],
        'corriges': {
            'EC501': "En sens inverse, presque aucun courant ne passe : la "
                     "résistance est élevée.",
            'EC513': "5,7 − 5,0 = 0,7 V, avec le plus sur l'anode : la diode au "
                     "silicium conduit.",
            'EC510': "Le triangle part de l'anode, le trait est la cathode. "
                     "L'anode est à 0,3 V, la cathode à −0,4 V : la différence "
                     "est de 0,7 V dans le bon sens.",
            'EC509': "L'anode est à 1,3 V, la cathode à 0,6 V : la différence "
                     "est de 0,7 V dans le bon sens.",
            'EC511': "Anode : −1,3 V. Cathode : −2,0 V. L'anode est plus "
                     "positive de 0,7 V.",
            'EC512': "Anode : −3,0 V. Cathode : −3,7 V. L'anode est plus "
                     "positive de 0,7 V.",
            'EC506': "Son seuil est le deuxième, vers 0,3 V : c'est le "
                     "germanium.",
            'EC507': "Son seuil est vers 0,6 V : c'est le silicium.",
            'EC508': "Son seuil dépasse 1,5 V : c'est une diode "
                     "électroluminescente.",
            'EC505': "C'est la première à conduire, avec le seuil le plus "
                     "faible : la diode Schottky, que nous verrons plus loin.",
            'EC514': "Les deux petites flèches indiquent que la diode émet de "
                     "la lumière.",
            'EC515': "R = (5,0 − 1,4) / 0,02 = 3,6 / 0,02 = 180 Ω.",
            'EC516': "R = (5,5 − 1,75) / 0,025 = 150 Ω. La puissance vaut "
                     "3,75 × 0,025 ≈ 0,094 W, d'où 0,1 W.",
            'EC517': "Le petit retour au bout du trait de cathode désigne la "
                     "diode Zener.",
            'EC520': "La résistance est en série. La Zener est en parallèle "
                     "avec la sortie, cathode du côté plus.",
            'EC521': "R = (13,8 − 5) / 0,03 = 8,8 / 0,03 ≈ 293 Ω.",
            'EC522': "La résistance est parcourue par les deux courants : "
                     "25 + 20 = 45 mA. R = (13,8 − 4,7) / 0,045 ≈ 202 Ω.",
        },
        'figures': {
            '859': "Une pile alimente une diode et une résistance en série. "
                   "Les flèches montrent les tensions Ua, Ud et Uk et le "
                   "courant Id.",
            '861': "Courbe du courant selon la tension : presque nul à gauche "
                   "et jusqu'au seuil Uth, puis très forte montée.",
            '858': "Quatre courbes de courant. Dans l'ordre des seuils "
                   "croissants : Schottky, germanium, silicium, LED.",
            '862': "Courbe d'une diode Zener : forte montée au-delà du seuil "
                   "Uth et forte descente en dessous de la tension Zener.",
            '860': "Symbole de la diode Zener : une diode dont le trait de "
                   "cathode porte un petit retour à angle droit.",
        },
        'essentiel': [
            'Une diode conduit quand l\'anode dépasse la cathode du seuil : '
            '0,2 à 0,4 V (germanium), 0,6 à 0,8 V (silicium).',
            'Résistance d\'une LED : $R = (U - U_{th}) / I$.',
            'La diode Zener, montée en inverse avec une résistance série, '
            'stabilise une tension.',
            'La diode Schottky a un seuil très faible et commute très vite.',
        ],
    },
    'diode_2': {
        'niveau': 'A', 'duree': 10,
        'titre': 'Varicap, photodiode, optocoupleur',
        'objectif': "Connaître l'effet de la température, l'écrêtage et les "
                    "diodes à usage particulier.",
        'etapes': ['Le sens des électrons', 'L\'effet de la température',
                   'La diode varicap', 'Limiter une tension',
                   'Lumière et courant', 'L\'optocoupleur'],
        'sans_separateurs': True,
        'retirer': [
            ["[question:AC401]", "La diode pn se compose", ""],
            ["Ainsi s'obtient la bonne réponse.", "Ce qui peut", "\n\n"],
            ["[question:AC403]", "Les diodes pn présentent",
             "[question:AC401]\n\n"],
            ["[question:AC404]", "La diode à capacité variable",
             "[question:AC403]\n\n"],
            ["Dans les questions AC405", "Dans ce qui suit sont",
             "[question:AC404]\n[question:T5-005]\n[question:T5-006]\n\n"
             "Deux diodes montées tête-bêche, dites *antiparallèles*, limitent "
             "l'amplitude d'une tension alternative. De tels circuits sont "
             "utilisés par exemple pour protéger les entrées de récepteurs "
             "contre des tensions qui pourraient détruire les transistors "
             "d'entrée.\n\n"
             "Tant que la tension reste inférieure au seuil, aucune diode ne "
             "conduit et le signal passe inchangé. Au-delà du seuil, l'une des "
             "deux conduit, selon le signe de la tension. Le signal est alors "
             "*écrêté* à la valeur du seuil.\n\n"
             "[question:AC405]\n[question:AC406]\n\n"],
            ["[question:AC408]", "Les optocoupleurs", "[question:AC407]\n\n"],
        ],
        'remplacer': [
            ["La diode à capacité variable (cf.", "La *diode à capacité "
             "variable*, ou *varicap* (cf."],
            [r"en règle empirique de $\qty{-2}{\milli\volt\per\kelvin}$ "
             "d'élévation de température",
             "d'environ 2 mV par degré"],
            ["Dans ce qui suit sont décrits des composants",
             "Voici deux composants"],
            [" : la photorésistance et la photodiode.",
             " : la *photorésistance* et la *photodiode*."],
            ["dispose de deux contacts non bloquants. Elle se comporte",
             "se comporte"],
            [" — le courant croît linéairement", " : le courant croît "
             "linéairement"],
            [" — les photons absorbés", " : les photons absorbés"],
            ["Un courant circule même pour $U_D=0$ (un courant de "
             "court-circuit).",
             "Un courant circule donc même sans pile dans le circuit."],
            ["Les optocoupleurs réunissent une diode électroluminescente et une "
             "photodiode dans un même boîtier, le côté entrée (diode "
             "électroluminescente) et le côté sortie (photodiode) étant isolés",
             "Les *optocoupleurs* réunissent une diode électroluminescente et "
             "un récepteur de lumière (photodiode ou phototransistor) dans un "
             "même boîtier. L'entrée et la sortie sont isolées"],
            ["l'un de l'autre", "l'une de l'autre"],
            ["ronflement secteur induit.\n", "ronflement à la fréquence du "
             "secteur.\n"],
            ["[picture:1070:a_optokoppler:Symbole de l'optocoupleur]",
             "[picture:1070:a_optokoppler:Symbole de l'optocoupleur]\n\n"
             "[question:AC408]"],
        ],
        'couper': ["Les diodes pn présentent", "La *diode à capacité",
                   "Deux diodes montées", "Voici deux composants",
                   "Les *optocoupleurs*"],
        'corriges': {
            'AC401': "Les électrons, en excès dans N, vont vers P. Le courant "
                     "conventionnel va de P vers N.",
            'AC404': "Moins de tension inverse, donc une zone isolante plus "
                     "mince : les « armatures » se rapprochent et la capacité "
                     "augmente.",
            'AC405': "Au silicium, le seuil est d'environ 0,6 V. La première "
                     "arche, de 0,5 V, passe inchangée. Les suivantes sont "
                     "écrêtées à ±0,6 V.",
            'AC406': "Au germanium, le seuil n'est que d'environ 0,3 V : toutes "
                     "les arches sont écrêtées.",
            'AC408': "La lumière transmet le signal sans aucune liaison "
                     "électrique entre les deux circuits.",
        },
        'figures': {
            '1068': "Symbole de la varicap : une diode accompagnée d'un petit "
                    "condensateur.",
            '1069': "Symbole de la photodiode : une diode vers laquelle "
                    "pointent deux flèches.",
            '1070': "Dans un même boîtier en pointillé, une LED à gauche "
                    "éclaire un phototransistor à droite, sans fil entre eux.",
        },
        'essentiel': [
            'Quand la température monte, la tension directe d\'une diode '
            'baisse d\'environ 2 mV par degré.',
            'Varicap : la capacité baisse quand la tension inverse augmente.',
            'Deux diodes tête-bêche écrêtent un signal à leur tension de '
            'seuil.',
            'L\'optocoupleur transmet un signal par la lumière et isole deux '
            'circuits.',
        ],
    },
    'transistor_1': {
        'niveau': 'E', 'duree': 14,
        'titre': 'Le transistor bipolaire',
        'objectif': "Reconnaître un transistor NPN ou PNP, savoir quand il "
                    "conduit et calculer ses courants.",
        'etapes': ['Un petit composant', 'NPN ou PNP ?', 'Quand conduit-il ?',
                   'Le gain en courant', 'Trois courants', 'À quoi sert-il ?'],
        'sans_separateurs': True,
        'retirer': [
            [", qui fait aussi très",
             "[question:EC602]", ".\n\n"],
            ["Nous n'aborderons la physique", "Ces porteurs", ""],
            ["[picture:863", "$I_\\mathrm{C} = I_\\mathrm{S}",
             r"""Les courants et tensions sur un transistor NPN sont représentés sur la figure [ref:e_npn_i_u].

[picture:863:e_npn_i_u:Courants et tensions sur un transistor NPN]

Un petit *courant de base* $I_\mathrm{B}$ commande un grand *courant de collecteur* $I_\mathrm{C}$. Dans de larges plages de fonctionnement, leur rapport est constant :

$\frac{I_\mathrm{C}}{I_\mathrm{B}} = B$

$B$ est le *gain en courant*, noté aussi $\beta$ ou $h_\mathrm{FE}$. Il vaut environ 50 à 350 dans les transistors réels.

<indepth>
Physiquement, le courant de collecteur dépend de façon exponentielle de la tension base-émetteur :

"""],
            ["$U_\\mathrm{T}$ vaut environ", "<tip>\nPour la commande",
             r"""$U_\mathrm{T}$ vaut environ $\qty{26}{\milli\volt}$ à température ambiante et $I_\mathrm{S}$ est le courant inverse de saturation, un très faible courant de fuite. Le courant de base suit la même loi, d'où un rapport constant. Il est souvent plus commode de se représenter le transistor comme commandé en courant.
</indepth>

"""],
        ],
        'remplacer': [
            ["Un vieux proverbe", "Un vieux dicton"],
            [" — un composant qui rencontra un grand succès, mais tout de même "
             "assez encombrant et peu performant", ", un composant qui "
             "rencontra un grand succès, mais encombrant et gourmand en énergie"],
            ["dans le transistor bipolaire PNP des électrons déficitaires, "
             "aussi appelés *trous*",
             "dans le transistor bipolaire PNP, ce sont des *trous*"],
            [" — dans le transistor bipolaire NPN", ". Dans le transistor "
             "bipolaire NPN"],
            ["[question:EC608]", "[question:EC608]\n[question:T5-016]"],
            ["sont constitués de deux diodes — la diode émetteur-base et la "
             "diode base-collecteur.\n",
             "contiennent deux jonctions, qui se comportent comme deux diodes : "
             "la diode émetteur-base et la diode base-collecteur.\n\n"],
            ["[question:EC615]", "[question:EC615]\n[question:T5-020]"],
            ["il existe une très vieille analogie faisant", "il existe une "
             "vieille analogie faisant"],
            [" Les plus âgés d'entre nous la connaissent peut-être encore du "
             "« Kleiner Radiomann » des éditions Kosmos…", ""],
            ["actionne la vanne — l'eau", "actionne la vanne : l'eau"],
            ["[question:EC603]", "[question:EC603]\n[question:T5-017]\n"
             "[question:T5-018]"],
            ["$I_E$", r"$I_\mathrm{E}$"],
            ["[question:EC611]", "[question:EC611]\n[question:T5-019]"],
            ["Outre les transistors bipolaires traités ici principalement, il "
             "existe surtout aussi les",
             "Outre les transistors bipolaires, il existe les"],
            [" (source de courant commandée en tension). Sous", ". Sous"],
            [" (de courant) (courant on/off)", ""],
        ],
        'couper': ["La figure [ref:e_npn_pnp_symbol]",
                   "Les transistors bipolaires contiennent",
                   "Les courants et tensions sur",
                   "Le courant d'émetteur", "Outre les transistors"],
        'corriges': {
            'EC605': "Deux traits obliques, dont un avec une flèche : c'est un "
                     "transistor bipolaire.",
            'EC606': "La flèche s'éloigne de la base : NPN.",
            'EC607': "La flèche pointe vers la base : PNP.",
            'EC609': "La flèche est toujours sur l'émetteur, la base arrive "
                     "perpendiculairement au trait. Reste le collecteur.",
            'EC612': "NPN : la base (2,0 V) dépasse l'émetteur (1,4 V) de "
                     "0,6 V, et le collecteur (5,6 V) est plus positif encore.",
            'EC613': "NPN : la base (−5,6 V) dépasse l'émetteur (−6,2 V) de "
                     "0,6 V, et le collecteur (0 V) est plus positif encore.",
            'EC614': "PNP : la base (−2,0 V) est 0,6 V plus négative que "
                     "l'émetteur (−1,4 V), et le collecteur (−5,6 V) plus "
                     "négatif encore.",
            'EC615': "PNP : la base (5,6 V) est 0,6 V plus négative que "
                     "l'émetteur (6,2 V), et le collecteur (0 V) plus négatif "
                     "encore.",
            'EC611': "Le courant d'émetteur est la somme des deux autres : "
                     "c'est le plus grand.",
        },
        'figures': {
            '864': "Symboles NPN et PNP avec les bornes B, C et E. Sur le NPN, "
                   "la flèche de l'émetteur sort. Sur le PNP, elle entre.",
            '863': "Transistor NPN. Les courants IC et IB entrent, IE sort par "
                   "l'émetteur. Les flèches bleues montrent les tensions UCB, "
                   "UBE et UCE.",
            '835': "Deux canaux. Le petit est vide et la vanne du grand canal "
                   "est fermée.",
            '837': "Un peu d'eau dans le petit canal ouvre à moitié la vanne du "
                   "grand.",
            '836': "Le petit canal est bien rempli et la vanne du grand est "
                   "complètement ouverte.",
        },
        'essentiel': [
            'Trois bornes : base, collecteur, émetteur. La flèche est sur '
            'l\'émetteur : elle sort sur un NPN, entre sur un PNP.',
            'Au silicium, il conduit avec environ 0,6 V entre base et '
            'émetteur : base positive sur un NPN, négative sur un PNP.',
            r'Gain en courant : $B = I_\mathrm{C} / I_\mathrm{B}$.',
            r"$I_\mathrm{E} = I_\mathrm{C} + I_\mathrm{B}$ : l'émetteur porte "
            'le plus grand courant.',
        ],
    },
    'transistor_2': {
        'niveau': 'A', 'duree': 17,
        'titre': 'Polariser un transistor',
        'objectif': "Calculer les résistances de base d'un transistor et "
                    "protéger un montage à relais.",
        'etapes': ['Bloqué ou passant', 'Dopage et commande',
                   'Une seule résistance de base', 'Un diviseur de tension',
                   'Avec une résistance d\'émetteur', 'Chercher la panne',
                   'La diode de roue libre'],
        'sans_separateurs': True,
        'retirer': [
            ["Nous avions déjà discuté du transistor", "Le transistor bipolaire "
             "se compose", ""],
            ["Physiquement, la tension base-émetteur $U_{BE}$",
             "Même si le transistor", ""],
            ["Dans ce qui suit, nous examinons encore", "Le point de "
             "fonctionnement souhaité",
             "Pour qu'un transistor amplifie correctement, il faut lui imposer "
             "un courant de collecteur au repos : c'est son *point de "
             "fonctionnement*. Voyons trois façons de le régler.\n\n"],
            ["Aux bornes de la résistance chute", "<indepth>\nCe circuit",
             "Aux bornes de cette résistance, on trouve la différence entre la "
             "tension d'alimentation et la tension de base, soit environ "
             "$\\qty{0,6}{\\volt}$ pour un transistor au silicium :\n\n"
             r"$R_1 = \frac{U - U_\mathrm{BE}}{I_\mathrm{B}}$" "\n\n"
             "[question:AC515]\n\n"],
            ["[question:AC516]", "<indepth>\nCe circuit non",
             "[question:AC516]\n\n"],
            ["Il y a aussi un exercice", "Le circuit suivant montre",
             r"""Le courant dans $R_1$ est la somme du courant de $R_2$ et du courant de base, donc $11 \cdot I_\mathrm{B}$ si $R_2$ porte dix fois le courant de base.

[question:AC518]

"""],
            ["Le circuit suivant montre", "C'est un bon circuit",
             "Le circuit suivant, très utilisé en pratique, ajoute une "
             "résistance $R_\\mathrm{E}$ entre l'émetteur et la masse. La "
             "tension de base est alors la somme de $U_\\mathrm{BE}$ et de la "
             "tension aux bornes de $R_\\mathrm{E}$.\n\n[question:AC517]\n\n"
             "<indepth>\n"],
            ["Le potentiel de base est fixé par", "Dans le prochain exercice",
             "Pour prévoir l'effet d'une panne, posez-vous deux questions. Le "
             "courant de base existe-t-il encore ? Dans quel sens la tension "
             "aux bornes de la résistance de collecteur change-t-elle ?\n\n"
             "[question:AC519]\n[question:AC520]\n\n"],
            ["Les transistors à effet de champ ont un principe", "", ""],
        ],
        'remplacer': [
            ["La figure [ref:a_bipolartransistor_aus] montre un transistor "
             "npn à l'état bloqué.",
             "La première figure montre un transistor NPN à l'état bloqué."],
            [" (cf. figure [ref:a_bipolartransistor_ein])", " (seconde "
             "figure)"],
            ["*transistor npn*, l'émetteur est dopé n, la base p et le "
             "collecteur n. Dans le transistor pnp, il s'agit en conséquence "
             "d'un émetteur p, d'une base n et d'un collecteur p.",
             "*transistor NPN*, l'émetteur est dopé N, la base P et le "
             "collecteur N. Dans le transistor PNP, c'est l'inverse : un "
             "émetteur P, une base N et un collecteur P."],
            ["alternativement dopées n et p", "alternativement dopées N et P"],
            ["mémoriser p. ex. le", "mémoriser par exemple le"],
            ["transistors npn et négative pour les pnp", "transistors NPN et "
             "négative pour les PNP"],
            ["par le transistor npn", "par le transistor NPN"],
            ["avec transistor npn", "avec transistor NPN"],
            [r"$\approx \qtyrange{0,6}{0,7}{\volt}$ pour le silicium",
             "0,6 à 0,7 V pour le silicium"],
            [r"dans la plage de $\num{20}$ à $\num{500}$", "entre 20 et 500"],
            ["Même si le transistor bipolaire est physiquement commandé par "
             r"$U_\mathrm{BE}$, on le désigne",
             "On désigne le transistor bipolaire"],
            ["Le courant de base est plus petit que le courant de collecteur du "
             "gain en courant donné de $\\num{298}$.",
             "On obtient le courant de base en divisant le courant de "
             "collecteur par le gain en courant."],
            [r"se situer entre $\num{200}$ et $\num{450}$",
             "se situer entre 200 et 450"],
            ["bien plus d'un facteur $2$", "bien plus d'un facteur 2"],
            ["avec environ $\\qty{-2}{\\milli\\volt\\per\\kelvin}$, dépend assez "
             "fortement de la température",
             "qui baisse d'environ 2 mV par degré, dépend de la température"],
            ["Nous ferons encore connaissance avec un circuit contenant une "
             "contre-réaction qui stabilise le point de fonctionnement.",
             "L'étape suivante montre comment y remédier."],
            [" — avec un grand effet", ", avec un grand effet"],
            ["$ U_{BE} = U_B - U_E $", "$U_{BE} = U_B - U_E$"],
            ["Dans le prochain exercice, il s'agit d'un relais commuté",
             "Voici enfin un relais commuté"],
            ["une haute tension négative, qui", "une haute tension de sens "
             "inverse, qui"],
            [" — elle doit donc être montée", " : elle est donc montée"],
            ["La tension négative qui apparaît brièvement à l'effondrement du "
             "courant fait passer la diode en sens direct ; la tension qui en "
             "résulte est limitée (pour les diodes au silicium) à "
             r"$\qty{-0,7}{\volt} \ldots \qty{-0,8}{\volt}$.",
             "La tension inversée qui apparaît à l'effondrement du courant fait "
             "conduire la diode. Elle est ainsi limitée à 0,7 ou 0,8 V pour une "
             "diode au silicium."],
            ["\n<indepth>\nC'est un bon circuit, également souvent utilisé en "
             "pratique, parce que",
             "\n<indepth>\nCe circuit est stable, parce que"],
        ],
        'couper': ["[question:AC503]", "Pour qu'un transistor amplifie",
                   "Pour obtenir une meilleure", "Le circuit suivant, très",
                   "Pour prévoir l'effet", "Voici enfin"],
        'corriges': {
            'AC503': "N-P-N : la zone P est celle du milieu, donc la base.",
            'AC504': "P-N-P : la zone N est celle du milieu, donc la base.",
            'AC515': "Courant de base : 5 mA / 298 ≈ 16,8 µA. Puis "
                     "R1 = (12 − 0,6) / 0,0000168 ≈ 680 kΩ.",
            'AC516': "Si le courant de R2 est bien plus grand que le courant "
                     "de base, les variations de celui-ci ne changent presque "
                     "pas la tension de base.",
            'AC518': "IB = 2 mA / 200 = 10 µA. Dans R1 passent 11 × 10 = "
                     "110 µA. R1 = (10 − 0,6) / 0,00011 ≈ 85,5 kΩ.",
            'AC517': "La base est à 0,6 + 1 = 1,6 V. Dans R1 passent 110 µA. "
                     "R1 = (10 − 1,6) / 0,00011 ≈ 76,4 kΩ.",
            'AC519': "Sans R1, plus de courant de base : le transistor est "
                     "bloqué. Aucune tension n'apparaît aux bornes de RC, donc "
                     "le collecteur monte à la tension d'alimentation.",
            'AC520': "Sans R2, tout le courant de R1 passe dans la base. Le "
                     "transistor conduit à fond, limité seulement par RC. La "
                     "tension de collecteur tombe à environ 0,1 V.",
            'AC524': "La diode est en parallèle avec la bobine du relais, "
                     "cathode du côté plus : elle ne conduit pas en "
                     "fonctionnement normal.",
        },
        'figures': {
            '1071': "Transistor NPN, interrupteur de base ouvert. Aucun courant "
                    "ne passe et la lampe est éteinte.",
            '1072': "Interrupteur de base fermé. Le transistor conduit et la "
                    "lampe est allumée. Les flèches donnent le sens de "
                    "déplacement des électrons.",
            '426': "Un transistor NPN commande un relais relié au plus. Une "
                   "diode est montée en parallèle sur la bobine, cathode vers "
                   "le plus.",
        },
        'essentiel': [
            'NPN : la base est dopée P. PNP : la base est dopée N.',
            r'Courant de base : $I_\mathrm{B} = I_\mathrm{C} / B$.',
            'Le courant du diviseur de base vaut environ dix fois le courant '
            'de base, pour un point de fonctionnement stable.',
            'Une diode de roue libre protège le transistor qui commande un '
            'relais.',
        ],
    },
    'transistor_fet': {
        'section': 'transistor_2',
        'niveau': 'A', 'duree': 14,
        'titre': 'Le transistor à effet de champ',
        'objectif': "Connaître les bornes d'un FET, reconnaître son symbole et "
                    "calculer un montage simple.",
        'etapes': ['Source, drain et grille', 'Une commande sans courant',
                   'Reconnaître les symboles', 'Deux calculs utiles'],
        'sans_separateurs': True,
        'retirer': [
            ["Nous avions déjà discuté du transistor", "Les transistors à effet "
             "de champ ont un principe", ""],
            ["[question:AC502]", "La ligne verticale symbolise",
             "[question:AC502]\n[question:T5-021]\n[question:AC514]\n\n"
             "<indepth>\nLe canal ne se comporte comme une résistance que pour "
             "de très petites tensions entre drain et source. Il serait plus "
             "juste de dire que la tension grille-source commande le courant "
             "du canal.\n</indepth>\n\n"],
            ["À gauche se voit la grille", "La figure [ref:a_fet_overview]",
             "À gauche se trouve la grille. "],
            ["[picture:1075", "* Le courant dans le canal",
             "[picture:1075:a_fet_overview:Les FET et leurs "
             "symboles]\n\nPour associer un type de FET à son "
             "symbole, voici quelques règles de base :\n\n"],
            ["Des exemples en sont le JFET", "Dans un *FET à grille", ""],
            ["[question:AC507]", "[question:AC508]",
             "[question:AC506]\n[question:AC513]\n[question:AC507]\n"],
            ["Dans ce qui suit, nous voulons aussi", "[question:AC521]", ""],
            ["Aucun courant continu ne circule dans la connexion", "",
             ""],
        ],
        'partout': [["canal n*", "canal N*"], ["canal p*", "canal P*"],
                    ["canal n ", "canal N "], ["canal p.", "canal P."],
                    ["canal n.", "canal N."],
                    ["dopées n ", "dopées N "], ["dopé p,", "dopé P,"],
                    ["dopée n.", "dopée N."]],
        'remplacer': [
            ["Les figures [ref:a_fet_schnitt_aus] et [ref:a_fet_schnitt_ein] "
             "montrent la coupe", "Les deux figures montrent la coupe"],
            [" (cf. figure [ref:a_fet_schnitt_ein])", " (seconde image)"],
            ["Alors que, pour les transistors bipolaires, il faut considérer "
             "aussi bien les électrons que les électrons manquants (« trous ») "
             "(d'où « bipolaire »), une seule sorte de porteurs de charge est "
             "impliquée dans le transistor à effet de champ (« unipolaire »).",
             "Dans un transistor bipolaire circulent à la fois des électrons "
             "et des trous, d'où son nom. Dans un transistor à effet de champ, "
             "une seule sorte de porteurs de charge circule."],
            ["Les électrodes du FET, représentées sur la figure "
             "[ref:a_fet_schnitt_aus], sont désignées comme suit :",
             "Les électrodes du FET sont désignées comme suit :"],
            [" (angl. source) des porteurs", " des porteurs"],
            [" Ne pas se laisser troubler : le sens", " Attention : le sens"],
            ["(angl. gate, « portail »)", "(en anglais « gate »)"],
            ["(angl. drain) ", ""],
            ["la couche isolante de SiO$_2$", "la couche isolante d'oxyde de "
             "silicium (SiO2)"],
            ["Sur l'image du haut", "Sur la première image"],
            [" *normalement passants* (selbstleitend)", " *normalement "
             "passants* (« à déplétion »)"],
            [" *normalement bloqués* (selbstsperrend)", " *normalement "
             "bloqués* (« à enrichissement »)"],
            ["Si la grille est une diode, nous parlons d'un FET à jonction.",
             "Si la grille est une diode, nous parlons d'un *FET à jonction*, "
             "ou JFET."],
            ["dans le FET à grille isolée, la flèche se voit entre le canal et "
             "la couche dite bulk, qui se trouve sous le canal et est le plus "
             "souvent reliée en interne à l'électrode de source.",
             "dans le FET à grille isolée, la flèche se trouve entre le canal "
             "et le substrat, le plus souvent relié à la source."],
            ["FET en coupe, non conducteur",
             "MOSFET en coupe, bloqué"],
            ["FET en coupe, conducteur", "MOSFET en coupe, conducteur"],
            ["[question:AC521]",
             "Aucun courant continu n'entre dans la grille d'un MOSFET. Un "
             "diviseur de tension relié à la grille n'est donc *pas chargé*, et "
             "la tension entre grille et source se calcule simplement :\n\n"
             r"$U_\mathrm{GS} = \frac{R_2}{R_1 + R_2} \cdot U_\mathrm{B}$"
             "\n\n[question:AC521]\n[question:AC522]\n\n"
             "Un MOSFET de puissance complètement passant se comporte comme une "
             "très petite résistance, notée $R_\\mathrm{DSon}$. Sa puissance "
             "dissipée vaut donc :\n\n"
             r"$P = I^2 \cdot R_\mathrm{DSon}$" "\n\n[question:AC523]\n"],
        ],
        'couper': ["Ce qui est commun à tous", "La ligne verticale symbolise",
                   "Aucun courant continu n'entre"],
        'corriges': {
            'AC513': "La grille porte la flèche. La source est la borne du même "
                     "côté que la grille, le drain est à l'opposé.",
            'AC506': "Un trait vertical pour le canal et une flèche sur la "
                     "grille : c'est un transistor à effet de champ.",
            'AC507': "Flèche vers le canal : canal N. Flèche vers l'extérieur : "
                     "canal P. Le trait du canal est continu : normalement "
                     "passant.",
            'AC508': "Grille séparée du canal : MOSFET. Flèche vers le canal : "
                     "canal N. Trait interrompu : normalement bloqué.",
            'AC509': "Il faut une grille séparée, une flèche vers le canal et "
                     "un trait interrompu.",
            'AC510': "Il faut une grille séparée, une flèche vers le canal et "
                     "un trait continu.",
            'AC511': "Il faut une grille séparée, une flèche qui s'éloigne du "
                     "canal et un trait continu.",
            'AC521': "U = 44 × 1 / (10 + 1) = 4 V. R3 n'intervient pas.",
            'AC522': "Aux bornes de R1 : 44 − 2,8 = 41,2 V. Le même courant "
                     "traverse R1 et R2, donc R2 = 10 kΩ × 2,8 / 41,2 ≈ 680 Ω.",
            'AC523': "P = 25² × 0,004 = 625 × 0,004 = 2,5 W.",
        },
        'figures': {
            '1073': "Coupe d'un MOSFET : deux îlots N dans un substrat P. Rien "
                    "ne les relie sous la grille.",
            '1074': "La même coupe avec une tension positive sur la grille : un "
                    "canal N relie la source et le drain.",
            '1075': "Six symboles : FET à jonction N et P, puis MOSFET N et P. "
                    "Un trait de canal continu signifie passant à 0 V, un trait "
                    "interrompu signifie bloqué à 0 V.",
        },
        'essentiel': [
            'Trois bornes : source, drain et grille.',
            'Le FET est commandé en tension : le courant de grille est presque '
            'nul.',
            'Flèche vers le canal : canal N. Trait interrompu : normalement '
            'bloqué. Grille séparée : MOSFET.',
            r'MOSFET passant : $P = I^2 \cdot R_\mathrm{DSon}$.',
        ],
    },
    'integrierte_schaltkreise': {
        'niveau': 'A', 'duree': 4,
        'titre': 'Les circuits intégrés',
        'objectif': "Savoir ce qu'est un circuit intégré et connaître les "
                    "avantages d'un MMIC.",
        'etapes': ['Des milliers de composants', 'Les amplificateurs MMIC'],
        'sans_separateurs': True,
        'retirer': [
            ["Pour le calcul des exercices", "Les condensateurs $C_1$",
             "La figure [ref:a_mmic] montre comment on alimente un MMIC.\n\n"],
            ["Nous ferons plus tard la connaissance", "Une particularité", "\n\n"],
            ["Selon l'énoncé, on peut", "", ""],
        ],
        'remplacer': [
            [" de la JKU Linz et de la JMU Würzburg, réalisé comme circuit "
             "intégré en technologie CMOS 130 nm",
             " des universités de Linz et de Wurtzbourg, réalisé comme circuit "
             "intégré"],
            ["Comme classe particulière des circuits intégrés, il existe les "
             "Monolithic Microwave Integrated Circuits (MMIC). Ils",
             "Les *MMIC* (en anglais « Monolithic Microwave Integrated "
             "Circuit ») sont des circuits intégrés pour les très hautes "
             "fréquences. Ils"],
            [r"R_\text{BIAS}", r"R_\mathrm{BIAS}"],
        ],
        'couper': ["Les *MMIC*"],
        'corriges': {
            'AC602': "Tout est sur la même puce, composants actifs et passifs. "
                     "« Monolithique » signifie « d'un seul bloc ».",
            'AC604': "Entrée et sortie sont déjà adaptées aux câbles usuels, "
                     "par exemple 50 Ω.",
        },
        'figures': {
            '334': "Dessin d'une puce électronique carrée : des milliers de "
                   "zones colorées, entourées de plots de connexion.",
            '773': "Schéma d'un amplificateur MMIC : C1 à l'entrée, C3 à la "
                   "sortie. La tension UCC arrive à la sortie du MMIC par la "
                   "résistance RBIAS et une self de choc, découplée par C2.",
        },
        'essentiel': [
            'Un circuit intégré réunit un circuit complexe sur un seul '
            'morceau de semi-conducteur.',
            'Un MMIC amplifie dans une large bande avec peu de composants.',
            'Son entrée et sa sortie sont adaptées à une impédance usuelle, '
            'par exemple 50 Ω.',
        ],
    },
}
