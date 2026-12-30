"""Chapitre « Alimentations » (voir lecons.py)."""

LECONS = {
    'batterien_und_akkus': {
        'niveau': 'N', 'duree': 10,
        'titre': 'Piles et batteries',
        'objectif': "Connaître le symbole d'une pile, associer des piles et "
                    "éviter les accidents.",
        'etapes': ['Pile ou accumulateur ?', 'Tension et capacité',
                   'Plusieurs piles en série', 'Le danger du court-circuit',
                   'Bien recharger'],
        'sans_separateurs': True,
        'remplacer': [
            ["Comme nous l'avons déjà appris, les piles", "Les piles"],
            ["par exemple lors d'un fieldday", "par exemple lors d'une "
             "activité en plein air"],
            ["Une pile avec marquage des pôles et avertissements",
             "Une pile avec sa polarité. Les avertissements, ici en allemand, "
             "demandent de ne pas la jeter au feu, l'ouvrir ou la recharger"],
            ["un courant d'un ampère pendant 5 heures — ou encore, par exemple, "
             "un courant", "un courant d'un ampère pendant 5 heures, ou encore "
             "un courant"],
            ["Tension totale", "tension totale"],
            ["Nombre de piles", "nombre de piles"],
            ["Tension d'une pile", "tension d'une pile"],
            ["\n<danger>\nAlors que", "\n<attention>\nAlors que"],
            ["d'accus puissants]\n</danger>", "d'accus puissants]\n</attention>"],
            ["[question:ND110]", "[question:ND110]\n[question:T6-018]"],
            [" (voir figure [ref:n_Bat_AA])", ""],
            ["rappelle qu'il faut respecter la polarité. Sur les piles, "
             "l'avertissement « non rechargeable » doit toujours être respecté.",
             "rappelle qu'il faut respecter la polarité. Une pile « non "
             "rechargeable » ne doit jamais être rechargée."],
        ],
        'couper': ["Il existe les piles et accus les plus divers",
                   "De nombreux appareils nécessitent",
                   "De manière générale, il faut",
                   "Les accus font appel"],
        'corriges': {
            'NB203': "Le trait long (1) est le plus, le trait court et épais "
                     "(2) est le moins.",
            'NB204': "Six piles en série : 6 × 1,5 = 9 V.",
        },
        'figures': {
            '89': "Pile AA marquée d'un signe plus, avec le symbole de la "
                  "poubelle barrée.",
            '517': "Symbole d'une pile : un trait long du côté 1, un trait "
                   "court et épais du côté 2.",
            '209': "Une pile AAA, une pile AA, une pile bouton LR41, toutes de "
                   "1,5 V, et une pile rectangulaire de 9 V.",
            '90': "Boîtier de distribution : une entrée protégée par un fusible "
                  "de 40 A et cinq sorties, chacune avec son fusible.",
        },
        'essentiel': [
            'Symbole : le trait long est le plus, le trait court est le moins.',
            'En série, les tensions s\'additionnent.',
            'Ne jamais court-circuiter une batterie : prévoir un fusible près '
            'd\'elle.',
            'Risques d\'une mauvaise manipulation : brûlures, brûlures '
            'chimiques, intoxications.',
        ],
    },
    'akku': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Capacité et énergie',
        'objectif': "Calculer l'énergie d'une batterie, son autonomie et "
                    "l'effet d'un groupement.",
        'etapes': ['La capacité', 'L\'énergie stockée', 'Série ou parallèle',
                   'Calculer une autonomie'],
        'sans_separateurs': True,
        'retirer': [
            ["Outre les accumulateurs au plomb", "* Capacité",
             "En portable, les radioamateurs utilisent de plus en plus des "
             "accumulateurs lithium-fer-phosphate (LiFePO4), à côté des "
             "batteries au plomb et des accumulateurs nickel-hydrure métallique "
             "(NiMH). Examinons celui de la figure [ref:a_akku_lifepo4].\n\n"
             "[photo:175:a_akku_lifepo4:Accumulateur LiFePO4]\n\n"
             "<indepth>\nSon étiquette porte deux indications :\n"],
            ["On obtient donc $\\qty{3,3}", "Dans un 4S2P",
             "On obtient donc $\\qty{3,3}{\\volt} \\cdot 4 = "
             "\\qty{13,2}{\\volt}$.\n\n"],
            ["Pour notre accumulateur pris en exemple, cela", "$t=\\frac{Q}{I}$\n\n$t=",
             "Cela signifie que l'accumulateur peut en théorie fournir "
             "$\\qty{4,2}{\\ampere}$ pendant $\\qty{1}{\\hour}$, ou "
             "$\\qty{2,1}{\\ampere}$ pendant $\\qty{2}{\\hour}$. Cela se décrit "
             "par la formule :\n\n"],
            ["Pour résoudre la question suivante, il faut savoir", "",
             "Dans une chaîne d'éléments en série, la tension totale est la "
             "somme des tensions. La charge totale reste en revanche celle d'un "
             "seul élément.\n\n[question:AB209]\n[question:T6-016]\n"
             "[question:T6-017]\n\n"
             "Pour calculer une autonomie, il faut d'abord déterminer la charge "
             "réellement utilisable. Une batterie de $\\qty{10}{\\ampere\\hour}$ "
             "dont on garde $\\qty{20}{\\percent}$ en réserve "
             "fournit $\\qty{8}{\\ampere\\hour}$. Avec un courant de "
             "$\\qty{0,5}{\\ampere}$, elle tient donc :\n\n"
             "$t=\\frac{\\qty{8}{\\ampere\\hour}}{\\qty{0,5}{\\ampere}} = "
             "\\qty{16}{\\hour}$\n\n[question:AB211]\n"],
        ],
        'remplacer': [
            ["note que des tensions", "notez que des tensions"],
            ["Mais nous voulons maintenant aussi savoir quelle",
             "Voyons maintenant quelle"],
            ["l'interconnexion 4S1P. Cela", "le montage 4S1P. Cela"],
        ],
        'couper': ["Voyons maintenant quelle", "Lors du montage en série",
                   "Pour calculer une autonomie"],
        'corriges': {
            'AB210': "Des mAh sont une charge : la capacité. Les volts donnent "
                     "la tension, les Wh l'énergie.",
            'AB501': "E = 5 Ah × 12 V = 60 Wh.",
            'AB209': "Six éléments en série : 6 × 2 = 12 V. La capacité reste "
                     "celle d'un élément, 10 Ah.",
            'AB211': "On utilise 90 % de 60 Ah, soit 54 Ah. "
                     "54 / 0,8 = 67,5 h, donc 67 heures et 30 minutes.",
        },
        'figures': {
            '175': "Accumulateur bleu rectangulaire marqué 4200, avec un fil "
                   "rouge.",
            '176': "Quatre éléments de 3,3 V et 4200 mAh en série : 13,2 V et "
                   "4200 mAh.",
            '177': "Deux chaînes en parallèle, chacune de quatre éléments de "
                   "3,3 V et 4200 mAh : 13,2 V et 8400 mAh.",
        },
        'essentiel': [
            'La capacité $Q$ se mesure en Ah. Durée : $t = Q / I$.',
            'Énergie en Wh = capacité en Ah × tension en V.',
            'En série, les tensions s\'ajoutent et la capacité ne change pas.',
            'En parallèle, les capacités s\'ajoutent et la tension ne change '
            'pas.',
        ],
    },
    'photovoltaik': {
        'niveau': 'A', 'duree': 6,
        'titre': 'Les panneaux solaires',
        'objectif': "Savoir ce que fait une cellule solaire et calculer la "
                    "tension d'un module.",
        'etapes': ['La cellule solaire', 'Du module au panneau'],
        'sans_separateurs': True,
        'remplacer': [
            ["Dans le chapitre sur les diodes, nous avons déjà fait connaissance "
             "avec la photodiode. Le même effet – la conversion d'énergie "
             "lumineuse en énergie électrique – est également exploité",
             "Nous avons déjà rencontré la photodiode. Le même effet, la "
             "conversion d'énergie lumineuse en énergie électrique, est "
             "exploité"],
            ["lors d'un field day", "lors d'une activité en plein air"],
            ["Albert Einstein a expliqué cet effet photoélectrique dès 1905 et "
             "a reçu plus tard pour cela le prix Nobel de physique.",
             "Albert Einstein a expliqué dès 1905 un phénomène proche, l'effet "
             "photoélectrique, ce qui lui a valu plus tard le prix Nobel de "
             "physique."],
            ["[picture:949:a_solarmodul:Assemblage de cellules solaires dans un "
             "module solaire]\n[photo:343:a_solarmodul_photo:Module solaire "
             "avec ses cellules]\n", ""],
            ["Dans un module solaire, plusieurs",
             "[picture:949:a_solarmodul:Assemblage de cellules solaires dans un "
             "module solaire]\n\nDans un module solaire, plusieurs"],
            ["Ici, \n30 cellules solaires de $\\qty{0,6}{\\volt}$ de tension à "
             "vide chacune",
             "Ici, 30 cellules solaires de $\\qty{0,6}{\\volt}$ chacune"],
            [r"$\qty{30}{} \cdot \qty{0,6}{\volt} = \qty{18}{\volt}$.",
             r"$30 \cdot \qty{0,6}{\volt} = \qty{18}{\volt}$"],
            [r"$\qty{4}{} \cdot \qty{1}{\ampere} = \qty{4}{\ampere}$.",
             r"$4 \cdot \qty{1}{\ampere} = \qty{4}{\ampere}$"],
            ["chaque cellule solaire, respectivement chaque branche,",
             "chaque branche"],
            ["[question:AD301]", "[photo:343:a_solarmodul_photo:Module solaire "
             "avec ses cellules]"],
        ],
        'couper': ["Les grandeurs caractéristiques importantes"],
        'figures': {
            '958': "Cellule solaire en coupe : une zone dopée N en haut, une "
                   "zone de charge d'espace, une zone dopée P en bas. La "
                   "lumière arrive par le dessus et une tension de 0,5 V "
                   "apparaît.",
            '938': "Symbole de la cellule solaire : une pile vers laquelle "
                   "pointent deux flèches.",
            '949': "Quatre chaînes en parallèle, chacune de 30 cellules de "
                   "0,6 V en série, parcourues par 1 A.",
            '343': "Panneau solaire bleu sombre, quadrillé de fins conducteurs.",
        },
        'essentiel': [
            'Une cellule solaire transforme le rayonnement en énergie '
            'électrique.',
            'En série, les tensions des cellules s\'ajoutent.',
            'En parallèle, les courants des branches s\'ajoutent.',
        ],
    },
    'netzgeraet_1': {
        'niveau': 'N', 'duree': 10,
        'titre': "L'alimentation secteur",
        'objectif': "Brancher sans risque une alimentation de 13,8 V à un "
                    "émetteur-récepteur.",
        'etapes': ['Du 230 V au 13,8 V', 'La prise de terre',
                   'Respecter la polarité', 'Les fusibles'],
        'retirer': [
            ["Une alimentation secteur est souvent raccordée", "La sortie de "
             "l'alimentation et",
             "La prise de courant fournit une tension alternative dangereuse de "
             "$\\qty{230}{\\volt}$ entre deux conducteurs, la *phase* (L) et le "
             "*neutre* (N). Une alimentation à boîtier métallique possède aussi "
             "une borne de *terre*, notée *PE* (de l'anglais « protective "
             "earth », terre de protection).\n\n"
             "<france>\nSur une prise française, la terre est la broche qui "
             "dépasse. Elle entre dans la fiche de l'appareil et relie son "
             "boîtier métallique à la terre.\n</france>\n\n"
             "Si un fil sous tension touche le boîtier, le courant s'écoule "
             "vers la terre et la protection de l'installation coupe le "
             "circuit. Le boîtier ne reste donc pas sous une tension "
             "dangereuse. Il ne faut jamais supprimer cette liaison.\n\n"
             "---\n\n"],
            ["On parle alors de *fusible grillé*", "[photo:88",
             "On parle alors de *fusible grillé*.\n\n"],
        ],
        'remplacer': [
            ["Une alimentation secteur (Netzgerät) convertit", "Une alimentation "
             "secteur convertit"],
            ["Dans le radioamateurisme, nous utilisons", "Nous utilisons"],
            ["Sinon, un court-circuit peut se produire, voire, dans le cas "
             "extrême, la destruction", "Sinon, un court-circuit peut se "
             "produire, ou même la destruction"],
            [" (Feinsicherungen)", ""],
            ["<indepth>\n*Approfondissement :* les fusibles miniatures",
             "<indepth>\nLes fusibles miniatures"],
            [r"$\qty{5}{\milli\meter} \times \qty{20}{\milli\meter}$",
             "5 mm sur 20 mm"],
            ["Fusibles miniatures]", "Fusibles miniatures. Sur les boîtes, « "
             "flink » signifie rapide et « träge » temporisé]"],
            ["<danger>\n*ATTENTION :* le pontage", "<attention>\nLe pontage"],
            ["Il y a risque d'incendie !\n</danger>",
             "Il y a risque d'incendie !\n</attention>"],
            ["Une fois le défaut éliminé, aucun fusible ne doit être remplacé.",
             "Une fois le défaut éliminé, aucun fusible n'est à remplacer. La "
             "*coupure thermique* arrête l'alimentation quand elle devient trop "
             "chaude."],
            ["| l: Caractéristique de déclenchement | l: Marquage | X: Temps de "
             "coupure |", "| l: Type | l: Repère | X: Coupure |"],
            [r"| max. $\qty{30}{\milli\second}$ |", "| ≤ 30 ms |"],
            [r"| max. $\qty{90}{\milli\second}$ |", "| ≤ 90 ms |"],
            [r"| max. $\qty{300}{\milli\second}$ |", "| ≤ 300 ms |"],
        ],
        'corriges': {
            'ND104': "Il faut un aller et un retour pour que le circuit soit "
                     "fermé.",
            'ND105': "Rouge pour le plus, noir pour le moins.",
        },
        'figures': {
            '740': "Face avant d'une alimentation : afficheurs de tension "
                   "(13,8 V) et de courant, bouton de réglage, voyant de "
                   "surcharge, bornes moins et plus.",
            '680': "L'alimentation reçoit le 230 V et fournit 13,8 V au "
                   "transceiver par deux fils. Un fusible protège le fil plus.",
            '88': "Boîtes de fusibles, porte-fusible rond et petit fusible en "
                  "verre.",
        },
        'essentiel': [
            'L\'alimentation transforme le 230 V alternatif en 13,8 V '
            'continu.',
            'Rouge pour le plus, noir pour le moins : vérifier la polarité '
            'avant d\'allumer.',
            'Remplacer un fusible par le même : même intensité, même '
            'rapidité.',
            'Ne jamais ponter un fusible.',
        ],
    },
    'sicherungen': {
        'niveau': 'E', 'duree': 3,
        'titre': 'Remplacer un fusible',
        'objectif': "Choisir le bon fusible après une panne.",
        'etapes': ['Réparer puis remplacer'],
        'remplacer': [
            ["Comme nous l'avons déjà appris dans le chapitre sur "
             "l'alimentation du cours de classe N, les fusibles",
             "Les fusibles"],
            ["* les Diazed/Neozed", "* les fusibles à cartouche des tableaux "
             "électriques"],
            ["qui trouvent aussi leur application en radioamateurisme",
             "utilisés aussi par les radioamateurs"],
        ],
        'corriges': {
            'EK204': "Il faut respecter les deux indications : 20 A et "
                     "« rapide ».",
        },
        'figures': {
            '295': "Trois fusibles à lame : un grillé et noirci, un jaune de "
                   "20 A, un transparent de 25 A.",
            '294': "Deux porte-fusibles montés sur un fil rouge, l'un pour un "
                   "fusible en verre, l'autre pour un fusible à lame de 25 A.",
        },
        'essentiel': [
            'Chercher et réparer la panne avant de remplacer le fusible.',
            'Même intensité et même caractéristique, par exemple « 20 A '
            'rapide ».',
        ],
    },
    'gleichrichter_1': {
        'niveau': 'E', 'duree': 6,
        'titre': 'Redresser avec une diode',
        'objectif': "Comprendre le redressement simple alternance.",
        'etapes': ['Le rôle de la diode', 'Une alternance sur deux',
                   'Lisser la tension'],
        'sans_separateurs': True,
        'remplacer': [
            ["Comme nous l'avons déjà appris en classe N, une diode",
             "Nous le savons déjà, une diode"],
            ["Outre le redressement simple alternance, il existe d'autres "
             "montages redresseurs, par exemple le redresseur en pont. Nous "
             "n'aborderons toutefois ces variantes plus en détail qu'en classe "
             "A.",
             "[question:T5-014]\n\nIl existe d'autres montages redresseurs, par "
             "exemple le redresseur en pont. Nous les verrons dans les leçons "
             "suivantes."],
            ["[question:ED304]", "[question:ED304]\n[question:T5-010]"],
        ],
        'couper': ["Nous utilisons cette propriété", "Si l'on monte maintenant"],
        'corriges': {
            'ED304': "La diode ne laisse passer que les alternances positives. "
                     "Entre deux arches, la tension est nulle.",
        },
        'figures': {
            '666': "Aide-mémoire : le courant va de l'anode vers la cathode. Le "
                   "trait du symbole est la cathode.",
            '797': "Transformateur, diode D en série, puis résistance de "
                   "charge RL.",
            '798': "Tension d'entrée : une sinusoïde complète.",
            '796': "Tension sur la charge : seules restent les arches "
                   "positives, séparées par des paliers à zéro.",
        },
        'essentiel': [
            'Une seule diode ne garde qu\'une alternance sur deux : c\'est le '
            'redressement simple alternance.',
            'Un condensateur en parallèle avec la charge lisse la tension.',
        ],
    },
    'gleichrichter_2': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Diode et condensateur',
        'objectif': "Choisir la tension que doivent supporter la diode et le "
                    "condensateur.",
        'etapes': ['Charge et décharge', 'La tension de crête',
                   'Ce que doit supporter la diode'],
        'sans_separateurs': True,
        'retirer': [
            ["Comme cela a déjà été montré", "Pour qu'il en résulte",
             "Une diode seule ne laisse passer que l'alternance positive. "],
            ["Il s'établira donc à vide", "Pour résoudre l'exercice suivant",
             "Sans charge, le condensateur se charge donc à environ "
             "$\\qty{21}{\\volt}$. Il doit supporter cette tension, avec une "
             "marge de sécurité.\n\n[question:AD303]\n\n"],
            ["Pour résoudre l'exercice suivant", "la valeur de crête de "
             "l'alternance négative", "Quand la diode est bloquée, "],
            ["Nous calculons : $U_", "[question:AD304]",
             "$U_{\\mathrm{inv}} = 2 \\cdot \\hat{U}$\n\n"
             "Il faut y ajouter une marge de sécurité, et tenir compte du "
             "rapport de transformation du transformateur.\n\n"],
        ],
        'couper': ["Lors du dimensionnement", "Quand la diode est bloquée"],
        'corriges': {
            'AD303': "Au secondaire : 230 / 20 = 11,5 V efficaces, soit "
                     "11,5 × 1,414 ≈ 16,3 V de crête. Avec 50 % de marge : "
                     "24,4 V, donc 25 V.",
            'AD304': "Au secondaire : 230 / 5 = 46 V efficaces, soit 65 V de "
                     "crête. La diode subit le double, 130 V. Avec 20 % de "
                     "marge : 156 V.",
        },
        'figures': {
            '795': "Transformateur, diode D en série, condensateur CL et "
                   "résistance RL en parallèle.",
            '75': "Écran d'oscilloscope : la tension continue ondule. Elle "
                  "monte vite, puis descend lentement.",
        },
        'essentiel': [
            r'Tension de crête : $\hat{U} = \sqrt{2} \cdot U_\mathrm{eff}$.',
            'Le condensateur se charge à la tension de crête.',
            'Avec un condensateur, la diode bloquée supporte deux fois la '
            'tension de crête.',
        ],
    },
    'vollweggleichrichter': {
        'niveau': 'A', 'duree': 5,
        'titre': 'Deux diodes et un point milieu',
        'objectif': "Comprendre le redressement double alternance.",
        'etapes': ['Une prise au milieu', 'Et avec les anodes réunies ?'],
        'sans_separateurs': True,
        'retirer': [
            ["À la place d'un redresseur en pont", "Pour comprendre le",
             "Un redressement *double alternance* utilise les deux alternances. "
             "On l'obtient avec deux diodes et un transformateur à prise "
             "médiane, comme sur la figure [ref:a_vollweggleichrichter].\n\n"
             "[picture:946:a_vollweggleichrichter:Redressement double "
             "alternance avec deux diodes]\n\n"],
        ],
        'remplacer': [
            ["Même moyen mnémotechnique que pour le redresseur en pont : les",
             "Pour s'en souvenir : les"],
            ["Pour comprendre le fonctionnement, il faut considérer séparément "
             "l'alternance positive et l'alternance négative.",
             "Considérons séparément l'alternance positive et l'alternance "
             "négative."],
        ],
        'couper': ["Lorsque deux anodes"],
        'corriges': {
            'AD307': "Les deux cathodes se rejoignent à la sortie plus, la "
                     "prise médiane est le moins.",
            'AD308': "Ici, ce sont les anodes qui se rejoignent : la sortie est "
                     "négative. Les deux alternances sont utilisées, il n'y a "
                     "donc pas de palier à zéro.",
        },
        'figures': {
            '946': "Transformateur à prise médiane. Les diodes D1 et D2 partent "
                   "des deux extrémités et leurs cathodes se rejoignent sur la "
                   "sortie plus. La prise médiane est la sortie moins.",
        },
        'essentiel': [
            'Deux diodes et une prise médiane redressent les deux '
            'alternances.',
            'Cathodes réunies : sortie positive. Anodes réunies : sortie '
            'négative.',
        ],
    },
    'brueckengleichrichter': {
        'niveau': 'A', 'duree': 8,
        'titre': 'Le pont de diodes',
        'objectif': "Reconnaître un pont de diodes et calculer sa tension de "
                    "sortie.",
        'etapes': ['Quatre diodes', 'Ajouter un filtrage'],
        'sans_separateurs': True,
        'retirer': [
            ["Il nécessite pour cela un transformateur", "[picture:67",
             "Il faut un transformateur et quatre diodes, comme sur la figure "
             "[ref:a_brueckenlgeichrichter]. Quelle que soit l'alternance, le "
             "courant traverse toujours la résistance de charge dans le même "
             "sens.\n\n"
             "[picture:965:a_brueckenlgeichrichter:Redresseur en pont]\n\n"
             "<tip>\n"],
            ["Cette disposition ne doit pas", "</tip>", "\n"],
            ["Nous devons en outre vérifier", "[question:AD306]",
             "La tension secondaire se calcule avec le rapport de "
             "transformation du transformateur.\n\n"],
        ],
        'remplacer': [
            ["[question:AD305]", "[question:AD305]\n[question:T5-012]\n"
             "[question:T5-011]\n[question:T4-006]"],
            ["[question:AD306]", "[question:AD306]\n[question:T5-015]"],
            ["6. FPU 4M", "6. FBU 4M"],
            ["2. B80 C 5000/3300 signifie : tension de service maximale "
             "$\\qty{80}{\\volt}$, C charge capacitive max. "
             "$\\qty{2500}{\\micro\\farad}$ avec résistance de protection $R = "
             "\\qty{1}{\\ohm}$, courant de charge permanent maximal : "
             "$\\qty{5000}{\\milli\\ampere}$ avec dissipateur thermique, "
             "$\\qty{3300}{\\milli\\ampere}$ sans dissipateur thermique",
             "2. B80 C 5000/3300 : tension maximale $\\qty{80}{\\volt}$, "
             "courant maximal $\\qty{5000}{\\milli\\ampere}$ avec dissipateur "
             "thermique, $\\qty{3300}{\\milli\\ampere}$ sans"],
        ],
        'couper': ["Si l'on installe après le redresseur"],
        'corriges': {
            'AD305': "Les cathodes (les traits) se rejoignent au plus, les "
                     "anodes au moins. L'alternatif arrive sur les deux autres "
                     "coins.",
            'AD306': "Au secondaire : 230 / 8 = 28,75 V efficaces. À vide, le "
                     "condensateur se charge à la crête : 28,75 × 1,414 ≈ "
                     "40,7 V.",
        },
        'figures': {
            '965': "Transformateur relié à un pont de quatre diodes, dont la "
                   "sortie alimente une résistance.",
            '67': "Quatre diodes en losange. Les cathodes se rejoignent en haut "
                  "au plus, les anodes en bas au moins. L'alternatif arrive à "
                  "gauche et à droite.",
            '66': "Le pont de diodes est suivi d'un condensateur, d'une bobine "
                  "en série et du condensateur CS.",
            '296': "Sept ponts de diodes de formes différentes, numérotés de 1 "
                   "à 7.",
        },
        'essentiel': [
            'Un pont comporte quatre diodes et redresse les deux '
            'alternances.',
            'Les traits des diodes se rejoignent à la sortie plus.',
            'À vide, le condensateur se charge à la tension de crête du '
            'secondaire.',
        ],
    },
    'restwelligkeit': {
        'niveau': 'A', 'duree': 5,
        'titre': "L'ondulation résiduelle",
        'objectif': "Lire l'ondulation d'une alimentation sur un oscilloscope.",
        'etapes': ['Une tension encore pulsée', "Vue à l'oscilloscope"],
        'sans_separateurs': True,
        'remplacer': [
            ["est appelée ondulation résiduelle.\nSa fréquence est de "
             "$f=\\qty{100}{\\hertz}$, car",
             "est appelée *ondulation résiduelle*.\n\nAprès un redressement "
             "double alternance, sa fréquence est de $f=\\qty{100}{\\hertz}$, "
             "car"],
            ["[include:applet_brumm]\n", ""],
            ["[question:AD310]", "[question:AD310]\n[question:T5-013]"],
            ["en n'oscilloscopant que la composante de tension alternative "
             "(voir figure [ref:a_AC-Kopplung] : couplage AC de l'entrée)",
             "en n'affichant que sa partie alternative. On choisit pour cela "
             "le couplage AC de l'entrée"],
            ["Dans la question suivante, il faut déterminer aussi bien la "
             "fréquence que l'amplitude de l'ondulation résiduelle.",
             "Pour lire l'ondulation, comptez les carreaux entre le creux et la "
             "crête, puis multipliez par le calibre en volts par division. La "
             "durée d'une période donne la fréquence : $f = 1/T$."],
        ],
        'couper': ["Cette tension peut être observée"],
        'corriges': {
            'AD309': "En hauteur, une division de 3 V. Une période occupe deux "
                     "divisions de 5 ms, soit 10 ms : f = 1 / 0,01 = 100 Hz.",
        },
        'figures': {
            '306': "Deux touches d'oscilloscope : GD à gauche, AC/DC à droite.",
        },
        'essentiel': [
            'L\'ondulation résiduelle est la partie alternative qui reste '
            'après filtrage.',
            'Double alternance sur le secteur à 50 Hz : ondulation à 100 Hz.',
            'Simple alternance : 50 Hz.',
        ],
    },
    'spannungsstabilisierung': {
        'niveau': 'A', 'duree': 14,
        'titre': 'Stabiliser une tension',
        'objectif': "Connaître les régulateurs linéaires et calculer leurs "
                    "pertes et leur rendement.",
        'etapes': ['Avec une diode Zener', 'Avec un transistor',
                   'Pertes et rendement', 'Les régulateurs intégrés'],
        'sans_separateurs': True,
        'retirer': [
            ["La résolution de l'exercice suivant est un peu", "On détermine "
             "d'abord", "Pour calculer le rendement, procédez en trois temps. "],
            ["Dans la question suivante est représentée une", "Une tension de "
             "référence", "La figure [ref:a_diskrete_pannungsstabilisierung] "
             "montre un montage à *transistor ballast*, placé en série avec la "
             "charge. "],
            ["Avec les régulateurs de tension linéaires, le rendement",
             "[question:AD320]",
             "Tout ce qui n'arrive pas à la charge est perdu en chaleur. Le "
             "rendement est donc souvent faible :\n\n"
             "$\\eta = \\frac{P_{\\mathrm{out}}}{P_{\\mathrm{in}}}$\n\n"],
            ["Pour résoudre l'exercice suivant, nous utilisons", "[question:AD318]",
             "La puissance dissipée dans le régulateur se calcule comme pour un "
             "régulateur à transistor. Le courant de charge $I_L$ se déduit de "
             "la résistance de charge. Le courant dans la borne de masse du "
             "régulateur est négligeable.\n\n"],
            ["<tip>\nLa démarche de résolution", "[photo:245", ""],
        ],
        'remplacer': [
            ["1. *Montage à diode Zener* \n", "1. Montage à diode Zener\n"],
            ["2. *Régulateurs de tension linéaires* \n",
             "2. Régulateur linéaire à transistor\n"],
            ["3. *Régulateurs de tension fixe* en circuit intégré",
             "3. Régulateur de tension fixe en circuit intégré"],
            ["Il existe 3 variantes de stabilisations de tension :",
             "Il existe trois façons de stabiliser une tension :"],
            [" et en sens inverse ($-U_Z$)", " et en sens inverse"],
            ["Le potentiel d'émetteur est, en régime de fonctionnement d'un "
             "transistor au silicium, inférieur d'environ $\\qty{0,6}{\\volt}$ "
             "au potentiel de base.",
             "La tension de l'émetteur est inférieure d'environ "
             "$\\qty{0,6}{\\volt}$ à celle de la base."],
            ["Les transistors dits ballast se trouvent donc toujours, dans les "
             "stabilisations de tension à régulation linéaire, sur un",
             "Le transistor ballast est donc toujours monté sur un"],
            ["Le transistor ballast d'une alimentation à régulation linéaire "
             "doit supporter de fortes puissances dissipées et est donc monté "
             "sur un dissipateur thermique.",
             "Un transistor ballast 2N3055 sur son dissipateur thermique"],
            ["La puissance dissipée $P_V$ résulte de la différence de  "
             "$P_{\\mathrm{in}} - P_{\\mathrm{out}}$. Avec la formule de la "
             "puissance $P = U \\cdot I$, la puissance dissipée peut être "
             "calculée.",
             "La puissance dissipée $P_V$ est la différence entre la puissance "
             "d'entrée et la puissance de sortie. Comme le même courant "
             "traverse le régulateur et la charge :\n\n"
             "$P_V = (U_{\\mathrm{in}} - U_{\\mathrm{out}}) \\cdot I$"],
            ["[photo:245:a_Festspannungsregler:Régulateurs de tension fixe pour "
             "$\\qty{5}{\\volt}$, $\\qty{12}{\\volt}$ et $\\qty{9}{\\volt}$ sur "
             "dissipateur thermique]",
             "[photo:245:a_regler_photo:Régulateurs 7905 (−5 V), 7812 (+12 V) "
             "et 7809 (+9 V) sur dissipateur thermique]"],
            ["Outre la diode Zener et le régulateur de tension linéaire, il "
             "existe aussi des *régulateurs",
             "Il existe aussi des *régulateurs"],
        ],
        'couper': ["Les *régulateurs de tension linéaires*",
                   "La puissance dissipée $P_V$ est",
                   "Il existe aussi des *régulateurs"],
        'corriges': {
            'AD321': "Sortie : 470 × 0,01² = 0,047 W. Entrée : 13,8 V × "
                     "(10 + 15) mA = 0,345 W. Rendement : 0,047 / 0,345 ≈ "
                     "0,14.",
            'AD315': "La Zener fixe la base à 5,6 V. L'émetteur est 0,6 V plus "
                     "bas : 5 V.",
            'AD319': "P = (13,8 − 9) × 0,9 = 4,8 × 0,9 = 4,32 W.",
            'AD320': "Sortie : 5 × 0,45 = 2,25 W. Entrée : 13,8 × 0,455 ≈ "
                     "6,28 W. Rendement : 2,25 / 6,28 ≈ 0,36.",
            'AD317': "Le régulateur a toujours assez de tension à l'entrée : sa "
                     "sortie reste à 12 V.",
            'AD318': "Courant : 5 V / 10 Ω = 0,5 A. P = (13,8 − 5) × 0,5 = "
                     "4,4 W.",
        },
        'figures': {
            '323': "Résistance RV en série depuis +13,8 V, puis diode Zener et "
                   "charge RL en parallèle.",
            '862': "Courbe d'une diode Zener : très forte descente à la "
                   "tension −UZ.",
            '1079': "Transistor en série entre l'entrée et la sortie A. Sa base "
                    "est maintenue par une Zener de 5,6 V, alimentée par une "
                    "résistance de 470 Ω.",
            '246': "Transistor rond métallique 2N3055 vissé sur un grand "
                   "radiateur noir à ailettes.",
            '200': "Régulateur IC1 entre l'entrée et la sortie, sa troisième "
                   "borne à la masse. Un condensateur de chaque côté.",
            '245': "Trois régulateurs à trois pattes montés sur des "
                   "radiateurs en aluminium.",
        },
        'essentiel': [
            'La tension d\'entrée doit dépasser la tension de sortie, '
            'd\'environ 3 V pour un régulateur fixe courant.',
            r'Puissance perdue : $P_V = (U_\mathrm{in} - U_\mathrm{out}) \cdot I$.',
            r'Rendement : $\eta = P_\mathrm{out} / P_\mathrm{in}$.',
            'Transistor ballast : tension de sortie = tension Zener moins '
            '0,6 V environ.',
        ],
    },
    'spannungswandler': {
        'niveau': 'A', 'duree': 5,
        'titre': 'Les convertisseurs de tension',
        'objectif': "Calculer le rendement d'un convertisseur.",
        'etapes': ['Élever ou abaisser une tension'],
        'remplacer': [
            ["En radioamateurisme, il peut s'agir par exemple", "Il peut s'agir "
             "par exemple"],
            ["un convertisseur Step-UP (élévateur) ; si elle est abaissée, d'un "
             "convertisseur Step-DOWN (abaisseur)",
             "un convertisseur *élévateur* (« step-up » ou « boost »). Si elle "
             "est abaissée, d'un convertisseur *abaisseur* (« step-down » ou "
             "« buck »)"],
            ["Pour les questions suivantes, il faut appliquer la formule de la "
             "puissance $P = U \\cdot I$ afin de calculer la puissance d'entrée "
             "et la puissance de sortie. On peut ensuite déterminer le "
             "rendement.",
             "Calculez d'abord la puissance d'entrée et la puissance de sortie "
             "avec $P = U \\cdot I$, puis leur rapport."],
            ["Ce convertisseur Buck-Boost", "Ce convertisseur"],
            [" (Step Down = Buck Mode)", ""],
            [" (Step Up = Boost Mode)", ""],
            ["Convertisseur abaisseur (Buck) et élévateur (Boost). Réglé",
             "Convertisseur abaisseur et élévateur. Réglé"],
        ],
        'corriges': {
            'AB213': "Entrée : 12 × 2 = 24 W. Sortie : 5 × 3 = 15 W. "
                     "15 / 24 = 0,625, soit 62,5 %.",
            'AB214': "Entrée : 5 × 3 = 15 W. Sortie : 12 × 1 = 12 W. "
                     "12 / 15 = 0,8, soit 80 %.",
        },
        'figures': {
            '300': "Petit circuit imprimé affichant 24,1 V, relié à un "
                   "multimètre qui indique 7,19 V.",
        },
        'essentiel': [
            r'Rendement : $\eta = P_\mathrm{out} / P_\mathrm{in}$, toujours '
            'inférieur à 1.',
            'Un convertisseur élève ou abaisse une tension continue.',
        ],
    },
    'schaltnetzteil_1': {
        'niveau': 'E', 'duree': 5,
        'titre': "L'alimentation à découpage",
        'objectif': "Connaître les avantages et l'inconvénient d'une "
                    "alimentation à découpage.",
        'etapes': ['Découper pour gagner du poids', 'Le prix à payer'],
        'remplacer': [
            [" Nous examinerons plus en détail en classe A comment cela "
             "fonctionne précisément.", " La leçon suivante montre comment."],
            [" (voir la section : Stabilisation de tension)", ""],
            ["\n* Montage complexe, davantage de composants nécessaires, "
             "probabilité de panne plus élevée",
             "\n* Montage complexe : davantage de composants et un risque de "
             "panne plus élevé"],
            ["rend nécessaires des mesures d'amélioration de la CEM",
             "peut perturber la réception ; il faut des filtres"],
        ],
        'couper': ["Mais les fréquences élevées"],
        'figures': {
            '308': "Intérieur d'une alimentation : un petit transformateur "
                   "entre deux grands radiateurs, des condensateurs et des "
                   "bobines.",
        },
        'essentiel': [
            'Avantages : bon rendement, faible poids, faible volume.',
            'Inconvénient principal : elle peut produire des perturbations '
            'haute fréquence.',
        ],
    },
    'schaltnetzteil_2': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Dans une alimentation à découpage',
        'objectif': "Comprendre le découpage, ses parasites et leur filtrage.",
        'etapes': ["L'interrupteur électronique", 'Isoler du secteur',
                   'Le spectre parasite', "Le filtre d'entrée"],
        'sans_separateurs': True,
        'retirer': [
            ["L'alimentation à découpage a déjà été", "[picture:35",
             "Voici le schéma simplifié d'une alimentation à découpage : le "
             "secteur est redressé, puis découpé par l'interrupteur du bloc E, "
             "avant de passer dans le transformateur.\n\n"],
            ["\nVoir figure [ref:a_innenansicht", "La variation du temps",
             "\n\n[photo:308:a_innenansicht:Le petit transformateur à noyau de "
             "ferrite se trouve entre les deux radiateurs]\n\n"],
            ["Compare aussi les filtres", "La self T",
             "Le conducteur de terre PE ne doit être relié directement ni à la "
             "phase L1 ni au neutre N. "],
            ["Filtre CEM = filtre", "[photo:242", ""],
        ],
        'remplacer': [
            ["L'important interrupteur électronique du bloc E sert aussi à la "
             "régulation d'une tension de sortie constante.\nComme il n'existe "
             "pas d'états intermédiaires entre transistor passant et transistor "
             "bloqué, il doit y avoir une autre possibilité de régulation. Le "
             "transport d'énergie",
             "L'interrupteur électronique du bloc E sert aussi à garder une "
             "tension de sortie constante. C'est un transistor, soit passant, "
             "soit bloqué. Le transport d'énergie"],
            ["Cette contre-réaction manque dans", "Cette liaison n'apparaît pas "
             "dans"],
            ["s'effectue ainsi via le modulateur de largeur d'impulsion",
             "s'effectue ainsi par *modulation de largeur d'impulsion*"],
            ["La figure [ref:a_störspektrum] montre le spectre perturbateur "
             "d'une alimentation à découpage. Le spectre perturbateur a été "
             "reçu", "La figure [ref:a_störspektrum] montre un tel spectre, reçu"],
            ["Lorsque les alimentations à découpage sont insuffisamment "
             "déparasitées, le spectre perturbateur nuit",
             "Quand une alimentation à découpage est mal filtrée, ce spectre "
             "nuit"],
            ["[question:AD312]", ""],
            ["[question:AD313]", "[question:AD312]\n[question:AD313]"],
            ["La self T ne doit pas produire de fonction de transformateur pour "
             "la tension alternative du secteur.",
             "Les deux enroulements de la self T sont traversés chacun par l'un "
             "des fils du secteur, et bloquent les perturbations communes aux "
             "deux fils."],
        ],
        'couper': ["La séparation galvanique", "La variation du temps",
                   "Pour empêcher que des perturbations"],
        'corriges': {
            'AD311': "Le bloc E ouvre et ferme le circuit. C'est la durée de "
                     "fermeture qui règle la tension de sortie.",
            'AD313': "Des signaux espacés régulièrement de 120 kHz trahissent "
                     "un découpage à cette fréquence et ses harmoniques.",
            'AD314': "La bobine T est en série sur les deux fils, les "
                     "condensateurs vont d'un fil à l'autre ou à la terre. "
                     "Aucun fil du secteur n'est relié directement à la terre.",
        },
        'figures': {
            '35': "Le 230 V passe par un pont de diodes et un condensateur, "
                  "puis par l'interrupteur E et un transformateur. Une diode et "
                  "un condensateur fournissent la sortie.",
            '308': "Intérieur d'une alimentation à découpage, avec son petit "
                   "transformateur entre deux radiateurs.",
            '277': "Spectre de 0 à 1300 kHz : de nombreuses raies verticales "
                   "régulièrement espacées.",
            '367': "Filtre : condensateur C1 entre L1 et N, double bobine T en "
                   "série, puis C2 et C3 vers la terre PE.",
            '242': "Boîtier métallique d'un filtre secteur, avec son schéma "
                   "imprimé dessus.",
            '243': "Prise d'appareil avec un filtre intégré dans un boîtier "
                   "métallique.",
        },
        'essentiel': [
            'La durée de fermeture de l\'interrupteur règle la tension de '
            'sortie : modulation de largeur d\'impulsion.',
            'Le découpage crée des parasites à intervalles réguliers.',
            'Un filtre passe-bas à l\'entrée empêche ces parasites de partir '
            'dans le secteur.',
        ],
    },
}
