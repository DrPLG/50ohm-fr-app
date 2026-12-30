"""Chapitre « Condensateurs, bobines et transformateurs » (voir lecons.py)."""

LECONS = {
    'e_feld': {
        'niveau': 'E', 'duree': 9,
        'titre': 'Le champ électrique',
        'objectif': "Calculer un champ électrique et reconnaître ses lignes "
                    "de champ.",
        'etapes': ['Deux champs réunis', 'Entre deux armatures',
                   'Calculer le champ', 'Reconnaître les lignes de champ'],
        'sans_separateurs': True,
        'couper': ["Commençons toutefois par le champ électrique",
                   "Pour calculer l'intensité du champ électrique dans",
                   "Une autre compétence importante consiste"],
        'remplacer': [
            ["l'intensité du champ est indépendante du lieu — nous parlons "
             "d'un champ *homogène*",
             "l'intensité du champ est la même partout. Le champ est alors dit "
             "*homogène*"],
            ["(attention aux unités !) :", "en convertissant tout en mètres :"],
            [r"\qty{0,00015}{m}", r"\qty{0,00015}{\meter}"],
            ["<danger>", "<attention>"],
            ["</danger>", "</attention>"],
            ["Pour ces questions, il faut impérativement veiller à la bonne "
             "unité !", "L'écartement doit toujours être mis en mètres avant "
             "le calcul."],
            ["l'épaisseur du diélectrique *d*", "l'épaisseur du diélectrique $d$"],
        ],
        'retirer': [
            ["Ici, on peut de nouveau calculer simplement",
             "Un *condensateur bobiné*", ""],
            ["Pour cette question aussi, nous faisons", "Les diélectriques", ""],
        ],
        'corriges_suivants': ['EB104'],
        'figures': {
            '881': "Deux armatures verticales reliées à une source de tension. "
                   "Entre elles, les lignes de champ sont droites, parallèles "
                   "et régulièrement espacées.",
            '884': "Antenne verticale au-dessus du sol : les lignes de champ "
                   "électrique E partent du sommet et rejoignent la terre.",
        },
        'corriges': {
            'EB101': "Entre deux plaques parallèles, les lignes de champ sont "
                     "droites et régulières : le champ électrique est homogène.",
            'EA103': "E = U/d : des volts divisés par des mètres.",
            'EB102': "0,6 cm = 0,006 m. Puis 9 / 0,006 = 1500 V/m.",
            'EB103': "0,15 mm = 0,00015 m. Puis 300 / 0,00015 = 2 000 000 V/m, "
                     "soit 2000 kV/m.",
            'EB105': "Ces lignes ont un début et une fin, elles vont de "
                     "l'antenne à la terre : ce sont des lignes de champ "
                     "électrique.",
        },
        'essentiel': [
            'Champ électrique entre deux armatures : $E = U / d$, en V/m.',
            'Convertir l\'écartement en mètres avant de calculer.',
            'Les lignes de champ électrique ont un début et une fin.',
        ],
    },
    'h_feld': {
        'niveau': 'E', 'duree': 9,
        'titre': 'Le champ magnétique',
        'objectif': "Décrire le champ d'un fil et d'une bobine, et le calculer "
                    "dans un tore.",
        'etapes': ['Autour d\'un fil', 'Dans une bobine', 'Le noyau torique',
                   'Autour d\'une antenne'],
        'sans_separateurs': True,
        'couper': ["À l'intérieur d'une bobine cylindrique",
                   "Il faut noter à ce sujet que",
                   "Les considérations sur le champ magnétique valent"],
        'remplacer': [
            ["(soit une intensité de champ magnétique constante sur toute la "
             "section de la bobine)", ""],
            ["dont l'intensité est en outre partout la même .",
             "dont l'intensité est en outre partout la même."],
            ["Nous avions déjà rencontré cette notion avec",
             "C'est la même idée que pour"],
            ["le champ électrique homogène à l'intérieur",
             "le champ électrique à l'intérieur"],
            ["(cf. figure [ref:e_ringkern])", "(figure [ref:e_ringkern])"],
            ["Pour cette question d'examen, nous calculons", "Nous calculons"],
            ["pour l'intensité du champ magnétique $H$ selon le formulaire :",
             "pour l'intensité du champ magnétique $H$ :"],
            [r"\qty{0,082}{\meter}} = \qty{183}{\ampere\per\meter}$",
             r"\qty{0,0817}{\meter}} = \qty{183,6}{\ampere\per\meter}$"],
            [r"= \qty{0,082}{\meter}$", r"= \qty{0,0817}{\meter}$"],
            ["Nous y reviendrons plus en détail dans la section sur le champ "
             "électromagnétique. ", ""],
            [", cf. figure [ref:e_vertikalantenne_magnetfeld]. On en déduit "
             "déjà la bonne réponse à cette question.",
             ", comme le montre la figure [ref:e_vertikalantenne_magnetfeld]."],
        ],
        'corriges_suivants': ['EB203'],
        'figures': {
            '833': "Un fil parcouru par un courant I. Les lignes de champ "
                   "magnétique H forment des cercles autour du fil.",
            '882': "Bobine cylindrique vue de côté : à l'intérieur, les lignes "
                   "de champ sont droites et parallèles.",
            '40': "Un fil enroulé autour d'un noyau en forme d'anneau.",
            '883': "Antenne verticale au-dessus du sol : les lignes de champ "
                   "magnétique H sont des boucles fermées autour de l'antenne.",
        },
        'corriges': {
            'EB201': "Les lignes de champ magnétique entourent le fil en "
                     "cercles concentriques.",
            'EA104': "H = I/(2·π·r) : des ampères divisés par des mètres.",
            'EB202': "Dans une longue bobine, les lignes de champ sont droites "
                     "et parallèles : le champ magnétique est homogène.",
            'EB206': "Ces lignes sont fermées sur elles-mêmes autour de "
                     "l'antenne : ce sont des lignes de champ magnétique.",
        },
        'essentiel': [
            'Un courant crée un champ magnétique, en A/m.',
            'Les lignes de champ magnétique sont toujours fermées.',
            r'Dans un tore : $H = N \cdot I / l_m$, où $l_m$ est la '
            r'circonférence moyenne.',
        ],
    },
    'em_feld': {
        'niveau': 'E', 'duree': 8,
        'titre': 'Le champ électromagnétique',
        'objectif': "Expliquer comment naît une onde et comment ses champs "
                    "sont orientés.",
        'etapes': ['Des champs qui varient', 'L\'un engendre l\'autre',
                   'Loin de l\'antenne'],
        'couper': ["Les conducteurs aident à comprendre",
                   "Loin de l'antenne, on parle"],
        'retirer': [
            ["Les relations décrites sont décrites mathématiquement",
             "L'existence du champ électromagnétique",
             "James Clerk Maxwell a mis ces relations en équations entre 1861 "
             "et 1864. Elles dépassent largement ce qu'il faut savoir en "
             "radioamateurisme.\n\n"],
            ["[picture:886:", "James Clerk", ""],
            ["Comme le montrent les figures et", "[question:EB303]",
             "Loin de l'antenne, on parle de *champ lointain*. La composante "
             "magnétique $H$ y est toujours perpendiculaire à la composante "
             "électrique $E$.\n\n"
             "[picture:886:e_emfeld_ausbreitung:Propagation de l'onde "
             "électromagnétique]\n\n"],
            ["Les composantes de champ magnétique et électrique, "
             "perpendiculaires", "On peut se le représenter ainsi",
             "La direction de propagation $S$ est elle-même perpendiculaire "
             "aux deux, comme le montre la figure [ref:e_emfeld_ausbreitung]. "],
        ],
        'remplacer': [
            ["En radiotechnique, de tels champs sont en réalité sans intérêt, "
             "car nous nous occupons",
             "En radio, nous nous occupons surtout"],
            ["Si les représentations par modèles faisant intervenir des "
             "conducteurs électriques nous sont parlantes, il est toutefois "
             "très important que ces conducteurs ne soient pas nécessaires. "
             "Les champs", "Les conducteurs aident à comprendre, mais ils ne "
             "sont pas nécessaires. Les champs"],
            ["Comme déjà décrit plus haut, des tensions et des courants",
             "Des tensions et des courants"],
            ["engendrer de champ électromagnétique", "engendrer d'onde "
             "électromagnétique"],
            ["L'existence du champ électromagnétique ne fut toutefois "
             "démontrée", "L'existence des ondes ne fut démontrée"],
        ],
        'figures': {
            '885': "Antenne verticale : les lignes de champ électrique E vont "
                   "du sommet à la terre, les lignes de champ magnétique H "
                   "forment des boucles autour de l'antenne.",
            '886': "Une onde au-dessus du sol : le champ électrique E, le champ "
                   "magnétique H et la direction de propagation S sont "
                   "perpendiculaires deux à deux.",
        },
        'corriges': {
            'EB302': "Le champ électrique variable crée un champ magnétique "
                     "variable, et inversement. Aucun support n'est nécessaire.",
            'EB301': "Il faut un courant qui varie. Un courant continu constant "
                     "ne crée pas d'onde.",
            'EB303': "Dans le champ lointain, E et H sont perpendiculaires : "
                     "90°.",
            'EB304': "E, H et la direction de propagation sont perpendiculaires "
                     "deux à deux.",
        },
        'essentiel': [
            'Un courant variable crée une onde électromagnétique.',
            'Les champs électrique et magnétique s\'entretiennent l\'un '
            'l\'autre, même dans le vide.',
            'Loin de l\'antenne, E, H et la direction de propagation sont '
            'perpendiculaires deux à deux.',
        ],
    },
    'kondensator_1': {
        'niveau': 'E', 'duree': 18,
        'titre': 'Le condensateur',
        'objectif': "Savoir de quoi dépend une capacité, comment un condensateur "
                    "se charge et quel type choisir.",
        'etapes': ['Deux plaques et un isolant', 'De quoi dépend la capacité ?',
                   'La charge du condensateur', 'La constante de temps',
                   'En courant alternatif', 'Les familles de condensateurs',
                   'Condensateurs variables et symboles'],
        'sans_separateurs': True,
        'couper': ["Lorsqu'une tension est appliquée à un condensateur",
                   "Considérons d'abord le condensateur",
                   "La vitesse de charge dépend",
                   "Avec une tension alternative, un autre",
                   "Nous avons maintenant découvert quelques",
                   "Les condensateurs variables sont souvent"],
        'retirer': [
            ["Cette formule ne figure pas dans", "<unit>",
             "[question:T3-029]\n\n"],
            [" Avec un oscilloscope, comme le montre", "[picture:185:", "\n\n"],
            ["[photo:247:", "Lors de la décharge", ""],
            ["Dans le cas des courants et tensions alternatifs", "$|X_C|",
             "La vitesse de charge dépend de la résistance $R$ et de la "
             "capacité $C$. On la mesure par la *constante de temps* $\\tau$ "
             "(lire « tau ») :\n\n$\\tau = R \\cdot C$\n\n"
             "Avec $R$ en ohms et $C$ en farads, $\\tau$ est en secondes.\n\n"
             "- Après une constante de temps, la tension atteint environ 63 % "
             "de la tension du générateur.\n"
             "- Après 5 constantes de temps, le condensateur est chargé à plus "
             "de 99 %. On le considère comme plein.\n\n"
             "<exemple>\nAvec 10 kΩ et 100 µF :\n\n"
             "$\\tau = \\num{10000} \\cdot \\num{0,0001} = \\qty{1}{\\second}$"
             "\n\nLe condensateur est donc presque plein au bout de 5 s.\n"
             "</exemple>\n\n"
             "[question:T3-012]\n[question:T3-001]\n[question:T3-014]\n\n"
             "Avec une tension alternative, un autre aspect devient important : "
             "un condensateur se comporte comme une résistance dépendante de "
             "la fréquence. Celle-ci se calcule par la relation\n\n"],
            ["Les fondements physiques précis", "la résistance d'un condensateur",
             "Retenons que "],
            ["Correspondance des symboles :", "",
             "- a : condensateur fixe\n"
             "- b : condensateur polarisé (électrolytique ou tantale)\n"
             "- c : condensateur variable\n"
             "- d : condensateur ajustable, pour le réglage\n\n"
             "[question:T3-030]\n"],
        ],
        'remplacer': [
            ["Nous avons déjà découvert cette relation dans le chapitre sur le "
             "champ électrique : plus", "Plus"],
            ["on utilise la formule suivante, tirée du formulaire :",
             "on utilise la formule suivante :"],
            [r"\qty{0,855e-11}{\ampere\second\per\volt\meter}",
             r"\qty{8,85e-12}{\farad\per\meter}"],
            [r"$\varepsilon_r$  (prononcer : « epsilon r ») est une propriété "
             r"particulière de l'isolant (diélectrique) : c'est ce que l'on "
             r"appelle la permittivité relative, qui dépend du matériau "
             r"utilisé. Le tableau [ref:e_Dielektrizitätszahl], avec les "
             r"valeurs des matériaux, figure aussi dans le formulaire.",
             r"$\varepsilon_r$ (prononcer « epsilon r ») est la permittivité "
             r"relative de l'isolant. Elle dépend du matériau."],
            ["À l'aide de la formule, on peut déjà résoudre une série de "
             "questions d'examen. On constate d'abord",
             "La formule permet de répondre à plusieurs questions. On constate "
             "d'abord"],
            ["les condensateurs SMD", "les composants montés en surface (CMS)"],
            ["[question:EC203]", "[question:EC203]\n[question:T3-016]\n"
             "[question:T3-017]"],
            ["Cela signifie qu'au début, un courant", "Au début, un courant"],
            ["et est appelée réactance capacitive $X_C$ (cf. formulaire).",
             "et s'appelle la réactance capacitive $X_C$."],
            ["[question:EC202]", "[question:EC202]\n[question:T3-005]"],
            [r"Permittivité relative $\varepsilon_r$ ]",
             "Permittivité relative de quelques isolants]"],
            ["quelques propriétés électriques fondamentales d'un condensateur "
             "; dans ce qui suit, nous allons encore nous intéresser aux "
             "différentes formes de construction.",
             "quelques propriétés d'un condensateur. Voyons maintenant ses "
             "formes de construction."],
            ["Les *condensateurs à air* et",
             "Voici les principales familles.\n\nLes *condensateurs à air* et"],
            ["(en abrégé ELKO, en français « chimique »)",
             "(ou « chimiques »)"],
            ["limitée, indiquée sur le condensateur.",
             "limitée, indiquée sur le condensateur.\n"],
            ["[question:EC207]", "\n[question:EC207]\n[question:T3-024]\n\n"
             "Même en bon état, un condensateur laisse passer un très faible "
             "courant à travers son isolant : le *courant de fuite*. Certains "
             "condensateurs céramique portent l'indication NP0 : leur capacité "
             "varie très peu avec la température.\n\n[question:T3-026]\n"
             "[question:T3-025]"],
        ],
        'figures': {
            '922': "Un condensateur : deux électrodes séparées par une couche "
                   "de diélectrique.",
            '1015': "Une pile, un interrupteur, une résistance R et un "
                    "condensateur C en série.",
            '206': "Condensateurs de plusieurs formes et tailles, de 18 pF à "
                   "220 nF, avec une échelle d'un centimètre.",
            '185': "La tension monte vite au début, puis de plus en plus "
                   "lentement jusqu'à sa valeur finale.",
            '923': "Coupe d'un condensateur céramique : des couches de métal "
                   "alternent avec des couches de céramique.",
            '49': "Condensateur bobiné : deux armatures métalliques et deux "
                  "films isolants enroulés ensemble.",
            '840': "Condensateur variable : des plaques montées sur un axe "
                   "tournent entre des plaques fixes.",
            '924': "Quatre symboles : a, deux traits parallèles ; b, une "
                   "armature marquée plus ; c, une flèche en travers ; d, un "
                   "trait terminé par une barre en travers.",
        },
        'corriges': {
            'EA101': "La capacité se mesure en farads. L'ampère-seconde est "
                     "l'unité de la charge.",
            'EC205': "La formule contient la surface, l'écartement et l'isolant, "
                     "mais pas la tension.",
            'EC204': "d est au dénominateur : quand l'écartement augmente, la "
                     "capacité diminue.",
            'EC203': "d est au dénominateur : quand l'écartement augmente, la "
                     "capacité diminue.",
            'EC201': "La tension part de zéro, monte vite, puis de plus en plus "
                     "lentement jusqu'à la tension de la source.",
            'EC202': "La fréquence est au dénominateur : quand elle augmente, la "
                     "réactance diminue.",
            'ED216': "Les condensateurs céramique ou à air ont peu de pertes en "
                     "haute fréquence.",
            'EC207': "La couche d'oxyde d'un condensateur électrolytique est "
                     "détruite si la polarité est inversée.",
            'EC206': "Des plaques mobiles tournent entre des plaques fixes : "
                     "c'est un condensateur variable.",
        },
        'essentiel': [
            'La capacité augmente avec la surface des armatures et diminue '
            'avec leur écartement.',
            r'Constante de temps : $\tau = R \cdot C$. À 5 $\tau$, le '
            r'condensateur est presque plein.',
            r'$X_C = 1 / (2\pi f C)$ : la réactance diminue quand la fréquence '
            r'augmente.',
            'Un condensateur électrolytique a une polarité à respecter.',
        ],
    },
    'reihe_parallel_kondensator': {
        'niveau': 'E', 'duree': 12,
        'titre': 'Groupements de condensateurs',
        'objectif': "Calculer la capacité de condensateurs en série, en "
                    "parallèle ou combinés.",
        'etapes': ['En parallèle, on additionne', 'En série, on inverse',
                   'Les montages mixtes'],
        'sans_separateurs': True,
        'couper': ["Pour un montage en série de condensateurs",
                   "Dans la question suivante, 3 condensateurs"],
        'partout': [[r'C_{\mathrm{ges}}', r'C_{\mathrm{tot}}']],
        'retirer': [
            ["Pour un montage en parallèle de condensateurs de même valeur",
             r"$C_{\mathrm{ges}} = C_{1} + C_{2}",
             "Les capacités s'additionnent. La tension maximale admissible "
             "reste celle du condensateur le plus faible.\n\n"],
            ["Celle-ci est très similaire au montage en parallèle de "
             "résistances :", "\n", "Le calcul ressemble à celui des "
             "résistances en parallèle :"],
        ],
        'remplacer': [
            ["est, dans un montage en parallèle, toujours supérieure à la plus "
             "petite des capacités individuelles",
             "est, dans un montage en parallèle, toujours supérieure à la plus "
             "grande des capacités individuelles"],
            [r", comme le montre la figure [ref:e_3C-parallel],", ","],
            ["[picture:823:e_3C-parallel:", "[picture:823:e_3C-serie:"],
            [r"[photo:262:a_Netzteil BEKO PA $7 \times \qty{10000}{\micro"
             r"\farad}$ parallel: Montage en parallèle de $7 \times "
             r"\qty{10000}{\micro\farad}$ dans une alimentation d'étage de "
             r"puissance]",
             "[photo:262:a_netzteil:Sept condensateurs de 10000 µF en "
             "parallèle dans l'alimentation d'un amplificateur]"],
            ["il est donc recommandé de choisir le préfixe nano "
             r"($\unit{\nano}$).", "le préfixe nano convient bien ici."],
            ["Dans l'exercice suivant se présente une difficulté "
             "supplémentaire, car les préfixes des valeurs de capacité sont "
             "différents. Il faut d'abord convertir",
             "Quand les préfixes sont différents, il faut d'abord convertir"],
            ["[question:ED118]", "[question:ED118]\n[question:T3-008]"],
            ["Pour la résolution des exercices, la démarche suivante est "
             "recommandée :", "Une démarche sûre :"],
            ["Esquisse le montage", "Dessinez le montage."],
            ["Inscris les valeurs de capacité à côté des composants.",
             "Écrivez les capacités à côté des composants."],
            ["Convertis vers", "Convertissez vers"],
            ["Simplifie le montage en regroupant les groupes de montage de "
             "même nature", "Regroupez les parties purement en série ou "
             "purement en parallèle."],
            ["Calcule pas à pas la capacité totale",
             "Calculez pas à pas la capacité totale."],
            ["en divisant une capacité individuelle par 3. Dans l'exercice "
             "suivant, on calcule",
             "en divisant une capacité individuelle par leur nombre. Pour "
             "trois condensateurs :"],
            ["Pour un montage en série, on peut alors appliquer la formule du "
             "formulaire.", "On applique ensuite la formule du montage en "
             "série."],
            ["[question:ED120]", "[question:ED120]\n[question:T3-007]\n"
             "[question:T3-009]"],
            [" Félicitations pour le résultat de $\\qty{10}{\\nano\\farad}$.",
             " Le résultat est $\\qty{10}{\\nano\\farad}$."],
            ["Quelle partie du montage peut être simplifiée en premier ? "
             "Exact : le montage en série.",
             "On simplifie d'abord la partie en série."],
            ["Les autres exercices sont similaires et faciles à résoudre.",
             ""],
        ],
        'corriges_suivants': ['ED121'],
        'figures': {
            '262': "Rangée de gros condensateurs cylindriques reliés par des "
                   "barres métalliques.",
            '822': "Trois condensateurs C1, C2 et C3 branchés entre les deux "
                   "mêmes fils.",
            '823': "Trois condensateurs C1, C2 et C3 l'un après l'autre.",
        },
        'corriges': {
            'ED117': "En nanofarads : 100 + 150 + 50 = 300 nF, soit 0,3 µF.",
            'ED118': "En nanofarads : 22 + 33 + 15 = 70 nF, soit 0,070 µF.",
            'ED119': "Trois condensateurs égaux en série : 0,33 / 3 = 0,11 µF.",
            'ED120': "Les deux 200 µF en série donnent 100 µF. Avec le "
                     "troisième de 100 µF, il reste 50 µF.",
            'ED122': "C2 et C3 en parallèle donnent 2 µF. En série avec C1 = "
                     "2 µF, on obtient la moitié : 1 µF.",
            'ED123': "C2 et C3 en parallèle donnent 8 nF. En série avec C1 = "
                     "8 nF, on obtient la moitié : 4 nF.",
            'ED124': "100000 pF = 100 nF. C2 et C3 en parallèle donnent 200 nF. "
                     "En série avec C1 = 200 nF, on obtient 100 nF.",
        },
        'essentiel': [
            'En parallèle, les capacités s\'additionnent.',
            'En série, ce sont les inverses qui s\'additionnent : c\'est le '
            'contraire des résistances.',
            'Deux condensateurs égaux en série donnent la moitié.',
            'Convertir toutes les valeurs avec le même préfixe.',
        ],
    },
    'spule_1': {
        'niveau': 'E', 'duree': 17,
        'titre': 'La bobine',
        'objectif': "Savoir de quoi dépend une inductance et comment une bobine "
                    "réagit au courant.",
        'etapes': ['Un fil enroulé', 'L\'inductance', 'Agir sur l\'inductance',
                   'Le rôle du noyau', 'À la mise sous tension',
                   'À la coupure', 'En courant alternatif'],
        'couper': ["De même que pour le condensateur, une bobine"],
        'retirer': [
            ["Le nombre $N$ de spires de la bobine, en fil", "4. $A_S$",
             "$N$ est le nombre de spires de la bobine.\n"],
            ["Si l'on comprime la bobine, $l$ diminue", "[question:EC306]", ""],
            ["Si l'on double la longueur $l$ de la bobine", "[question:EC307]",
             ""],
            ["Si le nombre de spires $N$ est doublé", "Si le nombre de spires "
             "est réduit", ""],
            ["Dans la question suivante, la réponse considérée comme correcte",
             "[question:EB205]", ""],
            [" On peut bien observer ces phénomènes", "On peut donc aussi",
             "\n\n"],
        ],
        'remplacer': [
            ["Comme nous l'avons déjà appris dans le chapitre sur le champ "
             "magnétique, un champ", "Un champ"],
            ["Différents types de bobines et leurs symboles sont représentés "
             "sur les figures [ref:e_spulen] et [ref:e_schaltsymbole_spulen]. ",
             ""],
            ["5. La longueur $l$ de la bobine.", "5. $l$ est la longueur de la "
             "bobine."],
            [" On peut toujours en retrouver la valeur dans le formulaire.", ""],
            ["À l'aide de la formule et des relations qualitatives suivantes, "
             "on peut déjà résoudre une série de questions d'examen :",
             "La formule montre comment agir sur l'inductance :"],
            ["4. Si le champ magnétique dans la bobine est renforcé par un "
             "matériau approprié, conducteur du magnétisme (par exemple du "
             "fer), l'inductance $L$ augmente.",
             "4. Si un noyau de fer ou de ferrite renforce le champ "
             "magnétique, l'inductance $L$ augmente."],
            ["[question:EC304]", "[question:EC304]\n[question:T3-018]\n"
             "[question:T3-020]"],
            [" (dont nous ne nous occupons toutefois pas encore ici)", ""],
            [r"dans la plage de $300\dots\num{10000}$",
             "de l'ordre de 300 à 10000"],
            ["[question:EB204]\n", "[question:EB204]\n[question:T3-019]\n"],
            ["C'est pourquoi l'inductance diminue. Le champ magnétique à "
             "l'intérieur du noyau s'en trouve réduit.",
             "Le champ magnétique ne pénètre presque plus dans le noyau : la "
             "section utile et l'inductance diminuent."],
            ["[question:EC301]", "Comme pour le condensateur, une constante de "
             "temps mesure la durée du phénomène. Pour une bobine en série "
             "avec une résistance :\n\n$\\tau = \\frac{L}{R}$\n\n"
             "Avec $L$ en henrys et $R$ en ohms, $\\tau$ est en secondes. "
             "Après 5 constantes de temps, le courant est pratiquement établi."
             "\n\n[question:EC301]\n[question:T3-013]\n[question:T3-028]"],
            ["$X_{\\textrm{L}}$", "$X_L$"],
            ["[question:EC303]", "[question:EC303]\n[question:T3-006]"],
        ],
        'figures': {
            '207': "Bobines de plusieurs formes, dont un gros tore bobiné, avec "
                   "une échelle d'un centimètre.",
            '942': "Symboles de la bobine : sans noyau, à noyau de fer avec un "
                   "trait, à noyau de ferrite avec un trait pointillé, et "
                   "variable avec une flèche.",
            '948': "Bobine cylindrique de longueur l, avec N spires autour d'un "
                   "noyau de section A.",
            '1016': "Une pile, un interrupteur, une résistance R et une bobine "
                    "L en série.",
            '186': "La tension aux bornes de la bobine est maximale au départ, "
                   "puis tombe vers zéro.",
        },
        'corriges': {
            'EA102': "L'inductance se mesure en henrys. En radio, on rencontre "
                     "surtout des microhenrys.",
            'EC305': "Comprimer la bobine diminue l, qui est au dénominateur : "
                     "l'inductance augmente.",
            'EC306': "Longueur double, inductance deux fois plus petite : "
                     "12 / 2 = 6 µH.",
            'EC307': "N est au carré : deux fois plus de spires donnent 4 fois "
                     "plus d'inductance, soit 48 µH.",
            'EC304': "Même un fil droit a une petite inductance. Elle compte "
                     "aux fréquences élevées.",
            'EB204': "Le fer, le cobalt et le nickel sont ferromagnétiques. Le "
                     "cuivre et l'aluminium ne le sont pas.",
            'EB205': "Les courants de Foucault repoussent le champ hors du "
                     "métal, ce qui réduit la section utile.",
            'EC301': "La tension est maximale à la fermeture, puis elle "
                     "disparaît quand le courant est établi.",
            'EC302': "La bobine freine l'établissement du courant dans la "
                     "lampe 2 : la lampe 1 s'allume en premier.",
            'EC303': "La fréquence est au numérateur : quand elle augmente, la "
                     "réactance augmente.",
        },
        'essentiel': [
            'L\'inductance varie avec le carré du nombre de spires.',
            'Comprimer la bobine ou ajouter un noyau de ferrite augmente '
            'l\'inductance.',
            'Une bobine s\'oppose aux variations du courant. En continu établi, '
            'elle se comporte comme un fil.',
            r'$X_L = 2\pi f L$ : la réactance augmente avec la fréquence.',
        ],
    },
    'reihenschaltung_spule': {
        'niveau': 'A', 'duree': 4,
        'titre': 'Groupements de bobines',
        'objectif': "Calculer l'inductance de bobines en série ou en parallèle.",
        'etapes': ['En série', 'En parallèle'],
        'couper': ["Pour le montage en parallèle de bobines"],
        'remplacer': [
            ["Avec l'inductance totale $L_{\\mathrm{tot}}$ et les inductances "
             "individuelles $L_1, L_2, L_3, \\dots$\n\n", ""],
            ["Dans la question suivante, veille à convertir toutes les valeurs "
             "du calcul dans la même unité !",
             "Attention à convertir toutes les valeurs dans la même unité."],
            ["[question:AD102]", "[question:AD102]\n[question:T3-011]"],
            ["ce sont d'ailleurs les inverses",
             "ce sont les inverses"],
            [r"\frac{1}{L_3} + \dots $", r"\frac{1}{L_3} + \dots $"
             "\n\nCes règles valent pour des bobines dont les champs ne "
             "s'influencent pas.\n\n[question:T3-010]"],
        ],
        'figures': {
            '291': "Longue bobine cylindrique avec de nombreux fils soudés à "
                   "différents endroits de l'enroulement.",
        },
        'corriges': {
            'AD102': "En microhenrys : 2,2 + 33 + 150 = 185,2 µH.",
        },
        'essentiel': [
            'En série, les inductances s\'additionnent.',
            'En parallèle, les inverses s\'additionnent.',
            'Les bobines suivent les mêmes règles que les résistances.',
        ],
    },
    'phase': {
        'niveau': 'A', 'duree': 6,
        'titre': 'La phase et le déphasage',
        'objectif': "Lire un angle de phase et mesurer le décalage entre deux "
                    "signaux.",
        'etapes': ['Un tour, une période', 'Deux signaux décalés'],
        'couper': ["Deux signaux différents peuvent présenter"],
        'retirer': [
            ["Ce mouvement de rotation peut en outre", "[picture:878",
             "Ce mouvement de rotation peut aussi être représenté par une "
             "flèche tournante, comme sur la figure [ref:a_phasenwinkel_zeit]."
             "\n\n"],
            ["Une oscillation sinusoïdale peut toujours être conçue",
             "[question:AB302]",
             "Un tour complet correspond à une période $T$. On peut donc "
             "graduer l'axe horizontal de trois façons : en temps, en degrés "
             "ou en radians.\n\n"
             "| Partie du tour | Temps | Degrés | Radians |\n"
             "| Quart de tour | T/4 | 90° | π/2 |\n"
             "| Demi-tour | T/2 | 180° | π |\n"
             "| Trois quarts | 3T/4 | 270° | 3π/2 |\n"
             "| Tour complet | T | 360° | 2π |\n"
             "[table:a_angles:Les repères à connaître]\n\n"],
            ["Celui-ci apparaît par exemple", "[question:AB303]",
             "Il apparaît par exemple dans les circuits qui contiennent des "
             "condensateurs ou des bobines. Pour le trouver, on mesure le "
             "décalage dans le temps $\\Delta t$ entre deux points semblables, "
             "puis on le compare à la période :\n\n"
             "$\\varphi = \\frac{\\Delta t}{T} \\cdot \\qty{360}{\\degree}$\n\n"
             "- Déphasage nul : les signaux sont *en phase*.\n"
             "- 90° : ils sont *en quadrature*.\n"
             "- 180° : ils sont *en opposition de phase*.\n\n"],
        ],
        'remplacer': [
            ["(principe du générateur, p. ex. au moyen d'un générateur dans "
             "une centrale électrique)", "(c'est le principe des générateurs "
             "des centrales électriques)"],
            ["Pour cette raison, on peut associer un axe temporel à une "
             "tension alternative sinusoïdale. ", ""],
            ["[question:AB303]", "[question:AB303]\n[question:T4-019]\n"
             "[question:T4-018]"],
        ],
        'figures': {
            '878': "À gauche, une flèche tourne sur un cercle. À droite, la "
                   "sinusoïde correspondante, avec trois axes gradués en temps, "
                   "en degrés et en radians.",
        },
        'corriges': {
            'AB302': "Le minimum de la sinusoïde se trouve aux trois quarts de "
                     "la période : 270°, soit 3π/2.",
            'AB303': "Le décalage est d'un huitième de période : 360 / 8 = 45°.",
        },
        'essentiel': [
            'Une période complète vaut 360°, ou 2π radians.',
            r'Déphasage : $\varphi = 360° \cdot \Delta t / T$.',
            '180° : les deux signaux sont en opposition de phase.',
        ],
    },
    'kondensator_2': {
        'niveau': 'A', 'duree': 15,
        'titre': 'Le condensateur en alternatif',
        'objectif': "Calculer une réactance capacitive et comprendre pourquoi "
                    "elle ne chauffe pas.",
        'etapes': ['La réactance', 'Calculer la réactance',
                   'Le courant en avance', 'Une puissance nulle en moyenne',
                   'Les pertes'],
        'sans_separateurs': True,
        'couper': ["La formule permet de calculer la réactance",
                   "Si l'on compare le courant et la tension",
                   "Le déphasage entre tension et courant est donc",
                   "Si un condensateur s'échauffe malgré tout"],
        'retirer': [
            ["Dans la classe E, nous avons déjà fait connaissance",
             "un condensateur se comporte comme une", "En tension alternative, "],
            ["Nous avions d'abord retenu que", "Si l'on diminue la fréquence",
             ""],
            ["Dans la classe A, nous voulons", "[question:AC102]",
             "Cette résistance particulière s'appelle une *réactance*. Par "
             "convention, celle du condensateur est comptée négative. Les "
             "barres de la formule indiquent qu'on en calcule la valeur sans "
             "le signe.\n\n"],
            ["Pour les lectrices et lecteurs ayant", "Il en ressort que",
             "Avec les nombres complexes, la réactance capacitive s'écrit\n\n"
             "$X_C = \\frac{1}{j\\omega C} = \\frac{-j}{\\omega C}$\n\n"
             "où $j$ représente l'unité imaginaire $\\sqrt{-1}$.\n\n"],
            ["Des appareils de mesure modernes", "[question:AC104]",
             "La formule permet de calculer la réactance. Il faut mettre la "
             "fréquence en hertz et la capacité en farads.\n\n"
             "<exemple>\n10 pF à 100 MHz :\n\n"
             "$|X_C| = \\frac{1}{2\\pi \\cdot 10^{8} \\cdot 10 \\cdot "
             "10^{-12}} = \\qty{159}{\\ohm}$\n</exemple>\n\n"
             "<tip>\nUn raccourci pratique : avec la fréquence en MHz et la "
             "capacité en pF, $|X_C| \\approx 159000 / (f \\cdot C)$.\n"
             "</tip>\n\n"
             "Les analyseurs d'antenne et les analyseurs de réseau (VNA) "
             "mesurent directement cette réactance selon la fréquence.\n\n"
             "[question:T3-003]\n"],
            ["Dans la question suivante, c'est la capacité", "[question:AC108]",
             "On peut aussi chercher la capacité. La loi d'Ohm donne d'abord "
             "la réactance, puis on retourne la formule :\n\n"
             "$C = \\frac{1}{2\\pi \\cdot f \\cdot |X_C|}$\n\n"],
            ["Si l'on effectue une mesure simultanée", "Cela signifie que",
             "Si l'on compare le courant et la tension d'un condensateur à "
             "l'oscilloscope, le résultat est d'abord surprenant : ils sont "
             "déphasés de $\\qty{90}{\\degree}$, et le courant est en avance "
             "sur la tension.\n\n"],
            ["La ligne rouge de la figure", "[question:AC101]", "\n\n"],
            ["[photo:268:", "<tip>", ""],
            ["Moyen mnémotechnique", "\n</tip>",
             "Pour s'en souvenir : il faut d'abord que le courant apporte des "
             "charges, et seulement ensuite la tension monte."],
            ["La tangente décrit en effet", r"$\tan\delta = \frac{R}",
             "Dans ce triangle, la tangente de l'angle $\\delta$ est le rapport "
             "entre les pertes $R$ et la réactance $X_C$ :\n\n"],
            ["Par cette addition complexe", "</indepth>", ""],
        ],
        'remplacer': [
            ["L'arrière-plan se trouve dans le calcul complexe des courants "
             "alternatifs, qui n'est pas strictement nécessaire pour l'examen "
             "radioamateur.", "L'explication, pour les curieux, passe par les "
             "nombres complexes."],
            ["non seulement négative, mais aussi complexe",
             "négative et imaginaire"],
            [", que nous examinerons encore plus précisément dans ce chapitre",
             ""],
            ["également représentée sur la figure [ref:a_blindleistung_"
             "kondensator].", "également représentée sur la figure."],
            ["[question:AC103]", "[question:AC103]\n[question:T3-027]"],
            [" (Equivalent Series Resistance)", ""],
            [" (Quality Factor)", ""],
            ["Grâce au calcul complexe des courants alternatifs, on peut "
             "représenter la réactance $X_C$ avec les pertes parasites $R$ "
             "sous forme d'un diagramme de Fresnel : ",
             "On peut représenter la réactance $X_C$ et les pertes $R$ par un "
             "triangle :"],
            ["$\\tan\\delta$ dans le diagramme de Fresnel complexe",
             "L'angle de pertes"],
            ["Le produit $U \\cdot I$ donne la courbe de puissance verte",
             "La puissance (en vert) est le produit de U et I"],
        ],
        'figures': {
            '943': "Tension en bleu, courant en rouge, en avance d'un quart de "
                   "période. La puissance, en vert, est tantôt positive, tantôt "
                   "négative.",
            '1065': "Un condensateur avec une résistance d'isolement en "
                    "parallèle, puis une résistance et une bobine en série.",
            '1066': "Triangle rectangle : R horizontal, X vertical, Z en "
                    "diagonale. L'angle delta est entre Z et X.",
        },
        'corriges': {
            'AC102': "La réactance du condensateur est négative. La formule "
                     "contient la fréquence et la capacité.",
            'AC104': "1 / (2π × 100 000 000 × 0,000 000 000 01) ≈ 159 Ω.",
            'AC105': "159 000 / (145 × 50) ≈ 22 Ω.",
            'AC106': "159 000 / (100 × 100) = 15,9 Ω.",
            'AC107': "159 000 / (435 × 100) ≈ 3,7 Ω.",
            'AC108': "Réactance : 16 V / 0,032 A = 500 Ω. Puis C = 1 / (2π × 50 "
                     "× 500) ≈ 6,37 µF.",
            'AC101': "Dans un condensateur, le courant est en avance de 90° sur "
                     "la tension.",
            'AC111': "Un condensateur rend toute l'énergie qu'il reçoit : la "
                     "puissance active est pratiquement nulle.",
            'AC103': "Une réactance idéale ne chauffe pas. Seule une résistance "
                     "transforme l'énergie en chaleur.",
            'AC109': "Le diélectrique et les connexions d'un condensateur réel "
                     "ont des pertes.",
            'AC110': "Q = 1 / tan δ : le facteur de pertes est l'inverse du "
                     "facteur de qualité.",
        },
        'essentiel': [
            r'$|X_C| = 1 / (2\pi f C)$, en ohms.',
            'Le courant est en avance de 90° sur la tension.',
            'Un condensateur idéal ne consomme aucune puissance active.',
            r'Facteur de qualité : $Q = 1 / \tan\delta$.',
        ],
    },
    'spule_2': {
        'niveau': 'A', 'duree': 15,
        'titre': 'La bobine en alternatif',
        'objectif': "Calculer une réactance inductive, une bobine sur tore, et "
                    "connaître les pertes.",
        'etapes': ['La réactance', 'Calculer la réactance',
                   'Le courant en retard', 'Les pertes', 'Bobiner sur un tore',
                   'Blinder une bobine'],
        'sans_separateurs': True,
        'couper': ["La formule permet de calculer la réactance",
                   "De manière semblable au condensateur, un déphasage",
                   "Si une bobine chauffe dans des applications",
                   "L'inductance augmente quand le nombre",
                   "Pour éviter qu'une bobine rayonne"],
        'retirer': [
            ["Dans la classe E, nous nous sommes aussi",
             "En courant continu, la bobine a", ""],
            ["Pour les lectrices et lecteurs ayant", "Il en ressort que",
             "Avec les nombres complexes, la réactance inductive s'écrit\n\n"
             "$X_L = j\\omega L$\n\n"
             "où $j$ représente l'unité imaginaire $\\sqrt{-1}$.\n\n"],
            ["Avec un analyseur de réseau vectoriel", "[question:AC204]",
             "La formule permet de calculer la réactance. Il faut mettre la "
             "fréquence en hertz et l'inductance en henrys.\n\n"
             "<exemple>\n3 µH à 100 MHz :\n\n"
             "$|X_L| = 2\\pi \\cdot 10^{8} \\cdot 3 \\cdot 10^{-6} = "
             "\\qty{1885}{\\ohm}$\n</exemple>\n\n"
             "<tip>\nLes mégahertz et les microhenrys se compensent. On peut "
             "calculer directement 6,28 × 100 × 3 = 1884.\n</tip>\n\n"
             "[question:T3-002]\n[question:T3-004]\n"],
            [" La ligne rouge de la figure", "<tip>", "\n\n"],
            ["Moyen mnémotechnique", "\n</tip>",
             "La bobine s'oppose aux variations du courant : la tension est là "
             "tout de suite, le courant suit avec du retard."],
            ["Nous avons maintenant fait connaissance avec la réactance",
             "Nous avons également déjà fait connaissance", ""],
            ["Nous avons également déjà fait connaissance",
             "l'inductance augmente quand", ""],
            ["Pour blinder un champ magnétique", "Les pots de blindage",
             "Pour éviter qu'une bobine rayonne et perturbe ses voisines, on "
             "l'enferme dans un boîtier métallique conducteur. En haute "
             "fréquence, les courants induits dans ce boîtier s'opposent au "
             "champ. La photo montre des bobines dans leurs pots de blindage. "],
            ["Si un matériau magnétiquement perméable", "</indepth>",
             "Un noyau de fer ou de ferrite renforce le champ magnétique. La "
             "densité de flux magnétique $B$, en teslas, se calcule ainsi :"
             "\n\n$B = \\mu_0 \\cdot \\mu_r \\cdot H$\n\n"
             "où $\\mu_r$ est la perméabilité relative du noyau. Elle vaut 1 "
             "pour l'air.\n"],
            ["Le calcul de l'inductance s'écrit alors", "<attention>",
             "L'inductance se calcule alors très simplement :\n\n"
             "$L = N^2 \\cdot A_\\text{L}$\n\n"
             "Pour trouver le nombre de spires, on retourne la formule :\n\n"
             "$N = \\sqrt{\\frac{L}{A_\\text{L}}}$\n\n"],
        ],
        'remplacer': [
            ["L'arrière-plan se trouve de nouveau dans le calcul complexe des "
             "courants alternatifs, qui n'est pas strictement nécessaire pour "
             "l'examen radioamateur.", "Là encore, l'explication passe par les "
             "nombres complexes."],
            ["non seulement positive, mais aussi complexe",
             "positive et imaginaire"],
            [", que nous examinerons encore plus précisément dans ce chapitre",
             ""],
            ["l'inductance augmente quand le nombre",
             "L'inductance augmente quand le nombre"],
            ["$X_{\\textrm{L}}$", "$X_L$"],
            ["Le produit $U \\cdot I$ donne la courbe de puissance verte",
             "La puissance (en vert) est le produit de U et I"],
            ["ce qu'on appelle la valeur $A_\\text{L}$ du matériau du noyau.",
             "la valeur $A_\\text{L}$ du noyau.\n"],
            ["s'y ajoute encore l'effet de peau, qui réduit en apparence la "
             "section du fil.",
             "s'y ajoute encore l'*effet de peau* : en haute fréquence, le "
             "courant ne circule plus que près de la surface du fil. La "
             "section utile diminue et la résistance augmente."],
            ["[question:AC209]",
             "Pour une bobine, le facteur de qualité est le rapport entre la "
             "réactance et la résistance de pertes :\n\n"
             "$Q = \\frac{X_L}{R}$\n\n[question:AC209]\n[question:T3-021]\n"
             "[question:T3-022]"],
        ],
        'figures': {
            '270': "Tore jaune en poudre de fer, marqué T68-6.",
            '271': "Tore de ferrite gris foncé.",
            '333': "Circuit imprimé avec plusieurs petits boîtiers métalliques "
                   "carrés, percés d'un trou sur le dessus.",
            '944': "Tension en bleu, courant en rouge, en retard d'un quart de "
                   "période. La puissance, en vert, est tantôt positive, tantôt "
                   "négative.",
        },
        'corriges': {
            'AC202': "La réactance de la bobine est positive. La formule "
                     "contient la fréquence et l'inductance.",
            'AC203': "En continu, seule la petite résistance du fil limite le "
                     "courant. En alternatif s'ajoute la réactance : le courant "
                     "est plus petit.",
            'AC204': "2π × 100 000 000 × 0,000 003 ≈ 1885 Ω.",
            'AC201': "Dans une bobine, le courant est en retard de 90° sur la "
                     "tension.",
            'AC209': "Q = 1 / tan δ : le facteur de pertes est l'inverse du "
                     "facteur de qualité.",
            'AC211': "La ferrite donne une grande inductance avec peu de "
                     "spires : c'est le choix habituel pour une self de choc.",
            'AC205': "14² × 1,5 = 196 × 1,5 = 294 nH, soit 0,294 µH.",
            'AC206': "300² × 1250 = 112 500 000 nH, soit 112,5 mH.",
            'AC207': "2 mH = 2 000 000 nH. 2 000 000 / 250 = 8000, et la racine "
                     "de 8000 vaut environ 89.",
            'AC208': "12 µH = 12 000 nH. 12 000 / 30 = 400, et la racine de 400 "
                     "vaut 20.",
            'AC210': "Un boîtier métallique conducteur retient le champ de la "
                     "bobine.",
        },
        'essentiel': [
            r'$|X_L| = 2\pi f L$, en ohms.',
            'Le courant est en retard de 90° sur la tension.',
            r'Sur un tore : $L = N^2 \cdot A_\text{L}$.',
            'L\'effet de peau augmente les pertes en haute fréquence.',
        ],
    },
    'reihe_parallel_gemischt': {
        'niveau': 'A', 'duree': 10,
        'titre': 'L\'impédance',
        'objectif': "Combiner des capacités et calculer l'impédance d'un "
                    "circuit série.",
        'etapes': ['Des capacités cachées', 'Résistance et réactance ensemble',
                   'Calculer une impédance'],
        'sans_separateurs': True,
        'couper': ["Dans les circuits en courant alternatif apparaissent",
                   "Pour la question suivante, il faut d'abord"],
        'retirer': [
            ["Dans la classe E, nous avons déjà appris comment",
             "Dans les circuits oscillants parallèles", ""],
            ["Il est particulièrement important de faire", "[question:AD103]",
             ""],
            ["Dans la classe E, nous avons appris que", "\n\n",
             "Ce sont les inverses des capacités qui s'additionnent :"],
            ["Ici aussi, les capacités doivent être", "[question:AD101]", ""],
        ],
        'remplacer': [
            ["Dans l'exercice suivant, les capacités des condensateurs et la "
             "capacité propre de la bobine peuvent être additionnées "
             "directement, car elles sont en parallèle les unes des autres.",
             "Cette capacité propre est en parallèle avec les condensateurs du "
             "circuit : elle s'ajoute donc directement aux leurs."],
            ["Dans l'exercice suivant, trois condensateurs sont montés en "
             "série.", "Et si les condensateurs sont en série ?"],
            [", comme nous les avons déjà rencontrées avec les condensateurs "
             "et les bobines", ", celles des condensateurs et des bobines"],
            [", comme sur la figure [ref:a_dreieck] :", " :"],
            ["est désignée comme impédance apparente $|Z|$.",
             "est l'*impédance* $Z$."],
            ["illustrant le calcul de l'impédance apparente $|Z|$ à partir de "
             "la résistance active $R$ et de la réactance $X$",
             "de l'impédance"],
            ["L'impédance apparente peut se calculer avec le théorème de "
             "Pythagore (cf. recueil de formules) :",
             "La valeur de l'impédance se calcule avec le théorème de "
             "Pythagore :"],
            ["La lettre $Z$ est utilisée pour ce qu'on appelle l'impédance. "
             "Pour les calculs de ce chapitre, il suffit toutefois de "
             "considérer le module $|Z|$ comme la résistance totale en "
             "courant alternatif du circuit.",
             "L'impédance s'exprime en ohms. Elle n'existe qu'en courant "
             "alternatif : un ohmmètre ne peut pas la mesurer.\n\n"
             "Si le circuit contient à la fois une bobine et un condensateur, "
             "leurs réactances agissent en sens opposés et se retranchent :"
             "\n\n$X = X_L - |X_C|$\n\n"
             "[question:AA101]\n[question:T4-028]\n\n"
             "La phase dépend du composant. Avec une bobine, le courant est en "
             "retard sur la tension. Avec un condensateur, il est en avance. "
             "Plus la résistance est grande devant la réactance, plus le "
             "déphasage est faible.\n\n[question:T4-027]"],
            ["La question suivante porte sur le calcul de l'impédance "
             "apparente d'un montage en série d'une résistance et d'une "
             "bobine. Nous calculons",
             "Avec une résistance et une bobine en série, la méthode est la "
             "même. Nous calculons"],
            [" Ici aussi, il faut faire attention aux puissances de dix pour "
             "que le calcul soit effectué correctement.", ""],
            ["Pour la question suivante, avant de pouvoir appliquer le "
             "théorème de Pythagore, il faut calculer la réactance $X_C$ du "
             "condensateur à $\\qty{1}{\\mega\\hertz}$. Nous utilisons pour "
             "cela la formule de la réactance d'un condensateur.",
             "Pour la question suivante, il faut d'abord calculer la réactance "
             "du condensateur à la fréquence donnée, puis appliquer le "
             "théorème de Pythagore."],
        ],
        'figures': {
            '1067': "Triangle rectangle : R horizontal, X vertical, Z en "
                    "diagonale.",
        },
        'corriges': {
            'AD103': "En picofarads : 100 + 1500 + 220 + 1 = 1821 pF.",
            'AD101': "En picofarads : 1/100 + 1/47 + 1/22 ≈ 0,0767, et "
                     "1/0,0767 ≈ 13 pF. En série, le résultat est toujours plus "
                     "petit que la plus petite capacité.",
            'AA101': "L'impédance se mesure en ohms, comme une résistance.",
            'AD104': "Réactance : 159 000 / (1 × 1000) = 159 Ω. Puis √(100² + "
                     "159²) ≈ 188 Ω.",
            'AD105': "Réactance : 6,28 × 1 × 100 = 628 Ω. Puis √(100² + 628²) ≈ "
                     "636 Ω.",
        },
        'essentiel': [
            r'$|Z| = \sqrt{R^2 + X^2}$ : la résistance et la réactance ne '
            r'''s'additionnent pas directement.''',
            'Les réactances d\'une bobine et d\'un condensateur se retranchent.',
            'Une bobine a aussi une petite capacité propre, en parallèle.',
        ],
    },
    'uebertrager_1': {
        'niveau': 'E', 'duree': 9,
        'titre': 'Le transformateur',
        'objectif': "Calculer une tension ou un nombre de spires.",
        'etapes': ['Deux bobines, un noyau', 'Le rapport de transformation',
                   'S\'entraîner'],
        'couper': ["Dans la question suivante, on cherche le nombre"],
        'remplacer': [
            ["Grâce à l'auto-induction dans les bobines, on peut",
             "Grâce à l'induction entre deux bobines voisines, on peut"],
            [", transférer de l'énergie entre deux bobines,",
             ", transférer de l'énergie de l'une à l'autre,"],
            ["Le transformateur peut alors surchauffer fortement et, dans le "
             "pire des cas, griller.",
             "Le transformateur peut alors surchauffer fortement et, dans le "
             "pire des cas, griller.\n\n[question:T10-006]"],
            [r"15 &= \frac", r"15 = \frac"],
            [r"$U_S = \frac{\qty{230}{\volt}}{5}$",
             r"$U_S = \frac{\qty{230}{\volt}}{5} = \qty{46}{\volt}$"],
            ["[question:EC401]", "[question:T10-002]\n[question:EC401]"],
            ["\n\nLe transformateur suivant élève la tension de sortie $U_S$ ; "
             "le nombre de spires secondaire doit donc être supérieur au "
             "nombre de spires primaire.", ""],
        ],
        'corriges_suivants': ['EC401', 'EC402', 'EC403', 'EC404'],
        'figures': {
            '239': "Transformateur avec deux enroulements placés l'un au-dessus "
                   "de l'autre.",
            '1017': "Symbole du transformateur : deux bobines face à face, le "
                    "primaire à gauche et le secondaire à droite.",
        },
        'corriges': {},
        'essentiel': [
            'Un transformateur ne fonctionne qu\'avec une tension variable.',
            r'$U_P / U_S = N_P / N_S$ : les tensions suivent les nombres de '
            r'spires.',
            'Plus de spires au secondaire : la tension monte. Moins de spires : '
            'elle baisse.',
        ],
    },
    'uebertrager_2': {
        'niveau': 'A', 'duree': 13,
        'titre': 'Transformer courants et impédances',
        'objectif': "Calculer les courants d'un transformateur et adapter une "
                    "impédance.",
        'etapes': ['Les courants', 'La section du fil',
                   'Le rapport d\'impédances', 'Adapter une antenne'],
        'sans_separateurs': True,
        'couper': ["Comme les lignes parcourues par un courant",
                   "L'un des domaines d'application les plus",
                   "Comme exemple, considérons une antenne"],
        'retirer': [
            ["Dans la classe E, nous avons déjà appris", "Si le champ magnétique",
             "Le transformateur repose sur l'induction électromagnétique. "],
            ["Dans la classe E, nous avons déjà rencontré", "Pour les courants",
             "Nous connaissons déjà le rapport de transformation $m$ entre les "
             "tensions. "],
            ["Avec cette formule, qui se trouve aussi", "[question:AC302]",
             "Si la tension est divisée par 10, le courant est donc multiplié "
             "par 10. Dans un transformateur idéal, la puissance est la même "
             "des deux côtés.\n\n"],
            ["Selon la VDE", "</indepth>",
             "Dans un fusible, le fil est choisi exprès très fin. La densité de "
             "courant peut y atteindre $\\qty{3000}{\\ampere\\per\\milli\\meter"
             "\\squared}$ avant la coupure.\n"],
            ["Essaie maintenant de répondre", "[question:AC307]",
             "La section d'un fil rond se calcule avec son diamètre $d$ :\n\n"
             "$A = \\frac{\\pi \\cdot d^2}{4}$\n\n"],
            ["Dérivation de la formule de transformation", "</indepth>",
             "D'où vient ce carré ? La puissance est la même des deux côtés :"
             "\n\n$\\frac{{U_p}^2}{Z_p} = \\frac{{U_s}^2}{Z_s}$\n\n"
             "On en tire le rapport des impédances :\n\n"
             "$\\frac{Z_p}{Z_s} = \\frac{{U_p}^2}{{U_s}^2} = m^2$\n"],
            ["Essaie maintenant de résoudre par toi-même", "[question:AC305]",
             ""],
        ],
        'remplacer': [
            ["[question:AC302]", "[question:AC302]\n[question:T10-003]\n\n"
             "En réalité, une petite partie de la puissance est perdue en "
             "chaleur. Le *rendement* est le rapport entre la puissance "
             "fournie et la puissance absorbée.\n\n[question:T10-007]\n"
             "[question:T10-030]"],
            [", selon les normes applicables,", ","],
            ["La formule de calcul s'écrit (voir recueil de formules — "
             "mot-clé : capacité de charge des enroulements) :",
             "Le courant admissible se calcule ainsi :"],
            ["**adaptation d'impédance**", "*adaptation d'impédance*"],
            ["Nous trouvons dans le recueil de formules la formule du rapport "
             "de transformation $m$ :",
             "Le rapport de transformation $m$ donne aussi le rapport des "
             "impédances :"],
            [" Ou, dit autrement, un rapport de spires donné conduit à un "
             "rapport d'impédances quadratiquement plus élevé.",
             " Avec 3 fois plus de spires, l'impédance est 9 fois plus grande."
             "\n\n[question:T10-004]\n[question:T10-005]"],
            [", que nous étudierons plus précisément dans un chapitre "
             "ultérieur", ""],
            [r"$Z_p:Z_s = \qty{50}{\ohm}:\qty{2450}{\ohm} = 1:49$",
             "de 1:49"],
            [r"Cela signifie $m^2 = 1:49$ et donc "
             r"$m=\sqrt{1}:\sqrt{49}=1:7$.",
             "Le rapport des spires est la racine de ce rapport, soit 1:7."],
            ["le rapport est de 1:49", "le rapport d'impédances est de 1:49"],
            ["Cela signifie que le côté primaire ne doit avoir",
             "Le côté primaire ne doit donc avoir"],
            [", p. ex. $N_p=1$ et $N_s=7$", ""],
            [r"$2:14$ (cf. figure [ref:a_unun])", "2:14, comme sur la photo"],
            [r"$1:7$, une", "1:7, une"],
            ["Exemple de transformateur unun avec un rapport de spires de 2 à "
             "14, les côtés primaire et secondaire étant bobinés ensemble en "
             "bifilaire (torsadés)",
             "Transformateur « unun » : 2 spires au primaire, 14 au "
             "secondaire"],
        ],
        'figures': {
            '332': "Boîtier transparent contenant un tore bobiné et une prise "
                   "coaxiale.",
            '260': "Câble de 50 ohms, self de choc sur la ligne, puis "
                   "transformateur 1:7 relié à un fil d'une demi-longueur "
                   "d'onde.",
        },
        'corriges': {
            'AC301': "Il faut un champ magnétique qui varie, donc un courant "
                     "variable dans la bobine voisine.",
            'AC302': "m = 230 / 6 ≈ 38,3. Le courant primaire est divisé "
                     "d'autant : 1,15 / 38,3 = 0,03 A, soit 30 mA.",
            'AC307': "Section : π × 0,5² / 4 ≈ 0,196 mm². Courant : 0,196 × 2,5 "
                     "≈ 0,49 A.",
            'AC306': "2500 / 50 = 50, et la racine de 50 vaut environ 7 : "
                     "rapport 1:7.",
            'AC303': "Rapport de spires 1:4, donc rapport d'impédances 1:16. "
                     "16 kΩ / 16 = 1 kΩ.",
            'AC304': "Rapport de spires 1:4, donc rapport d'impédances 1:16. "
                     "6,4 kΩ / 16 = 0,4 kΩ.",
            'AC305': "450 / 50 = 9, et la racine de 9 vaut 3 : rapport 3:1.",
        },
        'essentiel': [
            r'$I_S / I_P = N_P / N_S$ : le courant varie en sens inverse de la '
            r'tension.',
            'Le rapport des impédances est le carré du rapport des spires.',
            'Pour trouver le rapport de spires, prendre la racine du rapport '
            'des impédances.',
        ],
    },
}
