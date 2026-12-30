"""Chapitre « Émetteurs » (options expliquées dans lecons.py)."""

TELEGRAPHIE = r'''Un émetteur de télégraphie est encore plus simple. Il n'a ni microphone ni modulateur : on coupe et on rétablit la porteuse avec un *manipulateur*.

Voici ses étages :

1. L'*oscillateur* fixe la fréquence.
2. Le *séparateur*, ou étage tampon, isole l'oscillateur du reste du montage. Sans lui, chaque appui sur le manipulateur changerait la charge de l'oscillateur, et sa fréquence glisserait.
3. L'étage d'*excitation* fournit assez de puissance pour commander l'amplificateur final.
4. L'*amplificateur HF* donne la puissance d'émission.
5. Le *filtre en pi* réduit les harmoniques et adapte l'impédance de l'amplificateur à celle de la ligne d'antenne.

[question:T9-011]
[question:T9-013]
'''

DECIBELS = r'''---

On mesure une émission non désirée par rapport à l'émission principale. On l'exprime en *dBc* : le nombre de décibels par rapport à la porteuse (« c » pour l'anglais « carrier »). Une harmonique à −50 dBc est cent mille fois plus faible, en puissance, que l'émission.

Une autre grandeur s'emploie aussi : la puissance absolue de l'émission non désirée, par exemple en microwatts.

Prenons un émetteur de 100 W, soit 20 dBW, avec la règle vue dans la leçon « Les émissions non désirées ». L'atténuation demandée vaut d'abord 43 + 20 = 63 dB.

* À 14 MHz, le plafond est de 50 dB. On retient la valeur la moins contraignante : 50 dB. Il reste au plus 1 mW.
* À 145 MHz, le plafond est de 70 dB. On retient 63 dB. Il reste au plus 50 µW.

Pour contrôler un émetteur, l'appareil adapté est l'*analyseur de spectre*. Il montre à la fois la porteuse et ses harmoniques, et on lit directement l'écart entre elles. Cette vérification est importante quand on construit soi-même son émetteur.
'''

