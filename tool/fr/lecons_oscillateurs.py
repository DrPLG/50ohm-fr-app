"""Leçons du chapitre « Oscillateurs ».

Les options sont expliquées en tête de lecons.py.
"""

LECONS = {
    'oszillatoren': {
        'niveau': 'E', 'duree': 9,
        'titre': "L'oscillateur LC et le quartz",
        'objectif': "Savoir ce qui fixe la fréquence d'un oscillateur et ce "
                    "qui la fait varier.",
        'etapes': ['À quoi sert un oscillateur ?', "L'effet de la température",
                   'Le quartz'],
        'sans_separateurs': True,
        'retirer': [
            ["[include:applet_schwingkreis]", "La forme la plus simple", ""],
            ["Selon le formulaire", "La fréquence d'un oscillateur LC change",
             "La fréquence est celle du circuit oscillant, donnée par la "
             "formule de Thomson :\n\n"
             "$f_0 = \\frac{1}{2\\pi \\sqrt{L\\cdot C}}$\n\n"],
        ],
        'remplacer': [
            [" Il existe différentes façons de réaliser techniquement des "
             "oscillateurs.", ""],
            [", que nous avons découvert au chapitre précédent", ""],
            ["lorsque la capacité du condensateur *augmente*",
             "Lorsque la capacité du condensateur *augmente*"],
            [" La formule permet de voir comment cela agit sur la fréquence :",
             ""],
            ["Un type d'oscillateur nettement plus stable en fréquence est",
             "Un oscillateur nettement plus stable est"],
            ["[question:ED507]", "[question:ED507]\n[question:T8-016]"],
            ["\nPour éviter les rayonnements", "\nLe *calibrateur à quartz* "
             "utilise cette précision : il produit des signaux de fréquence "
             "connue, qui servent de repères sur le cadran d'un "
             "récepteur.\n\n[question:T8-029]\n\nPour éviter les "
             "rayonnements"],
        ],
        'couper': ["Les oscillateurs LC ont", "Un oscillateur nettement"],
        'corriges': {
            'ED503': "C diminue : le dénominateur diminue, la fréquence "
                     "augmente.",
            'ED505': "L diminue : la fréquence augmente.",
            'ED502': "C augmente : la fréquence diminue.",
            'ED504': "L augmente : la fréquence diminue.",
            'EF304': "La chaleur agit lentement : la fréquence dérive sans "
                     "saut.",
        },
        'essentiel': [
            'Oscillateur LC : fréquence fixée par une bobine et un '
            'condensateur.',
            'L ou C augmente : la fréquence diminue.',
            'Oscillateur à quartz : beaucoup plus stable en fréquence.',
            'Un boîtier métallique évite les rayonnements indésirables.',
        ],
    },
    'oszillator_schaltungen': {
        'niveau': 'A', 'duree': 13,
        'titre': "Le schéma d'un oscillateur",
        'objectif': "Connaître les conditions d'oscillation et savoir où "
                    "prélever le signal.",
        'etapes': ['Deux conditions', 'La réaction capacitive',
                   'Avec un quartz', "Prélever sans perturber"],
        'sans_separateurs': True,
        'retirer': [
            ["Les oscillateurs sont l'un des éléments", "Le cœur d'un "
             "oscillateur est", ""],
            ["Pour qu'un quartz puisse cependant", "[question:AD617]",
             "Pour travailler sur une harmonique, l'amplificateur doit "
             "comporter un circuit oscillant qui la sélectionne. S'il n'y en a "
             "pas, comme sur ce schéma, le quartz travaille sur sa fréquence "
             "fondamentale.\n\n"
             "[picture:497:a_oszillator_schaltungen_quarzoszillator:"
             "Oscillateur à quartz en collecteur commun]\n\n"],
            ["Le signal de l'oscillateur devrait toujours", "[question:AD610]",
             ""],
            ["[question:AD610]", "Un oscillateur devrait", ""],
            ["Un étage tampon est le plus souvent", "Les mesures sur les "
             "oscillateurs",
             "Il est le plus souvent monté en collecteur commun : son "
             "impédance d'entrée est élevée et charge très peu "
             "l'oscillateur.\n\n[question:AD610]\n\n"
             "Dans l'oscillateur lui-même, on prélève le signal au point de "
             "plus basse impédance. Dans un montage collecteur commun, c'est "
             "l'émetteur du transistor.\n\n[question:AD615]\n\n"],
            ["[question:AD615]\n[question:AD619]", "[question:AD618]",
             "[question:AD619]\n"],
        ],
        'remplacer': [
            [" On dit aussi que le *gain de boucle doit être supérieur à 1* "
             "pour qu'une auto-excitation, qui entretient l'oscillation, soit "
             "possible.", " On dit aussi que le *gain de boucle* doit être "
             "supérieur à 1 pour que l'oscillation démarre toute seule."],
            ["\n[picture:760:a_oszillator_schaltungen_oszillator:Montage d'un "
             "oscillateur à réaction capacitive]", ""],
            ["Le montage représenté sur la figure "
             "[ref:a_oszillator_schaltungen_oszillator] constitue un "
             "oscillateur à trois points à réaction capacitive.",
             "[picture:760:a_oszillator_schaltungen_oszillator:Oscillateur à "
             "réaction capacitive]\n\nCe montage est un oscillateur à trois "
             "points à réaction capacitive."],
            ["un oscillateur en montage collecteur commun, car le collecteur "
             "est à la masse du point de vue des tensions alternatives",
             "en collecteur commun, car le collecteur est relié à la masse, "
             "pour le signal alternatif, par un condensateur"],
        ],
        'couper': ["[picture:760", "Pour augmenter la stabilité",
                   "Un oscillateur devrait toujours"],
        'corriges': {
            'AD613': "Le signal doit revenir en phase, avec au moins la même "
                     "amplitude.",
            'AD614': "Le signal de l'émetteur revient sur la base par deux "
                     "condensateurs en série : la réaction est capacitive.",
            'AD616': "Leur point commun est relié à l'émetteur : ils forment "
                     "le diviseur de tension de la réaction.",
            'AD617': "Pas de circuit oscillant : fréquence fondamentale. "
                     "Sortie sur l'émetteur : collecteur commun.",
            'AD615': "Le point D est l'émetteur, à basse impédance.",
            'AD619': "Le point 4 est après l'étage tampon.",
            'AD618': "Le point 3 est avant l'étage tampon : la sonde ajoute sa "
                     "capacité au circuit.",
        },
        'figures': {
            '760': "Transistor en collecteur commun. Une bobine et un "
                   "condensateur ajustable sont reliés à la base. Deux "
                   "condensateurs en série ont leur point commun sur "
                   "l'émetteur, où l'on prélève la sortie.",
            '497': "Même principe avec un quartz et un condensateur ajustable "
                   "à la place du circuit oscillant.",
        },
        'essentiel': [
            'Il faut une réaction en phase et un gain de boucle d\'au moins '
            '1.',
            'Réaction capacitive : diviseur de deux condensateurs.',
            'Un étage tampon isole l\'oscillateur de la suite.',
            'On mesure la fréquence après l\'étage tampon.',
        ],
    },
    'oszillator_vco': {
        'niveau': 'A', 'duree': 6,
        'titre': "L'oscillateur commandé en tension",
        'objectif': "Comprendre comment une tension règle la fréquence.",
        'etapes': ['Une diode varicap dans le circuit'],
        'sans_separateurs': True,
        'retirer': [
            ["[picture:752:a_vco_schaltung", "Pour que la fréquence de "
             "l'oscillateur", ""],
            ["La diode à capacité variable est exploitée", "La tension "
             "inverse peut par ex.",
             "La diode varicap travaille en sens inverse. Plus la tension "
             "inverse est élevée, plus la zone isolante de la jonction PN "
             "s'élargit. La capacité diminue alors et la fréquence augmente. "
             "Si la tension diminue, c'est le contraire. "],
            ["Plus la tension aux bornes", "$U \\uparrow", ""],
            ["Pour tous les montages d'oscillateur", "[question:AD611]",
             "Tous les oscillateurs craignent les retours de haute fréquence. "
             "Un signal de l'émetteur qui revient sur l'oscillateur rend sa "
             "fréquence instable.\n\n"],
        ],
        'remplacer': [
            ["Les oscillateurs dont la fréquence peut être commandée peuvent "
             "être réalisés de différentes manières. Une possibilité est "
             "l'*oscillateur commandé en tension VCO - Voltage controlled "
             "oscillator*.",
             "La fréquence d'un *VCO* (voltage controlled oscillator) se règle "
             "avec une tension : c'est un *oscillateur commandé en tension*."],
            ["une diode à capacité variable, dont la capacité peut être "
             "influencée par une tension continue (cf. figure "
             "[ref:a_vco_schaltung]).",
             "une *diode varicap*, appelée aussi diode à capacité variable. Sa "
             "capacité dépend de la tension continue qu'on lui "
             "applique.\n\n[question:T8-017]\n\n"
             "[picture:752:a_vco_schaltung:Circuit oscillant réglé par une "
             "diode varicap]\n\n"],
            ["peut par ex. être produite", "peut être produite"],
            [r"$U \uparrow \quad\rightarrow\quad C \downarrow "
             r"\quad\rightarrow\quad f \uparrow$",
             "La tension monte, la capacité baisse, la fréquence monte."],
            [r"$U \downarrow \quad\rightarrow\quad C \uparrow "
             r"\quad\rightarrow\quad f \downarrow$",
             "La tension baisse, la capacité monte, la fréquence baisse."],
        ],
        'corriges': {
            'AD218': "Vers X, la tension inverse de la diode augmente. Sa "
                     "capacité diminue, donc la fréquence augmente.",
        },
        'figures': {
            '752': "Un potentiomètre alimenté par une pile fournit, à travers "
                   "une résistance, la tension inverse d'une diode varicap. "
                   "Celle-ci est dans un circuit avec un condensateur et une "
                   "bobine.",
        },
        'essentiel': [
            'VCO : oscillateur commandé en tension.',
            'Tension inverse plus grande : capacité plus petite, fréquence '
            'plus élevée.',
        ],
    },
    'oszillator_spannungsstabilitaet': {
        'niveau': 'A', 'duree': 5,
        'titre': "Une alimentation bien stable",
        'objectif': "Savoir alimenter un oscillateur et reconnaître le chirp.",
        'etapes': ['Stabiliser et filtrer', 'Le chirp'],
        'sans_separateurs': True,
        'retirer': [
            ["La fréquence d'un VFO dépend directement", "[question:AD612]",
             "Un *VFO* (variable frequency oscillator) est un oscillateur à "
             "fréquence variable. Sa fréquence dépend un peu de sa tension "
             "d'alimentation.\n\n"
             "Cette tension doit donc être continue et *stabilisée*, par "
             "exemple par un régulateur. Il faut aussi la *filtrer* et la "
             "*découpler* des autres étages, surtout de l'amplificateur de "
             "puissance.\n\n"
             "[picture:200:a_osc_stab:Régulateur de tension fixe]\n\n"],
            ["Voici un exemple d'un tel signal", "", ""],
        ],
        'remplacer': [
            ["[question:AD607]\n\n\n[picture:200:a_osc_stab:Régulateur de "
             "tension fixe]\n", "[question:AD607]\n"],
            ["au début de chaque dit ou de chaque dah", "au début de chaque "
             "point ou de chaque trait"],
            ["Lorsque la tension de service est mal stabilisée, les émetteurs "
             "CW très simples peuvent présenter une perturbation de la hauteur "
             "du son, appelée *chirp* :",
             "Lorsque l'on manipule, un émetteur télégraphique tire plus de "
             "courant et la tension d'alimentation varie. Si elle est mal "
             "stabilisée, la hauteur du son varie aussi : c'est le *chirp*. À "
             "l'oreille,"],
        ],
        'couper': ["Lorsque l'on manipule"],
        'figures': {
            '200': "Un régulateur entre l'entrée UE et la sortie UA, avec un "
                   "condensateur vers la masse de chaque côté.",
        },
        'essentiel': [
            'Un VFO demande une tension continue stabilisée, filtrée et '
            'découplée.',
            'Chirp : la fréquence bouge à chaque manipulation, car la tension '
            'varie.',
        ],
    },
    'oszillator_tcxo_ocxo': {
        'niveau': 'A', 'duree': 9,
        'titre': 'TCXO et OCXO',
        'objectif': "Classer les oscillateurs à quartz selon leur stabilité.",
        'etapes': ["Éloigner la chaleur", 'XO, TCXO, OCXO',
                   'En très haute fréquence'],
        'sans_separateurs': True,
        'retirer': [
            ["[photo:333:a_xo", "[question:AD602]", ""],
            ["En particulier lors du fonctionnement", "[question:AD604]",
             "Pour atteindre une fréquence très élevée, l'appareil multiplie "
             "celle de son oscillateur de référence. Les écarts sont "
             "multipliés aussi. Une petite dérive devient alors très gênante, "
             "surtout en BLU, où quelques dizaines de hertz s'entendent. Sur "
             "la bande des 3 cm, vers 10 GHz, il faut donc au moins un "
             "*TCXO*.\n\n"],
        ],
        'remplacer': [
            [" Pour les transistors et les diodes, cela concerne par exemple "
             "le facteur d'amplification, la tension de seuil et les "
             "capacités. Les composants passifs comme les condensateurs, les "
             "résistances et en particulier les quartz présentent eux aussi "
             "des propriétés électriques dépendantes de la température.",
             " C'est vrai des transistors et des diodes, mais aussi des "
             "condensateurs, des résistances et des quartz."],
            ["(cf. figure [ref:a_xo]) ", ""],
            ["est appelé *XO*, abréviation de Crystal Oscillator.",
             "est appelé *XO*, pour « crystal oscillator »."],
            ["(Temperature Compensated Crystal Oscillator) compense",
             "(temperature compensated crystal oscillator) est compensé en "
             "température : il corrige"],
            ["(Oven-Controlled Crystal Oscillator) stabilise",
             "(oven controlled crystal oscillator) stabilise"],
            [" par des composants supplémentaires dans le montage de "
             "l'oscillateur, de telle sorte que leurs effets dépendants de la "
             "température se compensent largement les uns les autres dans la "
             "plage des températures de service usuelles.",
             " avec des composants supplémentaires, dont les effets se "
             "compensent."],
            ["l'OCXO offre la stabilité de fréquence la plus élevée. ",
             "l'OCXO offre la stabilité de fréquence la plus élevée.\n\n"
             "[photo:333:a_xo:Circuit avec un oscillateur à quartz simple (XO) "
             "de 433,75 MHz]\n\n"
             "[photo:337:a_ocxo:Oscillateur OCXO de 10 MHz]\n\n"],
        ],
        'couper': ["Il existe différents types d'oscillateurs",
                   "Pour atteindre une fréquence très"],
        'corriges': {
            'AF215': "Même compensé, un VFO craint les variations de "
                     "température.",
            'AD605': "L'OCXO garde son quartz à température constante.",
        },
        'figures': {
            '333': "Intérieur d'un émetteur : bobines blindées, condensateurs "
                   "et un quartz marqué 433,75.",
            '337': "Boîtier métallique carré soudé sur un circuit, marqué "
                   "OCXO, 10 MHz.",
        },
        'essentiel': [
            'TCXO : quartz compensé en température.',
            'OCXO : quartz chauffé à température constante, le plus stable.',
            'Loin des sources de chaleur, la fréquence dérive moins.',
        ],
    },
    'oszillator_gpsdo': {
        'niveau': 'A', 'duree': 8,
        'titre': "L'oscillateur asservi au GPS",
        'objectif': "Savoir ce qu'est un GPSDO et ce qu'il apporte.",
        'etapes': ['Quand un quartz ne suffit plus', "L'heure des satellites",
                   'Le meilleur des deux'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans le chapitre précédent, nous avons vu", "Les appareils radio "
             "modernes", ""],
            ["On pourrait consacrer beaucoup", "Heureusement, il existe", ""],
            ["Comment cette régulation fonctionne", "On pourrait maintenant "
             "se demander",
             "\n\n[picture:1081:a_gpsdo:Un GPSDO donne sa fréquence de "
             "référence à une station pour le satellite QO-100]\n\n"],
            ["De cette manière, un GPSDO atteint", "[question:AD606]",
             "Un GPSDO est donc très stable à court terme et à long terme, "
             "grâce à un signal de référence externe.\n\n"
             "[photo:335:a_gpsdo_homebrew:GPSDO de construction "
             "personnelle]\n\n"],
            ["[question:AD606]", "", "[question:AD606]\n"],
        ],
        'remplacer': [
            ["\n[picture:1081:a_gpsdo:GPS-Disciplined Oscillator (GPSDO) dans "
             "le contexte d'une station QO-100]\n", "\n"],
            [r"$\pm\qty{0,5}{\ppm}$", "± 0,5 ppm, soit 0,5 millionième"],
            [r"$\pm\qty{5}{\hertz}$", "± 5 Hz"],
            [r"$\pm\qty{5000}{\hertz}$", "± 5 000 Hz"],
            [r"$\qtyrange{9,999995}{10,000005}{\mega\hertz}$",
             "9,999995 à 10,000005 MHz"],
            ["Il peut ainsi déjà être supérieur à la largeur de bande d'un "
             "filtre SSB usuel.", "C'est plus que la largeur d'un filtre BLU."],
            ["Heureusement, il existe une autre possibilité : les",
             "Les"],
            [", en anglais Global Navigation Satellite Systems (GNSS),", ""],
            ["ou Galileo, ont besoin", "ou Galileo ont besoin"],
            ["oscillateur synchronisé par GPS, ou en anglais GPS-Disciplined "
             "Oscillator (GPSDO)", "*GPSDO* (GPS disciplined oscillator), "
             "oscillateur asservi au GPS"],
            ["On pourrait maintenant se demander pourquoi nous n'utilisons pas "
             "directement comme signal d'oscillateur la référence de temps "
             "fournie par le GPS.", "Pourquoi ne pas utiliser directement "
             "le signal du GPS ?"],
        ],
        'couper': ["Les systèmes de navigation", "Pourquoi ne pas utiliser"],
        'corriges': {
            'AD606': "Le quartz assure la stabilité à court terme, le GPS, "
                     "référence externe, la stabilité à long terme.",
        },
        'figures': {
            '1081': "Schéma d'une station pour QO-100. Le bloc GPSDO, en bleu, "
                    "est relié à la radio logicielle (SDR), elle-même reliée à "
                    "l'ordinateur, à la réception à 10 GHz et à l'émission à "
                    "2,4 GHz.",
            '335': "Circuit imprimé vert avec un récepteur GPS, des "
                   "connecteurs coaxiaux et une prise USB.",
        },
        'essentiel': [
            'GPSDO : un quartz corrigé en permanence par le GPS.',
            'Il est stable à court terme et à long terme.',
        ],
    },
    'oszillator_pll': {
        'niveau': 'A', 'duree': 13,
        'titre': 'La boucle à verrouillage de phase (PLL)',
        'objectif': "Connaître les éléments d'une PLL et calculer sa fréquence "
                    "de sortie.",
        'etapes': ["Les éléments", "La boucle se verrouille",
                   'Une référence précise', 'Choisir la fréquence'],
        'sans_separateurs': True,
        'retirer': [
            ["En option, la PLL peut être complétée", "Le comparateur de phase "
             "mesure",
             "Un *diviseur de fréquence*, placé entre la sortie et le "
             "comparateur, permet d'obtenir un multiple de la fréquence de "
             "référence.\n\n"],
            ["La fréquence de sortie est stable et correspond", "L'oscillateur "
             "de référence délivre",
             "La fréquence de sortie vaut donc $n$ fois la fréquence de "
             "référence.\n\n"
             "[picture:45:a_oszillator_pll:Boucle à verrouillage de phase]\n\n"
             "Prenons un exemple sur cette figure. "],
        ],
        'remplacer': [
            ["peut par exemple synchroniser un VCO variable et potentiellement "
             "instable avec un oscillateur de référence stable (G)",
             "synchronise un VCO, peu stable, avec un oscillateur de référence "
             "très stable (G)"],
            [" Dans le service amateur, les PLL sont employées avant tout pour "
             "l'élaboration stable et précise des fréquences dans les "
             "émetteurs et les récepteurs, par exemple pour le choix du canal, "
             "pour la production de fréquences de mélange et pour la "
             "synchronisation d'oscillateurs.",
             " Presque tous les émetteurs-récepteurs en utilisent une pour "
             "produire leurs fréquences."],
            ["[question:AD701]", "[question:AD701]\n[question:T8-018]"],
            ["La précision et la stabilité de la fréquence de sortie de la "
             "PLL", "La précision et la stabilité de la fréquence de sortie"],
            ["[question:AD704]", "[question:AD704]\n[question:T8-019]"],
        ],
        'couper': ["Un *diviseur de fréquence*", "La précision et la stabilité",
                   "Pour régler une PLL"],
        'corriges': {
            'AD702': "Le comparateur compare A et B : quand la boucle est "
                     "verrouillée, les deux fréquences sont égales.",
            'AD705': "La sortie suit la référence : c'est le quartz qui "
                     "compte.",
            'AD703': "Un pas de n change la sortie d'une fois la fréquence de "
                     "référence.",
            'AD704': "12 000 / 12,5 = 960 et 14 000 / 12,5 = 1 120.",
        },
        'figures': {
            '45': "Le générateur de référence (point A) et le diviseur par n "
                  "(point B) entrent dans le comparateur de phase. Suivent le "
                  "passe-bas, le VCO et la sortie. La sortie revient au "
                  "diviseur (point C).",
        },
        'essentiel': [
            'Au minimum : VCO, passe-bas, comparateur de phase.',
            'Boucle verrouillée : fréquences égales à l\'entrée du '
            'comparateur.',
            'Fréquence de sortie : $n$ fois la fréquence de référence.',
        ],
    },
    'oszillator_dds': {
        'niveau': 'A', 'duree': 9,
        'titre': 'La synthèse numérique directe (DDS)',
        'objectif': "Reconnaître le schéma d'une DDS et comprendre son "
                    "principe.",
        'etapes': ['Une sinusoïde lue dans une table', 'Changer la fréquence',
                   'La reconnaître'],
        'sans_separateurs': True,
        'retirer': [
            ["La structure fondamentale d'une DDS", "À chaque coup d'horloge, "
             "un accumulateur",
             "Une horloge donne le rythme, à fréquence fixe. "],
            ["L'exemple suivant le rend concret", "Pour un incrément de phase",
             ""],
        ],
        'remplacer': [
            ["\n[picture:1082:a_dds_aufbau:Schéma fonctionnel d'une DDS "
             "(Direct Digital Synthesizer)]\n", "\n"],
            ["et lisse le signal de sortie.", "et lisse le signal de "
             "sortie.\n\n[picture:1082:a_dds_aufbau:Schéma fonctionnel d'une "
             "DDS]"],
            ["Elle est aujourd'hui fréquemment employée dans les appareils "
             "radioamateur modernes, à côté de la synthèse de fréquence par "
             "circuits PLL.", "Elle est fréquente dans les appareils modernes, "
             "à côté de la PLL."],
            ["(lookup table)", "(en anglais « lookup table »)"],
            [" Le signal de sortie qui en résulte est représenté en "
             "[ref:a_dds_phaseninkrement_k1].", ""],
            [" C'est ce que montre [ref:a_dds_phaseninkrement_k2].", ""],
            ["Signal de comparaison]", "Sortie de la DDS avec K = 1]"],
            ["Incrément de phase doublé et fréquence de sortie doublée]",
             "Sortie avec K = 2 : la fréquence est doublée]"],
            ["\n[question:AD620]\n", "\nPour reconnaître une DDS, cherchez la "
             "table de sinus suivie d'un convertisseur numérique-analogique "
             "(D/A sur le schéma).\n\n[question:AD620]\n"],
        ],
        'couper': ["Pour un incrément de phase", "Pour reconnaître une DDS"],
        'corriges': {
            'AD620': "Compteur, table de sinus et convertisseur "
                     "numérique-analogique : c'est une DDS.",
        },
        'figures': {
            '1082': "De gauche à droite : générateur d'horloge, compteur "
                    "d'adresses, table de sinus, registre et convertisseur "
                    "numérique-analogique.",
            '1083': "Sinusoïde en escalier : deux périodes.",
            '1084': "Sinusoïde en escalier sur la même durée : quatre "
                    "périodes.",
        },
        'essentiel': [
            'DDS : une table de sinus lue au rythme d\'une horloge.',
            'Un pas de lecture deux fois plus grand double la fréquence.',
            'La fréquence se règle très finement et change très vite.',
        ],
    },
    'frequenzvervielfacher_1': {
        'niveau': 'E', 'duree': 8,
        'titre': 'Multiplier une fréquence',
        'objectif': "Calculer la fréquence à la sortie d'une chaîne de "
                    "multiplicateurs.",
        'etapes': ['Pourquoi multiplier ?', 'Une chaîne de multiplicateurs'],
        'sans_separateurs': True,
        'retirer': [
            ["De ce fait, les harmoniques retombent", "De manière générale",
             ""],
        ],
        'remplacer': [
            ["De manière générale, il", "Il"],
            ["Il est avantageux, à cet égard, que les différentes bandes de "
             "fréquences soient dans des rapports fixes entre elles (par",
             "Plusieurs bandes sont en effet des multiples de la plus basse "
             "(par"],
            [", etc.) et soient le plus souvent des multiples entiers de la "
             "bande la plus basse.", ", etc.)."],
            ["Un multiplicateur de fréquence est typiquement réalisé au moyen "
             "d'une non-linéarité (par exemple une diode), qui produit",
             "Un composant non linéaire, par exemple une diode, produit"],
            ["Inversement, un tel circuit peut naturellement aussi se calculer "
             "en sens inverse. Il faut alors diviser par les facteurs partiels "
             "correspondants.", "Pour remonter de la sortie à l'oscillateur, on "
             "divise par ces facteurs."],
            ["[question:EF301]", "[question:EF301]\n[question:T8-011]\n"
             "[question:T9-012]"],
        ],
        'couper': ["La figure [ref:n_f_vervielfacher]"],
        'corriges': {
            'EF303': "La sortie a suit deux doubleurs : 3,51 × 2 × 2 = "
                     "14,04 MHz.",
            'EF302': "La sortie a suit un doubleur puis un tripleur : "
                     "21,360 / 6 = 3,560 MHz.",
            'EF301': "2 × 3 × 2 = 12. 145,2 / 12 = 12,1 MHz.",
        },
        'figures': {
            '1042': "Un bloc marqué f, 2f : 3,5 MHz à l'entrée, 7 MHz à la "
                    "sortie.",
        },
        'essentiel': [
            'Un multiplicateur produit des harmoniques et en garde une.',
            'Dans une chaîne, les facteurs se multiplient entre eux.',
        ],
    },
    'frequenzvervielfacher_2': {
        'niveau': 'A', 'duree': 9,
        'titre': "Le multiplicateur de l'intérieur",
        'objectif': "Reconnaître un multiplicateur sur un schéma et prévoir "
                    "les fréquences gênantes.",
        'etapes': ['Déformer puis filtrer', 'Un schéma typique',
                   'Les fréquences intermédiaires'],
        'sans_separateurs': True,
        'retirer': [
            ["La multiplication de fréquence et, le cas échéant",
             "[question:AF313]", ""],
            ["[question:AF313]", "Un montage typique de multiplicateur", ""],
            ["Lorsque plusieurs étages multiplicateurs", "[question:AF314]",
             "Chaque étage d'une chaîne produit sa propre fréquence. Si elle "
             "rayonne, elle peut gêner d'autres services. Les étages doivent "
             "donc être bien *blindés*.\n\n[question:AF313]\n\n"
             "Ces fréquences dépendent de l'ordre des étages. Pour les "
             "trouver, on calcule la fréquence après chaque étage.\n\n"],
        ],
        'remplacer': [
            ["Il peut s'agir par ex. d'un", "Il peut s'agir d'un"],
            ["l'harmonique souhaité du signal est sélectionné dans le mélange "
             "de signaux au moyen de filtres et transmis à l'étage suivant",
             "l'harmonique souhaitée est sélectionnée par un filtre et "
             "transmise à l'étage suivant"],
            ["En pratique, on n'utilise (à quelques exceptions près) que le 2e "
             "harmonique ou le 3e harmonique de la fréquence fondamentale "
             "(doublement, triplement).",
             "En pratique, on n'utilise guère que l'harmonique 2 ou 3 : on "
             "parle de *doubleur* et de *tripleur*."],
            ["Un montage typique de multiplicateur (voir figure "
             "[ref:a_frequenzvervielfacher_schaltung] ) contient",
             "Un montage typique contient"],
            ["amplificateur en fonctionnement classe C", "amplificateur de "
             "classe C"],
            ["Exemple de montage d'un multiplicateur de fréquence avec "
             "amplificateur de classe C sans tension de polarisation de base]",
             "Multiplicateur de fréquence : 96 MHz à l'entrée, 288 MHz à la "
             "sortie]"],
        ],
        'couper': ["Un montage typique contient", "Chaque étage d'une chaîne"],
        'corriges': {
            'AF311': "Il faut déformer le signal pour créer des harmoniques, "
                     "puis garder la bonne.",
            'AF312': "96 MHz à l'entrée, 288 MHz à la sortie : la fréquence "
                     "est multipliée par 3.",
            'AF314': "12 × 2 = 24, × 2 = 48, × 3 = 144 MHz, puis × 3 = "
                     "432 MHz. Les autres ordres ne passent pas par 144 MHz.",
        },
        'figures': {
            '489': "Un transistor sans polarisation de base reçoit 96 MHz. "
                   "Deux circuits accordés couplés donnent 288 MHz à la "
                   "sortie.",
        },
        'essentiel': [
            'Un étage non linéaire crée des harmoniques, un filtre en garde '
            'une.',
            'Doubleur : × 2. Tripleur : × 3.',
            'Bien blindés, les étages rayonnent moins.',
        ],
    },
}
