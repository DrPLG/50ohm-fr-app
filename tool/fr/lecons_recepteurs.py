"""Chapitre « Récepteurs » (options expliquées dans lecons.py)."""

FI = ["f_\\text{ZF}", "f_\\text{FI}"]

MICRO = r'''
Le son est une vibration de l'air. Un *microphone* transforme ces vibrations en un signal électrique. C'est un signal BF, très faible : quelques millivolts. Il faut donc l'amplifier avant de l'envoyer au modulateur.

[question:T8-022]

Deux types de microphones sont courants :

* le *microphone dynamique* : une membrane porte une petite bobine, placée dans le champ d'un aimant. Quand la membrane vibre, la bobine bouge et une tension est induite. Il n'a pas besoin d'alimentation.
* le *microphone à électret* : la membrane est l'une des armatures d'un condensateur chargé en permanence. Quand elle vibre, la capacité change. Un petit transistor, logé dans la capsule, amplifie ce signal. Il faut donc l'alimenter.

[question:T8-024]

---

Le *haut-parleur* fait le travail inverse. Le courant BF traverse une bobine placée dans le champ d'un aimant. Une force s'exerce sur la bobine, qui entraîne la membrane. La membrane fait vibrer l'air.

Le haut-parleur électrodynamique et le microphone dynamique ont donc la même constitution. Certains portatifs et interphones utilisent d'ailleurs un seul et même composant pour les deux fonctions.

[question:T8-023]

<tip>
L'impédance d'un haut-parleur est faible : 4 à 8 Ω le plus souvent. L'amplificateur BF doit pouvoir fournir le courant nécessaire.
</tip>
'''

DEBUT_SELECTIVITE = r'''La *sélectivité* d'un récepteur est sa capacité à séparer le signal souhaité des signaux de fréquences voisines.

Elle demande une faible largeur de bande : dans l'idéal, tout juste celle du signal à recevoir.

[question:EF210]
[question:T8-014]

Ne la confondez pas avec la *sensibilité*, qui est la capacité à recevoir des signaux faibles.

---

Dans un superhétérodyne, ce sont les filtres de l'amplificateur FI qui fixent la sélectivité. Leur fréquence ne change jamais : on peut donc les rendre très étroits.

[question:AF205]
[question:AF115]
[question:T8-013]

---

'''

