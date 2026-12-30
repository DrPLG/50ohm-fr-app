"""Chapitre « Modulations » (options expliquées dans lecons.py)."""

CLASSES = r'''
Le droit et le journal de bord ne parlent pas de « BLU » ou de « FM ». Ils emploient un code de trois caractères : la *classe d'émission*. Il vient du Règlement des radiocommunications.

Chaque caractère répond à une question :

1. la première lettre : comment la porteuse est-elle modulée ?
2. le chiffre : par quel signal est-elle modulée ?
3. la dernière lettre : quelle information est transmise ?

La téléphonie en BLU s'écrit ainsi J3E : J pour la bande latérale unique, 3 pour un signal analogique, E pour la téléphonie.

[question:R4-012]
[question:R4-013]
[question:R4-014]

---

| l: Lettre | X: Modulation de la porteuse |
| A | amplitude, double bande latérale |
| R | bande latérale unique, porteuse réduite |
| H | bande latérale unique, porteuse complète |
| J | bande latérale unique, porteuse supprimée |
| C | bande latérale résiduelle |
| F | fréquence |
| G | phase |
| N | porteuse non modulée |
[table:premiere:Premier caractère]

[question:R4-026]
[question:R4-023]
[question:R4-024]
[question:R4-001]
[question:R4-025]

---

| l: Chiffre | X: Signal modulant |
| 0 | aucun |
| 1 | une voie numérique, sans sous-porteuse |
| 2 | une voie numérique, avec sous-porteuse |
| 3 | une voie analogique |
| 7 | plusieurs voies numériques |
| 8 | plusieurs voies analogiques |
[table:deuxieme:Deuxième caractère]

Le Morse obtenu en coupant la porteuse est un signal « numérique » : il n'a que deux états. Il porte donc le chiffre 1. Si une tonalité manipulée module l'émetteur, elle sert de *sous-porteuse* : c'est le chiffre 2.

[question:R4-015]
[question:R4-016]
[question:R4-017]
[question:R4-018]

---

| l: Lettre | X: Information transmise |
| N | aucune |
| A | télégraphie auditive (à l'oreille) |
| B | télégraphie automatique (par une machine) |
| C | fac-similé (image fixe) |
| D | données |
| E | téléphonie |
| F | télévision |
| W | combinaison de plusieurs types |
[table:troisieme:Troisième caractère]

<attention>
Une même lettre change de sens selon sa place. En première position, F désigne la modulation de fréquence. En dernière position, F désigne la télévision.
</attention>

[question:R4-019]
[question:R4-020]
[question:R4-021]
[question:R4-022]
[question:R4-030]

---

Voici les classes les plus courantes :

| l: Classe | X: Émission |
| A1A | Morse, par coupure de la porteuse |
| A3E | téléphonie en AM |
| J3E | téléphonie en BLU |
| F3E | téléphonie en FM |
| G3E | téléphonie en modulation de phase |
| F1B | télétype (RTTY) par déplacement de fréquence |
| F2D | données par sous-porteuse en FM |
[table:courantes:Classes courantes]

Pour les autres, décomposez le code caractère par caractère.

[question:R4-007]
[question:R4-002]
[question:R4-003]
[question:R4-005]
[question:R4-004]
[question:R4-006]
[question:R4-008]
[question:R4-009]
[question:R4-010]
[question:R4-011]
[question:R4-027]
'''

BANDE = r'''
La *largeur de bande* d'un signal est la place qu'il occupe dans le spectre. C'est la différence entre sa fréquence la plus haute et sa fréquence la plus basse. Elle se mesure en hertz ($\unit{\hertz}$).

[question:EA105]

Un signal ne s'arrête pas net. Le Règlement des radiocommunications retient donc la bande qui contient $\qty{99}{\percent}$ de la puissance moyenne. Il reste au plus $\qty{0,5}{\percent}$ de la puissance en dessous, et $\qty{0,5}{\percent}$ au-dessus.

[picture:1121:bandbreite_leistungsverteilung:Répartition de la puissance d'une émission]

[question:AE101]

<indepth>
Pour mesurer la largeur de bande d'une émission, il faut un analyseur de spectre.

Pour un filtre ou un récepteur, on emploie une autre définition : la largeur entre les deux points où la puissance est tombée à la moitié du maximum, soit $\qty{-3}{\dB}$.

[picture:1044:e_bandbreite:Largeur de bande à mi-puissance]
</indepth>

---

La réglementation française plafonne la largeur de bande occupée, selon la fréquence d'émission. Ces plafonds valent pour tous les modes.

| l: Fréquence d'émission | l: Largeur maximale |
| en dessous de 28 MHz | 6 kHz |
| de 28 à 144 MHz | 12 kHz |
| de 144 à 225 MHz | 20 kHz |
| au-dessus de 225 MHz | pas de limite chiffrée |
[table:plafonds:Largeur de bande occupée en France]

La BLU, avec moins de 3 kHz, tient partout. La télévision d'amateur demande plusieurs mégahertz : elle n'est possible qu'à partir de la bande des 430 MHz.

[question:R8-024]
[question:R8-025]
[question:R8-026]

---

'''

