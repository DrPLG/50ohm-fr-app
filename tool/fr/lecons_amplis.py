r"""Leçons du chapitre « Décibels et amplificateurs ».

Les options sont expliquées en tête de lecons.py. « texte » : leçon écrite
pour l'application, faute de section correspondante dans les manuels.
"""

TABLEAU_TENSIONS = r'''| c:dB | c:≈ Rapport de tensions |
| $-20$ | $0,1$ |
| $-6$ | $0,5$ |
| $-3$ | $0,71$ |
| $0$ | $1$ |
| $3$ | $1,41$ |
| $6$ | $2$ |
| $10$ | $3,16$ |
| $20$ | $10$ |
[table:a_spannungsverhaeltnisse:Rapports de tensions importants en décibels]
'''

LECONS = {
    'dezibel_1': {
        'niveau': 'E', 'duree': 10,
        'titre': 'Le décibel',
        'objectif': "Comprendre à quoi sert le décibel et connaître les "
                    "valeurs les plus utiles.",
        'etapes': ['Des nombres trop longs', 'Le logarithme',
                   'Du bel au décibel', 'Les valeurs à connaître'],
        'sans_separateurs': True,
        'retirer': [
            [" En classe N, nous avons encore", "Ces rapports peuvent",
             " On peut les donner sous la forme de simples facteurs, par "
             "exemple : « l'antenne a un gain de facteur 2 ».\n\n"],
            ["| c:dB | c:≈ facteur de puissance |", "Du logarithme", ""],
            ["Le formulaire donne, pour", "où $P_1$",
             "Pour convertir un rapport de puissance, on utilise cette "
             "formule :\n\n$g = 10\\cdot \\log_{10}\\left(\\frac{P_2}{P_1}"
             "\\right)\\unit{\\dB}$\n\n"],
            ["Pour la classe E, il suffit", "<tip>",
             "Un facteur de puissance de 2 correspond donc à 3 dB. Quelques "
             "valeurs suffisent pour calculer de tête :\n\n"
             "| c:dB | c:≈ facteur de puissance |\n"
             "| $-10$ | $0,1$ |\n| $-3$ | $0,5$ |\n"
             "| $0$ | $1$ |\n| $3$ | $2$ |\n| $6$ | $4$ |\n| $10$ | $10$ |\n"
             "| $20$ | $100$ |\n"
             "[table:e_dezibel_leistungsfaktoren:Facteurs de puissance "
             "importants en décibels]\n\n"
             "Les facteurs se multiplient, les décibels s'additionnent. Un "
             "facteur 4, c'est 2 fois 2, donc 3 dB + 3 dB = 6 dB.\n\n"],
            ["Outre l'unité", "", ""],
        ],
        'remplacer': [
            ["possède par exemple un facteur d'amplification total de "
             "$\\num{1000000000000}$, soit un un suivi de douze zéros",
             "peut amplifier un signal d'un facteur 1 000 000 000 000 : un 1 "
             "suivi de douze zéros"],
            ["En simplifiant, il existe toutefois un outil mathématique",
             "Il existe un outil mathématique"],
            ["Ce nom rend hommage à l'enseignant américain pour sourds et "
             "pionnier du téléphone, *Alexander Graham Bell*. Dans l'exemple "
             "ci-dessus, nous aurions aussi pu écrire :",
             "Ce nom rend hommage à Alexander Graham Bell, pionnier du "
             "téléphone. Le logarithme d'un rapport de puissance $b$ donne sa "
             "valeur en bels :"],
            ["$\\log_{10}(b)=\\qty{a}{\\bel}$", "$a = \\log_{10}(b)$"],
            ["$10 \\cdot \\log_{10}(b) = \\qty{a}{\\dB}$",
             "$a = 10 \\cdot \\log_{10}(b)$"],
        ],
        'couper': ["Il est donc devenu d'usage", "Du logarithme décimal",
                   "Un facteur de puissance de 2"],
        'corriges': {
            'EA107': "Un facteur 2 en puissance correspond à "
                     "$10 \\cdot \\log_{10}(2) \\approx 3$ dB.",
        },
        'essentiel': [
            'Le décibel exprime un rapport : $g = 10 \\cdot '
            '\\log_{10}(P_2/P_1)$.',
            'Puissance doublée : +3 dB. Puissance divisée par 2 : −3 dB.',
            'Puissance multipliée par 10 : +10 dB. Par 100 : +20 dB.',
            "Les facteurs se multiplient, les décibels s'additionnent.",
        ],
    },
    'dezibel_2': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Calculer un gain',
        'objectif': "Passer d'un facteur de puissance aux décibels, et "
                    "inversement.",
        'etapes': ['Du facteur aux décibels', 'Des décibels au facteur',
                   'Sans calculatrice'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans la classe E, nous avons déjà fait", "[question:AD428]",
             "Le gain d'un amplificateur compare la puissance de sortie $P_2$ "
             "à la puissance d'entrée $P_1$ :\n\n"
             "$g = 10\\cdot \\log_{10}\\left(\\frac{P_2}{P_1}\\right)"
             "\\unit{\\dB}$\n\n"
             "Avec 2 W à l'entrée et 50 W à la sortie, le facteur vaut 25. Le "
             "gain est de $10\\cdot \\log_{10}(25) \\approx 14$ dB.\n\n"],
            ["Si l'on veut déterminer un facteur", "[question:AA105]",
             "Pour retrouver le facteur $x$ à partir du gain $g$ en décibels, "
             "on divise par 10, puis on élève 10 à cette puissance :\n\n"
             "$x = 10^{\\frac{g}{10}}$\n\n"
             "Avec 13 dB : $x = 10^{1,3} \\approx 20$.\n\n"],
            ["Dans la classe E, nous avons déjà rencontré l'astuce",
             "Mais même pour", "Une valeur qui se termine par 0 est "
             "immédiate : 30 dB, trois zéros, facteur 1 000.\n\n"],
            ["Mais on peut aussi utiliser des valeurs en décibels pour", "",
             ""],
        ],
        'remplacer': [
            ["Mais même pour des valeurs", "Pour des valeurs"],
            ["ce qui correspond à une multiplication de $4\\cdot 2 = 8$",
             "soit un facteur $4\\cdot 2 = 8$"],
            ["donc facteur $100$ divisé par $2$ égale $50$",
             "donc $100$ divisé par $2$, soit un facteur $50$"],
            ["Le décibel ($\\unit{\\dB}$) décrit fondamentalement",
             "Le décibel décrit fondamentalement"],
        ],
        'couper': ["Pour retrouver le facteur", "<tip>"],
        'corriges': {
            'AD428': "38 / 2,5 = 15,2. Le gain vaut "
                     "$10 \\cdot \\log_{10}(15,2) \\approx 11,8$ dB.",
            'AA105': "40 = 4 × 10. En décibels : 6 + 10 = 16 dB.",
            'AA106': "16 dB = 10 dB + 6 dB, soit un facteur 10 × 4 = 40. La "
                     "sortie donne 40 W, moins que le maximum de 100 W.",
            'AD426': "16 dB = 10 dB + 6 dB, soit un facteur 40 : "
                     "1 W × 40 = 40 W.",
        },
        'essentiel': [
            'Du facteur aux décibels : $g = 10 \\cdot \\log_{10}(P_2/P_1)$.',
            'Des décibels au facteur : $x = 10^{g/10}$.',
            'Pour aller vite, décomposez : 16 dB = 10 + 6, soit '
            '10 × 4 = 40.',
        ],
    },
    'dezibel_2b': {
        'section': 'dezibel_2',
        'niveau': 'A', 'duree': 10,
        'titre': 'dBm et dBW',
        'objectif': "Lire une puissance en dBm ou en dBW et suivre un signal "
                    "le long d'une chaîne.",
        'etapes': ['Une référence fixe', 'De dBm à watts',
                   'Additionner au lieu de multiplier'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans la classe E, nous avons déjà fait",
             "Mais on peut aussi utiliser", ""],
            ["| $\\unit{\\dBu}$ ", "[table:a_bezugsgroessen", ""],
            ["Les questions suivantes peuvent", "[question:AA109]",
             "1 W vaut 1 000 mW. Un niveau de 0 dBW correspond donc à "
             "30 dBm : on ajoute 30 pour passer des dBW aux dBm.\n\n"],
            [" Comme déjà évoqué dans la classe E, l'utilisation",
             "Grâce à la", " "],
            ["La figure [ref:e_signalkette_2]", "[picture:877", ""],
            ["[picture:1053", "<indepth>",
             "Un atténuateur se compte de la même façon, avec un signe moins. "
             "Ici, il affaiblit le signal de 20 dB. Le signal passe de 0 dBm "
             "à 10 dBm, puis à −10 dBm, et revient à 0 dBm, soit "
             "1 mW.\n\n[picture:1053:e_signalkette_2:Chaîne de signal avec "
             "deux amplificateurs et un atténuateur]\n\n"],
            ["<indepth>", "Pour déterminer le gain total", ""],
            ["Nous avons de plus déjà", "", ""],
        ],
        'remplacer': [
            ["Mais on peut aussi utiliser des valeurs en décibels pour "
             "indiquer un niveau absolu. Une grandeur de référence fixe $P_0$ "
             "est toutefois nécessaire pour cela :",
             "Un décibel seul compare deux puissances. Il peut aussi indiquer "
             "une puissance précise, si l'on fixe une référence $P_0$ :"],
            ["Le tableau [ref:a_bezugsgroessen] liste les principales "
             "grandeurs de référence et leurs abréviations en $\\unit{\\dB}$ "
             "respectives.", "Deux références servent pour les puissances :"],
            ["Grandeurs de référence importantes du recueil de formules",
             "Références des puissances"],
            ["des chaînes de signal complètes peuvent s'estimer très "
             "simplement par addition et soustraction, sans devoir recourir à "
             "des multiplications et divisions laborieuses",
             "on suit un signal d'étage en étage par de simples additions et "
             "soustractions"],
            ["il faut effectuer la différence entre la puissance de sortie et "
             "la puissance d'entrée par soustraction, en respectant les "
             "signes, des valeurs en dBm",
             "on soustrait le niveau d'entrée du niveau de sortie, tous deux "
             "en dBm, en respectant les signes"],
        ],
        'couper': ["Si l'on rencontre par exemple",
                   "Pourquoi fait-on tout cela"],
        'corriges': {
            'AA109': "1 W = 1 000 mW, soit 30 dBm. On ajoute le gain : "
                     "30 + 10 = 40 dBm.",
            'AA110': "0 dBm : facteur 1, donc 1 mW. 3 dBm : facteur 2, donc "
                     "2 mW. 20 dBm : facteur 100, donc 100 mW.",
            'AA107': "1 W correspond à 0 dBW. On ajoute le gain : "
                     "0 + 10 = 10 dBW.",
            'AA108': "20 dB : facteur 100. La puissance vaut "
                     "100 × 1 W = 100 W, soit $10^2$ W.",
            'AF428': "Le niveau passe de −5 dBm à 43 dBm. Le gain vaut "
                     "43 − (−5) = 48 dB.",
        },
        'figures': {
            '877': 'Trois amplificateurs à la suite : gains de 10, 20 et 30 dB. Le signal passe de 0 dBm, soit 1 mW, à 60 dBm, soit 1000 W.',
            '1053': 'Un amplificateur de 10 dB, un atténuateur de 20 dB et un amplificateur de 10 dB. Le signal part de 0 dBm et revient à 0 dBm.',
        },
        'essentiel': [
            '0 dBm = 1 mW. 0 dBW = 1 W = 30 dBm.',
            'On ajoute les gains et on retranche les atténuations.',
            'Le gain total est le niveau de sortie moins le niveau '
            "d'entrée.",
        ],
    },
    'dezibel_2c': {
        'section': 'dezibel_2',
        'niveau': 'A', 'duree': 8,
        'titre': 'Décibels et tensions',
        'objectif': "Calculer un gain en tension en décibels.",
        'etapes': ['20 au lieu de 10', 'Niveaux de tension'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans la classe E, nous avons déjà fait",
             "À côté des rapports de puissances", ""],
            ["Nous pouvons donc écrire :", "[question:AA111]",
             "La puissance dépend du carré de la tension. À résistances "
             "égales :\n\n"
             "$g = 10 \\cdot \\log_{10}\\left(\\left(\\frac{U_2}{U_1}"
             "\\right)^2\\right)$\n\n"
             "Le logarithme d'un carré est le double du logarithme. Pour des "
             "tensions, on multiplie donc par 20 et non par 10 :\n\n"
             "$g = 20 \\cdot \\log_{10}\\left(\\frac{U_2}{U_1}\\right)"
             "\\unit{\\dB}$\n\n" + TABLEAU_TENSIONS + "\n"],
            ["Pour déterminer des niveaux de tension", "Pour les signaux",
             "Un niveau de tension se donne par rapport à une tension de "
             "référence. "],
            ["Dans la question suivante, la valeur", "[question:AA112]",
             "Un champ électrique se mesure de la même façon, avec "
             "1 µV/m comme référence.\n\n"],
            ["Pour les tensions aussi", "* À combien", ""],
        ],
        'remplacer': [
            ["À côté des rapports de puissances, nous pouvons aussi utiliser "
             "le décibel pour indiquer des *rapports de tensions* et des "
             "*niveaux de tension*. Nous pouvons pour cela utiliser la "
             "formule $P = \\frac{U^2}{R}$.",
             "Le décibel sert aussi à comparer des *tensions*. On part de la "
             "formule $P = \\frac{U^2}{R}$."],
            ["nous aimons mesurer les (très petites) tensions à l'entrée du "
             "récepteur en $\\unit{\\micro\\volt}$. Le niveau de tension "
             "correspondant a alors l'unité $\\unit{\\dBuV}$. Exemple :",
             "la référence est 1 µV, et le niveau se donne en dBµV. "
             "Pour 10 µV :"],
            ["$\\qty{10}{\\micro\\volt} \\rightarrow 20 \\cdot "
             "\\log_{10}\\left(\\frac{\\qty{10}{\\micro\\volt}}{\\qty{1}"
             "{\\micro\\volt}}\\right)=\\qty{20}{\\dBuV}$",
             "$20 \\cdot \\log_{10}\\left(\\frac{10}{1}\\right) = 20$ dBµV"],
            ["* À combien de $\\unit{\\dB}$ correspond",
             "À combien de décibels correspond"],
        ],
        'couper': ["Un niveau de tension se donne"],
        'corriges': {
            'AA111': "$20 \\cdot \\log_{10}(15) \\approx 23,5$ dB. "
                     "Avec 10 au lieu de 20, on trouverait 11,8 dB : c'est "
                     "le piège.",
            'AD427': "Le rapport des tensions est 4 = 2 × 2. En "
                     "décibels : 6 + 6 = 12 dB.",
            'AA112': "120 dB pour une tension ou un champ : facteur "
                     "$10^{120/20} = 10^6$. Un million de microvolts par "
                     "mètre, c'est 1 V/m.",
        },
        'essentiel': [
            'Puissances : $10 \\cdot \\log_{10}$. Tensions : '
            '$20 \\cdot \\log_{10}$.',
            'Tension doublée : +6 dB. Tension multipliée par 10 : +20 dB.',
            '0 dBµV correspond à 1 µV.',
        ],
    },
    'verstaerker': {
        'niveau': 'E', 'duree': 12,
        'titre': 'À quoi sert un amplificateur ?',
        'objectif': "Reconnaître un amplificateur et savoir pourquoi il doit "
                    "souvent être linéaire.",
        'etapes': ['Un petit signal en commande un grand', 'En BF et en HF',
                   'Linéaire ou non', "L'amplificateur de microphone"],
        'sans_separateurs': True,
        'retirer': [
            ["Habituellement, les composantes", "Pour une bonne",
             "Cet amplificateur supprime le plus souvent les fréquences situées sous 300 Hz, "
             "comme le ronflement du secteur, et celles situées au-dessus de "
             "3 kHz. C'est un *passe-bande*. La bande occupée par l'émission "
             "reste ainsi étroite. "],
        ],
        'remplacer': [
            ["Dans le chapitre sur les transistors, nous avons déjà appris "
             "qu'un petit", "Nous avons vu qu'un petit"],
            ["— qu'il s'agisse de signaux numériques, de signaux basse",
             ": signaux numériques, signaux basse"],
            ["Le signal d'entrée est amplifié. En cas d'écrêtage dû au manque "
             "de linéarité, le signal de sortie est déformé.",
             "Un signal trop amplifié est écrêté, et donc déformé"],
            ["Si un amplificateur ne travaille pas linéairement, son signal "
             "de sortie contient des fréquences qui n'existent pas dans le "
             "signal d'entrée (ce qu'on appelle le splatter).",
             "Si un amplificateur ne travaille pas linéairement, son signal "
             "de sortie contient des fréquences qui n'existent pas dans le "
             "signal d'entrée. En BLU, ces débordements sur les fréquences "
             "voisines s'appellent des *splatters*."],
            ["[question:EF403]", "[question:AD431]\n\nIl faut un amplificateur "
             "linéaire chaque fois que l'information se trouve dans "
             "l'amplitude du signal, comme en AM et en BLU (SSB).\n\n"
             "[question:EF403]"],
            ["[question:EF307]", "[question:EF307]\n[question:AD433]"],
        ],
        'couper': ["La figure [ref:e_nf", "Pour qu'un amplificateur puisse",
                   "On ne trouve pas"],
        'corriges': {
            'ED402': "Le haut-parleur montre que l'étage amplifie un signal "
                     "audio : c'est un amplificateur BF.",
            'ED403': "Ils augmentent la puissance du signal avant l'antenne.",
            'ED401': "L'énergie ajoutée au signal vient de l'alimentation.",
            'AD431': "Le signal de sortie est plus grand, mais il a la même "
                     "forme.",
            'EF403': "En BLU, l'information se trouve aussi dans l'amplitude. "
                     "Il ne faut pas la déformer.",
            'EF405': "Sans découplage, la HF revient dans les autres étages "
                     "par les fils d'alimentation.",
            'EF308': "De 300 Hz à 3 kHz environ, soit à peu près 2,5 kHz.",
            'EF307': "La courbe garde la bande de 0,3 à 3 kHz et coupe des "
                     "deux côtés.",
            'AD433': "Il faut couper les graves et les aigus, donc garder "
                     "une bande au milieu.",
        },
        'figures': {
            '763': "Un transistor avec un condensateur d'entrée, deux résistances de polarisation et un haut-parleur sur le collecteur.",
            '828': "Trois courbes : un petit signal d'entrée, le signal amplifié qui dépasse une limite, et le signal de sortie aux sommets coupés.",
            '246': 'Gain constant entre 0,3 et 3 kHz, qui chute des deux côtés.',
        },
        'essentiel': [
            "Amplifier, c'est augmenter la puissance d'un signal avec "
            "l'énergie de l'alimentation.",
            'Linéaire : la sortie a la même forme que l\'entrée.',
            'AM et BLU demandent un amplificateur linéaire.',
            'Parole : une bande de 300 Hz à 3 kHz suffit.',
        ],
    },
    'kollektorschaltung': {
        'niveau': 'A', 'duree': 11,
        'titre': 'Le collecteur commun',
        'objectif': "Reconnaître un collecteur commun et savoir à quoi il "
                    "sert.",
        'etapes': ['Reconnaître le montage', "L'émetteur suit la base",
                   'Le schéma complet', 'Un gain inférieur à 1 ?'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans les deux prochains chapitres", "[picture:1118",
             "Un transistor a trois bornes. Selon la borne commune à l'entrée "
             "et à la sortie, on obtient des montages différents. Voici les "
             "deux plus utilisés :\n\n"],
            ["La figure [ref:a_kennlinie]", "La résistance d'émetteur "
             "convertit", ""],
        ],
        'remplacer': [
            ["La dénomination des montages fondamentaux d'un transistor "
             "bipolaire dépend de la borne qui ne sert ni d'entrée ni de "
             "sortie du montage et qui constitue donc le point de référence "
             "commun au circuit d'entrée et au circuit de sortie.",
             "Le montage porte le nom de la borne qui ne sert ni d'entrée ni "
             "de sortie."],
            ["Les montages amplificateurs à transistors bipolaires sont "
             "désignés d'après la borne à laquelle ne sont directement "
             "raccordées ni l'entrée ni la sortie (cf. figure "
             "[ref:a_emitter_collector]).",
             "Cherchez la sortie. Si elle est prise sur l'émetteur, c'est un "
             "collecteur commun. Si elle est prise sur le collecteur, c'est "
             "un émetteur commun."],
            [", que nous examinons maintenant", ""],
            ["[question:AD403]", "[question:AD403]\n[question:T5-022]"],
            ["[question:AD404]", "[question:AD404]\n[question:T8-009]"],
            ["comme *étage tampon entre l'oscillateur et les autres parties "
             "du montage*, qui chargeraient sinon l'oscillateur en basse "
             "impédance, afin d'obtenir un découplage et une meilleure "
             "stabilisation en fréquence de l'oscillateur",
             "comme *étage tampon*, aussi appelé *étage séparateur*, entre "
             "l'oscillateur et la suite du montage. L'oscillateur est alors "
             "peu chargé, et sa fréquence reste plus stable"],
        ],
        'couper': ["Comme le collecteur est", "La figure [ref:a_collector",
                   "Le gain en tension du montage"],
        'corriges': {
            'AD401': "La sortie est prise sur l'émetteur. Le collecteur est "
                     "relié directement au plus.",
            'AD405': "L'émetteur suit la base : les deux tensions montent et "
                     "descendent ensemble.",
            'AD402': "La sortie est prise sur l'émetteur : gain un peu "
                     "inférieur à 1, et pas de déphasage.",
            'AD403': "C'est l'intérêt du montage : entrée à haute impédance, "
                     "sortie à basse impédance.",
            'AD404': "Il charge peu l'oscillateur et peut alimenter une "
                     "charge de faible impédance.",
        },
        'figures': {
            '1118': "À gauche, émetteur commun : sortie sur le collecteur. À droite, collecteur commun : sortie sur l'émetteur.",
            '140': "Deux résistances polarisent la base. Le collecteur est relié au plus, la sortie est prise sur l'émetteur par un condensateur.",
        },
        'essentiel': [
            "Sortie sur l'émetteur : c'est un collecteur commun, ou "
            "émetteur suiveur.",
            'Gain en tension un peu inférieur à 1, sans déphasage.',
            "Impédance d'entrée élevée, impédance de sortie faible.",
            "Il sert d'étage tampon après un oscillateur.",
        ],
    },
    'emitterschaltung': {
        'niveau': 'A', 'duree': 17,
        'titre': "L'émetteur commun",
        'objectif': "Connaître le rôle de chaque composant d'un émetteur "
                    "commun.",
        'etapes': ['Reconnaître le montage', 'Le point de fonctionnement',
                   'Un signal inversé', "Le condensateur d'émetteur",
                   'Sans polarisation'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans le chapitre précédent, nous", "[picture:1118",
             "Dans le *montage émetteur commun*, la sortie est prise sur le "
             "collecteur. C'est le montage de gauche :\n\n"],
            ["Résumons brièvement", "| l: Propriété", ""],
            ["Comme nous l'avons appris", "[question:AD409]", ""],
            ["<tip>", "La figure [ref:a_emitterschaltung]", ""],
        ],
        'remplacer': [
            ["| Impédance de sortie | élevée | faible |",
             "| Impédance de sortie | élevée | faible |\n"
             "[table:a_montages:Les deux montages]"],
            ["| Impédance d'entrée | élevée | élevée |",
             "| Impédance d'entrée | moyenne | élevée |"],
            ["$\\num{100}\\dots\\num{300}$", "100 à 300"],
            ["$\\num{0,9}\\dots\\num{0,98}$", "0,9 à 0,98"],
            ["X: Montage émetteur commun", "X: Émetteur commun"],
            ["X: Montage collecteur commun", "X: Collecteur commun"],
            ["dans la plage de $100\\dots 300$ et est donc très élevé par "
             "rapport à celui du", "entre 100 et 300. Il est donc bien plus "
             "élevé que celui du"],
            ["[question:AD407]", "[question:AD407]\n[question:T5-023]"],
            [", comme dans la question suivante, sans", " sans"],
            [" C'est ainsi que s'explique le signal de sortie "
             "correspondant.", ""],
            ["shunte la résistance d'émetteur", "court-circuite la "
             "résistance d'émetteur"],
        ],
        'couper': ["La figure [ref:a_emitterschaltung]",
                   "Le déphasage entre le signal", "Le condensateur placé à",
                   "Lorsqu'un montage émetteur"],
        'corriges': {
            'AD409': "La sortie est prise sur le collecteur. L'émetteur est "
                     "commun à l'entrée et à la sortie.",
            'AD411': "$R_1$ et $R_2$ forment un diviseur de tension. Il fixe "
                     "la tension de la base au repos.",
            'AD412': "Un condensateur laisse passer le signal alternatif et "
                     "bloque la tension continue.",
            'AD407': "La tension monte sur la base, elle descend sur le "
                     "collecteur : 180°.",
            'AD408': "Le courant de collecteur suit l'entrée. La tension du "
                     "collecteur et celle de la sortie sont inversées. Le "
                     "condensateur de sortie retire la composante continue.",
            'AD410': "La sortie est prise sur le collecteur : gain élevé et "
                     "phase inversée.",
            'AD413': "$C_1$ court-circuite la résistance d'émetteur pour le "
                     "signal. La contre-réaction disparaît et le gain est "
                     "maximal.",
            'AD414': "Sans $C_1$, la résistance d'émetteur freine le signal : "
                     "le gain diminue.",
            'AD415': "Le gain vaut à peu près le rapport des deux résistances "
                     ": 22 kΩ / 2,2 kΩ = 10.",
            'AD406': "Au repos, le transistor est bloqué et la sortie reste "
                     "à +10 V. Elle ne baisse que pendant les crêtes "
                     "positives de l'entrée.",
        },
        'figures': {
            '1118': "À gauche, émetteur commun : sortie sur le collecteur. À droite, collecteur commun : sortie sur l'émetteur.",
            '136': "Deux résistances polarisent la base. La sortie est prise sur le collecteur par un condensateur. Un autre condensateur est en parallèle sur la résistance d'émetteur.",
        },
        'essentiel': [
            "Sortie sur le collecteur : c'est un émetteur commun.",
            'Gain en tension élevé, signal inversé (180°).',
            'Un diviseur de tension fixe le point de fonctionnement.',
            "Sans condensateur d'émetteur, le gain tombe à peu près à "
            "$R_C/R_E$.",
        ],
    },
    'basisschaltung': {
        'niveau': 'E', 'duree': 7,
        'titre': 'Base commune et liaisons',
        'objectif': "Comparer les trois montages et connaître les liaisons "
                    "entre étages.",
        'etapes': ['La base commune', 'Relier deux étages'],
        'texte': '''
Le transistor connaît un troisième montage : la *base commune*. Le signal entre par l'émetteur et sort par le collecteur. La base est reliée à la masse pour le signal, souvent par un condensateur.

Son impédance d'entrée est très faible. Le courant qui entre par l'émetteur ressort presque entier par le collecteur : le gain en courant est un peu inférieur à 1. Le gain en tension, lui, est élevé. On l'emploie surtout en haute fréquence, car l'entrée et la sortie y sont bien séparées.

| l: Montage | X: Gain en tension | X: Impédance d'entrée | X: Phase |
| Émetteur commun | élevé | moyenne | inversée |
| Collecteur commun | un peu moins de 1 | élevée | conservée |
| Base commune | élevé | faible | conservée |
[table:trois_montages:Les trois montages du transistor bipolaire]

[question:T5-024]

---

Un seul étage suffit rarement. On en place plusieurs à la suite, et on les relie de trois façons.

*Par condensateur.* Le condensateur laisse passer le signal alternatif et bloque le continu. Chaque étage garde ainsi son propre point de fonctionnement.

[question:T1-016]

*Par transformateur.* Lui aussi bloque le continu. Il peut en plus adapter l'impédance de sortie d'un étage à l'impédance d'entrée du suivant.

[question:T1-017]

*Par liaison directe.* Un simple fil relie les deux étages. Le continu passe aussi. On peut alors amplifier des signaux très lents, mais les points de fonctionnement dépendent les uns des autres.

[question:T1-018]
''',
        'essentiel': [
            "Base commune : entrée à faible impédance, gain en courant un "
            "peu inférieur à 1.",
            'Condensateur ou transformateur : le continu ne passe pas.',
            'Liaison directe : le continu passe aussi.',
        ],
    },
    'verstaerker_wirkungsgrad': {
        'niveau': 'A', 'duree': 7,
        'titre': "Le rendement d'un amplificateur",
        'objectif': "Calculer le rendement d'un amplificateur.",
        'etapes': ['Où va la puissance ?', 'Calculer le rendement'],
        'sans_separateurs': True,
        'remplacer': [
            ["contribue tout particulièrement ; nous l'examinerons de plus "
             "près au chapitre suivant.",
             "contribue tout particulièrement. La leçon suivante y revient."],
            ["Dans les questions d'examen qui suivent, le",
             "Dans les questions qui suivent, le"],
            ["Le rendement d'un amplificateur de puissance HF est ainsi "
             "défini par le rapport de la puissance HF de sortie délivrée par "
             "l'amplificateur de puissance à la puissance d'alimentation en "
             "courant continu fournie à l'amplificateur.\n", ""],
        ],
        'couper': ["Le *rendement*"],
        'corriges': {
            'AF401': "La puissance utile est la HF de sortie. La puissance "
                     "payée est le continu fourni par l'alimentation.",
            'AD430': "$P_{DC} = 12,5 \\cdot 16 = 200$ W. Le rendement vaut "
                     "90 / 200 = 0,45, soit 45 %.",
            'AD429': "10 / 25 = 0,4, soit 40 %. La puissance d'entrée de 1 W "
                     "ne compte pas dans ce calcul.",
        },
        'figures': {
            '1120': "Une flèche de puissance continue entre dans l'amplificateur. Il en sort une flèche de puissance HF utile et une flèche de pertes.",
        },
        'essentiel': [
            'Rendement = puissance HF de sortie / puissance continue '
            'fournie.',
            'Puissance continue : $P = U \\cdot I$.',
            'Le reste devient de la chaleur.',
        ],
    },
    'verstaerker_klasse': {
        'niveau': 'A', 'duree': 13,
        'titre': 'Les classes A et B',
        'objectif': "Relier le point de fonctionnement à la classe d'un "
                    "amplificateur.",
        'etapes': ['Quatre points de fonctionnement', 'La classe A',
                   'La classe B', 'Retrouver une sinusoïde'],
        'sans_separateurs': True,
        'retirer': [
            ["Comme nous l'avons vu dans", "[picture:1085",
             "Un transistor ne conduit qu'à partir d'une certaine tension "
             "d'entrée. Au-delà, son courant de sortie augmente à peu près "
             "en ligne droite : c'est la partie *linéaire*.\n\n"],
            ["Conjointement avec l'amplitude", "[question:AD416]",
             "Il détermine pendant quelle part de chaque période le "
             "transistor conduit. On distingue ainsi les classes A, AB, B et "
             "C.\n\n"],
            ["Pour obtenir une excursion aussi grande", "Le choix du point",
             "Le point de repos se trouve à peu près au milieu de la partie "
             "linéaire. "],
            ["Tous les signaux dont l'information", "Résumé du "
             "fonctionnement en classe A :", ""],
            ["Pour réduire, voire supprimer", "- Une possibilité",
             "En pratique, on rétablit la sinusoïde de deux façons.\n\n"],
            ["Une autre possibilité pour réaliser", "", ""],
        ],
        'remplacer': [
            ["- Une possibilité est un montage push-pull, en anglais "
             "*push-pull amplifier*, à deux transistors, comme le montre la "
             "figure [ref:a_gegentakt].",
             "- Le montage *push-pull*, ou montage symétrique, emploie deux "
             "transistors."],
            ["- Outre un étage push-pull, on peut utiliser, pour les "
             "amplificateurs HF à bande étroite, un circuit oscillant "
             "accordé.", "- On peut aussi placer un circuit oscillant accordé "
             "en sortie."],
            [" (cf. [ref:a_ausgangsstrom_a])", ""],
            [", comme celle représentée sur la figure "
             "[ref:a_eingangsspannung]", ""],
            ["[question:AD419]", "[question:AD419]\n[question:T5-025]"],
            ["[picture:1089:a_ausgangsstrom_b:Exemple de courant de sortie "
             "HF $I_\\mathrm{C}$ d'un transistor en classe B]\n", ""],
            ["contient donc un taux d'harmoniques élevé. ",
             "contient beaucoup d'harmoniques.\n\n[picture:1089:"
             "a_ausgangsstrom_b:Classe B : courant d'un seul transistor]\n\n"
             "[question:T5-001]\n"],
            ["Exemple de tension d'entrée HF $U_\\mathrm{BE}$ d'un "
             "transistor", "Tension d'entrée"],
            ["Exemple de courant de sortie HF $I_\\mathrm{C}$ d'un transistor "
             "en classe A", "Classe A : le courant de sortie circule toujours"],
            ["Autrement dit, le circuit oscillant agit comme un filtre qui "
             "supprime les composantes harmoniques.",
             "Il agit comme un filtre qui supprime les harmoniques."],
            ["- angle de conduction $\\Theta = \\qty{180}{\\degree}$, "
             "c'est-à-dire qu'une seule alternance est amplifiée",
             "- chaque transistor conduit pendant une demi-période "
             "(180°)"],
        ],
        'couper': ["En *classe A*", "Lorsque le point de fonctionnement est",
                   "En pratique, on rétablit"],
        'corriges': {
            'AD416': "Plus la polarisation est élevée, plus le transistor "
                     "conduit longtemps. De gauche à droite : C, B, AB, A.",
            'AD419': "Le transistor conduit toujours : peu de déformation, "
                     "mais un courant de repos élevé et un rendement faible.",
            'AD420': "Le transistor est au bord de la conduction : presque "
                     "pas de courant au repos, et un meilleur rendement.",
            'AD417': "En classe B, le transistor est au seuil. Dès que la "
                     "tension base-émetteur monte, le courant augmente vite.",
        },
        'figures': {
            '1085': 'Courbe du courant de collecteur selon la tension base-émetteur. De gauche à droite : C à zéro, B au seuil, AB puis A sur la partie droite.',
            '1086': 'Une sinusoïde complète.',
            '1087': 'Une sinusoïde complète autour du courant de repos, toujours au-dessus de zéro.',
            '1089': 'Une seule alternance, puis un courant nul.',
            '1091': "Deux transistors en opposition. L'un donne l'alternance positive, l'autre l'alternance négative.",
        },
        'essentiel': [
            'Classe A : le transistor conduit toute la période. Rendement '
            "d'environ 40 %.",
            'Classe B : il conduit une demi-période. Rendement jusqu\'à '
            '80 %.',
            'En push-pull, deux transistors amplifient chacun une '
            'alternance.',
        ],
    },
    'verstaerker_klasse_2': {
        'section': 'verstaerker_klasse',
        'niveau': 'A', 'duree': 15,
        'titre': 'Les classes AB et C',
        'objectif': "Choisir la bonne classe selon le signal à amplifier.",
        'etapes': ['La classe AB', 'La classe C', 'Quelle classe choisir ?',
                   'Calculer la puissance de sortie'],
        'sans_separateurs': True,
        'partout': [["A/B", "AB"]],
        'retirer': [
            ["Comme nous l'avons vu dans", "Une autre possibilité", ""],
            [", comme le montre la figure [ref:a_ausgangsstrom_ab]",
             " Le rendement", "."],
            ["Des procédés particuliers, comme", "Résumé : fonctionnement",
             "\n\n"],
            ["[question:AD418]", "Résumons une dernière",
             "[question:AD418]\n[question:AD421]\n[question:T5-026]\n"
             "[question:AF402]\n[question:AF403]\n\n"],
            ["[question:AD424]", "Outre les classes",
             "[question:AD424]\n[question:AD425]\n\n<indepth>\n"],
            [" De tels amplificateurs exigent", "",
             "\n</indepth>\n"],
        ],
        'remplacer': [
            ["Une autre possibilité pour réaliser un amplificateur est le "
             "fonctionnement en classe AB, dans lequel le",
             "En *classe AB*, le"],
            ["$I_\\mathrm{AB}$) y est", "$I_\\mathrm{A/B}$) y est"],
            [" (cf. figure [ref:a_ausgangsstrom_c])", ""],
            ["Exemple de courant de sortie HF $I_\\mathrm{C}$ d'un transistor "
             "en classe AB", "Classe AB : courant de sortie d'un transistor"],
            ["Exemple de courant de sortie HF $I_\\mathrm{C}$ d'un transistor "
             "en classe C", "Classe C : de brèves impulsions de courant"],
            ["Résumons une dernière fois, dans un tableau d'ensemble, les "
             "classes d'amplificateurs étudiées :",
             "Voici les quatre classes côte à côte :"],
            ["| l: Propriété | X: Classe A | X: Classe B | X: Classe AB | X: "
             "Classe C |\n| Courant de repos | $I_\\mathrm{A}$ | 0 | "
             "$I_\\mathrm{AB}$ | 0 |\n| Rendement | $\\qty{40}{\\percent}$ | "
             "jusqu'à $\\qty{80}{\\percent}$ | $\\qtyrange{50}{80}{\\percent}$ "
             "| $\\qtyrange{80}{87}{\\percent}$ |\n| Angle de conduction | "
             "$\\Theta = \\qty{360}{\\degree}$ | $\\Theta = \\qty{180}"
             "{\\degree}$ | $\\qty{180}{\\degree} < \\Theta < \\qty{360}"
             "{\\degree}$ | $\\Theta < \\qty{180}{\\degree}$ |\n| Mesures "
             "contre les harmoniques | Filtre | Étage push-pull ou filtre | "
             "Étage push-pull ou filtre | Filtre |\n",
             "| l: Classe | X: Conduction | X: Repos | X: Rendement |\n"
             "| A | toute la période | élevé | 40 % |\n"
             "| AB | plus d'une demi-période | faible à moyen | 50 à 80 % |\n"
             "| B | une demi-période | presque nul | jusqu'à 80 % |\n"
             "| C | moins d'une demi-période | nul | 80 à 87 % |\n"
             "[table:a_klassen:Les classes d'amplification]\n\n"
             "Un signal BLU ou AM demande une classe A, AB ou B. La classe C "
             "déformerait son amplitude.\n\n"
             "[question:AD422]\n[question:AJ218]\n[question:T5-027]\n"],
            ["sans tension de polarisation", "tension de polarisation "
             "inférieure au seuil de conduction"],
            ["Par exemple, un rendement de $\\qty{40}{\\percent}$ correspond "
             "alors à un facteur de $0,4$. Essaie maintenant de résoudre les "
             "exercices suivants :",
             "Un amplificateur de classe AB alimenté sous 13,8 V et 20 A "
             "reçoit 276 W. Avec un rendement de 60 %, il en fournit "
             "0,6 × 276 ≈ 166 W."],
            ["par le facteur numérique du rendement, $\\qty{100}{\\percent}$ "
             "correspondant à un rendement de $1$", "par le rendement"],
        ],
        'couper': ["Le fonctionnement dit en", "Voici les quatre classes",
                   "La puissance de sortie d'un amplificateur"],
        'corriges': {
            'AD423': "Saturé, l'amplificateur n'est plus linéaire. Le signal "
                     "déborde sur les fréquences voisines.",
            'AD418': "Le transistor est bloqué au repos : le courant est "
                     "nul.",
            'AD421': "De brèves impulsions de courant : très bon rendement, "
                     "mais beaucoup d'harmoniques.",
            'AF402': "Plus la conduction est brève, plus le signal est "
                     "déformé.",
            'AF403': "Les harmoniques sont fortes dans cette partie du "
                     "montage. Le blindage les empêche de rayonner.",
            'AD422': "La BLU demande un amplificateur linéaire. Seule la "
                     "classe C est exclue.",
            'AJ218': "La classe C déforme l'amplitude, donc la voix.",
            'AD424': "50 V × 2 A = 100 W fournis. En classe A, environ 40 % : "
                     "40 W.",
            'AD425': "50 V × 2 A = 100 W fournis. En classe C, de 80 à 87 % : "
                     "environ 85 W.",
        },
        'figures': {
            '1088': "Plus d'une alternance, puis un courant nul pendant le reste de la période.",
            '1090': "Une impulsion plus courte qu'une alternance.",
        },
        'essentiel': [
            'Classe AB : un compromis entre A et B, courant en BLU.',
            "Classe C : moins d'une demi-période, meilleur rendement, le "
            "plus d'harmoniques.",
            'La classe C convient à la FM et à la CW, pas à la BLU.',
            'Puissance de sortie = $U \\cdot I$ × rendement.',
        ],
    },
    'leistungsvertaerker': {
        'niveau': 'A', 'duree': 11,
        'titre': "L'amplificateur de puissance",
        'objectif': "Distinguer un amplificateur à large bande d'un "
                    "amplificateur sélectif.",
        'etapes': ['Avant l\'antenne', 'À large bande', 'Sélectif',
                   'À plusieurs étages'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans le chapitre consacré aux", "On distingue "
             "fondamentalement",
             "L'*amplificateur de puissance*, ou étage final, amène le signal "
             "HF à la puissance de sortie de l'émetteur. L'étage placé juste "
             "avant s'appelle *étage d'excitation*, ou *driver*. Il fournit "
             "la puissance nécessaire pour commander l'étage "
             "final.\n\n[question:T8-010]\n\n"],
            ["Entre les étages amplificateurs d'un", "", ""],
        ],
        'remplacer': [
            ["On distingue fondamentalement deux types",
             "Il existe deux grands types"],
            [", cf. figure [ref:a_breitbandverstärker]", ""],
            [", cf. figure [ref:a_selektiver_verstaerker]", ""],
            ["Les amplificateurs HF à large bande se",
             "Les amplificateurs à large bande se"],
            ["On retrouve également, dans de nombreux amplificateurs de "
             "puissance HF, le principe déjà connu de l'amplificateur "
             "push-pull.", "Beaucoup sont montés en push-pull."],
            ["typiquement à leur conception sélective en fréquence, "
             "caractérisée par des circuits oscillants série ou parallèle "
             "dans le trajet du signal HF", "à leurs circuits oscillants, "
             "placés sur le trajet du signal HF"],
            ["Amplificateur de puissance HF sélectif, à conception sélective "
             "en fréquence", "Amplificateur HF sélectif"],
        ],
        'couper': ["Les amplificateurs à large bande se",
                   "Les amplificateurs HF sélectifs se",
                   "Les amplificateurs des types"],
        'ajouter': [
            ['Les tubes', '''
Avant les transistors, les amplificateurs employaient des *tubes électroniques*. On en trouve encore dans des amplificateurs HF de forte puissance.

Dans un tube, un filament chauffe la *cathode*, qui émet des électrons. L'*anode*, portée à une tension positive élevée, les attire. Entre les deux, une *grille* de commande, négative, règle le courant.

| l: Tube | l: Transistor à effet de champ |
| cathode | source |
| grille | grille |
| anode | drain |
[table:tube_transistor:Les électrodes équivalentes]

[question:T5-028]

<danger>
Un amplificateur à tubes contient des tensions mortelles, de plusieurs centaines à plusieurs milliers de volts. Ses condensateurs restent chargés après la coupure du secteur.
</danger>
'''],
        ],
        'corriges': {
            'AF412': "Deux transistors en opposition entre deux "
                     "transformateurs, sans circuit accordé : push-pull à "
                     "large bande.",
            'AF408': "Les bobines sont montées avec des condensateurs : ce "
                     "sont des circuits accordés sur une fréquence.",
            'AF413': "Deux transistors à la suite, reliés par un "
                     "transformateur, sans circuit accordé.",
        },
        'figures': {
            '491': "Deux transistors en opposition, entre un transformateur d'entrée et un transformateur de sortie.",
            '778': "Un transistor avec un circuit oscillant à l'entrée et un autre à la sortie.",
        },
        'essentiel': [
            "L'étage d'excitation commande l'étage final.",
            'Large bande : des transformateurs, sans circuit accordé.',
            'Sélectif : des circuits oscillants accordés sur une bande.',
            'Tube : la cathode émet les électrons.',
        ],
    },
    'leistungsvertaerker_2': {
        'section': 'leistungsvertaerker',
        'niveau': 'A', 'duree': 15,
        'titre': 'Adapter les impédances',
        'objectif': "Savoir comment relier les étages d'un amplificateur de "
                    "puissance, puis l'antenne.",
        'etapes': ['Pourquoi adapter ?', 'Avec un circuit accordé',
                   'Avec un transformateur', 'Le filtre en pi'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans le chapitre consacré aux", "Entre les étages "
             "amplificateurs d'un", ""],
            ["Dans le cas de l'adaptation sélective", "[question:AF409]",
             "Un circuit accordé adapte l'impédance de deux façons :\n\n"
             "- avec une bobine à prise, et un condensateur en parallèle ;\n"
             "- avec deux condensateurs en série, et une bobine en "
             "parallèle.\n\nLa prise partage la tension, comme un diviseur. "
             "Plus elle est proche de la masse, plus l'impédance est "
             "faible.\n\n"],
            ["[question:AF414]", "[question:AF407]", ""],
            ["La figure [ref:a_fet_verstaerker] montre", "Il ne faut pas",
             "À large bande, on emploie un transformateur. Le rapport des "
             "impédances est le carré du rapport des spires.\n\n"
             "[question:AF414]\n\n"
             "Les amplificateurs modernes emploient souvent des transistors "
             "à effet de champ de type LDMOS, montés en push-pull.\n\n"
             "[picture:786:a_fet_verstaerker:Amplificateur décamétrique à "
             "transistors à effet de champ]\n\n"],
            [" Le transformateur d'entrée $T_1$", "[question:AF417]",
             " Le transformateur d'entrée $T_1$ adapte donc les 50 Ω à "
             "cette faible impédance.\n\n"],
            ["Comme évoqué plus haut, les éléments", "Un filtre en Pi", ""],
            ["Dans les amplificateurs de puissance, il importe", "", ""],
        ],
        'remplacer': [
            ["il est nécessaire de procéder à une adaptation d'impédance. "
             "Cela est nécessaire pour que l'impédance HF de sortie d'un "
             "étage précédent soit adaptée au mieux à l'impédance HF d'entrée "
             "de l'étage suivant, en vue d'un gain maximal, de distorsions "
             "minimales et d'un rendement optimal (évitement des réflexions "
             "et des non-linéarités).",
             "il faut adapter les impédances. Chaque étage transmet alors le "
             "mieux possible sa puissance au suivant, avec un bon rendement "
             "et peu de distorsion."],
            ["Un filtre en Pi (cf. figure [ref:a_pi_filter])",
             "Un *filtre en pi*"],
            ["Il ne faut pas se laisser tromper par la propriété bien connue "
             "d'un transistor à effet de champ : en", "En"],
            ["La bobine du filtre en PI", "La bobine du filtre"],
            ["Le filtre en PI supprime", "Le filtre supprime"],
            ["Filtre en PI]", "Filtre en pi]"],
            ["[question:AF405]", "[question:AF405]\n[question:T8-012]"],
        ],
        'couper': ["Un circuit accordé adapte", "À large bande, on emploie",
                   "Un *filtre en pi*"],
        'corriges': {
            'AF409': "Une prise sur la bobine d'entrée adapte l'impédance "
                     "de l'étage précédent.",
            'AF410': "$C_1$ et $C_2$ forment un diviseur de tension "
                     "capacitif : c'est une adaptation d'impédance.",
            'AF407': "Placés entre l'entrée et la base, ils adaptent "
                     "l'impédance de l'étage précédent à celle du "
                     "transistor.",
            'AF406': "Placés entre le collecteur et la sortie, ils adaptent "
                     "l'impédance de la charge.",
            'AF414': "$T_1$ relie le collecteur du premier transistor à la "
                     "base du second. Ce sont deux émetteurs communs.",
            'AF417': "Un transistor de puissance HF a de faibles impédances "
                     "à l'entrée comme à la sortie.",
            'AF405': "Deux condensateurs et une bobine : le filtre adapte "
                     "l'impédance et agit en passe-bas.",
            'AF404': "Comme le filtre en pi : adapter l'impédance et réduire "
                     "les harmoniques.",
        },
        'figures': {
            '786': 'Deux transistors à effet de champ entre les transformateurs T1 et T2. En bas, les résistances qui fixent la tension de grille.',
            '1100': 'Une bobine en série, avec un condensateur vers la masse de chaque côté.',
        },
        'essentiel': [
            "Adapter les impédances, c'est bien transmettre la puissance.",
            'Bobine à prise ou deux condensateurs : adaptation sur une '
            'bande.',
            'Transformateur : adaptation à large bande.',
            'Le filtre en pi adapte et réduit les harmoniques.',
        ],
    },
    'leistungsvertaerker_3': {
        'section': 'leistungsvertaerker',
        'niveau': 'A', 'duree': 7,
        'titre': "Découpler l'alimentation",
        'objectif': "Savoir comment empêcher la HF de passer par "
                    "l'alimentation.",
        'etapes': ['Une bobine et des condensateurs',
                   'Un petit et un gros condensateur'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans le chapitre consacré aux", "Dans les amplificateurs de "
             "puissance, il importe", ""],
            ["<france>", "", ""],
        ],
        'remplacer': [
            ["il importe de découpler au mieux les différents étages de la "
             "tension de service du point de vue de la HF, afin d'éviter les "
             "réactions sur d'autres étages (tendance aux oscillations, "
             "effets de modulation, etc.)",
             "la HF ne doit pas passer d'un étage à l'autre par "
             "l'alimentation commune. Elle pourrait provoquer des "
             "oscillations"],
            ["Pour cela, les amenées de tension de service des différents "
             "étages sont découplées les unes des autres par des inductances "
             "montées en série ainsi que par des condensateurs de découplage "
             "vers la masse.",
             "On place donc une bobine en série dans chaque arrivée "
             "d'alimentation, et des condensateurs de découplage vers la "
             "masse."],
            ["Cette disposition constitue un passe-bas, car, dans le cas "
             "idéal, seule la tension de service continue souhaitée est "
             "laissée passer, tandis que les composantes HF sont bloquées.",
             "Cet ensemble est un *passe-bas* : le continu passe, la HF est "
             "bloquée."],
        ],
        'couper': ["Les propriétés HF"],
        'corriges': {
            'AF411': "La bobine laisse passer le courant continu et bloque la "
                     "HF.",
            'AF419': "La bobine bloque la HF, $C_2$ et $C_3$ l'envoient à la "
                     "masse.",
            'AF418': "Bobine en série, condensateurs vers la masse : c'est un "
                     "passe-bas.",
            'AF415': "Le petit condensateur reste efficace aux fréquences "
                     "élevées. Le gros s'occupe des fréquences basses.",
        },
        'essentiel': [
            'Bobine en série et condensateurs vers la masse : un passe-bas '
            "pour l'alimentation.",
            'Petite capacité pour les fréquences élevées, grande capacité '
            'pour les basses.',
        ],
    },
    'verstaerker_eigenschwingung': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Éviter les oscillations',
        'objectif': "Savoir pourquoi un amplificateur se met à osciller, et "
                    "comment l'en empêcher.",
        'etapes': ['Quand la sortie revient à l\'entrée'],
        'remplacer': [
            ["plus l'amplificateur est enclin aux oscillations propres par "
             "des réactions correspondantes !",
             "plus il risque d'osciller."],
            ["On connaît bien l'effet de la réaction et de l'oscillation "
             "propre avec les amplificateurs audio, exploités avec un "
             "microphone à l'entrée lors de manifestations, etc. Si l'on "
             "s'approche trop près d'un des haut-parleurs (sortie) avec le "
             "microphone (entrée), il se produit une réaction et une "
             "oscillation propre de l'amplificateur, qui se manifeste par une "
             "oscillation/un sifflement. On peut y remédier par une distance "
             "suffisante (découplage) aux haut-parleurs ou par une réduction "
             "de la sensibilité du microphone (réduction du facteur "
             "d'amplification).",
             "C'est l'effet Larsen des sonorisations. Si le microphone "
             "(l'entrée) s'approche trop d'un haut-parleur (la sortie), "
             "l'ensemble se met à siffler. On éloigne alors le microphone, ou "
             "on baisse le volume."],
        ],
        'ajouter': [
            ['Les oscillations parasites', '''
Les *oscillations parasites* naissent surtout dans les étages de puissance HF. De petites capacités ou des couplages entre les composants ramènent une partie du signal vers l'entrée. Leur fréquence n'a en général aucun rapport avec la fréquence de travail de l'émetteur. On les repère par exemple à des fluctuations de la puissance de sortie pendant l'accord.

[question:AJ212]
[question:AJ213]

Dans un émetteur VHF, on peut les supprimer avec une perle de ferrite, enfilée sur la connexion d'émetteur du transistor de puissance, aussi près que possible du transistor.

[photo:351:a_parasitics:Perles de ferrite enfilées sur les pattes de deux transistors]

Dans un étage final décamétrique à large bande, une résistance placée en parallèle sur le transformateur amortit les oscillations.

[question:AJ217]
[question:AF416]
'''],
        ],
        'corriges': {
            'AD432': "Une partie du signal de sortie revient à l'entrée et se "
                     "trouve amplifiée de nouveau.",
            'AJ216': "Le blindage empêche un étage de capter le signal d'un "
                     "autre.",
            'AJ215': "Sans couplage entre la sortie et l'entrée, "
                     "l'oscillation ne peut pas s'entretenir.",
            'AJ212': "Elles dépendent des petites capacités du montage, pas "
                     "de la fréquence d'émission.",
            'AJ213': "Des sauts brusques pendant l'accord sont un signe "
                     "typique d'oscillations parasites.",
            'AJ217': "La perle amortit la HF au plus près du transistor.",
            'AF416': "La résistance amortit le transformateur : il oscille "
                     "moins facilement.",
        },
        'figures': {
            '351': "Petites perles de ferrite enfilées sur les pattes de deux transistors, vissés à un dissipateur.",
        },
        'essentiel': [
            "Un amplificateur oscille quand sa sortie revient à son entrée.",
            'Remèdes : blinder les étages, séparer l\'entrée de la sortie.',
            'Oscillations parasites : perle de ferrite ou résistance '
            "d'amortissement.",
        ],
    },
    'daempfungsglieder': {
        'niveau': 'A', 'duree': 11,
        'titre': "L'atténuateur",
        'objectif': "Reconnaître un atténuateur et calculer la puissance "
                    "qu'il absorbe.",
        'etapes': ['En T ou en pi', 'Calculer avec un atténuateur'],
        'sans_separateurs': True,
        'retirer': [
            ["Il existe ici différentes variantes", "[picture:342",
             "Les deux montages les plus courants portent le nom de la lettre "
             "que dessinent leurs résistances : l'atténuateur en π et "
             "l'atténuateur en T. La puissance absorbée devient de la "
             "chaleur.\n\n"],
            ["Un atténuateur symétrique peut par exemple", "<indepth>", ""],
            ["Les valeurs de résistance d'un atténuateur en $\\pi$",
             "</indepth>",
             "Les résistances se calculent. Pour un atténuateur en T de "
             "6 dB et 50 Ω, il faut deux résistances de 16,6 Ω sur la "
             "ligne et une de 66,9 Ω vers la masse.\n"],
        ],
        'remplacer': [
            ["Un atténuateur doit ici toujours être conçu",
             "Un atténuateur est toujours conçu"],
            [" Cela s'obtient par un réseau de résistances approprié.", ""],
            ["Atténuateur en configuration PI avec source et résistance de "
             "charge", "Atténuateur en π, avec la source et la charge"],
            ["Atténuateur en configuration T avec source et résistance de "
             "charge", "Atténuateur en T, avec la source et la charge"],
        ],
        'couper': ["L'atténuation d'un atténuateur est"],
        'corriges': {
            'AD801': "Trois résistances en T, sans bobine ni condensateur ni "
                     "transistor : il ne filtre pas et n'amplifie pas.",
            'AD802': "Trois résistances en π : c'est aussi un "
                     "atténuateur.",
            'AD806': "20 dB : la sortie reçoit 100 W / 100 = 1 W. "
                     "Les 99 W restants deviennent de la chaleur.",
            'AD803': "20 dB correspondent à un facteur 100 en puissance.",
            'AD804': "6 dB = 3 dB + 3 dB, soit un facteur 2 × 2 = 4.",
            'AD805': "Un atténuateur de 50 Ω terminé par 50 Ω présente "
                     "aussi 50 Ω à son entrée.",
        },
        'figures': {
            '342': 'Source de 50 ohms, R1 vers la masse, R2 en série, R3 vers la masse, puis la charge.',
            '341': 'Source de 50 ohms, R1 et R3 en série, R2 vers la masse au milieu, puis la charge.',
        },
        'essentiel': [
            'Trois résistances en T ou en π : un atténuateur.',
            "20 dB d'atténuation : il reste un centième de la puissance.",
            'La puissance absorbée devient de la chaleur.',
            'Bien terminé, il garde une impédance de 50 Ω.',
        ],
    },
    'operationsverstaerker': {
        'niveau': 'E', 'duree': 10,
        'titre': "L'amplificateur opérationnel",
        'objectif': "Calculer le gain d'un montage inverseur ou "
                    "non-inverseur.",
        'etapes': ['Un amplificateur presque parfait',
                   'Le montage inverseur', 'Le montage non-inverseur'],
        'texte': '''
Un *amplificateur opérationnel* est un circuit intégré. Sur un schéma, c'est un triangle. Il a deux entrées, notées − et +, et une sortie. Il amplifie énormément la différence de tension entre ses deux entrées.

L'amplificateur *idéal* a trois propriétés :

- son impédance d'entrée est infinie : aucun courant n'entre par ses entrées ;
- son impédance de sortie est nulle ;
- son gain propre est infini.

[question:T10-011]

Un gain aussi grand ne s'emploie pas tel quel. On ramène une partie de la sortie vers l'entrée −, par une résistance. C'est une *contre-réaction*. Deux résistances suffisent alors à fixer le gain du montage.

---

Le signal arrive sur l'entrée −, à travers $R_1$. L'entrée + est à la masse.

[picture:9001:ampli_inverseur:Montage inverseur]

La contre-réaction maintient l'entrée − à 0 V. Le courant qui traverse $R_1$ continue donc tout entier dans $R_2$. On en tire le gain :

$G = -\\frac{R_2}{R_1}$

Le signe moins indique que la sortie est inversée. Avec $R_1$ = 10 kΩ et $R_2$ = 20 kΩ, le gain vaut −2. Pour 1 V à l'entrée, la sortie donne −2 V.

[question:T10-008]
[question:T10-010]

---

Le signal arrive cette fois sur l'entrée +. La résistance $R_1$ relie l'entrée − à la masse.

[picture:9002:ampli_non_inverseur:Montage non-inverseur]

La contre-réaction maintient les deux entrées à la même tension. $R_1$ et $R_2$ forment un diviseur de tension entre la sortie et la masse. On en tire le gain :

$G = 1 + \\frac{R_2}{R_1}$

La sortie n'est pas inversée. Avec $R_1$ = 10 kΩ et $R_2$ = 20 kΩ, le gain vaut 3.

[question:T10-009]

<tip>
Regardez où arrive le signal. Sur l'entrée −, le gain est négatif : $-R_2/R_1$. Sur l'entrée +, il est positif : on n'oublie pas d'ajouter 1.
</tip>
''',
        'figures': {
            '9001': "Triangle. L'entrée E passe par R1 vers la borne moins. R2 relie la sortie S à la borne moins. La borne plus est à la masse.",
            '9002': "Triangle. L'entrée E arrive sur la borne plus. R1 relie la borne moins à la masse, R2 relie la sortie S à la borne moins.",
        },
        'essentiel': [
            "Idéal : impédance d'entrée infinie, impédance de sortie nulle.",
            'Montage inverseur : $G = -R_2/R_1$.',
            'Montage non-inverseur : $G = 1 + R_2/R_1$.',
        ],
    },
}