LECONS = {
    'aufbau_empfaenger': {
        'niveau': 'N', 'duree': 8,
        'titre': "Les étages d'un récepteur",
        'objectif': "Suivre le signal de l'antenne au haut-parleur.",
        'etapes': ['Un schéma-bloc', 'De bloc en bloc', 'La sensibilité'],
        'couper': ["Selon sa constitution exacte"],
        'remplacer': [
            [" (Blockdiagramm)", ""],
            [" (Geradeausempfänger)", ""],
            [" (NF en allemand)", ""],
            [" Le fonctionnement d'une diode sera expliqué plus loin, dans "
             "le chapitre « Composants et circuits ».", ""],
            ["[question:NF303]", "[question:NF303]\n\nL'amplificateur HF "
             "placé à l'entrée relève les signaux faibles venus de "
             "l'antenne.\n\n[question:T8-015]\n[question:T8-004]"],
        ],
        'corriges': {
            'NF201': "Le signal va de l'antenne au haut-parleur, à travers "
                     "un démodulateur.",
            'NF303': "Sensible veut dire capable de recevoir un signal "
                     "faible.",
        },
        'figures': {
            '736': "De gauche à droite : 1 antenne, 2 filtre passe-bande, 3 amplificateur, 4 démodulateur à diode, 5 amplificateur, 6 haut-parleur.",
        },
        'essentiel': [
            'Antenne, filtre, ampli HF, démodulateur, ampli BF, '
            'haut-parleur.',
            'Démoduler, c\'est retrouver le signal BF dans la porteuse.',
            'Sensibilité : capacité à recevoir des signaux faibles.',
        ],
    },
    'detektorempfänger': {
        'niveau': 'E', 'duree': 7,
        'titre': 'Le récepteur à détecteur',
        'objectif': "Reconnaître le plus simple des récepteurs.",
        'etapes': ['Une diode et un casque', 'Les limites'],
        'retirer': [
            ["\n---\n", "[picture:799", "\n"],
        ],
        'couper': ["Un récepteur à détecteur ne dispose pas de pile"],
        'remplacer': [
            ["mis en oscillation par un signal de radiodiffusion reçu "
             "[ref:am_detektor_antenne], amené par l'antenne",
             "mis en oscillation par un signal de radiodiffusion reçu par "
             "l'antenne (cf. figure [ref:am_detektor_antenne])"],
            ["[picture:799:am_detektor:", "[picture:799:am_schema:"],
            ["[question:EF101]", "[question:EF101]\n\nUn récepteur dont la "
             "fréquence n'est jamais changée avant le détecteur est un "
             "récepteur *à amplification directe*.\n\n[question:T8-021]\n"
             "[question:T9-017]"],
        ],
        'corriges': {
            'EF101': "Un circuit accordé, une diode et un casque, sans "
                     "aucune alimentation.",
        },
        'figures': {
            '193': "Un boîtier noir avec une bobine en nid d'abeille, un détecteur et un bouton d'accord.",
            '799': "L'antenne, un circuit oscillant parallèle accordable, une diode et un casque de 2,7 kilo-ohms.",
            '800': "Une porteuse modulée en amplitude, au-dessus et au-dessous de zéro.",
            '801': "Le même signal après la diode : seule la moitié positive reste.",
            '802': "Une courbe en dents de scie qui suit les crêtes du signal.",
        },
        'essentiel': [
            'Circuit accordé, diode, casque à haute impédance.',
            "Il n'a pas de pile : l'énergie vient du signal.",
            'Il ne convient qu\'aux émetteurs AM puissants et proches.',
        ],
    },
    'ueberlagerungsempfaenger_einfachsuper_1': {
        'niveau': 'E', 'duree': 16,
        'titre': 'Le récepteur superhétérodyne',
        'objectif': "Comprendre la fréquence intermédiaire et calculer "
                    "l'oscillateur local.",
        'etapes': ["Le défaut de l'amplification directe",
                   'Une fréquence fixe', 'De bons filtres',
                   "Calculer l'oscillateur local", 'La conversion directe'],
        'couper': ["Les récepteurs superhétérodynes peuvent travailler"],
        'retirer': [
            ["Un récepteur superhétérodyne présente cependant",
             "<indepth>", "Le superhétérodyne a aussi un défaut : la "
             "*fréquence image*. Une leçon lui est consacrée.\n\n"],
        ],
        'partout': [["f_\\mathrm{z}", "f_\\text{FI}"]],
        'remplacer': [
            ["Nous avons découvert au chapitre précédent le récepteur à "
             "détecteur, le plus simple des récepteurs. Le récepteur à "
             "détecteur est ce qu'on appelle un récepteur à amplification "
             "directe (Geradeausempfänger), que nous connaissons déjà de la "
             "classe N.",
             "Le récepteur à détecteur est un récepteur à amplification "
             "directe."],
            [" (Trennschärfe)", " : il sépare mal les stations voisines"],
            [" (Überlagerungsempfänger, cf. figure", " (cf. figure"],
            [" dans le langage technique", ""],
            [", angl. Variable Frequency Oscillator)",
             ", Variable Frequency Oscillator), aussi appelé *oscillateur "
             "local*"],
            ["(souvent appelée FI, en allemand ZF)", "(en abrégé FI)"],
            ["[question:EF102]", "[question:EF102]\n[question:T8-030]\n"
             "[question:T9-005]\n[question:T9-006]\n[question:T9-029]\n\n"
             "---\n\nL'oscillateur local peut se trouver au-dessus ou "
             "au-dessous du signal reçu. L'écart est toujours égal à la "
             "FI :\n\n"
             "$f_\\text{o} = f_\\text{e} + f_\\text{FI}$\n\n"
             "$f_\\text{o} = f_\\text{e} - f_\\text{FI}$\n\n"
             "Exemple : pour recevoir 14 MHz avec une FI de 9 MHz, "
             "l'oscillateur doit être à 23 MHz ou à 5 MHz.\n\n"
             "[question:T9-021]\n[question:T9-022]\n"],
        ],
        'corriges': {
            'EF102': "Des filtres fixes sont bien plus étroits que des "
                     "filtres accordables.",
            'EF208': "La différence des deux fréquences doit donner "
                     "directement la BF.",
        },
        'figures': {
            '736': "Antenne, filtre passe-bande, amplificateur, démodulateur à diode, amplificateur et haut-parleur.",
            '803': "Antenne, ampli HF, mélangeur avec VFO, ampli FI, second mélangeur avec BFO, ampli BF et haut-parleur.",
            '913': "Même suite avec les filtres : 3 à 30 MHz à l'entrée, 455 kHz en FI. Le VFO va de 3,455 à 30,455 MHz.",
        },
        'essentiel': [
            'Le mélangeur transpose le signal sur une FI fixe.',
            "L'amplificateur FI apporte le gain et la sélectivité.",
            'Oscillateur local : signal reçu plus ou moins la FI.',
        ],
    },
    'mischer_2': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Le mélangeur du récepteur',
        'objectif': "Savoir pourquoi un mélangeur est non linéaire et "
                    "pourquoi on le préfère équilibré.",
        'etapes': ['Un composant non linéaire', 'Le mélangeur équilibré'],
        'couper': ["Le but d'un mélangeur"],
        'remplacer': [
            ["[include:applet_ringmodulator]",
             "[picture:805:mischer_ringmischer:Mélangeur équilibré, ou "
             "mélangeur en anneau]"],
            ["(voir [ref:mischer_linear_vs_nichtlinear])",
             "(voir figure [ref:mischer_linear_vs_nichtlinear])"],
            ["montés en anneau [ref:mischer_ringmischer].",
             "montés en anneau."],
            ["Il importe de savoir distinguer", "Sachez distinguer"],
            ["Un comportement purement linéaire", "[question:T8-002]\n\n"
             "Un comportement purement linéaire"],
            ["[question:AF212]", "[question:AF212]\n[question:T8-003]"],
        ],
        'corriges': {
            'AF212': "Un étage linéaire ne crée aucune fréquence nouvelle.",
            'AF213': "Sa symétrie supprime les signaux d'entrée à la "
                     "sortie.",
            'AF214': "En anneau et équilibré : c'est le montage le plus "
                     "symétrique.",
        },
        'figures': {
            '804': "Courant selon la tension : une droite pour la résistance, une courbe qui monte brusquement vers 0,6 volt pour la diode.",
            '805': "Deux transformateurs reliés par quatre diodes en anneau. L'oscillateur est branché entre les points milieux.",
        },
        'essentiel': [
            'Pour mélanger, il faut un composant non linéaire ou une '
            'commutation.',
            "Le mélangeur équilibré en anneau supprime le mieux les "
            "signaux indésirables.",
        ],
    },
    'spiegelfrequenzen': {
        'niveau': 'A', 'duree': 18,
        'titre': 'La fréquence image',
        'objectif': "Calculer une fréquence image et savoir comment "
                    "l'éliminer.",
        'etapes': ['Deux fréquences pour une FI', 'Un exemple',
                   "Au-dessus ou au-dessous", "Éliminer l'image"],
        'couper': ["Si l'oscillateur oscille *au-dessus*"],
        'partout': [FI, ["f_\\mathrm{ZF}", "f_\\text{FI}"],
                    ["f_\\mathrm{E}", "f_\\text{e}"],
                    ["f_\\mathrm{OSC}", "f_\\text{o}"],
                    ["f_\\mathrm{S}", "f_\\text{image}"]],
        'remplacer': [
            ["[picture:807:spiegelfrequenzen_mischen1:Processus de mélange "
             "avec la fréquence de réception $f_\\text{e}$, la fréquence "
             "d'oscillateur $f_\\text{o}$ et la fréquence intermédiaire "
             "$f_\\text{FI}$]",
             "[picture:807:spiegelfrequenzen_mischen1:Deux fréquences "
             "reçues donnent la même fréquence intermédiaire]"],
            ["Fréquences de réception conduisant toutes deux à la même "
             "$f_\\text{FI}$", "L'oscillateur est à égale distance des deux "
             "fréquences reçues"],
            [" Cette relation figure également dans le recueil de "
             "formules.", ""],
            ["Essaie maintenant, avec ces connaissances, de résoudre les "
             "questions suivantes.\n",
             "En résumé, l'image est toujours du même côté que "
             "l'oscillateur, deux fois plus loin.\n"],
            ["Cela se reconnaît également sur la figure "
             "[ref:spiegelfrequenzen_fe1_fe2] — à mesure",
             "En effet, à mesure"],
            ["[question:AF108]", "[question:AF108]\n[question:T9-018]\n"
             "[question:T9-019]"],
        ],
        'corriges': {
            'AF106': "La FI entre le signal et l'oscillateur, puis encore "
                     "la FI entre l'oscillateur et l'image.",
            'AF201': "Le signal et l'image sont de part et d'autre de "
                     "l'oscillateur, chacun à une FI de lui.",
            'AF202': "FI : 145,6 − 134,9 = 10,7 MHz. Image : "
                     "134,9 − 10,7 = 124,2 MHz.",
            'AF203': "FI : 39 − 28,3 = 10,7 MHz. Image : "
                     "39 + 10,7 = 49,7 MHz.",
            'AF107': "FI : 24,94 − 14,24 = 10,7 MHz. Image : "
                     "24,94 + 10,7 = 35,64 MHz.",
            'AF108': "28,5 + 2 × 10,7 = 49,9 MHz.",
            'AF109': "Avec une FI de 50 MHz, l'image est 100 MHz plus loin "
                     "que le signal.",
            'AF110': "L'écart entre le signal et l'image vaut deux fois la "
                     "FI.",
            'AF111': "L'image s'éloigne : le filtre d'entrée l'élimine plus "
                     "facilement.",
            'AF204': "La présélection est le filtre placé avant le "
                     "mélangeur. Après lui, il est trop tard : l'image est "
                     "déjà sur la FI.",
        },
        'figures': {
            '807': "Les fréquences fe1 et fe2 entrent dans un mélangeur avec fo. Il en sort la FI.",
            '806': "Sur un axe : la FI à 0,455 MHz, fe1 à 3,5 MHz, fo à 3,955 MHz et fe2 à 4,410 MHz.",
            '808': "Un filtre passe-bande placé avant le mélangeur ne laisse passer que fe1.",
        },
        'essentiel': [
            'Écart entre le signal et son image : deux fois la FI.',
            "L'image est du même côté que l'oscillateur.",
            'On la supprime avant le mélangeur ; une FI élevée facilite le '
            'filtrage.',
        ],
    },
    'doppelueberlagerungsempfaenger_doppelsuper': {
        'niveau': 'A', 'duree': 20,
        'titre': 'Le double changement de fréquence',
        'objectif': "Reconnaître les étages d'un double superhétérodyne et "
                    "calculer ses oscillateurs.",
        'etapes': ['Deux fréquences intermédiaires', 'Le filtre roofing',
                   "Les étages, de l'antenne au son",
                   'Calculer les oscillateurs'],
        'couper': ["Après le premier mélangeur, on peut",
                   "Le double superhétérodyne se compose",
                   "Pour calculer les fréquences d'oscillateur"],
        'remplacer': [
            ["Dans la classe E, nous avons déjà fait connaissance avec le "
             "récepteur superhétérodyne. Dans cette classe, nous allons "
             "maintenant nous intéresser au récepteur à double changement "
             "de fréquence (double superhétérodyne). Contrairement au "
             "superhétérodyne simple, le double superhétérodyne utilise 2 "
             "fréquences intermédiaires",
             "Contrairement au superhétérodyne simple, le récepteur à "
             "double changement de fréquence, ou *double superhétérodyne*, "
             "utilise deux fréquences intermédiaires"],
            ["La 1re FI devrait donc valoir le double",
             "La 1re FI devrait donc valoir plus du double"],
            ["[question:AF113]", "[question:AF113]\n[question:T9-020]"],
            ["[question:AF210]", "[question:T9-008]"],
            ["Fort de ces connaissances, on peut répondre aux questions "
             "suivantes.", "Exemple : on reçoit 14 MHz avec des FI de 9 MHz "
             "et 455 kHz. Le VFO peut être à 23 MHz ou à 5 MHz. Le CO peut "
             "être à 9,455 MHz ou à 8,545 MHz.\n\n[question:AF210]"],
        ],
        'corriges': {
            'AF112': "FI élevée : l'image est loin du signal.",
            'AF113': "Aux basses fréquences, les filtres étroits sont plus "
                     "faciles à réaliser.",
            'AF114': "D'abord une FI élevée contre l'image, puis une FI "
                     "basse pour la sélectivité.",
            'AF116': "Un filtre plus étroit couperait le mode le plus "
                     "large.",
            'AF209': "X et Y sont suivis d'une FI : ce sont des mélangeurs. "
                     "Z reçoit le BFO et donne la BF.",
            'AF117': "X est variable : c'est le VFO. Y porte un quartz : "
                     "c'est le CO. Z alimente le détecteur : c'est le BFO.",
            'AF210': "Au-dessous : de 50 − 30 = 20 à 50 − 3 = 47 MHz. "
                     "Au-dessus : de 50 + 3 = 53 à 50 + 30 = 80 MHz.",
            'AF120': "50 − 3,65 = 46,35 MHz. 50 − 9 = 41 MHz. "
                     "9 + 0,455 = 9,455 MHz.",
            'AF118': "VFO : 21,1 + 9 = 30,1 MHz. CO : 9 − 0,46 = 8,54 MHz.",
            'AF119': "VFO : 28 + 10,7 = 38,7 MHz. CO : 10,7 + 0,46 = "
                     "11,16 MHz.",
        },
        'figures': {
            '810': "Ampli HF, premier mélangeur, première FI, second mélangeur, seconde FI, détecteur de produit, ampli BF. L'AGC agit sur les amplis HF et FI.",
        },
        'essentiel': [
            "Première FI élevée : bonne réjection de l'image.",
            'Seconde FI basse : bonne sélectivité.',
            "Fréquence d'oscillateur : entrée du mélangeur plus ou moins "
            "sa sortie.",
        ],
    },
    'trennschaerfe_2': {
        'niveau': 'A', 'duree': 11,
        'titre': 'La sélectivité',
        'objectif': "Choisir la largeur d'un filtre selon le mode reçu.",
        'etapes': ['Séparer deux stations', 'Le rôle de la FI',
                   'Une largeur par mode', 'Quel filtre choisir ?'],
        'couper': ["Les filtres, leurs largeurs de bande"],
        'retirer': [
            ["La sélectivité d'un récepteur est déterminée",
             "Cette largeur de bande doit", DEBUT_SELECTIVITE],
        ],
        'remplacer': [
            ["Cette largeur de bande doit toujours",
             "La largeur de bande du filtre FI doit toujours"],
        ],
        'corriges': {
            'EF210': "Un filtre étroit rejette les stations voisines.",
            'AF205': "C'est là que se trouvent les filtres les plus "
                     "étroits.",
            'AF115': "Le filtre d'entrée laisse passer toute une bande. "
                     "Seul le filtre FI isole une station.",
            'AF206': "Un filtre à peine plus large que le signal.",
            'AF207': "Une division vaut 1 kHz : le filtre est large d'un "
                     "peu moins de 3 kHz.",
            'AF208': "Le quartz a le facteur de qualité le plus élevé.",
        },
        'figures': {},
        'essentiel': [
            'Sélectivité : capacité à séparer des signaux voisins.',
            'Elle dépend surtout des filtres FI.',
            'SSB : 2,7 kHz. CW et RTTY : 500 Hz. FM : 12 kHz.',
            'Les filtres à quartz ont les flancs les plus raides.',
        ],
    },
    'demodulator': {
        'niveau': 'A', 'duree': 11,
        'titre': "Démoduler l'AM",
        'objectif': "Reconnaître un démodulateur d'enveloppe.",
        'etapes': ["Retrouver le signal", "Le démodulateur d'enveloppe",
                   'Lisser la BF'],
        'couper': ["La forme la plus simple de démodulation",
                   "Au point de connexion X"],
        'retirer': [
            ["\n---\n\n[picture:841", "", ""],
            [" La façon dont fonctionne la modulation dans le domaine",
             "\n", " Cette leçon et les deux suivantes traitent des signaux "
             "analogiques."],
        ],
        'remplacer': [
            ["d'un signal haute fréquence est celle de la modulation "
             "d'amplitude (AM).\n", "est celle de la modulation "
             "d'amplitude (AM). "],
            ["[question:AD501]", "[question:AD501]\n[question:T9-004]"],
        ],
        'corriges': {
            'AD501': "Une diode, un condensateur et une résistance en "
                     "parallèle : le montage suit l'enveloppe.",
            'AD502': "Le condensateur se charge à chaque crête et se "
                     "décharge un peu entre deux : d'où les dents de scie.",
        },
        'figures': {
            '141': "Un transformateur FI accordé, une diode, un condensateur et une résistance en parallèle. La BF sort par un condensateur.",
            '607': "Le signal FI modulé en amplitude, et le même montage avec le point X après la diode.",
            '146': "Au point X, une courbe en dents de scie qui suit les crêtes.",
            '147': "Après filtrage, une sinusoïde lisse.",
        },
        'essentiel': [
            "Démodulateur d'enveloppe : diode, condensateur, résistance.",
            'Il convient aux signaux AM.',
            'Un filtre retire ensuite les restes de porteuse.',
        ],
    },
    'demodulator_fm': {
        'section': 'demodulator',
        'niveau': 'A', 'duree': 14,
        'titre': 'Démoduler la FM',
        'objectif': "Connaître le rôle du limiteur et du discriminateur.",
        'etapes': ['Limiter', 'Le discriminateur', 'La PLL'],
        'retirer': [
            ["Contrairement à la modulation, qui a lieu",
             "[picture:841",
             "[picture:828:begrenzer:L'amplificateur limiteur]\n\n"
             "En FM, l'information est dans la fréquence. Les variations "
             "d'amplitude ne sont que des parasites : on cherche à les "
             "supprimer.\n\nC'est le rôle de l'*amplificateur limiteur*, "
             "placé dans la partie FI. Il amplifie fortement le signal, "
             "puis coupe ses crêtes à une hauteur fixe. La fréquence, elle, "
             "ne change pas.\n\n[question:AF226]\n[question:T8-001]\n"
             "[question:T9-002]\n\n---\n\n"],
            ["---\n\nPour démoduler les signaux modulés en SSB", "", ""],
        ],
        'partout': [FI],
        'remplacer': [
            ["Un montage très semblable au démodulateur d'enveloppe "
             "précédent peut être utilisé pour démoduler les signaux FM.\n",
             "Un *discriminateur* transforme les variations de fréquence en "
             "variations de tension.\n\nUn montage très semblable au "
             "démodulateur d'enveloppe convient.\n"],
            ["[question:AD504]", "[question:AD504]\n[question:T8-020]\n"
             "[question:T9-003]\n[question:T9-014]"],
        ],
        'corriges': {
            'AF226': "Les parasites modifient surtout l'amplitude : le "
                     "limiteur les efface.",
            'AD504': "Le circuit oscillant n'est pas accordé sur la FI : le "
                     "signal est sur son flanc.",
            'AD505': "On reconnaît le comparateur de phase, le filtre et le "
                     "VCO d'une PLL. La BF est la tension de commande.",
        },
        'figures': {
            '828': "Un signal faible est amplifié, puis ses crêtes sont coupées à une hauteur fixe.",
            '841': "Une courbe de résonance. La FI est sur le flanc gauche : un écart de fréquence donne un écart de tension.",
            '149': "Un circuit oscillant décalé par rapport à la FI de 10,7 MHz, suivi d'une diode, d'un condensateur et d'une résistance.",
            '77': "Un comparateur de phase, un filtre passe-bas et un VCO en boucle. La sortie est prise sur la tension de commande.",
        },
        'essentiel': [
            'Le limiteur supprime les variations d\'amplitude.',
            'Le discriminateur transforme la fréquence en tension.',
            'Une PLL peut aussi démoduler la FM.',
        ],
    },
    'demodulator_ssb': {
        'section': 'demodulator',
        'niveau': 'A', 'duree': 17,
        'titre': 'Démoduler la BLU et la CW',
        'objectif': "Comprendre le rôle de l'oscillateur de battement.",
        'etapes': ['Remplacer la porteuse', 'Le détecteur de produit',
                   'Entendre la télégraphie'],
        'retirer': [
            ["Contrairement à la modulation, qui a lieu",
             "Pour démoduler les signaux modulés en SSB",
             "En BLU, la porteuse n'est pas émise. Le récepteur doit donc la "
             "remplacer. C'est le rôle de l'*oscillateur de battement*, en "
             "anglais Beat Frequency Oscillator ou *BFO*.\n\n"
             "[picture:838:bfo:Le BFO dans un récepteur superhétérodyne]\n\n"
             "[question:EF209]\n[question:T9-007]\n\n"
             "Le BFO doit être très stable. Sinon, il faudrait sans cesse "
             "corriger l'accord. On choisit donc un oscillateur à quartz."
             "\n\n[question:AF216]\n\n---\n\n"],
            ["Pour démoduler un signal SSB, on emploie fréquemment",
             "Le fonctionnement s'explique", ""],
        ],
        'remplacer': [
            [", déjà rencontré au chapitre consacré aux récepteurs,", ""],
            [" (Beat Frequency Oscillator). Par le", ". Par le"],
            ["\n[question:AD506]", "\n[question:AD506]\n[question:T9-001]\n\n"
             "---\n\nEn télégraphie, l'émetteur n'envoie qu'une porteuse "
             "découpée. Seule, elle ne produit aucun son.\n\n"
             "Le BFO est donc décalé d'environ 800 Hz par rapport à la "
             "dernière FI. La différence des deux fréquences donne une note "
             "agréable à entendre. La plupart des opérateurs préfèrent une "
             "note de 600 à 900 Hz.\n\n[question:AF211]\n[question:T8-008]\n"
             "[question:T9-015]\n"],
        ],
        'corriges': {
            'EF209': "La BLU et la CW arrivent sans porteuse utilisable : "
                     "le BFO la fournit.",
            'AF216': "Le quartz est le plus stable.",
            'AD506': "Un anneau de diodes reçoit la FI et le BFO : c'est un "
                     "mélangeur qui donne la BF.",
            'AF211': "La différence est la note entendue, vers 800 Hz.",
        },
        'figures': {
            '838': "Un récepteur superhétérodyne. Le BFO, en couleur, est relié au second mélangeur.",
            '153': "Quatre diodes entre deux transformateurs. L'un reçoit la FI, l'autre le BFO. La BF sort du point milieu.",
            '1125': "Trois courbes : le BFO en créneaux, le signal FI qui change de signe à chaque créneau, et la BF retrouvée.",
        },
        'essentiel': [
            'Le BFO remplace la porteuse absente.',
            'Le détecteur de produit mélange la FI et le BFO.',
            'En CW, le BFO est décalé d\'environ 800 Hz.',
        ],
    },
    'agc_1': {
        'niveau': 'E', 'duree': 11,
        'titre': 'La commande automatique de gain',
        'objectif': "Comprendre comment le volume reste constant.",
        'etapes': ['Un volume constant', 'Lente ou rapide'],
        'remplacer': [
            ["La régulation automatique de gain *(Automatic-Gain-Control, "
             "en abrégé AGC)*",
             "La commande automatique de gain (*CAG*, en anglais Automatic "
             "Gain Control ou *AGC*)"],
            ["temps de réponse, temps de retombée", "temps d'attaque, temps "
             "de retombée"],
            ["\n---\n", "\n[question:T8-005]\n[question:EF212]\n"
             "[question:EF211]\n\n---\n"],
            ["\n[question:EF211]\n[question:EF212]\n\n<tip>", "\n<tip>"],
        ],
        'ajouter': [('La tension de régulation', '''
Une diode redresse une partie du signal FI. Une résistance et un condensateur lissent le résultat. On obtient une tension continue, d'autant plus grande que le signal est fort.

[picture:142:agc_regelspannung:Tension de régulation de l'AGC, au point X]

Cette *tension de régulation* commande le gain des étages HF et FI. Un signal plus fort réduit donc le gain. C'est une boucle fermée.

[question:AF224]
[question:AD503]
''')],
        'corriges': {
            'EF211': "Elle mesure le signal reçu et corrige le gain.",
            'EF212': "AGC : Automatic Gain Control.",
            'AF224': "Signal fort, gain réduit. Signal faible, gain "
                     "augmenté.",
            'AD503': "Après la diode, la résistance et le condensateur "
                     "chimique lissent la tension. La BF sort, elle, par le "
                     "condensateur du haut.",
        },
        'figures': {
            '1055': "Un récepteur superhétérodyne. Une ligne AGC part du second mélangeur et agit sur les amplis HF et FI.",
            '142': "Un transformateur FI, une diode, puis une résistance et un condensateur qui lissent la tension au point X.",
        },
        'essentiel': [
            'La CAG garde un volume à peu près constant.',
            'Signal fort : gain réduit.',
            "Ne la confondez pas avec l'ALC, qui agit dans l'émetteur.",
        ],
    },
    'squelch': {
        'niveau': 'N', 'duree': 6,
        'titre': 'Le silencieux (squelch)',
        'objectif': "Régler le silencieux d'un récepteur FM.",
        'etapes': ['Supprimer le bruit', 'Comment ça marche'],
        'couper': ["<indepth>\nLe silencieux exploite"],
        'remplacer': [
            ["\n[question:NF302]", "\nLe silencieux analyse soit le signal "
             "FI (sa force), soit le signal BF (son rapport signal sur "
             "bruit).\n\n[question:AF225]"],
            ["<indepth>\nLe silencieux exploite", "[question:NF302]\n"
             "[question:T8-006]\n\n<indepth>\nLe silencieux exploite"],
            ["[picture:737:squelch:Évolution temporelle de l'amplitude sur "
             "une fréquence ; on voit une émission forte et une émission "
             "faible, entourées d'absence d'émission (bruit) ; le squelch "
             "supprime aussi bien le bruit que les signaux faibles lorsque "
             "l'amplitude est inférieure à la valeur réglée.]",
             "[picture:737:squelch:Tout ce qui est sous le seuil est coupé : "
             "le bruit, mais aussi le signal faible]"],
        ],
        'corriges': {
            'NF302': "Squelch est le nom anglais du silencieux.",
            'AF225': "Il lui faut un signal déjà sélectionné, en FI ou en "
                     "BF.",
        },
        'figures': {
            '737': "Tension selon le temps : un signal fort dépasse le seuil du squelch, le bruit et un signal faible restent dessous.",
        },
        'essentiel': [
            'Il coupe le son en l\'absence de signal.',
            'Réglez-le juste assez pour faire taire le bruit.',
            'Trop fort, il cache les stations faibles.',
        ],
    },
    's_meter': {
        'niveau': 'A', 'duree': 14,
        'titre': 'Le S-mètre',
        'objectif': "Passer des échelons S aux décibels.",
        'etapes': ['Une échelle de force', 'Compter les échelons',
                   'Les tensions'],
        'couper': ["[question:AF101]"],
        'remplacer': [
            ["Dans la classe N, nous avons déjà fait connaissance avec le "
             "*S-mètre*, aussi bien dans sa variante analogique (fig. "
             "[ref:a_s_meter_analog]) que dans sa variante numérique (fig. "
             "[ref:a_s_meter_digital]). Il sert",
             "Le *S-mètre* peut être à aiguille (figure "
             "[ref:a_s_meter_analog]) ou à l'écran (figure "
             "[ref:a_s_meter_digital]). Il sert"],
            ["[question:AF101]\n", "[question:T8-007]\n\nExemple : de S6 à "
             "S9 plus 10 dB, il y a 3 × 6 + 10 = 28 dB.\n\n"
             "[question:AA113]\n[question:AF101]\n"],
            ["\n[question:AA113]\n[question:AF102]", "\n[question:AF102]"],
            ["À partir du domaine VHF ($\\qty{144}{\\mega\\hertz}$)",
             "\nAu-dessus de $\\qty{30}{\\mega\\hertz}$"],
        ],
        'corriges': {
            'AA113': "Trois échelons de 6 dB : 18 dB.",
            'AF101': "Puissance multipliée par 4 : 6 dB, soit un échelon.",
            'AF102': "Puissance multipliée par 4 : 6 dB, soit un échelon.",
            'AF103': "Puissance multipliée par 10 : 10 dB. Un échelon prend "
                     "6 dB, il en reste 4.",
            'AF104': "De S7 à S9 : 12 dB. Avec 8 dB de plus : 20 dB, soit "
                     "un facteur 100.",
            'AA114': "20 dB jusqu'à S9, puis 6 dB jusqu'à S8.",
            'AF105': "Un échelon de moins : tension divisée par 2.",
        },
        'figures': {
            '578': "Un afficheur sur 144,315 MHz. Le S-mètre, numéro 2, est une barre graduée de 1 à 9 puis plus 20 et plus 40.",
            '420': "Un cadran à aiguille gradué de S1 à S9, puis jusqu'à plus 60 dB.",
        },
        'essentiel': [
            'Un échelon S vaut 6 dB : tension × 2, puissance × 4.',
            'Au-dessus de S9, on compte en décibels.',
            'S9 vaut 50 µV en HF et 5 µV en VHF, sur 50 Ω.',
        ],
    },
    'vorverstaerker_daempfungsglied': {
        'niveau': 'E', 'duree': 7,
        'titre': 'Atténuer ou préamplifier',
        'objectif': "Savoir quand réduire et quand renforcer le signal "
                    "d'entrée.",
        'etapes': ['Trop de signal', 'Pas assez de signal'],
        'retirer': [
            ["signal souhaité.\n\n---\n", "\nPour éviter cela",
             "signal souhaité.\n"],
        ],
        'remplacer': [
            ["et une variante en $\\pi$. Nous découvrirons le schéma exact "
             "en classe A.", "et une variante en $\\pi$."],
            ["[picture:1054:e_att_blockschaltbild:Préamplificateur dans un "
             "récepteur superhétérodyne]",
             "[picture:1054:e_att_blockschaltbild:Symboles d'un atténuateur "
             "en π (a) et en T (b)]"],
        ],
        'corriges': {
            'EF217': "Il affaiblit tous les signaux avant l'entrée.",
            'EF218': "Le câble affaiblit le signal et ajoute du bruit : il "
                     "faut amplifier avant lui.",
        },
        'figures': {
            '199': "Un atténuateur de puissance : un bloc métallique à ailettes avec une prise coaxiale.",
            '1054': "Deux carrés sur une ligne, l'un marqué d'un pi, l'autre d'un T.",
            '839': "Un récepteur superhétérodyne. L'amplificateur HF, en couleur, est le premier étage.",
        },
        'essentiel': [
            'Récepteur saturé : insérer un atténuateur.',
            "Préamplificateur VHF ou UHF : le plus près possible de "
            "l'antenne.",
            'Il doit être coupé pendant l\'émission.',
        ],
    },
    'snr_rauschzahl': {
        'niveau': 'A', 'duree': 7,
        'titre': 'Signal et bruit',
        'objectif': "Comprendre le rapport signal sur bruit et le facteur "
                    "de bruit.",
        'etapes': ['Le rapport signal sur bruit', 'Le facteur de bruit'],
        'couper': ["Le facteur de bruit est fréquemment indiqué"],
        'retirer': [
            ["<indepth>\nSelon la norme DIN", "",
             "<tip>\nEn français, on réserve parfois « facteur de bruit » à "
             "la valeur linéaire (2) et « figure de bruit » à la valeur en "
             "décibels (3 dB). Les questions emploient « facteur de bruit » "
             "dans les deux cas.\n</tip>\n"],
        ],
        'corriges': {
            'AF227': "S pour signal, N pour noise, le bruit.",
            'AF228': "Tout amplificateur ajoute du bruit : le rapport "
                     "baisse, ici de 1,8 dB.",
            'AF229': "Un facteur 2 vaut 3 dB.",
        },
        'figures': {
            '1097': "Tension selon le temps. Le SNR est l'écart entre la hauteur du signal et celle du bruit.",
        },
        'essentiel': [
            'SNR élevé : le signal ressort bien du bruit.',
            'Un amplificateur dégrade toujours un peu le SNR.',
            'Facteur de bruit : 2 correspond à 3 dB.',
        ],
    },
    'intermodulation_kreuzmodulation': {
        'niveau': 'A', 'duree': 15,
        'titre': 'Quand les signaux sont trop forts',
        'objectif': "Distinguer intermodulation et transmodulation, et y "
                    "remédier.",
        'etapes': ['Deux défauts', 'Un circuit d\'absorption',
                   "Le point d'interception", "L'atténuateur"],
        'couper': ["Pour supprimer un signal indésirable fort",
                   "La tenue aux forts signaux d'un récepteur",
                   "Pour réduire l'apparition"],
        'retirer': [
            ["où $m,n \\in", "L'ordre d'un tel produit", ""],
        ],
        'remplacer': [
            ["en évidence :", "en évidence, avec la mention (3) :"],
            ["La figure suivante [ref:a_intermodulation]",
             "La figure [ref:a_intermodulation]"],
            ["le diagramme en cascade", "le diagramme en chute d'eau"],
            ["Intermodulation de deux signaux $f_1$ et $f_2$]",
             "Intermodulation de deux signaux, à 10 et 11 MHz]"],
        ],
        'corriges': {
            'AF217': "Un étage non linéaire se comporte comme un mélangeur.",
            'AF219': "La modulation du signal fort passe sur le signal "
                     "utile.",
            'AF222': "Un signal voisin très fort provoque intermodulation "
                     "et transmodulation.",
            'AF218': "Plus les signaux sont forts, plus l'étage sort de sa "
                     "zone linéaire.",
            'AF223': "Un circuit série vers la masse court-circuite la "
                     "fréquence gênante.",
            'AF221': "Plus l'IP3 est élevé, mieux le récepteur supporte les "
                     "signaux forts.",
            'AF220': "Avec 10 dB d'atténuation, les produits d'ordre 3 "
                     "baissent de 30 dB.",
        },
        'figures': {
            '1095': "Raies à 10 et 11 MHz. Les produits d'ordre 3 à 9 et 12 MHz sont tout près ; les autres sont loin.",
            '1096': "Puissance de sortie selon l'entrée : les droites du signal et de l'ordre 3 se croisent au point IP3, au-dessus de la saturation.",
        },
        'essentiel': [
            'Intermodulation : deux signaux forts en créent de nouveaux.',
            'Transmodulation : la modulation d\'un signal fort passe sur '
            'un autre.',
            'Remède : un atténuateur à l\'entrée.',
            'IP3 élevé : bonne tenue aux signaux forts.',
        ],
    },
    'noise_reduction': {
        'niveau': 'E', 'duree': 9,
        'titre': 'Réduire le bruit et les parasites',
        'objectif': "Choisir entre NR, NB et filtre notch.",
        'etapes': ['Le bruit et les impulsions'],
        'remplacer': [
            ["peuvent en revanche être éliminés", "peuvent être éliminés"],
        ],
        'ajouter': [('Le filtre notch', '''
Un *filtre notch*, ou filtre réjecteur, est très étroit. Il supprime une seule fréquence du signal reçu. Il élimine par exemple une porteuse gênante, en laissant le reste presque intact.

[question:EF215]

[picture:242:notch:Réponse en fréquence d'un filtre notch]

« Notch » veut dire encoche : c'est la forme de sa courbe.

[question:EF216]

Il peut agir sur la BF ou sur la FI. En FI, il est plus efficace contre les signaux forts, car il les empêche aussi d'agir sur la CAG.

<tip>
Sur les appareils modernes, le filtre est souvent numérique. La fonction Auto-Notch trouve et supprime seule une porteuse fixe.
</tip>
''')],
        'corriges': {
            'EF213': "Noise Reduction veut dire réduction du bruit.",
            'EF214': "Le noise blanker coupe le récepteur pendant la très "
                     "courte durée de l'impulsion.",
            'EF215': "Il ne retire qu'une plage très étroite.",
            'EF216': "Tout passe, sauf une encoche.",
        },
        'figures': {
            '326': "Une main règle un poste FT-710. La touche DNR est entourée.",
            '242': "Le gain selon la fréquence : une courbe en V, très basse à une seule fréquence.",
        },
        'essentiel': [
            'NR : réduit le bruit continu.',
            'NB (noise blanker) : supprime les parasites impulsifs.',
            'Notch : supprime une fréquence précise.',
        ],
    },
    'rit': {
        'niveau': 'N', 'duree': 6,
        'titre': 'Le RIT',
        'objectif': "Corriger la réception sans changer l'émission.",
        'etapes': ['Décaler la réception', 'Pourquoi ce réglage ?'],
        'couper': ["<indepth>\nPourquoi vouloir"],
        'remplacer': [
            ["\n<indepth>\nPourquoi vouloir",
             "\n[question:NF111]\n\n<indepth>\nPourquoi vouloir"],
            ["\n[question:NF111]\n[question:NF112]", ""],
        ],
        'corriges': {
            'NF111': "Le RIT ne change que la fréquence de réception.",
        },
        'figures': {},
        'essentiel': [
            "Le RIT décale la réception, pas l'émission.",
            'Il sert surtout en BLU, quand la voix est trop aiguë ou trop '
            'grave.',
        ],
    },
    'wasserfall': {
        'niveau': 'N', 'duree': 8,
        'titre': "Lire un spectre et une chute d'eau",
        'objectif': "Repérer les stations sur l'écran du récepteur.",
        'etapes': ['Voir la bande', "Le spectre d'amplitude",
                   "La chute d'eau"],
        'remplacer': [
            ["[question:NF104]\n[question:NF105]\n[question:NF106]\n", ""],
            [" que nous avons déjà rencontré", ""],
        ],
        'corriges': {
            'NI401': "Oscillogramme : le temps sur l'axe horizontal. "
                     "Spectre : la fréquence.",
        },
        'figures': {
            '95': "Un écran affiche 144.315.00, un spectre avec une forte crête au centre et, dessous, une chute d'eau avec une trace claire.",
            '135': "Le même écran, avec seulement le spectre en évidence.",
            '136': "Le même écran, avec seulement la chute d'eau en évidence.",
        },
        'essentiel': [
            "Spectre : fréquence en largeur, force en hauteur.",
            "Chute d'eau : fréquence en largeur, temps en hauteur, force en "
            "couleur.",
        ],
    },
    'mikrofon': {
        'niveau': 'N', 'duree': 6,
        'texte': MICRO,
        'titre': 'Le microphone et le haut-parleur',
        'objectif': "Savoir comment le son devient un signal, et "
                    "inversement.",
        'etapes': ['Du son au signal', 'Du signal au son'],
        'corriges': {},
        'figures': {},
        'essentiel': [
            'Microphone : son vers signal BF.',
            "Le microphone à électret doit être alimenté.",
            'Haut-parleur : une bobine dans le champ d\'un aimant entraîne '
            'la membrane.',
        ],
    },
}