LECONS = {
    'rauch_und_morsezeichen': {
        'niveau': 'N', 'duree': 7,
        'titre': 'Moduler une porteuse',
        'objectif': "Comprendre ce qu'est une porteuse et ce que veut dire "
                    "la moduler.",
        'etapes': ['Des signaux de fumée', 'Le Morse', 'Porteuse et '
                   'modulation'],
        'remplacer': [
            ["Avec un manipulateur comme celui de la figure [ref:n_cwtast]",
             "Avec un manipulateur, comme ceux de la photo [ref:n_cwtast]"],
            ["Ce procédé de transmission est aussi appelé Continuous Wave "
             "(CW).",
             "Ce procédé de transmission est aussi appelé *CW* (Continuous "
             "Wave)."],
            [" Nous apprendrons le code Morse complet dans un chapitre "
             "ultérieur.", ""],
            ["La figure [ref:n_cqcq_horiz] représente l'émission de la "
             "séquence « CQ » en télégraphie Morse.",
             "La figure [ref:n_cqcq_horiz] montre deux fois l'appel « CQ » "
             "en Morse."],
            [" C'est l'objet des sections suivantes.",
             " C'est l'objet des leçons suivantes.\n\n<attention>\nLa "
             "porteuse ne doit pas s'établir ni s'arrêter trop brusquement. "
             "Des fronts trop raides élargissent le signal : les stations "
             "voisines entendent des claquements.\n</attention>\n\n"
             "[question:T9-030]"],
        ],
        'corriges': {
            'NE201': "La porteuse est présente ou absente, au rythme du "
                     "manipulateur.",
            'NE101': "Moduler, c'est modifier la porteuse pour lui faire "
                     "transporter une information.",
        },
        'figures': {
            '104': "Dessin : une personne couvre un feu d'une couverture. Trois nuages de fumée forment les signes I, un cœur et U.",
            '109': "Trois manipulateurs Morse : une pioche, un manipulateur semi-automatique et une clé à deux palettes.",
            '216': "Les signes Morse des lettres C et Q, écrits deux fois.",
        },
        'essentiel': [
            "La porteuse est une oscillation haute fréquence.",
            "La moduler, c'est la modifier pour transmettre une information.",
            'En CW, on établit et on coupe la porteuse.',
        ],
    },
    'modulationsarten': {
        'niveau': 'N', 'duree': 5,
        'titre': 'Amplitude ou fréquence ?',
        'objectif': "Reconnaître une porteuse pure, une AM et une FM sur un "
                    "dessin.",
        'etapes': ['Une porteuse pure', "Modifier l'amplitude ou la "
                   "fréquence"],
        'retirer': [["<france>", "", ""]],
        'remplacer': [
            ["Souvenons-nous : nous avons rencontré deux propriétés "
             "importantes", "Deux propriétés décrivent la force et le rythme"],
            ["\n---\nCes deux propriétés",
             "\nQuand ces propriétés ne changent pas, la porteuse n'est pas "
             "modulée. Elle n'occupe qu'une seule fréquence et ne transporte "
             "aucune information.\n\n"
             "[picture:904:e_unmodulierter_traeger:Porteuse non modulée]\n\n"
             "[question:EE101]\n\n---\nCes deux propriétés"],
            [" Nous en aborderons quelques-uns dans la suite du cours.",
             " On peut par exemple modifier la phase. Nous y reviendrons à "
             "la fin du chapitre."],
        ],
        'corriges': {
            'EE101': "L'amplitude et la fréquence restent constantes, et la "
                     "courbe n'a pas de cassure.",
        },
        'figures': {
            '790': "Une sinusoïde. L'amplitude va de la ligne du zéro au sommet, la période d'une oscillation à la suivante.",
            '904': "Une sinusoïde régulière : même hauteur et même écart partout.",
            '905': "Une sinusoïde de fréquence constante, tantôt haute, tantôt basse.",
            '906': "Une sinusoïde de hauteur constante, tantôt serrée, tantôt étirée.",
        },
        'essentiel': [
            "Porteuse non modulée : amplitude et fréquence constantes.",
            "AM : l'amplitude change, pas la fréquence.",
            "FM : la fréquence change, pas l'amplitude.",
        ],
    },
    'emissionsklassen': {
        'niveau': 'N', 'duree': 15,
        'texte': CLASSES,
        'titre': "Les classes d'émission",
        'objectif': "Lire un code comme J3E ou F2D.",
        'etapes': ['Trois caractères', 'La première lettre', 'Le chiffre',
                   'La dernière lettre', 'Lire une classe entière'],
        'figures': {},
        'essentiel': [
            "Première lettre : la modulation. A amplitude, J bande latérale "
            "unique, F fréquence, G phase.",
            'Chiffre : le signal. 1 numérique, 2 numérique avec '
            'sous-porteuse, 3 analogique.',
            "Dernière lettre : l'information. A Morse à l'oreille, B "
            "machine, D données, E téléphonie, F télévision.",
            'A1A : Morse. A3E : AM. J3E : BLU. F3E : FM.',
        ],
    },
    'sprachsignale': {
        'niveau': 'N', 'duree': 5,
        'titre': 'La voix, un signal à transmettre',
        'objectif': "Lire le spectre d'un signal vocal.",
        'etapes': ['Du son au signal électrique', 'Un spectre simplifié'],
        'remplacer': [
            ["\n[include:spektrum_sprachsignale]\n", ""],
            ["Dans la suite, nous nous intéressons surtout à la modulation de "
             "la voix. Il nous faut d'abord comprendre ce qui caractérise la "
             "voix. ", ""],
            ["L'axe X", "L'axe horizontal"], ["L'axe Y", "L'axe vertical"],
            ["en spectre d'amplitude", "sous forme de spectre"],
            ["La voix humaine dans le spectre d'amplitude",
             "Spectre de la voix humaine"],
            ["La figure [ref:n_sprachspektrum_symbolisch]",
             "La première figure"],
            ["La figure [ref:n_sprachspektrum_beispiel]",
             "La seconde figure"],
        ],
        'figures': {
            '742': "Courbe de l'amplitude selon la fréquence, de 20 Hz à 20 kHz. Elle est haute de 100 à 500 Hz et s'effondre au-delà de 10 kHz.",
            '730': "Une surface entre les sons graves, à gauche et forts, et les sons aigus, à droite et plus faibles.",
            '475': "Une surface de 0,3 à 2,7 kHz, un peu plus haute à gauche.",
        },
        'essentiel': [
            'Le microphone change le son en signal électrique.',
            'La voix tient dans une bande de 300 Hz à environ 3 kHz.',
            'Le signal qui module la porteuse est le signal modulant.',
        ],
    },
    'am': {
        'niveau': 'N', 'duree': 9,
        'titre': "La modulation d'amplitude",
        'objectif': "Savoir quelles fréquences contient un signal AM.",
        'etapes': ["Faire varier l'amplitude", 'Deux bandes latérales',
                   'La largeur de bande'],
        'couper': ["Pour moduler un signal vocal en AM",
                   "La largeur de bande occupée par l'AM"],
        'retirer': [
            ["*Pourquoi des fréquences supplémentaires", "[picture:738",
             "<indepth>\n*Pourquoi des fréquences supplémentaires ?* Prenons "
             "le chemin inverse et additionnons plusieurs sinusoïdes de "
             "fréquences différentes.\n\n"],
            ["Reste la question", "[picture:739",
             "On obtient une oscillation déformée :\n\n"],
            ["Ce sont simplement deux points", "[question:NE202]",
             "Ce sont deux façons de voir la même chose. Une porteuse dont "
             "l'amplitude varie est une somme de plusieurs sinusoïdes : la "
             "porteuse et les bandes latérales.\n</indepth>\n\n"],
        ],
        'remplacer': [
            ["Nous avons déjà rencontré le cas le plus simple",
             "[question:NE202]\n\nNous avons déjà rencontré le cas le plus "
             "simple"],
            ["</indepth>\n\n[question:NE202]\n", "</indepth>\n\n"],
            ["Le diagramme en chute d'eau de la figure [ref:n_Wasserfall0]",
             "Le diagramme en cascade (waterfall) de la figure "
             "[ref:n_Wasserfall0]"],
            ["Dans notre exemple de la section précédente",
             "Dans l'exemple de la leçon précédente"],
            ["largeur de bande de $\\qty{5400}{\\hertz}$.",
             "largeur de bande de $\\qty{5400}{\\hertz}$.\n\n"
             "[question:T9-025]\n\nUn son de fréquence unique donne trois "
             "fréquences : la porteuse, la porteuse moins ce son, et la "
             "porteuse plus ce son.\n\n[question:T9-026]"],
        ],
        'corriges': {
            'NE202': "En modulation d'amplitude, seule l'amplitude change.",
            'NE206': "L'AM contient la porteuse et ses deux bandes "
                     "latérales.",
        },
        'figures': {
            '716': "Diagramme en cascade sur 60 secondes : une ligne fine et constante au milieu, et des traces symétriques de chaque côté.",
            '738': "Trois sinusoïdes de fréquences différentes.",
            '739': "La somme des trois : une courbe irrégulière.",
            '476': "Un trait haut à la fréquence de la porteuse, entre deux bandes symétriques.",
        },
        'essentiel': [
            "En AM, l'amplitude de la porteuse suit le signal modulant.",
            'Un signal AM contient la porteuse et deux bandes latérales.',
            'Largeur de bande : deux fois la fréquence BF la plus haute.',
        ],
    },
    'am_2': {
        'niveau': 'A', 'duree': 7,
        'titre': 'Le taux de modulation',
        'objectif': "Reconnaître une surmodulation et calculer un taux de "
                    "modulation.",
        'etapes': ['De 0 à 100 %', 'La surmodulation', 'Calculer le taux'],
        'remplacer': [
            ["la porteuse est excursionnée en totalité",
             "la modulation est complète"],
            [" (avec la figure [ref:modulationsgrad] du recueil de "
             "formules)", " (voir la figure [ref:modulationsgrad])"],
            ["Essaie maintenant, dans la question suivante, de relever les "
             "valeurs et de calculer le taux de modulation $m$ :",
             "Sur un oscillogramme, on relève l'amplitude la plus grande et "
             "la plus petite de l'enveloppe. Le taux vaut leur différence "
             "divisée par leur somme :\n\n$m = \\frac{\\hat{U}_\\mathrm{max}"
             " - \\hat{U}_\\mathrm{min}}{\\hat{U}_\\mathrm{max} + "
             "\\hat{U}_\\mathrm{min}}$\n\nAvec 10 V et 6 V : 4 / 16 = 0,25, "
             "soit 25 %."],
        ],
        'corriges': {
            'AE201': "L'enveloppe descend juste à zéro, sans y rester.",
            'AE204': "Au-delà de 100 %, le signal est écrêté et déborde sur "
                     "les fréquences voisines.",
            'AE203': "La porteuse disparaît pendant un moment : l'enveloppe "
                     "reste à zéro.",
            'AE202': "Maximum : 3 divisions. Minimum : 1 division. "
                     "(3 − 1) / (3 + 1) = 0,5, soit 50 %.",
        },
        'figures': {
            '27': "Une bande de hauteur constante.",
            '26': "Une bande dont la hauteur ondule légèrement.",
            '24': "Une bande qui se pince jusqu'à zéro, en un seul point.",
            '28': "Des fuseaux séparés par des intervalles où le signal est nul.",
            '328': "L'enveloppe ondule autour de l'amplitude de la porteuse, notée Ûp. L'écart maximal est noté Ûmod.",
        },
        'essentiel': [
            "Taux de modulation : amplitude du signal modulant / amplitude "
            "de la porteuse.",
            "À 100 %, l'enveloppe descend juste à zéro.",
            'Au-delà, il y a surmodulation : distorsion et splatter.',
        ],
    },
    'ssb': {
        'niveau': 'N', 'duree': 8,
        'titre': 'La bande latérale unique',
        'objectif': "Comprendre ce que la BLU supprime, et distinguer LSB et "
                    "USB.",
        'etapes': ['Supprimer ce qui ne sert pas', 'LSB ou USB'],
        'remplacer': [
            ["La dénomination anglaise single-sideband modulation, abrégée "
             "*SSB*, est la plus courante.",
             "En français, on l'abrège en *BLU*. L'abréviation anglaise "
             "*SSB*, pour single sideband, est très courante aussi."],
            ["soit $\\qty{2700}{\\hertz}$ — donc un peu moins de la moitié "
             "de la largeur de bande de l'AM.",
             "elle vaut $\\qty{2700}{\\hertz}$ : de $\\qty{300}{\\hertz}$ à "
             "$\\qty{3}{\\kilo\\hertz}$. C'est un peu moins de la moitié de "
             "la largeur de bande de l'AM, $\\qty{6}{\\kilo\\hertz}$."],
            ["celle du signal modulé", "celle du signal modulant"],
            ["[question:NE203]\n",
             "[question:NE205]\n\n[question:NE203]\n\n[question:T9-028]\n"],
            ["[question:NE207]\n\n[question:NE205]", "[question:NE207]"],
        ],
        'corriges': {
            'NE205': "La bande a est sous la porteuse : LSB. La bande b est "
                     "au-dessus : USB.",
            'NE203': "La BLU supprime la porteuse et une bande latérale.",
            'NE204': "L comme lower, inférieure. U comme upper, supérieure.",
            'NE208': "Une seule bande, au-dessous de la fréquence de la "
                     "porteuse, et pas de porteuse.",
            'NE207': "Une seule bande, au-dessus de la fréquence de la "
                     "porteuse, et pas de porteuse.",
        },
        'figures': {
            '482': "La porteuse au milieu, une bande a au-dessous et une bande b au-dessus.",
            '743': "Pour un signal de 300 Hz à 3 kHz : l'AM occupe 6 kHz, l'USB et la LSB 2,7 kHz, au-dessus ou au-dessous de la porteuse.",
        },
        'essentiel': [
            "La BLU n'émet qu'une bande latérale, sans porteuse.",
            'LSB : bande inférieure. USB : bande supérieure.',
            "Toute la puissance sert à l'information.",
        ],
    },
    'ssb_2': {
        'niveau': 'E', 'duree': 13,
        'titre': 'La BLU en pratique',
        'objectif': "Calculer la fréquence émise en BLU et régler son "
                    "microphone.",
        'etapes': ['Calculer la fréquence émise', 'Une bande étroite',
                   'Et la CW ?',
                   "2,7 kHz suffisent", 'Le gain du microphone'],
        'couper': ["Pour éviter de perturber les stations voisines dans",
                   "Des perturbations des stations voisines"],
        'retirer': [
            ["En classe N, nous avons appris", "Avec la modulation à bande "
             "latérale unique", ""],
        ],
        'remplacer': [
            ["La figure [ref:e_ssb_einzelsignal] en montre deux exemples : "
             "si l'on", "Si l'on"],
            ["Les questions suivantes peuvent être résolues selon ce "
             "schéma.\n", ""],
            ["[question:EE204]\n",
             "[question:EE204]\n\nUn signal vocal contient de nombreuses "
             "fréquences. En USB, le signal émis va de la porteuse plus la "
             "fréquence BF la plus basse à la porteuse plus la fréquence BF "
             "la plus haute.\n\n[question:T9-027]\n"],
            ["Comme nous l'avons déjà appris en classe N au sujet de la "
             "télégraphie Morse en *Continuous Wave* (CW), une porteuse "
             "haute fréquence constante y est mise en marche et arrêtée "
             "selon un certain rythme. Les signaux CW",
             "En *CW*, on établit et on coupe une porteuse constante. Les "
             "signaux CW"],
            ["Cette largeur de bande est tout à fait suffisante pour une "
             "bonne intelligibilité de la parole. C'est pourquoi le",
             "Cette largeur suffit pour bien comprendre la parole. Le"],
            [" Nous y reviendrons plus en détail dans le chapitre sur le "
             "compresseur de dynamique. ", ""],
            [" (ni trop fort, ni trop faible)", " : ni trop fort, ni trop "
             "faible"],
            ["-\\qty{1}{\\kilo\\hertz}", "- \\qty{1}{\\kilo\\hertz}"],
            ["[picture:1056:e_ssb_einzelsignal:Bandes latérales en AM et en "
             "SSB]", "[picture:1056:e_ssb_einzelsignal:Un son de 1 kHz en "
             "USB et en LSB]"],
        ],
        'corriges': {
            'EE203': "En USB, on ajoute : 21,250 MHz + 0,001 MHz = 21,251 "
                     "MHz.",
            'EE204': "En LSB, on retranche : 3,650 MHz − 0,002 MHz = 3,648 "
                     "MHz.",
            'EE202': "La BLU déplace le signal BF vers la haute fréquence, "
                     "sans l'élargir.",
            'EE201': "L'AM occupe deux fois la fréquence BF la plus haute. "
                     "La BLU n'a qu'une bande latérale.",
            'EE207': "Une seule porteuse coupée lentement occupe quelques "
                     "centaines de hertz.",
            'EJ211': "Au-delà de 3 kHz, le son n'apporte presque rien à la "
                     "compréhension.",
            'EJ210': "De 300 Hz à 3 kHz : 2,7 kHz.",
            'EF310': "Le filtre laisse passer une seule bande latérale, à "
                     "peu près aussi large que la voix.",
            'EJ215': "Les étages saturent. Le signal s'élargit et déborde "
                     "sur les voisins.",
            'EE206': "En BLU, la puissance émise suit l'amplitude du signal "
                     "BF.",
            'EE205': "Moins de signal BF, donc moins de puissance HF.",
        },
        'figures': {
            '1056': "Un son de 1 kHz et une porteuse de 7,100 MHz : 7,101 MHz en USB, 7,099 MHz en LSB.",
            '743': "Pour un signal de 300 Hz à 3 kHz : l'AM occupe 6 kHz, l'USB et la LSB 2,7 kHz.",
        },
        'essentiel': [
            'USB : porteuse + BF. LSB : porteuse − BF.',
            'La BLU occupe la largeur du signal BF : 2,7 kHz au plus.',
            'De la plus étroite à la plus large : CW, BLU, AM.',
            'Trop de gain au microphone : splatter. Trop peu : faible '
            'puissance.',
        ],
    },
    'senderausgangsleistung': {
        'niveau': 'E', 'duree': 8,
        'titre': 'La puissance de crête',
        'objectif': "Savoir où et comment se mesure la puissance d'un "
                    "émetteur.",
        'etapes': ['Pourquoi la mesurer', "À la sortie de l'émetteur",
                   'Puissance de crête, puissance moyenne'],
        'retirer': [
            ["Les radioamateurs sont légalement tenus", "---",
             "En France, la puissance d'un émetteur d'amateur est limitée. "
             "Sauf sur trois bandes basses, la limite porte sur la "
             "*puissance en crête* à la sortie de l'émetteur. En anglais, on "
             "parle de Peak Envelope Power, ou *PEP*.\n\nLa limite dépend de "
             "la bande :\n\n"
             "| l: Bandes | l: Puissance maximale |\n"
             "| de 1,8 à 24,99 MHz | 500 W |\n"
             "| de 28 à 29,7 MHz | 250 W |\n"
             "| à partir de 50 MHz | 120 W |\n"
             "[table:puissances:Puissance en crête autorisée en France]\n\n"
             "Les bandes de 136 kHz, 472 kHz et 5 MHz ont des limites "
             "particulières, exprimées en puissance rayonnée. L'opérateur "
             "doit disposer d'un indicateur de puissance.\n\n"],
            ["<france>", "", ""],
        ],
        'remplacer': [
            [" La manière de mesurer exactement la PEP — par exemple à "
             "l'aide d'un oscilloscope — ne sera traitée en détail qu'en "
             "classe A.", " La leçon suivante montre comment la mesurer avec "
             "un oscilloscope."],
            ["Avec ce raisonnement, on peut identifier très facilement la "
             "bonne réponse à la question suivante.", ""],
            ["[question:EB501]\n", "[question:EB501]\n[question:R5-015]\n"],
            ["le manipulateur morse", "le manipulateur Morse"],
        ],
        'corriges': {
            'EF401': "On mesure à la prise de sortie, avant le ROS-mètre, "
                     "les filtres et le câble.",
            'EF402': "Sans signal BF, un émetteur BLU n'émet rien. Il faut "
                     "un ou deux sons d'amplitude constante.",
            'EB501': "Les mots à repérer : une période de la haute "
                     "fréquence, au sommet de l'enveloppe.",
            'EB502': "Les mots à repérer : un intervalle de temps long par "
                     "rapport à la modulation.",
        },
        'figures': {
            '916': "Un émetteur-récepteur, un ROS-mètre, un filtre passe-bas et une antenne. La puissance de sortie se mesure juste après l'émetteur.",
            '875': "Une porteuse dont l'enveloppe varie. Une période est marquée en rouge au sommet de l'enveloppe.",
        },
        'essentiel': [
            "La puissance se mesure à la sortie de l'émetteur, avant tout "
            "accessoire.",
            "PEP : puissance moyenne sur une période HF, au sommet de "
            "l'enveloppe.",
            'Puissance moyenne : sur une durée longue par rapport à la '
            'modulation.',
        ],
    },
    'ssb_3': {
        'niveau': 'A', 'duree': 13,
        'titre': 'Le signal à deux tons',
        'objectif': "Contrôler un émetteur BLU et calculer sa puissance de "
                    "crête.",
        'etapes': ['Un signal propre', 'Un ton, deux tons',
                   'Mesurer la puissance de crête'],
        'couper': ["L'oscilloscope permet aussi"],
        'retirer': [
            ["Pour les exercices suivants, il faut déterminer",
             "La PEP décrit",
             "L'oscilloscope permet aussi de mesurer la puissance de crête "
             "(PEP). "],
            ["La tension de crête servant au calcul", "[picture:875",
             "\n\nOn relève l'amplitude $\\hat{U}$ au sommet de l'enveloppe, "
             "du milieu de l'écran jusqu'en haut. Sur une charge $R$ :\n\n"
             "$P = \\frac{\\hat{U}^2}{2 \\cdot R}$\n\nExemple : "
             "$\\qty{50}{\\volt}$ de crête sur $\\qty{50}{\\ohm}$ donnent "
             "2500 / 100 = 25 W.\n\n<attention>\nTenez compte de la sonde. "
             "Une sonde 10:1 divise la tension par 10 : il faut multiplier "
             "la valeur lue par 10.\n</attention>\n\n"],
        ],
        'remplacer': [
            ["Afin de réduire la largeur de bande maximale d'un signal SSB "
             "émis et d'utiliser efficacement le spectre de fréquences "
             "disponible, la", "La"],
            ["dépasser $\\qty{2,7}{\\kilo\\hertz}$. Cela",
             "dépasser $\\qty{2,7}{\\kilo\\hertz}$. Cela"],
            ["requis.\n[question:AE205]", "requis.\n\n[question:AE205]"],
            ["concerné.\n[question:AE213]", "concerné.\n\n[question:AE213]"],
            ["un battement de la HF de $\\qty{500}{\\hertz}$, qui devrait "
             "dans le cas idéal être sinusoïdal",
             "un battement de $\\qty{500}{\\hertz}$. Dans le cas idéal, "
             "l'enveloppe est faite d'arches de sinusoïde"],
            ["La figure [ref:a_ssb_zweiton] montre en 1. un signal à un ton, "
             "c'est-à-dire un simple ton BF sinusoïdal. En 2. et 3. est "
             "représentée la façon dont ce signal à un ton est transposé sur "
             "la HF en AM respectivement en SSB.",
             "Sur la figure [ref:a_ssb_zweiton], la courbe 1 est un seul son "
             "BF. Les courbes 2 et 3 montrent ce que l'on émet en AM, puis en "
             "BLU."],
            ["En 4. est visible un signal utile à deux tons, constitué de la "
             "superposition de deux tons sinusoïdaux",
             "La courbe 4 est un signal à deux tons : la superposition de "
             "deux sons"],
            ["En 5. et 6. est montrée la façon dont ce signal à deux tons "
             "est transposé sur la HF en AM respectivement en SSB.",
             "Les courbes 5 et 6 montrent ce que l'on émet en AM, puis en "
             "BLU."],
            ["Dans le signal SSB à deux tons en 6. apparaissent",
             "Dans la courbe 6 apparaissent"],
            ["Le signal SSB en 3.", "La courbe 3"],
            ["par ex. utiliser", "par exemple utiliser"],
        ],
        'corriges': {
            'AE208': "La largeur émise en BLU est celle du signal BF.",
            'AE209': "2,7 kHz par signal, plus une petite marge.",
            'AE205': "Trop de modulation déforme le signal, qui déborde.",
            'AE213': "Chaque voix est différente. L'égaliseur renforce ou "
                     "atténue certaines fréquences.",
            'AI304': "L'oscilloscope montre la forme de l'enveloppe. Sa "
                     "bande passante doit couvrir la HF.",
            'AE207': "L'enveloppe est faite d'arches qui se touchent au "
                     "zéro, sans porteuse : c'est la BLU à deux tons.",
            'AI305': "2 divisions × 50 V = 100 V de crête. "
                     "100² / (2 × 50) = 100 W.",
            'AI306': "2 divisions × 3 V = 6 V, soit 60 V avec la sonde 10:1. "
                     "60² / (2 × 50) = 36 W.",
        },
        'figures': {
            '1092': "Six courbes : un son BF, son émission en AM (enveloppe qui ondule) et en BLU (enveloppe constante) ; puis deux sons, leur émission en AM et en BLU (enveloppe en arches).",
            '875': "Une porteuse dont l'enveloppe varie. Une période est marquée en rouge au sommet de l'enveloppe.",
        },
        'essentiel': [
            'Signal BF limité à 2,7 kHz, stations BLU espacées de 3 kHz.',
            "Deux tons en BLU donnent une enveloppe en arches.",
            "$P_\\mathrm{PEP} = \\hat{U}^2 / (2 R)$, sans oublier le rapport "
            "de la sonde.",
        ],
    },
    'dynamik_compressor_2': {
        'niveau': 'A', 'duree': 7,
        'titre': 'Le compresseur de dynamique',
        'objectif': "Savoir ce que fait un compresseur, et ne pas en "
                    "abuser.",
        'etapes': ['Rapprocher le fort et le faible', 'Sans excès'],
        'couper': ["Lors de l'emploi d'un compresseur de parole"],
        'remplacer': [
            ["[question:AE210]\n", "[question:EF306]\n[question:AE210]\n"],
            ["Un *compresseur de dynamique BF, ou processeur de parole BF*, "
             "travaille comme processeur de parole en vue de réduire la plage "
             "de dynamique dans la modulation — les composantes fortes du "
             "signal sont moins amplifiées",
             "Un *compresseur de dynamique BF*, ou processeur de parole, "
             "réduit cette plage. Les composantes fortes du signal sont moins "
             "amplifiées"],
            ["Principe de fonctionnement d'un compresseur",
             "Au-delà d'un seuil, la sortie augmente moins que l'entrée"],
            ["  1. Réglage du gain du microphone sans activation du Dynamic "
             "Compressor, de telle sorte que l'indicateur ALC de "
             "l'émetteur-récepteur réagisse tout juste, respectivement se "
             "situe dans sa plage de régulation.",
             "1. Régler le gain du microphone sans le compresseur. "
             "L'indicateur ALC doit réagir tout juste."],
            ["Pour un réglage optimal du Dynamic Compressor, il faut "
             "procéder comme suit :", "Pour bien régler le compresseur :\n"],
        ],
        'retirer': [
            ["  2. Activation progressive du Dynamic Compressor", "</tip>",
             "2. Augmenter peu à peu la compression, en demandant à un "
             "correspondant si le signal reste clair.\n\nOn peut aussi "
             "s'écouter avec un second récepteur, l'émetteur étant relié à "
             "une charge fictive. On ne dérange ainsi personne.\n"],
        ],
        'corriges': {
            'EF306': "Il réduit l'écart entre les sons faibles et les sons "
                     "forts.",
            'AE210': "Dynamique : l'écart entre le plus faible et le plus "
                     "fort. Le compresseur le réduit.",
            'AE211': "Les passages faibles sont relevés. La puissance de "
                     "crête, elle, ne change pas.",
            'AE212': "Trop comprimée, la voix devient artificielle et le "
                     "bruit de fond remonte.",
        },
        'figures': {
            '1043': "Un signal d'entrée à deux bosses inégales passe par une caractéristique qui se redresse au-delà d'un seuil. À la sortie, la grande bosse est réduite et la petite est intacte.",
        },
        'essentiel': [
            "Le compresseur réduit l'écart entre sons forts et faibles.",
            'La puissance moyenne augmente, pas la puissance de crête.',
            'Trop de compression rend la voix moins intelligible.',
        ],
    },
    'fm': {
        'niveau': 'N', 'duree': 8,
        'titre': 'La modulation de fréquence',
        'objectif': "Comprendre la FM, l'excursion et leur effet sur la "
                    "puissance.",
        'etapes': ['Faire varier la fréquence', "L'excursion",
                   'Une puissance constante'],
        'couper': ["Comme l'amplitude de la porteuse n'est pas modifiée"],
        'retirer': [
            ["Il faut aussi tenir compte, dans ce contexte",
             "Si l'excursion ne peut pas être réglée",
             "En France, une émission d'amateur ne doit pas occuper plus de "
             "$\\qty{20}{\\kilo\\hertz}$ sur la bande des $\\qty{2}{\\meter}$."
             "\n\n"],
            ["Si l'excursion ne peut pas être réglée",
             "Dans ces situations",
             "Certains postes anciens ont une excursion fixe trop grande. "
             "Leur émission peut alors atteindre $\\qty{25}{\\kilo\\hertz}$."
             "\n\n"],
        ],
        'remplacer': [
            ["et de la largeur de bande du signal BF",
             "et de la fréquence la plus haute du signal BF"],
            ["un signal BF d'une largeur de $\\qty{3}{\\kilo\\hertz}$",
             "un signal BF montant jusqu'à $\\qty{3}{\\kilo\\hertz}$"],
        ],
        'corriges': {
            'NE301': "En modulation de fréquence, seule la fréquence change.",
            'NE302': "Le nom le dit : c'est la fréquence qui est modifiée.",
            'NE303': "L'amplitude de la porteuse reste constante.",
            'NE306': "Une voix plus faible fait varier la fréquence moins "
                     "loin.",
            'NE304': "L'amplitude ne change pas, la puissance non plus.",
        },
        'figures': {
            '711': "Diagramme en cascade sur 60 secondes : une bande large et irrégulière autour de la fréquence de la porteuse.",
            '357': "Une sinusoïde de hauteur constante, tantôt serrée, tantôt étirée.",
        },
        'essentiel': [
            "En FM, l'amplitude et la puissance restent constantes.",
            "L'excursion est l'écart maximal de la fréquence.",
            "Parler plus fort augmente l'excursion et la largeur de bande.",
        ],
    },
    'fm_2': {
        'niveau': 'E', 'duree': 7,
        'titre': 'Excursion et parasites',
        'objectif': "Savoir ce que transporte l'excursion et pourquoi la FM "
                    "résiste aux parasites.",
        'etapes': ['Reconnaître une FM', "Le rôle de l'excursion",
                   'Peu sensible aux parasites'],
        'couper': ["Du fait que l'information modulée"],
        'retirer': [
            ["En classe N, nous avons déjà appris qu'avec", "l'amplitude de "
             "la porteuse reste au contraire",
             "En modulation de fréquence (FM), "],
            ["<indepth>", "[question:EE306]", ""],
            ["<france>", "", ""],
        ],
        'remplacer': [
            ["Pour respecter les prescriptions légales concernant la largeur "
             "de bande occupée par un signal FM, le",
             "Pour respecter la largeur de bande autorisée, le"],
            ["L'excursion de fréquence du modulateur à l'excursion maximale "
             "du volume est alors soit fixée, soit réglable au moyen d'un "
             "réglage d'excursion.",
             "L'excursion obtenue pour le son le plus fort est soit fixe, "
             "soit réglable."],
        ],
        'corriges': {
            'EE301': "L'amplitude est constante et la fréquence varie : "
                     "c'est de la FM.",
            'EE306': "Plus le son est fort, plus la fréquence s'écarte.",
            'EE304': "La fréquence balaie une plage plus grande.",
            'EE305': "Moins d'excursion, moins de largeur de bande.",
            'EE302': "Les parasites modifient l'amplitude. L'information, "
                     "elle, est dans la fréquence.",
            'EE303': "L'allumage d'un moteur crée des parasites d'amplitude, "
                     "que la FM ignore.",
        },
        'figures': {
            '906': "Une sinusoïde de hauteur constante, tantôt serrée, tantôt étirée.",
            '827': "Un signal BF sinusoïdal déplace la porteuse de Δf vers le haut et vers le bas.",
        },
        'essentiel': [
            "En FM, le volume sonore est transmis par l'excursion.",
            "Plus d'excursion, plus de largeur de bande.",
            "La FM résiste bien aux parasites d'amplitude.",
        ],
    },
    'fm_3': {
        'niveau': 'A', 'duree': 14,
        'titre': 'La règle de Carson',
        'objectif': "Calculer la largeur de bande et l'indice de modulation "
                    "d'une FM.",
        'etapes': ['Une information hors de l\'amplitude',
                   'Volume et hauteur du son', 'Calculer la largeur de '
                   'bande'],
        'retirer': [
            ["Comme nous l'avons déjà appris dans les classes N et E, en",
             " modulation de fréquence", "En"],
            ["Nous allons maintenant examiner comment", "---", ""],
            ["Par la variation de la capacité", "[question:AE303]",
             "Une diode à capacité variable, placée dans un oscillateur, "
             "suffit à produire une FM : le signal BF fait varier sa "
             "capacité, donc la fréquence. La dernière leçon du chapitre "
             "montre le montage.\n\n"],
            ["[picture:155", "La fréquence de modulation influence", ""],
        ],
        'partout': [["f_{\\textrm{p}}", "f"]],
        'remplacer': [
            ["La fréquence de modulation influence ici la fréquence à "
             "laquelle la fréquence de l'oscillateur varie.",
             "Un son plus fort éloigne davantage la fréquence. Un son plus "
             "aigu la fait varier plus souvent."],
            ["par ex. par des étincelles d'allumage, des moteurs électriques "
             "ou similaires",
             "par exemple par l'allumage d'un moteur"],
            ["au fonctionnement en véhicule automobile", "au trafic en "
             "voiture"],
            ["seuls les passages par zéro du signal porteur doivent être "
             "exploités dans le récepteur",
             "le récepteur n'exploite que les passages par zéro du signal"],
            ["À strictement parler, la", "La"],
            ["En première approximation, pour une faible excursion et une "
             "basse fréquence de modulation, la formule de Carson peut être "
             "appliquée. Elle indique", "La *règle de Carson* en donne une "
             "bonne approximation. Elle indique"],
            ["Au moyen de la formule de Carson, la largeur de bande occupée "
             "d'une émission FM peut être calculée lorsque les valeurs de "
             "l'excursion et de la fréquence de modulation sont connues. Par "
             "une transformation appropriée de la formule, les autres "
             "grandeurs peuvent également être calculées.",
             "Exemple : une excursion de 3 kHz et un son de 2 kHz donnent "
             "2 × (3 + 2) = 10 kHz.\n\nPour trouver l'excursion ou la "
             "fréquence de modulation, divisez la largeur de bande par 2, "
             "puis retranchez l'autre valeur."],
            ["[question:AE308]\n", "[question:AE308]\n[question:T9-024]\n"],
        ],
        'ajouter': [("L'indice de modulation",
                     "L'*indice de modulation* compare l'excursion à la "
                     "fréquence de modulation :\n\n"
                     "$m = \\frac{\\Delta f}{f_{\\textrm{mod}}}$\n\n"
                     "Avec une excursion de 5 kHz et un son de 2 kHz, il "
                     "vaut 2,5. C'est un nombre sans unité. En FM, il peut "
                     "dépasser 1 sans créer de distorsion, contrairement au "
                     "taux de modulation de l'AM.\n\n"
                     "[question:T9-023]\n")],
        'corriges': {
            'AE302': "Une étincelle modifie l'amplitude. En FM, "
                     "l'information n'y est pas.",
            'AE303': "La diode change la capacité, donc la fréquence de "
                     "l'oscillateur.",
            'AE301': "Un son de 1 kHz fait varier la fréquence 1000 fois par "
                     "seconde. L'ampleur de la variation dépend, elle, du "
                     "volume.",
            'AE305': "Le récepteur retransforme l'excursion en volume "
                     "sonore.",
            'AE306': "Le signal devient trop large et déborde.",
            'AE307': "Une attaque plus forte augmente l'excursion, donc la "
                     "largeur de bande.",
            'AE304': "La largeur de bande dépend aussi de la fréquence de "
                     "modulation.",
            'AE309': "2 × (1,8 + 2) = 7,6 kHz.",
            'AE308': "2 × (2,5 + 2,7) = 10,4 kHz.",
            'AE311': "10 / 2 = 5 kHz. 5 − 2,5 = 2,5 kHz.",
            'AE312': "10 / 2 = 5 kHz. 5 − 2,7 = 2,3 kHz.",
            'AE310': "Avec 2,5 kHz d'excursion et 2,7 kHz de modulation, on "
                     "occupe 10,4 kHz : cela tient dans 12,5 kHz.",
        },
        'figures': {
            '910': "La porteuse au centre. De chaque côté, l'excursion Δf, puis la fréquence de modulation maximale.",
        },
        'essentiel': [
            'Le volume fixe l\'excursion ; la hauteur du son fixe le rythme '
            'de la variation.',
            'Règle de Carson : $B \\approx 2 \\cdot (\\Delta f + '
            'f_\\mathrm{mod\\,max})$.',
            'Indice de modulation : $m = \\Delta f / f_\\mathrm{mod}$.',
        ],
    },
    'pm': {
        'niveau': 'A', 'duree': 5,
        'titre': 'La modulation de phase',
        'objectif': "Distinguer la modulation de phase de la modulation de "
                    "fréquence.",
        'etapes': ['Décaler la porteuse', 'Phase ou fréquence ?'],
        'couper': ["La modulation de phase et la modulation de fréquence "
                   "appartiennent"],
        'retirer': [
            ["[include:applet_pm]", "\n", ""],
            ["<indepth>", "Les deux types de modulation FM et PM",
             "<indepth>\n"],
            ["Mathématiquement, on peut exprimer", "</indepth>",
             "La fréquence mesure en effet la vitesse à laquelle la phase "
             "change. Un émetteur peut donc produire de la FM avec un "
             "modulateur de phase, si le signal BF est d'abord corrigé.\n"],
        ],
        'remplacer': [
            ["On peut se représenter imagée la modulation de phase",
             "On peut se représenter la modulation de phase"],
            [" Cette variation de la phase se conserve au cours du signal et "
             "varie, par rapport à l'onde porteuse initiale, selon un motif "
             "déterminé. Le résultat est un signal sinusoïdal dont le "
             "« décalage » (phase) s'adapte en permanence, sans que "
             "l'amplitude du signal ne change.",
             " L'amplitude, elle, ne change pas."],
            ["Modulation de phase avec inversion de la phase",
             "Modulation de phase : la courbe saute d'une demi-période"],
            ["\n[question:AE313]",
             "\nSa classe d'émission en téléphonie est G3E."],
            ["La modulation de phase et la modulation de fréquence "
             "appartiennent", "[question:AE313]\n\nLa modulation de phase et "
             "la modulation de fréquence appartiennent"],
        ],
        'corriges': {
            'AE313': "PM vient de l'anglais phase modulation : c'est la "
                     "phase qui change.",
        },
        'figures': {
            '907': "Une sinusoïde de hauteur et de fréquence constantes, avec des cassures là où la phase s'inverse.",
        },
        'essentiel': [
            "En modulation de phase, le signal décale la porteuse dans le "
            "temps.",
            "L'amplitude reste constante, comme en FM.",
            'Les deux sont des modulations angulaires.',
        ],
    },
    'bandbreite': {
        'niveau': 'N', 'duree': 10,
        'titre': 'Rester dans la bande',
        'objectif': "Connaître la largeur de bande autorisée et l'écart à "
                    "garder avec les limites.",
        'etapes': ['Mesurer une largeur de bande', 'Les plafonds français',
                   'Près des limites'],
        'retirer': [
            ["Comme nous l'avons appris, la largeur",
             "Il faut être particulièrement vigilant",
             BANDE],
            ["<france>", "", ""],
        ],
        'remplacer': [
            [", nous ne devons pas appuyer sur le PTT !",
             ", nous ne devons pas émettre !"],
        ],
        'corriges': {
            'EA105': "Une largeur de bande est une différence de "
                     "fréquences.",
            'AE101': "0,5 % de chaque côté : il reste 99 % dans la bande.",
            'NE305': "Le signal s'étend de 15 / 2 = 7,5 kHz de chaque côté.",
        },
        'figures': {
            '1121': "Un spectre dont 99 % de la surface est à l'intérieur de la bande, et 0,5 % de chaque côté.",
            '1044': "Une courbe en cloche. La largeur de bande est prise à 50 % du maximum.",
            '908': "Un signal centré sur 430 MHz : sa moitié gauche sort de la bande des 70 cm.",
            '909': "Un signal centré sur 430,0075 MHz : il est tout entier dans la bande.",
        },
        'essentiel': [
            'La bande occupée contient 99 % de la puissance.',
            'Plafonds : 6 kHz sous 28 MHz, 12 kHz de 28 à 144 MHz, 20 kHz '
            'de 144 à 225 MHz.',
            "En AM et en FM, restez à au moins une demi-largeur de bande de "
            "la limite.",
        ],
    },
    'ask_fsk_afsk': {
        'niveau': 'E', 'duree': 5,
        'titre': 'Moduler avec des 0 et des 1',
        'objectif': "Reconnaître une modulation par déplacement d'amplitude "
                    "ou de fréquence.",
        'etapes': ["Deux amplitudes", 'Deux fréquences'],
        'remplacer': [
            [" Nous montrerons plus loin des procédés dans lesquels on "
             "commute entre plus de deux amplitudes différentes.", ""],
        ],
        'corriges': {
            'EE406': "La hauteur de la courbe passe d'une valeur à une "
                     "autre, la fréquence ne change pas.",
            'EE407': "L'écart entre les oscillations change, leur hauteur "
                     "non.",
        },
        'figures': {
            '700': "Les bits 0 0 1 0 1 1 : la porteuse est basse pour un 0 et haute pour un 1.",
            '703': "Les bits 0 0 1 0 1 1 : la porteuse est moins serrée pour un 0 et plus serrée pour un 1.",
        },
        'essentiel': [
            'ASK : deux amplitudes. La CW en est un cas particulier.',
            'FSK : deux fréquences.',
        ],
    },
    'mischer': {
        'niveau': 'E', 'duree': 9,
        'titre': 'Mélanger deux fréquences',
        'objectif': "Calculer les fréquences qui sortent d'un mélangeur.",
        'etapes': ['Déplacer un signal', 'Le mélangeur', 'Somme et '
                   'différence'],
        'retirer': [
            ["Pour cette question, il suffit d'additionner",
             "Les questions suivantes fonctionnent", ""],
        ],
        'remplacer': [
            ["Les questions suivantes fonctionnent selon le même "
             "principe.\n", ""],
            ["Les barres de valeur absolue $|x|$ signifient que seule la "
             "valeur numérique, sans signe, est considérée. Si $x$ est "
             "négatif, il est rendu positif. Si $x$ est déjà positif, il "
             "reste inchangé.",
             "Les barres $|x|$ indiquent la valeur absolue : on ignore le "
             "signe moins.\n\nExemple : 14 MHz et 5 MHz donnent 19 MHz et "
             "9 MHz."],
            ["$2 * f_\\text{in1} + f_\\text{in2}$, etc",
             "$2 \\cdot f_1 + f_2$"],
            [" (balance-mixer)", ""],
        ],
        'corriges': {
            'EF201': "Somme : 21 + 31,7 = 52,7 MHz. Différence : "
                     "31,7 − 21 = 10,7 MHz.",
            'EF202': "38,7 − 28 = 10,7 MHz et 38,7 + 28 = 66,7 MHz.",
            'EF203': "39 − 30 = 9 MHz et 39 + 30 = 69 MHz.",
            'EF204': "145 − 136 = 9 MHz et 145 + 136 = 281 MHz.",
            'EF205': "145 − 136 = 9 MHz et 145 + 136 = 281 MHz.",
            'EF206': "Le blindage retient les nombreuses fréquences "
                     "produites par le mélange.",
        },
        'figures': {
            '903': "Un cercle barré d'une croix reçoit le signal d'entrée et celui d'un oscillateur. Il en sort la somme et la différence des fréquences.",
        },
        'essentiel': [
            'Un mélangeur donne la somme et la différence des deux '
            'fréquences.',
            'Un filtre garde ensuite le produit voulu.',
            'Un étage mélangeur doit être bien blindé.',
        ],
    },
    'modulatoren': {
        'niveau': 'A', 'duree': 13,
        'titre': 'Produire une AM',
        'objectif': "Reconnaître un modulateur AM et un modulateur "
                    "équilibré.",
        'etapes': ['Une diode', 'Un anneau de diodes', "Équilibrer le "
                   "montage"],
        'retirer': [
            ["La simulation suivante montre", "<indepth>\nUn signal AM", ""],
            ["Un signal AM peut également être décrit", "[picture:1127",
             "Un son de fréquence $f_\\mathrm{m}$ donne trois raies : la "
             "porteuse $f_\\mathrm{p}$, puis $f_\\mathrm{p} - f_\\mathrm{m}$ "
             "et $f_\\mathrm{p} + f_\\mathrm{m}$. La porteuse reste présente "
             "même quand personne ne parle.\n\n"],
            ["Ce principe apparaît clairement", "[question:AD507]", ""],
            ["<indepth>\nLa suppression de la porteuse", "---", ""],
            ["L'applet suivant montre", "[question:AF309]", ""],
            ["---\n\nLe modulateur équilibré constitue", "", ""],
        ],
        'remplacer': [
            [" Un tel montage, nous l'avons déjà rencontré au chapitre "
             "« Mélangeur II » sous le nom de *mélangeur équilibré*. Il y "
             "servait à transposer un signal HF vers une fréquence "
             "intermédiaire. Dans l'émetteur, nous utilisons maintenant le "
             "même principe de base pour produire un signal modulé.",
             " On l'appelle *mélangeur équilibré*, ou modulateur équilibré."],
            ["f_\\mathrm{OSC}", "f_\\mathrm{osc}"],
        ],
        'corriges': {
            'AD507': "Une porteuse de 3,7 MHz et un son de 1 kHz arrivent "
                     "sur une diode, suivie d'un circuit accordé sur 3,7 "
                     "MHz.",
            'AE206': "La symétrie du montage annule la porteuse.",
            'AF302': "Équilibré veut dire symétrique : la porteuse "
                     "s'annule.",
            'AF308': "L'anneau de quatre diodes est la signature du "
                     "modulateur équilibré.",
            'AD510': "La porteuse est supprimée, les deux bandes latérales "
                     "restent.",
            'AF309': "R1 égalise les amplitudes, C1 les phases. La porteuse "
                     "s'annule alors au mieux.",
        },
        'figures': {
            '772': "Une source de 3,7 MHz et une source de 1 kHz arrivent sur une diode. Un circuit oscillant accordé sur 3,7 MHz précède la sortie.",
            '1127': "Trois raies : la bande latérale inférieure, la porteuse et la bande latérale supérieure.",
            '759': "Quatre diodes en anneau reçoivent la BF et le signal de l'oscillateur. Un potentiomètre et un condensateur ajustable équilibrent le montage.",
        },
        'essentiel': [
            'BF et HF sur une diode, puis un circuit accordé : modulateur '
            'AM.',
            'Quatre diodes en anneau : modulateur équilibré.',
            'Sa sortie : deux bandes latérales, sans porteuse (DSB).',
        ],
    },
    'modulatoren_ssb': {
        'section': 'modulatoren',
        'niveau': 'A', 'duree': 11,
        'titre': 'Produire une BLU',
        'objectif': "Suivre le signal dans un émetteur BLU.",
        'etapes': ['Filtrer une bande latérale', 'Un filtre pour LSB et '
                   'USB', "Lire un synoptique"],
        'retirer': [
            ["Nous avons déjà rencontré les diodes",
             "Le modulateur équilibré constitue", ""],
            ["[question:AF305]", "\n", ""],
            ["---\n\nPour produire un signal modulé en fréquence", "",
             "---\n\nVoici la suite des étages d'un émetteur BLU :\n\n"
             "1. l'amplificateur BF, après le microphone ;\n"
             "2. le modulateur équilibré, relié à l'oscillateur de "
             "porteuse ;\n"
             "3. le filtre à quartz, qui garde une bande latérale ;\n"
             "4. un mélangeur, qui déplace le signal vers la bande "
             "d'émission ;\n"
             "5. l'amplificateur HF.\n\n"
             "[question:T9-009]\n[question:T9-010]\n[question:T9-016]\n"
             "[question:AF305]\n"],
        ],
        'remplacer': [
            ["[include:applet_dsp_filter]",
             "[picture:831:a_lsb:LSB : la porteuse est au-dessus du filtre]\n"
             "[picture:940:a_lsb2:LSB : seule la bande inférieure passe]\n"
             "[picture:832:a_usb:USB : la porteuse est au-dessous du filtre]\n"
             "[picture:941:a_usb2:USB : seule la bande supérieure passe]"],
        ],
        'corriges': {
            'AF306': "La BF et l'oscillateur arrivent sur un mélangeur. Il "
                     "en sort un signal DSB : le mélangeur est équilibré.",
            'AF304': "Le modulateur équilibré supprime la porteuse, le "
                     "filtre une bande latérale.",
            'AF303': "Deux étapes : le modulateur équilibré, puis le filtre "
                     "de bande latérale.",
            'AF305': "Entre le modulateur équilibré et le mélangeur, il faut "
                     "un filtre étroit : un filtre à quartz.",
            'AF307': "En USB, la porteuse est sous le filtre : "
                     "9 MHz − 1,5 kHz = 8,9985 MHz.",
        },
        'figures': {
            '500': "Microphone, amplificateur, mélangeur, filtre passe-bande. Un générateur alimente le mélangeur, avec un quartz pour la LSB et un pour l'USB.",
            '831': "Position LSB : quartz de 9001,5 kHz. Le filtre garde la bande de 8998,5 à 9001,2 kHz.",
            '832': "Position USB : quartz de 8998,5 kHz. Le filtre garde la bande de 8998,8 à 9001,5 kHz.",
            '940': "Le filtre garde la bande latérale inférieure, sous 9001,5 kHz.",
            '941': "Le filtre garde la bande latérale supérieure, au-dessus de 8998,5 kHz.",
        },
        'essentiel': [
            'Modulateur équilibré : porteuse supprimée.',
            'Filtre à quartz : une seule bande latérale passe.',
            "On passe de LSB à USB en changeant la fréquence de "
            "l'oscillateur, pas le filtre.",
        ],
    },
    'modulatoren_fm': {
        'section': 'modulatoren',
        'niveau': 'A', 'duree': 6,
        'titre': 'Produire une FM',
        'objectif': "Reconnaître un modulateur FM et un limiteur "
                    "d'excursion.",
        'etapes': ['La diode à capacité variable', "Limiter l'excursion"],
        'retirer': [
            ["Nous avons déjà rencontré les diodes",
             "Pour produire un signal modulé en fréquence", ""],
        ],
        'remplacer': [
            ["(« excursion » FM)", "(l'excursion)"],
            ["Une limitation de l'« excursion » par un réglage et une "
             "limitation de l'amplitude BF est donc nécessaire.",
             "Il faut donc limiter l'amplitude du signal BF."],
            ["à environ la tension de coude des diodes",
             "à leur tension de seuil, environ 0,6 V. Un potentiomètre règle "
             "ensuite l'excursion"],
            ["Les figures [ref:a_fm_modulator_hub1] et "
             "[ref:a_fm_modulator_hub2] en montrent un exemple.",
             "Les deux figures [ref:a_fm_modulator_hub1] en montrent un "
             "exemple."],
            ["Limitation du signal]", "Les crêtes trop hautes sont "
             "coupées]"],
        ],
        'corriges': {
            'AD508': "La diode à capacité variable, dans le circuit de "
                     "l'oscillateur, fait varier la fréquence.",
            'AF310': "Sa capacité suit la tension BF. Elle déplace la "
                     "résonance du circuit.",
            'AD509': "Les deux diodes limitent la tension BF, et le "
                     "potentiomètre la règle. L'excursion en dépend.",
        },
        'figures': {
            '155': "Le signal BF arrive sur une diode à capacité variable, reliée au circuit oscillant d'un oscillateur à transistor.",
            '44': "Microphone, amplificateur, deux diodes tête-bêche, potentiomètre et filtre passe-bas de 3 kHz, vers l'oscillateur.",
            '828': "Un petit signal est amplifié ; ce qui dépasse la limite est coupé.",
        },
        'essentiel': [
            'Une diode à capacité variable dans un oscillateur produit une '
            'FM.',
            "Deux diodes tête-bêche limitent la tension BF, donc "
            "l'excursion.",
        ],
    },
}