LECONS = {
    'aufbau_sender': {
        'niveau': 'N', 'duree': 9,
        'titre': "Les étages d'un émetteur",
        'objectif': "Suivre le signal du microphone à l'antenne.",
        'etapes': ['Un émetteur AM', "Reconnaître l'émetteur",
                   "L'émetteur de télégraphie"],
        'couper': ["[question:NF401]"],
        'retirer': [
            ["Une installation radioamateur doit être", "",
             "---\n\n" + TELEGRAPHIE],
        ],
        'remplacer': [
            [" Le fonctionnement précis d'un mélangeur fait partie du cours "
             "de la classe A.", " Une leçon lui est consacrée dans le "
             "chapitre « Modulations »."],
        ],
        'corriges': {
            'NF401': "Le signal va du microphone à l'antenne : c'est un "
                     "émetteur.",
            'NF403': "La BF est d'abord amplifiée, puis mélangée à "
                     "l'oscillateur. On filtre, on amplifie en HF, on filtre "
                     "encore.",
            'NF402': "Seule cette réponse contient l'oscillateur et le "
                     "mélangeur. Un démodulateur appartient à un récepteur.",
        },
        'figures': {
            '735': "De gauche à droite : 1 microphone, 2 amplificateur, 3 mélangeur relié à 4 oscillateur, 5 filtre passe-bande, 6 amplificateur, 7 filtre passe-bas, 8 antenne.",
        },
        'essentiel': [
            'Micro, ampli BF, mélangeur et oscillateur, filtre, ampli HF, '
            'filtre, antenne.',
            "Le séparateur protège l'oscillateur des variations de charge.",
            "Le filtre en pi réduit les harmoniques et adapte l'impédance.",
        ],
    },
    'trxmodulation': {
        'niveau': 'N', 'duree': 8,
        'titre': 'Choisir le mode',
        'objectif': "Choisir la bonne modulation et la bonne bande "
                    "latérale.",
        'etapes': ['Le bouton « Mode »', 'LSB ou USB ?',
                   'Une voix incompréhensible'],
        'remplacer': [
            ["En sachant que SSB, FM et AM sont des types de modulation, la "
             "question suivante se traite facilement. La plupart des autres "
             "termes cités dans la question ne sont d'ailleurs pas des types "
             "de modulation, mais des procédés de transmission numériques, "
             "que nous aborderons en partie plus tard.",
             "Ne confondez pas les types de modulation avec les procédés de "
             "transmission numériques, comme RTTY, PSK31 ou FT8."],
            ["<tip>\nCompte tenu des bandes autorisées, la classe N peut "
             "toujours utiliser l'USB.\n</tip>\n", ""],
            [" (« lower sideband »)", ""],
            [" (« upper sideband »)", ""],
            ["En radioamateurisme,", "Chez les radioamateurs,"],
        ],
        'corriges': {
            'NE102': "Les autres réponses citent des procédés numériques ou "
                     "la télévision à balayage lent (SSTV).",
            'NE209': "USB : upper sideband, bande latérale supérieure.",
            'NE211': "LSB : lower sideband, bande latérale inférieure.",
            'NE210': "USB : upper sideband, bande latérale supérieure.",
            'NE212': "Mauvaise bande latérale ou fréquence décalée : ce sont "
                     "les deux causes habituelles.",
        },
        'figures': {},
        'essentiel': [
            'LSB au-dessous de 10 MHz, USB à partir de 10 MHz.',
            'Modes numériques : toujours USB.',
            'Voix incompréhensible : vérifier la bande latérale, puis '
            'affiner avec le VFO.',
        ],
    },
    'vox': {
        'niveau': 'N', 'duree': 3,
        'titre': "L'émission déclenchée par la voix (VOX)",
        'objectif': "Savoir ce que fait le VOX.",
        'etapes': ['Émettre sans les mains'],
        'remplacer': [
            ["pour faire passer un émetteur-récepteur en émission. Sur",
             "pour faire passer un émetteur-récepteur en émission. PTT "
             "signifie « push to talk », c'est-à-dire « appuyer pour "
             "parler ». Cette touche se trouve en général sur le "
             "microphone. Quand on la relâche, l'appareil repasse en "
             "réception.\n\n[question:NF108]\n\nSur"],
            ["[question:NF109]", "<attention>\nLe VOX réagit à tous les "
             "bruits : une toux, une porte, le son du haut-parleur. Coupez-le "
             "quand vous ne vous en servez pas.\n</attention>\n\n"
             "[question:NF109]"],
        ],
        'corriges': {
            'NF108': "PTT : « push to talk », appuyer pour parler.",
            'NF109': "VOX : voice-operated exchange. Le PTT est la touche "
                     "d'émission.",
            'NF110': "Avec le VOX, un simple bruit suffit à déclencher "
                     "l'émission.",
        },
        'figures': {},
        'essentiel': [
            "PTT : la touche d'émission.",
            "VOX : la voix déclenche l'émission.",
        ],
    },
    'alc': {
        'niveau': 'E', 'duree': 8,
        'titre': "L'ALC, gardien de l'étage final",
        'objectif': "Comprendre et lire l'indicateur d'ALC.",
        'etapes': ['Limiter le niveau', "Lire l'écran"],
        'couper': ["Tant que l'indicateur d'ALC"],
        'retirer': [
            ["---\n\nPour les émissions avec des procédés",
             "[question:EF305]",
             "L'autre barre de l'écran, graduée jusqu'à 20, montre la "
             "puissance d'émission. C'est le *power-mètre*, ou "
             "wattmètre.\n\n[question:NF102]\n"],
        ],
        'corriges': {
            'EF305': "L'ALC agit à l'émission, avant l'étage final. C'est "
                     "l'AGC qui agit à la réception.",
            'NF102': "En émission, l'échelle P indique la puissance.",
        },
        'figures': {
            '914': "Ampli BF, modulateur équilibré, filtre, mélangeur, filtre, étage pilote, étage final PA, filtre, antenne. L'ALC, en couleur, relie la sortie du PA à l'étage pilote.",
            '915': "Écran d'un poste en émission sur 144,315 MHz : barre de puissance, et barre ALC à moitié remplie, au-dessus d'une zone verte puis rouge.",
        },
        'essentiel': [
            "ALC : à l'émission, elle réduit un signal trop fort.",
            'AGC : à la réception.',
            "En BLU, une légère action de l'ALC est normale.",
        ],
    },
    'digimod_uebersteuerung': {
        'niveau': 'E', 'duree': 10,
        'titre': 'Régler le niveau en numérique',
        'objectif': "Éviter la saturation avec FT8, PSK31 et les autres.",
        'etapes': ['Un son trop fort', "Surveiller l'ALC",
                   "Quand l'amplitude porte l'information"],
        'couper': ["Avec les procédés de transmission numériques à amplitude"],
        'remplacer': [
            ["diagramme en cascade", "diagramme en chute d'eau"],
            ["dans la cascade du logiciel WSJTX", "dans la chute d'eau du "
             "logiciel WSJT-X"],
            ["dans la cascade du TRX", "dans la chute d'eau du poste"],
            ["Le [manuel](https://50ohm.de/wsjtx) du logiciel WSJTX",
             "Le manuel du logiciel WSJT-X"],
            [" (en anglais : Automatic Level Control, ALC)", " (ALC)"],
        ],
        'corriges': {
            'EJ218': "Si l'ALC ne bouge pas, elle ne déforme rien.",
            'EJ217': "Le signal s'élargit et déborde sur les fréquences "
                     "voisines.",
            'EJ219': "La cause est un niveau BF trop fort : c'est lui qu'il "
                     "faut baisser.",
        },
        'figures': {
            '720': "Chute d'eau : une trace jaune à gauche et neuf copies bleues, de plus en plus larges, vers la droite.",
            '328': "Fenêtre de WSJT-X, de 200 à 3000 Hz : la même émission apparaît plusieurs fois, à intervalles réguliers.",
        },
        'essentiel': [
            "Numérique : l'ALC ne doit pas intervenir.",
            "Si elle intervient, baisser le niveau BF.",
            'Trop fort, le signal gêne les fréquences voisines.',
        ],
    },
    'transverter_1': {
        'niveau': 'E', 'duree': 14,
        'titre': 'Convertisseurs et transverters',
        'objectif': "Utiliser un poste sur une bande qu'il ne couvre pas.",
        'etapes': ['Changer de bande', 'Le convertisseur',
                   'Le transverter', "La stabilité de l'oscillateur"],
        'couper': ["Les transverters et convertisseurs conçus"],
        'remplacer': [
            [" (Konverter)", ""],
            ["Les figures [ref:e_transverter_rx] et [ref:e_transverter_tx] "
             "montrent", "Les deux figures ci-dessous montrent"],
            ["employés dans le radioamateurisme", "employés par les "
             "radioamateurs"],
            ["vers le $\\qty{2}{\\meter}$/$\\qty{70}{\\centi\\meter}$ ou le "
             "$\\qty{23}{\\centi\\meter}$",
             "vers la bande des $\\qty{2}{\\meter}$, des "
             "$\\qty{70}{\\centi\\meter}$ ou des "
             "$\\qty{23}{\\centi\\meter}$"],
        ],
        'corriges': {
            'EF501': "Le sens s'inverse entre la réception et l'émission. La "
                     "modulation, elle, ne change pas.",
            'EF502': "Un oscillateur et un mélangeur : c'est toujours un "
                     "mélange.",
            'EF504': "144 MHz + 2,256 GHz = 2,4 GHz, soit 13 cm. Un seul "
                     "sens : c'est un convertisseur.",
            'EF503': "28 MHz + 3 × 38,666 MHz = 144 MHz. Il y a deux trajets, "
                     "RX et TX : c'est un transverter.",
        },
        'figures': {
            '651': "Entrée 144 MHz, filtre, mélangeur, filtre, sortie 2,4 GHz. Un TCXO de 10 MHz et une PLL fournissent 2,256 GHz au mélangeur.",
            '842': "Commutateurs sur RX : antenne, ampli HF, mélangeur, poste 28-30 MHz. 144 − 116 = 28 MHz et 146 − 116 = 30 MHz.",
            '843': "Commutateurs sur TX : poste 28-30 MHz, mélangeur, étage pilote, PA, antenne. 28 + 116 = 144 MHz et 30 + 116 = 146 MHz.",
        },
        'essentiel': [
            'Convertisseur : un seul sens.',
            "Transverter : dans les deux sens, à l'émission et à la "
            "réception.",
            'Le changement de bande se fait par mélange.',
        ],
    },
    'transverter_2': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Calculer un convertisseur',
        'objectif': "Trouver la fréquence de l'oscillateur et du quartz.",
        'etapes': ['Des bandes de largeurs différentes',
                   'Deux quartz pour deux sous-bandes', 'Les calculs'],
        'couper': ["Pour la première sous-plage"],
        'partout': [["f_\\mathrm{OSC}", "f_\\text{osc}"]],
        'remplacer': [
            ["Dans la classe E, nous avons déjà fait connaissance avec les "
             "convertisseurs et les transverters, qui sont employés dans le "
             "service amateur pour ouvrir, avec des appareils existants, des "
             "plages de fréquences supplémentaires que ces appareils ne "
             "couvrent pas à l'origine. Comme le montre la figure "
             "[ref:a_konverter_2], il faut pour cela",
             "Pour passer d'une bande à une autre, comme sur la figure "
             "[ref:a_konverter_2], il faut"],
            ["$f_\\text{osc} = \\qty{436}{\\mega\\hertz}$ - "
             "$\\qty{28}{\\mega\\hertz} = \\qty{408}{\\mega\\hertz}$",
             "$f_\\text{osc} = \\qty{436}{\\mega\\hertz} - "
             "\\qty{28}{\\mega\\hertz} = \\qty{408}{\\mega\\hertz}$"],
            ["$f_\\text{osc} = \\qty{438}{\\mega\\hertz}$ - "
             "$\\qty{30}{\\mega\\hertz} = \\qty{408}{\\mega\\hertz}$",
             "$f_\\text{osc} = \\qty{438}{\\mega\\hertz} - "
             "\\qty{30}{\\mega\\hertz} = \\qty{408}{\\mega\\hertz}$"],
            ["$f_\\text{osc} = \\qty{440}{\\mega\\hertz} - "
             "\\qty{30}{\\mega\\hertz} = \\qty{438}{\\mega\\hertz} - "
             "\\qty{28}{\\mega\\hertz} = \\qty{410}{\\mega\\hertz}$.",
             "$f_\\text{osc} = \\qty{440}{\\mega\\hertz} - "
             "\\qty{30}{\\mega\\hertz} = \\qty{410}{\\mega\\hertz}$"],
            ["quartz s'établissent à $f_\\mathrm{quartz,1}=",
             "quartz s'établissent à (valeurs arrondies) :\n\n"
             "$f_\\mathrm{quartz,1}="],
            ["$ et $f_\\mathrm{quartz,2}=", "$\n\n$f_\\mathrm{quartz,2}="],
            ["$ (arrondies dans chaque cas).", "$"],
            ["Fort de ces connaissances, nous pouvons maintenant traiter les "
             "exercices suivants.", ""],
        ],
        'corriges': {
            'AF301': "5,3 MHz + 9 MHz = 14,3 MHz. Le filtre retire l'autre "
                     "produit du mélange, 3,7 MHz.",
        },
        'figures': {
            '651': "Entrée 144 MHz, filtre, mélangeur, filtre, sortie 2,4 GHz. Un TCXO de 10 MHz et une PLL fournissent 2,256 GHz au mélangeur.",
            '85': "Antenne, filtre 436-440 MHz, ampli HF, mélangeur, filtre 28-30 MHz. L'oscillateur, avec deux quartz au choix, passe par un multiplicateur par neuf.",
        },
        'essentiel': [
            'Mélangeur, oscillateur et filtre de bande.',
            'Oscillateur au-dessous du signal : on soustrait la '
            'fréquence du poste.',
            "Quartz : la fréquence obtenue, divisée par le facteur de "
            "multiplication.",
            "Oscillateur au-dessus du signal : USB et LSB s'échangent.",
        ],
    },
    'dummy_load_1': {
        'niveau': 'N', 'duree': 7,
        'titre': 'La charge fictive',
        'objectif': "Régler un émetteur sans rien rayonner.",
        'etapes': ["Remplacer l'antenne", "Accorder l'antenne"],
        'retirer': [
            ["Les émissions destinées à l'accord", "<attention>",
             "Une boîte d'accord automatique a besoin d'un signal pour se "
             "régler : ces émissions d'accord ne peuvent pas être totalement "
             "évitées. Faites-les aussi brèves que possible.\n\n"],
        ],
        'remplacer': [
            [", employé tel quel en allemand au même titre "
             "qu'*Abschlusswiderstand*", ""],
            [" (cf. chapitre Composants et circuits)", ""],
            ["# Le seul appareil obligatoire", "*Le seul appareil "
             "obligatoire*"],
        ],
        'corriges': {
            'NJ202': "La charge fictive transforme la puissance en chaleur : "
                     "presque rien n'est rayonné.",
            'NF107': "Sans charge, la puissance revient vers l'étage final.",
        },
        'figures': {
            '68': "Un bloc noir à ailettes de refroidissement, avec un connecteur N sur sa face avant.",
        },
        'essentiel': [
            "Charge fictive : une résistance à la place de l'antenne.",
            'Elle transforme la puissance en chaleur.',
            'Jamais d\'émission sans antenne adaptée ni charge fictive.',
        ],
    },
    'unerwuenschte_aussendungen_1': {
        'niveau': 'N', 'duree': 8,
        'titre': 'Les émissions non désirées',
        'objectif': "Savoir pourquoi un émetteur doit être filtré.",
        'etapes': ['Des fréquences en trop', 'Les limiter'],
        'couper': ["Afin de ne perturber ni"],
        'retirer': [
            ["<indepth>", "[question:NJ201]", ""],
        ],
        'remplacer': [
            [" (unerwünschte Aussendungen)", ""],
            ["# Le niveau des rayonnements non essentiels\n\n", "*Le "
             "niveau des rayonnements non essentiels*\n\n"],
            ["$$43 + 10\\,\\log(P)$$", "43 + 10 × log(P)"],
            ["$10\\,\\log(P)$", "10 × log(P)"],
            ["Elles peuvent au contraire se trouver, par exemple,",
             "Elles peuvent tomber, par exemple,"],
        ],
        'corriges': {
            'NJ201': "Une émission non désirée peut gêner d'autres services "
                     "radio.",
            'NF404': "Le filtre laisse passer la bande utile et bloque le "
                     "reste.",
        },
        'figures': {},
        'essentiel': [
            'Mélangeurs et amplificateurs créent des fréquences en trop.',
            "Un filtre après l'émetteur ne garde que la bande utile.",
            'Le niveau restant doit être le plus faible possible.',
        ],
    },
    'unerwuenschte_aussendungen_2': {
        'niveau': 'E', 'duree': 16,
        'titre': 'Réduire les harmoniques',
        'objectif': "Choisir le bon filtre à la sortie de l'émetteur.",
        'etapes': ["Des multiples de la fréquence", 'Mesurer au bon endroit',
                   "Le filtre d'harmoniques", 'Choisir le filtre',
                   "L'étage final"],
        'couper': ["Comme mentionné précédemment"],
        'retirer': [
            ["En classe N, nous avons déjà", "Les émissions non désirées des "
             "émetteurs", ""],
            ["Des émissions non désirées peuvent aussi apparaître au "
             "voisinage", "", ""],
            [" Nous examinerons ce sujet plus en détail en classe A.",
             "</indepth>", "\n"],
            [" La façon exacte de réaliser", "\n", ""],
            ["L'importance de ce sujet se voit", "[picture:591", ""],
        ],
        'remplacer': [
            [" (Oberwellen)", ""],
            [" (Nebenaussendungen)", ""],
            ["harmoniques (OW) et émissions parasites (NA)",
             "harmoniques et émissions parasites"],
            ["Nous examinerons les émissions parasites à la fin de cette "
             "leçon.", "Les émissions parasites font l'objet de la leçon "
             "suivante."],
            ["dans la bande de radiodiffusion VHF", "dans une bande de "
             "télévision"],
            ["DVB-T2", "TNT"],
            [", comme nous l'avons déjà vu au chapitre sur les circuits "
             "oscillants", ""],
        ],
        'corriges': {
            'EJ209': "On mesure ce qui part vers l'antenne : après l'émetteur, "
                     "le ROS-mètre et le filtre.",
            'EJ201': "Une sinusoïde pure ne contient que sa fréquence "
                     "fondamentale.",
            'EJ202': "C'est un passe-bas, placé à la sortie.",
            'EJ204': "Les harmoniques sont au-dessus de la fréquence "
                     "d'émission : le passe-bas les arrête toutes.",
            'EJ205': "Même en UHF, les harmoniques sont au-dessus de la "
                     "fréquence d'émission.",
            'EJ206': "Bobines en série, condensateur vers la masse : c'est "
                     "un passe-bas.",
            'EJ207': "Tout passe jusqu'à 30 MHz, rien au-dessus.",
            'EJ208': "Le filtre doit laisser passer toutes les bandes "
                     "décamétriques et bloquer au-dessus de 30 MHz.",
            'EJ203': "Un passe-haut laisserait passer les harmoniques.",
            'EF404': "Un nouveau point de fonctionnement change la linéarité, "
                     "donc les harmoniques.",
        },
        'figures': {
            '1008': "Spectre : l'émission à f0, deux raies parasites tout près, et des harmoniques décroissantes à 2, 3, 4 et 5 f0.",
            '745': "Un émetteur sur 145,9 MHz et un téléviseur réglé sur le canal 35, de 582 à 590 MHz.",
            '917': "Émetteur-récepteur, ROS-mètre, filtre passe-bas, antenne. La flèche de mesure pointe à la sortie du filtre.",
            '591': "La puissance reste constante, puis tombe à zéro après la fréquence de coupure.",
            '320': "Une petite plaque avec trois bobines sur tores et des condensateurs.",
            '593': "La puissance n'est forte qu'autour d'une fréquence, et nulle des deux côtés.",
        },
        'essentiel': [
            'Harmoniques : multiples entiers de la fréquence.',
            'Passe-bas à la sortie de l\'émetteur.',
            "La mesure se fait après le ROS-mètre et le filtre.",
            "Après un réglage de l'étage final : contrôler les harmoniques.",
        ],
    },
    'unerwuenschte_aussendungen_2b': {
        'section': 'unerwuenschte_aussendungen_2',
        'niveau': 'E', 'duree': 8,
        'titre': 'Les émissions parasites (splatter)',
        'objectif': "Ne pas gêner les stations voisines.",
        'etapes': ['Tout près du signal', 'En FM et en numérique',
                   'Une fréquence stable'],
        'couper': ["Il en va de même", "La stabilité de l'oscillateur"],
        'retirer': [
            ["En classe N, nous avons déjà", "Des émissions non désirées "
             "peuvent aussi apparaître", ""],
        ],
        'remplacer': [
            [" (cf. figure [ref:e_unerwuenschte_aussendungen_uebersicht])",
             ""],
            ["par des mesures appropriées. Ces",
             "par des mesures appropriées.\n\n"
             "[picture:1008:e_parasites:Les émissions parasites entourent le "
             "signal]\n\nCes"],
        ],
        'corriges': {
            'EJ213': "Un étage saturé écrête le signal : de nouvelles "
                     "fréquences apparaissent.",
            'EJ214': "La saturation élargit le signal SSB. Trop peu de BF ne "
                     "gêne personne.",
            'EJ212': "Moins d'excursion, donc moins de largeur de bande.",
            'EJ216': "Si la fréquence dérive près d'une limite, l'émission "
                     "sort de la bande.",
        },
        'figures': {
            '1008': "Spectre : l'émission à f0, deux raies parasites tout près, et des harmoniques décroissantes à 2, 3, 4 et 5 f0.",
        },
        'essentiel': [
            'Saturation : splatter sur les fréquences voisines.',
            "Aucun filtre de sortie ne l'enlève : il faut baisser le niveau.",
            'AFSK en FM : réduire la BF ou l\'excursion.',
        ],
    },
    'unerwuenschte_aussendungen_3': {
        'niveau': 'A', 'duree': 12,
        'titre': 'Compter les harmoniques',
        'objectif': "Ne plus confondre harmonique et harmonique supérieure.",
        'etapes': ["Un signal écrêté", 'Deux façons de compter',
                   'Calculer', 'Combien de décibels ?'],
        'retirer': [
            ["En classe E, nous avons déjà fait connaissance",
             "Les harmoniques supérieures, ou harmoniques, d'un signal", ""],
            ["---\n\nSelon le règlement allemand", "", DECIBELS],
            ["La question d'examen suivante en donne un exemple : lorsqu'un",
             " amplificateur est saturé", "Lorsqu'un"],
        ],
        'remplacer': [
            [" Harmoniques supérieures (OW), harmoniques (Harm.) et "
             "émissions parasites (NA)",
             "La fondamentale (H1), ses harmoniques et les émissions "
             "parasites"],
            ["Le tableau ci-contre [ref:a_harmonische] montre cette "
             "relation.", "Le tableau montre cette relation."],
            ["| l: Multiple de la fréquence fondamentale | l: Harmonique | "
             "l: Harmonique supérieure |",
             "| l: Fréquence | l: Harmonique | l: Harm. supérieure |"],
            ["| $f_0$ | 1 | ~ |", "| $f_0$ | 1 | – |"],
            ["[table:a_harmonische:", "[table:a_rangs:"],
            ["La radiodiffusion UKW est la radiodiffusion « classique » en "
             "ondes ultracourtes (UKW). La diffusion des programmes radio "
             "s'effectue dans la plage de fréquences de "
             "$\\qtyrange{87,6}{107,9}{\\mega\\hertz}$.",
             "La radiodiffusion FM occupe la bande de "
             "$\\qtyrange{87,5}{108}{\\mega\\hertz}$."],
        ],
        'corriges': {
            'AJ207': "Les crêtes sont coupées : l'étage sature, et des "
                     "harmoniques apparaissent.",
            'AJ203': "La 3e harmonique supérieure est la 4e harmonique : "
                     "4 × 7,20 = 28,80 MHz.",
            'AJ204': "3 × 29,5 = 88,5 MHz, dans la bande de 87,5 à 108 MHz.",
            'AJ210': "Pour une seule fréquence, un circuit bouchon accordé "
                     "sur elle suffit.",
        },
        'figures': {
            '868': "Spectre : l'émission à f0 (H1), des raies parasites tout près, et les harmoniques H2, H3 et H4 à 2, 3 et 4 f0.",
        },
        'essentiel': [
            '1re harmonique : la fondamentale.',
            '3e harmonique supérieure = 4e harmonique = 4 fois '
            'la fréquence.',
            'Une seule harmonique à supprimer : un circuit bouchon.',
            'dBc : décibels par rapport à la porteuse.',
        ],
    },
    'unerwuenschte_aussendungen_3b': {
        'section': 'unerwuenschte_aussendungen_3',
        'niveau': 'A', 'duree': 10,
        'titre': 'Mélanges, micro et alimentation',
        'objectif': "Trouver l'origine d'une émission non désirée.",
        'etapes': ['Après le mélangeur', 'Un micro trop poussé',
                   'Une alimentation mal filtrée'],
        'couper': ["Des émissions non désirées peuvent aussi se trouver",
                   "Une tension d'alimentation insuffisamment"],
        'retirer': [
            ["En classe E, nous avons déjà fait connaissance",
             "Les émissions non désirées ne naissent pas seulement", ""],
        ],
        'remplacer': [
            [" La figure [ref:a_harmonische] montre les émissions "
             "parasites.", ""],
            [" C'est ce que nous allons maintenant examiner d'un peu plus "
             "près.", ""],
        ],
        'corriges': {
            'AJ211': "Les produits indésirables sont au-dessus et au-dessous "
                     "de la fréquence utile : il faut un passe-bande.",
            'AJ209': "Les sous-harmoniques sont au-dessous, les harmoniques "
                     "au-dessus : il faut couper des deux côtés.",
            'AJ208': "Une seule bande à laisser passer : la courbe d'un "
                     "passe-bande.",
            'AJ219': "La BF déformée élargit le signal autour de la fréquence "
                     "d'émission. Ce ne sont pas des harmoniques.",
            'AJ222': "La tension d'alimentation commande l'amplitude de "
                     "l'étage final.",
            'AJ223': "Si la tension d'alimentation varie, l'amplitude varie : "
                     "c'est de l'AM.",
        },
        'figures': {},
        'essentiel': [
            'Après un mélangeur : un passe-bande.',
            'Micro trop fort : splatter autour de la fréquence.',
            "Ronflement sur l'alimentation : modulation d'amplitude.",
        ],
    },
    'parasitaere_schwingungen': {
        'niveau': 'A', 'duree': 5,
        'titre': 'Les oscillations parasites',
        'objectif': "Les reconnaître et les supprimer.",
        'etapes': ['Les reconnaître', 'Les supprimer'],
        'couper': ["[photo:351"],
        'remplacer': [
            ["\n[question:AF416]", ""],
            ["Perles de ferrite sur un circuit intégré",
             "Perles de ferrite sur les pattes de deux transistors"],
            ["du fait de contre-réactions indésirables",
             "du fait de réactions indésirables"],
        ],
        'corriges': {
            'AJ212': "Elles dépendent des capacités et bobines parasites du "
                     "montage. Les harmoniques, elles, sont des multiples "
                     "entiers.",
            'AJ213': "Des sauts de puissance pendant l'accord trahissent une "
                     "oscillation qui s'amorce.",
            'AJ217': "La perle se place sur la connexion du transistor, pas "
                     "sur son boîtier.",
        },
        'figures': {
            '351': "Deux transistors de puissance vissés sur un radiateur, avec de petites perles noires enfilées sur leurs pattes.",
        },
        'essentiel': [
            'Aucun rapport avec la fréquence de travail.',
            'Signe : la puissance fluctue pendant l\'accord.',
            "Remède : une perle de ferrite sur l'émetteur du transistor.",
        ],
    },
}
