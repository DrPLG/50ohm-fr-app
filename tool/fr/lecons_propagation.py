"""Chapitre « Propagation » (options expliquées dans lecons.py)."""

LECONS = {
    'funkhorizont': {
        'niveau': 'N', 'duree': 7,
        'titre': "L'horizon radio",
        'objectif': "Savoir quel chemin prend une onde selon sa fréquence, "
                    "et jusqu'où porte la VHF.",
        'etapes': ['Les chemins des ondes', "Un peu plus loin que l'horizon",
                   'Calculer la distance'],
        'remplacer': [
            ["Les ondes radio des domaines VHF et UHF se comportent",
             "Selon leur fréquence, les ondes radio n'empruntent pas les "
             "mêmes chemins autour de la Terre :\n\n"
             "* l'horizon radio, un peu plus loin que l'horizon visible (VHF, "
             "UHF et au-delà) ;\n"
             "* les portées exceptionnelles dues à la météo, dans la "
             "troposphère (VHF, UHF et au-delà) ;\n"
             "* les portées exceptionnelles dues à la couche E sporadique "
             "(VHF) ;\n"
             "* l'onde d'espace, renvoyée par l'ionosphère (ondes "
             "courtes).\n\n"
             "[picture:731:n_ionos:Troposphère, régions de l'ionosphère et "
             "couche E sporadique]\n\n---\n\n"
             "Les ondes radio des domaines VHF et UHF se comportent"],
            ["un peu la courbure de la Terre (figure [ref:n_funkhorizont]). "
             "On parle", "un peu la courbure de la Terre. On parle"],
            ["[picture:484:n_funkhorizont:Propagation]",
             "[picture:484:n_funkhorizont:Une colline placée entre "
             "l'émetteur S et une station gêne la liaison]"],
            ["[question:NH302]",
             "[question:NH302]\n\n[question:T1-013]\n\n---\n\n"
             "La distance de l'horizon radio dépend de la hauteur de "
             "l'antenne. Au-dessus d'un sol plat, on emploie la formule "
             "suivante, avec *d* en kilomètres et *h* en mètres :\n\n"
             "$d = 4{,}1 \\cdot \\sqrt{h}$\n\n"
             "Exemple : pour une antenne à 9 m, la racine de 9 est 3, et "
             "l'horizon radio est à 4,1 × 3 ≈ 12 km. La distance augmente "
             "avec la racine de la hauteur : pour porter deux fois plus loin, "
             "il faut une antenne quatre fois plus haute.\n\n"
             "[question:T1-014]"],
        ],
        'corriges': {
            'NH301': "L'horizon radio est un peu plus loin que l'horizon "
                     "visible : environ 15 % de plus.",
            'NH302': "Plus l'antenne est haute, plus l'horizon est loin.",
            'NH303': "En VHF, il faut une vue dégagée. E3 est sur une hauteur, "
                     "en vue directe. Une colline cache les trois autres.",
        },
        'figures': {
            '731': "Couches au-dessus de la Terre : troposphère jusqu'à 10 km "
                   "environ, région D de 50 à 90 km, région E de 90 à 130 km "
                   "avec une zone Sporadic-E, régions F1 et F2 de 130 à "
                   "400 km.",
            '484': "Un relief avec un émetteur S sur un sommet et quatre "
                   "stations E1 à E4. Des lignes droites relient S aux "
                   "stations.",
        },
        'essentiel': [
            "En VHF et en UHF, l'horizon radio est environ 15 % plus loin que "
            "l'horizon visible.",
            "Une antenne plus haute porte plus loin.",
            "d = 4,1 × √h, avec d en km et h en m.",
        ],
    },
    'ionosphaere': {
        'niveau': 'N', 'duree': 6,
        'titre': "L'ionosphère",
        'objectif': "Comprendre comment les ondes courtes font le tour de la "
                    "Terre.",
        'etapes': ["Le miroir des ondes courtes", 'Le cycle solaire'],
        'retirer': [["---\n\nEn trafic sur les bandes", "", ""]],
        'remplacer': [
            ["onde d'espace — par opposition à l'onde de sol, qui",
             "*onde d'espace*, par opposition à l'*onde de sol*, qui"],
        ],
        'corriges': {
            'NH101': "Magnétosphère, hémisphère et hydrosphère sont d'autres "
                     "choses : le champ magnétique, une moitié de la Terre et "
                     "l'eau.",
            'NH102': "Le Soleil arrache des électrons aux atomes. Ce sont ces "
                     "charges qui dévient les ondes.",
            'NH201': "Tous les onze ans environ, le Soleil est très actif et "
                     "les ondes courtes portent plus loin.",
        },
        'figures': {
            '732': "Une onde d'espace part de l'émetteur, est renvoyée par "
                   "l'ionosphère, touche le sol, repart et atteint le "
                   "récepteur. L'onde de sol s'arrête vite.",
            '729': "Nombre de taches solaires depuis 1750. Un pic revient "
                   "tous les onze ans environ.",
        },
        'essentiel': [
            "L'ionosphère contient des particules chargées, produites par le "
            "Soleil.",
            "Elle dévie les ondes courtes vers la Terre : c'est l'onde "
            "d'espace.",
            "L'activité du Soleil suit un cycle d'environ onze ans.",
        ],
    },
    'ionosphaere_2': {
        'niveau': 'E', 'duree': 14,
        'titre': "Les régions D, E et F",
        'objectif': "Connaître le rôle de chaque région de l'ionosphère.",
        'etapes': ["L'ionisation", 'Trois régions',
                   'La région D : elle absorbe', 'La région E',
                   'La région F : la plus utile', 'Le maximum solaire'],
        'couper': ["La plus basse des trois"],
        'retirer': [
            ["Nous nous sommes déjà penchés", "Le rayonnement venant", ""],
            ["[picture:733:e_sporadic_e", "[question:EH106]", ""],
            ["Pour les questions d'examen de la classe E, seule",
             "Il faut savoir que", ""],
            ["Ce n'est qu'en classe A", "[question:EH102]", "\n\n"],
            [" — comme nous l'avons déjà appris", "est le cycle", " "],
        ],
        'remplacer': [
            ["Ces zones sont appelées *régions* (parfois aussi « couches »).",
             "Ces zones sont appelées *régions*, ou souvent « couches »."],
            ["particulièrement importantes : les régions D, E et F, "
             "représentées sur les figures [ref:e_wellenausbreitung_"
             "refraktion] et [ref:e_schichten_jahreszeiten].",
             "particulièrement importantes : les régions D, E et F, "
             "représentées sur la figure [ref:e_schichten_jahreszeiten]."],
            ["**Région D**\n", ""], ["**Région E**\n", ""],
            ["**Région F**\n", ""],
            ["p. ex. $\\qty{80}{\\meter}$ ou", "par exemple "
             "$\\qty{80}{\\meter}$ ou"],
            ["(p. ex. $\\qty{10}{\\meter}$)", "(par exemple "
             "$\\qty{10}{\\meter}$)"],
            [", que nous avons déjà rencontrée dans les questions d'examen de "
             "la classe N", ""],
            [" (cf. figure [ref:e_ionosphaere_sonnenflecken])", ""],
            ["\n[picture:729:e_ionosphaere_sonnenflecken:Le nombre de taches "
             "solaires, qui fluctue au fil du cycle solaire de onze ans]\n",
             "\n"],
            ["est particulièrement bien utilisable de jour — et cela même "
             "avec une faible", "est particulièrement bien utilisable de "
             "jour, même avec une faible"],
            ["[question:EH105]", "[question:EH105]\n\n[question:T1-004]"],
            ["[question:EH104]", "[question:EH104]\n\n[question:T1-003]\n\n"
             "[question:T1-005]"],
        ],
        'corriges': {
            'EH101': "Des couches d'air électriquement chargées dévient "
                     "l'onde : c'est la réfraction.",
            'EH219': "Au maximum solaire, l'ionosphère renvoie les fréquences "
                     "élevées. Les bandes de 80 m et de 160 m sont absorbées "
                     "de jour par la région D.",
            'EH102': "Les liaisons lointaines passent par les régions F, les "
                     "plus hautes.",
            'EH210': "La région D, la plus basse, absorbe les fréquences les "
                     "plus basses.",
            'EH105': "La région D n'existe que de jour. Elle absorbe surtout "
                     "les bandes de 80 m et de 160 m.",
            'EH106': "C'est la couche E sporadique, fréquente en été.",
            'EH103': "Plus la région est haute, plus le saut est long. F2 est "
                     "la plus haute.",
            'EH104': "La nuit, les régions D et E ont disparu. Il reste la "
                     "région F2.",
            'EH107': "Le cycle dure en moyenne onze ans.",
            'EH205': "Plus de taches solaires, plus de rayonnement, donc plus "
                     "d'ionisation dans la région F.",
        },
        'figures': {
            '865': "L'onde monte, se courbe dans la région F et redescend. En "
                   "pointillés, la réflexion apparente, plus haute. Au sol, "
                   "l'onde de sol puis la zone de silence.",
            '874': "Jour d'été : D, E, F1 et F2, avec F2 entre 300 et 450 km. "
                   "Jour d'hiver : D, E et une seule région F. Nuit : "
                   "seulement la région F.",
        },
        'essentiel': [
            "Région D : seulement de jour. Elle absorbe les bandes basses.",
            "Région E : sauts jusqu'à 2 000 km environ, et couche E sporadique "
            "en été.",
            "Région F2 : la plus haute, sauts jusqu'à 4 000 km, présente jour "
            "et nuit.",
        ],
    },
    'ionosphaere_3': {
        'niveau': 'A', 'duree': 13,
        'titre': 'Altitudes, bandes et flux solaire',
        'objectif': "Retenir l'altitude des régions et choisir une bande "
                    "selon l'heure.",
        'etapes': ['Les altitudes à retenir', 'Quelle bande, à quelle heure ?',
                   'Une éruption, une région gênante', 'Le flux solaire',
                   'La polarisation'],
        'couper': ["Cette dépendance à l'heure", "Un autre aspect qui joue"],
        'retirer': [
            ["Nous nous sommes déjà penchés, dans les questions",
             "[question:AH101]", "Le rayonnement ultraviolet du Soleil ionise "
             "les molécules de l'ionosphère.\n\n"],
            ["Les principales régions de l'ionosphère — les régions",
             "La figure [ref:a_schichten_jahreszeiten] montre", ""],
            [", qui est, tout comme la bande des $\\qty{20}{\\meter}$,",
             "Elle montre une performance", ". "],
            [", justement pour les liaisons lointaines à l'intérieur",
             "[question:AH201]", ", par exemple pour les liaisons d'un bout à "
             "l'autre de la France.\n\n"],
        ],
        'remplacer': [
            ["[question:AH201]\n", ""],
            ["\n\n[question:AH203]\n[question:AH221]\n[question:AH107]\n\n---",
             "\n[question:AH203]\n\n---\n\nLa région F1 est donc plutôt "
             "gênante. La région D l'est encore plus lors d'une forte "
             "éruption solaire : elle absorbe alors toutes les ondes "
             "courtes.\n\n[question:AH107]\n\n[question:AH221]\n\n---"],
        ],
        'corriges': {
            'AH101': "Ioniser, c'est arracher des électrons. Il faut un "
                     "rayonnement énergique : l'ultraviolet, pas "
                     "l'infrarouge.",
            'AH103': "De bas en haut : D de 50 à 90 km, E de 90 à 130 km, F1 "
                     "de 130 à 200 km, F2 de 250 à 450 km.",
            'AH104': "De bas en haut : D, puis E de 90 à 130 km.",
            'AH105': "F1 est juste au-dessus de E : de 130 à 200 km.",
            'AH106': "F2 est la plus haute : de 250 à 450 km.",
            'AH108': "En été vers midi, le Soleil chauffe et dilate la haute "
                     "atmosphère : la région F2 monte.",
            'AH202': "Au minimum solaire, la bande des 10 m est souvent "
                     "fermée, et les bandes de 80 m et de 160 m sont absorbées "
                     "de jour. Reste la bande des 20 m.",
            'AH203': "La nuit, la MUF baisse mais la région D disparaît : les "
                     "bandes basses s'ouvrent.",
            'AH107': "F1 est plus basse que F2. Si elle renvoie l'onde, le "
                     "saut est plus court.",
            'AH221': "La région D, très ionisée, absorbe les ondes courtes.",
            'AH102': "Le flux se mesure à 2,8 GHz, donc dans le domaine des "
                     "gigahertz. Au-dessus de 100, les bandes hautes "
                     "s'ouvrent.",
            'AH219': "Dans l'ionosphère, la polarisation tourne d'une façon "
                     "imprévisible, et non d'un angle fixe de 90°.",
        },
        'figures': {
            '874': "Jour d'été : D, E, F1 et F2, avec F2 entre 300 et 450 km. "
                   "Jour d'hiver : D, E et une seule région F. Nuit : "
                   "seulement la région F.",
            '988': "Nombre de taches solaires et flux solaire de 2005 à 2025. "
                   "Les deux courbes montent et descendent ensemble. Le flux "
                   "ne descend pas au-dessous de 65 environ.",
        },
        'essentiel': [
            "D : 50 à 90 km. E : 90 à 130 km. F1 : 130 à 200 km. F2 : 250 à "
            "450 km.",
            "De nuit, 160 m, 80 m et 40 m. De jour, plutôt les bandes "
            "hautes.",
            "Un flux solaire au-dessus de 100 annonce de bonnes conditions "
            "sur les bandes hautes.",
        ],
    },
    'bodenwelle': {
        'niveau': 'E', 'duree': 6,
        'titre': "L'onde de sol",
        'objectif': "Savoir quand l'onde de sol porte loin.",
        'etapes': ['Elle suit la courbure de la Terre',
                   'La portée selon la bande'],
        'couper': ["Ce mode de propagation est donc"],
        'remplacer': [
            ["Nous avons déjà fait connaissance avec différents modes de "
             "propagation :", "On distingue trois façons d'aller de "
             "l'émetteur au récepteur :\n"],
            ["(p. ex. en visibilité directe)", "(par exemple en visibilité "
             "directe)"],
            ["plusieurs centaines de kilomètres — chaque émetteur que l'on y "
             "entend de jour est", "plusieurs centaines de kilomètres : "
             "chaque émetteur que l'on y entend de jour est"],
            ["basses, p. ex. sur", "basses, par exemple sur"],
            ["[question:EH211]", "[question:EH211]\n\n[question:T1-015]"],
        ],
        'corriges': {
            'EH212': "Deux points à vérifier : elle porte au-delà de "
                     "l'horizon, et les fréquences élevées sont plus "
                     "affaiblies.",
            'EH211': "De jour, la région D absorbe l'onde d'espace sur 160 m. "
                     "Il ne reste que l'onde de sol.",
        },
        'figures': {
            '866': "Portée de l'onde de sol : ondes longues environ 1 000 km, "
                   "ondes moyennes et 160 m environ 200 km, 80 m environ "
                   "100 km, 10 m environ 20 km.",
        },
        'essentiel': [
            "L'onde de sol suit la courbure de la Terre.",
            "Plus la fréquence est basse, plus elle porte loin.",
        ],
    },
    'sprungdistanz_1': {
        'niveau': 'E', 'duree': 5,
        'titre': 'Le saut',
        'objectif': "Savoir de quoi dépend la longueur d'un saut.",
        'etapes': ['Un aller-retour vers l\'ionosphère'],
        'retirer': [["<indepth>\n[include", "[question:EH208]", ""]],
        'remplacer': [
            ["Un *saut* (ou en anglais *hop*)", "Un *saut*, ou *bond* (en "
             "anglais « hop »),"],
            ["[question:EH208]", "[question:EH208]\n\n[question:T1-012]"],
        ],
        'corriges': {
            'EH208': "C'est de la géométrie : un angle rasant donne un long "
                     "saut. La puissance et le gain n'y changent rien.",
        },
        'figures': {},
        'essentiel': [
            "Un saut va du sol à l'ionosphère et revient au sol.",
            "Angle rasant et région haute : saut long.",
        ],
    },
    'sprungdistanz_2': {
        'niveau': 'A', 'duree': 9,
        'titre': 'La longueur des sauts',
        'objectif': "Retenir les distances maximales et ce qui les fait "
                    "varier.",
        'etapes': ["L'angle de rayonnement", 'Un exemple sur 40 m',
                   'Le jour, la nuit, les saisons', 'La fréquence'],
        'retirer': [
            ["Comme nous l'avons déjà appris dans la classe E, la distance",
             "L'angle de rayonnement d'un dipôle", "La distance de saut "
             "dépend de l'angle de rayonnement. "],
        ],
        'remplacer': [
            ["d'autres facteurs supplémentaires — comme l'altitude",
             "d'autres facteurs, comme l'altitude"],
            ["ses propriétés de réfraction spécifiques. Important",
             "ses propriétés de réfraction. Important"],
        ],
        'corriges': {
            'AH213': "La région F2 est la plus haute : 4 000 km. Pour la "
                     "région E, c'est environ la moitié.",
            'AH212': "Une puissance plus forte rend le signal plus fort, mais "
                     "il suit le même chemin.",
        },
        'figures': {
            '872': "Distance de saut par la région F2 : 4 000 km pour un "
                   "angle de 0°, 2 300 km environ à 10°, 1 000 km à 30°, zéro "
                   "à 90°.",
            '994': "Trajets sur 40 m pour des angles de 10° à 80°. Plus "
                   "l'angle est petit, plus l'onde retombe loin, jusqu'à "
                   "1 000 km environ.",
            '996': "Trajets sur 80 m à 45°. De nuit, l'onde monte à près de "
                   "300 km et retombe à environ 600 km. De jour, elle est "
                   "renvoyée vers 100 km et s'éteint.",
            '995': "Trajets à 45° en hiver, de jour. Sur 3,5 MHz, l'onde "
                   "retombe à 300 km, sur 7 MHz à 400 km, sur 14 MHz à "
                   "600 km environ.",
        },
        'essentiel': [
            "Un saut au plus : environ 4 000 km par la région F2, 2 000 km par "
            "la région E.",
            "Une antenne haute rayonne plus près de l'horizon.",
            "La puissance ne change pas la distance de saut.",
        ],
    },
    'tote_zone_1': {
        'niveau': 'E', 'duree': 6,
        'titre': 'La zone de silence',
        'objectif': "Comprendre pourquoi une station proche peut rester "
                    "inaudible.",
        'etapes': ["Trop loin et trop près", "Un anneau autour de l'émetteur"],
        'retirer': [
            ["En classe N, nous avons déjà", "[picture:741",
             "Sur les bandes d'ondes courtes, on n'entend souvent qu'une "
             "seule des deux stations d'une liaison. L'autre se trouve dans "
             "la *zone de silence*. On peut alors croire, à tort, que la "
             "fréquence est libre.\n\n"],
            [", que nous n'aborderons qu'en classe A", "Pour comprendre",
             ". "],
        ],
        'remplacer': [
            ["Simulation d'un émetteur de 100 W sur la bande des 20 m en "
             "Allemagne, août 2025, 07 h 00 UTC", "Simulation d'un émetteur "
             "de 100 W sur la bande des 20 m, placé en Allemagne, en août "
             "2025 à 7 h UTC. L'échelle donne le rapport signal sur bruit en "
             "décibels"],
            ["[question:EH201]", "[question:EH201]\n\n[question:T1-006]"],
        ],
        'corriges': {
            'EH201': "L'onde de sol s'est déjà éteinte, et l'onde d'espace "
                     "passe au-dessus.",
        },
        'figures': {
            '741': "L'onde de sol s'arrête près de l'émetteur. L'onde "
                   "d'espace ne touche le sol que beaucoup plus loin. Entre "
                   "les deux, la zone de silence.",
            '992': "Carte de l'Europe et de l'Atlantique. Un anneau rouge "
                   "entoure l'émetteur. Au milieu de l'anneau, une zone bleue "
                   "sans réception.",
        },
        'essentiel': [
            "La zone de silence est trop loin pour l'onde de sol et trop près "
            "pour l'onde d'espace.",
            "Une fréquence silencieuse n'est pas forcément libre : demandez "
            "avant d'émettre.",
        ],
    },
    'tote_zone_2': {
        'niveau': 'A', 'duree': 6,
        'titre': "L'étendue de la zone de silence",
        'objectif': "Savoir quand la zone de silence s'agrandit.",
        'etapes': ["La fréquence et l'angle", 'Une fréquence faussement '
                   'libre'],
        'couper': ["Justement sur les bandes hautes"],
        'retirer': [
            ["Dans les classes N et E", "- Plus la fréquence", "Deux règles "
             "sont à retenir :\n\n"],
        ],
        'remplacer': [
            [" : figure [ref:a_tote_zone_1]", " (première figure) ;"],
            [" : figure [ref:a_tote_zone_2]", " (seconde figure)."],
            ["Justement sur les bandes hautes, elle mène vite à la situation "
             "où l'on croit à tort qu'une fréquence est inoccupée, parce que "
             "l'on ne peut recevoir qu'une seule station du QSO qui s'y "
             "déroule.", "Justement sur les bandes hautes, on croit vite à "
             "tort qu'une fréquence est inoccupée, parce que l'on ne reçoit "
             "qu'une seule des stations en liaison, ou aucune."],
        ],
        'corriges': {
            'AH215': "60 km, c'est trop loin pour l'onde de sol sur 20 m, et "
                     "trop près pour l'onde d'espace. La station A, à "
                     "1 500 km, reçoit l'onde d'espace.",
        },
        'figures': {
            '995': "Trajets à 45° en hiver, de jour. Sur 3,5 MHz, l'onde "
                   "retombe à 300 km, sur 7 MHz à 400 km, sur 14 MHz à "
                   "600 km environ.",
            '994': "Trajets sur 40 m pour des angles de 10° à 80°. Plus "
                   "l'angle est petit, plus l'onde retombe loin.",
        },
        'essentiel': [
            "Fréquence plus élevée : zone de silence plus grande.",
            "Rayonnement plus rasant : zone de silence plus grande.",
        ],
    },
    'muf_luf_1': {
        'niveau': 'E', 'duree': 9,
        'titre': 'La MUF et la LUF',
        'objectif': "Savoir entre quelles limites choisir une fréquence.",
        'etapes': ['La fréquence la plus élevée', "L'effet du Soleil",
                   'La fréquence la plus basse', 'Quand plus rien ne passe'],
        'couper': ["La MUF dépend de la densité",
                   'Vers le bas, la limite est',
                   "En particulier lors d'une activité"],
        'retirer': [
            ["Les relations exactes de la MUF", "plus l'ionisation de "
             "l'ionosphère", "À retenir : "],
            ["Nous avons déjà fait connaissance avec la région D",
             "Vers le bas, c'est donc", ""],
            ["La figure [ref:e_muf_luf] montre aussi une prévision",
             "", "Sur la figure de l'étape 2, c'est le cas le matin, entre "
             "7 h et 11 h environ : la courbe bleue de la LUF passe alors "
             "au-dessus de la courbe rouge de la MUF.\n"],
        ],
        'remplacer': [
            ['La figure [ref:e_muf_luf2] montre un autre exemple',
             'La seconde figure montre un autre exemple'],
            ["*MUF* (*maximum usable frequency*)", "*MUF* (« maximum usable "
             "frequency »)"],
            ["[question:EH204]", "[question:EH204]\n\n[question:T1-001]"],
            ["[question:EH206]", "[question:EH206]\n\n[question:T1-011]"],
            ["Vers le bas, c'est donc la LUF qui constitue la limite. Elle "
             "est déterminée", "Vers le bas, la limite est la *LUF* "
             "(« lowest usable frequency »), la fréquence utilisable la plus "
             "basse. Au-dessous, l'atténuation est trop forte. La LUF est "
             "déterminée"],
            ["une MUF d'env. $\\qty{7,5}{\\mega\\hertz}$", "une MUF "
             "d'environ 7,5 MHz"],
            ["un angle de rayonnement de $\\qty{45}{\\degree}$]",
             "un angle de rayonnement de 45°]"],
        ],
        'corriges': {
            'EH204': "MUF : la fréquence maximale utilisable.",
            'EH207': "Plus d'électrons libres : l'ionosphère renvoie des "
                     "fréquences plus élevées.",
            'EH206': "Plus d'ionisation, MUF plus élevée.",
            'EH209': "C'est l'absorption dans la région D qui fixe la limite "
                     "basse.",
        },
        'figures': {
            '991': "MUF en rouge et LUF en bleu sur 24 heures. La MUF monte "
                   "jusqu'à 32 MHz environ vers 17 h. Entre 7 h et 11 h, la "
                   "LUF est au-dessus de la MUF.",
            '997': "Trajets à 45°. Sur 3,5 MHz et 7 MHz, l'onde revient au "
                   "sol. Sur 8 MHz, 10 MHz et 14 MHz, elle traverse "
                   "l'ionosphère.",
        },
        'essentiel': [
            "MUF : la fréquence la plus élevée encore renvoyée vers le "
            "correspondant.",
            "LUF : la plus basse encore utilisable, à cause de la région D.",
            "Plus d'ionisation dans la région F2 : MUF plus élevée.",
            "LUF au-dessus de la MUF : pas de liaison par l'onde d'espace.",
        ],
    },
    'muf_luf_2': {
        'niveau': 'A', 'duree': 13,
        'titre': "Calculer la MUF",
        'objectif': "Passer de la fréquence critique à la MUF.",
        'etapes': ["MUF et angle", 'La fréquence critique',
                   'De la fréquence critique à la MUF',
                   'La fréquence optimale', 'La LUF'],
        'couper': ["La LUF est déterminée par la région D"],
        'retirer': [
            ["La *MUF* (*maximum usable frequency*)", "[question:AH206]",
             "La *MUF* est la fréquence la plus élevée que l'ionosphère "
             "renvoie encore vers le correspondant. Elle dépend de la densité "
             "des électrons libres, et aussi de l'angle de rayonnement.\n\n"],
            ["Comme nous le savons aussi déjà", "Plus l'onde frappe", ""],
            [" Nous allons examiner cette relation plus précisément",
             "\n\n[picture:998", ""],
            ["Dans la classe E, nous avons déjà fait connaissance",
             "La région D *atténue*", "La LUF est déterminée par la région D. "
             "C'est la fréquence utilisable la plus basse : au-dessous, "
             "l'atténuation est trop forte. "],
        ],
        'remplacer': [
            ["(p. ex. $\\qty{60}{\\degree}$)", "(par exemple "
             "$\\qty{60}{\\degree}$)"],
            ["(p. ex. $\\qty{30}{\\degree}$)", "(par exemple "
             "$\\qty{30}{\\degree}$)"],
            ["on a $f_\\text{c} = MUF$.", "la MUF est égale à $f_\\text{c}$."],
            ["donc p. ex. $f_\\text{oF2}$", "par exemple $f_\\text{oF2}$"],
            ["[picture:999:e_muf_fof2:MUF et $f_\\text{c}$ le 08.09.2025]",
             "[picture:999:e_muf_fof2:MUF et fréquence critique le "
             "8 septembre 2025]"],
            ["le 08.09.2025, mesurée avec l'ionosonde de Juliusruh. MUF "
             "$\\qty{3000}{\\kilo\\meter}$", "le 8 septembre 2025, mesurée "
             "avec la station de Juliusruh, en Allemagne. « MUF 3 000 km »"],
            ["[question:AH205]", "[question:AH205]\n\n[question:T1-002]"],
            ["à l'aide de la formule suivante du recueil de formules (valable "
             "pour", "à l'aide de la formule suivante (valable pour"],
            ["$MUF \\approx \\frac{f_\\text{c}}{sin(\\alpha)}$",
             "$\\textrm{MUF} \\approx \\frac{f_\\text{c}}{\\sin(\\alpha)}$"],
            ["désigne l'angle de rayonnement (cf. figure [ref:e_muf_winkel])",
             "désigne l'angle de rayonnement"],
            ["que la fréquence critique — et ce d'autant plus",
             "que la fréquence critique, et ce d'autant plus"],
            ["la notion de *FOT* (*frequency of optimal transmission*, "
             "fréquence optimale de transmission)", "la notion de *FOT*, la "
             "fréquence optimale de transmission"],
            [" Nous trouvons cette relation dans le recueil de formules sous "
             "la forme ", " La formule est :\n"],
            ["$f_\\text{OPT} = MUF \\cdot 0,85$",
             "$f_\\textrm{opt} = \\textrm{MUF} \\cdot 0{,}85$"],
            ["Avec ces informations, nous pouvons maintenant résoudre "
             "l'exercice suivant ; une calculatrice y est utile.",
             "Exemple : la fréquence critique est de 5 MHz et l'angle de "
             "60°. Le sinus de 60° vaut environ 0,87. La MUF est de "
             "5 / 0,87 ≈ 5,8 MHz et la fréquence optimale de "
             "5,8 × 0,85 ≈ 4,9 MHz."],
        ],
        'corriges': {
            'AH206': "MUF : la fréquence la plus élevée utilisable. La "
                     "fréquence critique ne vaut que pour la verticale.",
            'AH207': "Le M de MUF veut dire « maximum ».",
            'AH204': "Critique : rayonnement vertical, fréquence la plus "
                     "élevée encore renvoyée.",
            'AH205': "La fréquence critique vaut pour la verticale, soit 90°. "
                     "À 45°, la limite serait plus élevée : environ 17 MHz.",
            'AH208': "On divise par un sinus, toujours inférieur à 1 : la MUF "
                     "est plus élevée que la fréquence critique. Plus l'angle "
                     "est bas, plus elle monte.",
            'AH209': "sin 45° ≈ 0,71. MUF : 3 / 0,71 ≈ 4,2 MHz. Fréquence "
                     "optimale : 4,2 × 0,85 ≈ 3,6 MHz.",
            'AH210': "Le L de LUF veut dire « lowest » : la plus basse.",
            'AH211': "Au-dessous de 6 MHz, l'atténuation est trop forte pour "
                     "l'onde d'espace.",
        },
        'figures': {
            '998': "Trajets sur 7 MHz. À 30°, l'onde retombe vers 1 050 km. À "
                   "45°, vers 800 km. À 60°, elle traverse l'ionosphère.",
            '870': "Une onde renvoyée par l'ionosphère, avec l'angle de "
                   "rayonnement alpha au sol et l'angle phi dans la couche. "
                   "Une onde plus verticale traverse. La fréquence critique fc "
                   "est marquée à la verticale.",
            '999': "Sur 24 heures, la fréquence critique va de 3 à 8 MHz et la "
                   "MUF pour 3 000 km de 8 à 27 MHz environ.",
        },
        'essentiel': [
            "Fréquence critique : la plus élevée renvoyée à la verticale.",
            "MUF ≈ fréquence critique / sin α.",
            "Fréquence optimale = 0,85 × MUF.",
            "Fréquence deux fois plus basse : quatre fois plus "
            "d'atténuation dans la région D.",
        ],
    },
    'moegel_dellinger_effekt': {
        'niveau': 'E', 'duree': 8,
        'titre': "L'effet Mögel-Dellinger",
        'objectif': "Savoir ce qu'une éruption solaire fait aux ondes "
                    "courtes.",
        'etapes': ['Trop de rayonnement', 'Un silence soudain',
                   "L'éruption du 3 octobre 2024"],
        'couper': ["L'effet survient brutalement"],
        'retirer': [
            ["Le 3 octobre 2024, plus de 20 stations",
             "L'intense rayonnement libéré", "---\n\nLe 3 octobre 2024, vers "
             "12 h 19 UTC, s'est produite une éruption solaire "
             "exceptionnellement puissante, de classe X9.0. "],
            [" Les conséquences furent si graves", "La figure "
             "[ref:e_dellinger] montre", "\n\n"],
            ["\n[question:EH214]\n[question:EH215]", "", "\n"],
        ],
        'remplacer': [
            [' — de puissantes éruptions de rayonnement — ',
             ' (de puissantes éruptions de rayonnement) '],
            ["En principe, une bonne chose : ce sont", "En principe, c'est "
             "une bonne chose : ce sont"],
            ["des électrons libres — la condition même pour que la "
             "propagation des ondes courtes soit possible.", "des électrons "
             "libres, sans lesquels les ondes courtes ne se propageraient "
             "pas aussi loin."],
            ["tout doucement, du bruit.", "tout doucement, du bruit.\n\n"
             "[question:EH214]\n\n[question:EH215]"],
            ["montre le centre de l'éruption solaire sur la surface terrestre "
             "à 12 h 19. La\nfigure", "montre où l'effet était le plus fort "
             "sur la Terre. La seconde figure"],
            ["Fréquence la plus élevée touchée par une absorption de "
             "$\\qty{1}{\\dB}$ le 03.10.2024 à 12 h 19. Cela indique où "
             "l'effet Mögel-Dellinger agit le plus fortement. Source NOAA",
             "Fréquence la plus élevée absorbée d'au moins 1 dB, en MHz, le "
             "3 octobre 2024 à 12 h 19 UTC. Source : NOAA"],
            ["Atténuation due à l'effet Mögel-Dellinger le 03.10.2024 à "
             "12 h 19. Source NOAA", "Atténuation au cours de la journée du "
             "3 octobre 2024. Source : NOAA"],
        ],
        'corriges': {
            'EH214': "Éruption solaire, région D trop ionisée, silence sur les "
                     "ondes courtes : c'est l'effet Mögel-Dellinger.",
            'EH215': "L'onde d'espace est absorbée pendant quelques minutes à "
                     "quelques heures.",
        },
        'figures': {
            '1011': "Carte du monde. Une grande tache rouge couvre l'Afrique "
                    "et l'Atlantique, sur la face éclairée de la Terre. La "
                    "face de nuit reste bleue.",
            '1010': "Atténuation sur 24 heures. Un peu après 12 h, elle bondit "
                    "à plus de 20 dB sur 3,6 MHz, à 8 dB environ sur 7,1 MHz "
                    "et à moins de 3 dB sur 14,15 MHz.",
        },
        'essentiel': [
            "Une forte éruption solaire ionise trop la région D.",
            "L'onde d'espace est absorbée sur la face éclairée de la Terre.",
            "L'effet arrive d'un coup et disparaît lentement.",
        ],
    },
    'greyline': {
        'niveau': 'E', 'duree': 4,
        'titre': 'La greyline',
        'objectif': "Savoir pourquoi le crépuscule est un bon moment.",
        'etapes': ['La limite entre le jour et la nuit'],
        'retirer': [["[include:greyline]", "", ""]],
        'remplacer': [
            ["Ainsi — particulièrement à la période des équinoxes — des "
             "liaisons", "Ainsi, particulièrement à la période des "
             "équinoxes, des liaisons"],
        ],
        'corriges': {
            'EH213': "« Grey line » veut dire « ligne grise » : la zone du "
                     "crépuscule.",
        },
        'figures': {},
        'essentiel': [
            "Greyline : la zone du crépuscule, au lever et au coucher du "
            "Soleil.",
            "La région D y est faible et la région F encore active : les "
            "bandes basses portent très loin.",
        ],
    },
    'fading': {
        'niveau': 'E', 'duree': 5,
        'titre': "L'évanouissement (fading)",
        'objectif': "Comprendre pourquoi un signal monte et descend.",
        'etapes': ['Deux ondes qui se superposent', 'Le fading'],
        'couper': ["De telles superpositions sont appelées"],
        'retirer': [["<indepth>\n[include", "De telles superpositions", ""]],
        'remplacer': [
            ["[question:EH202]", "[question:EH202]\n\n[question:T1-007]"],
        ],
        'corriges': {
            'EH203': "Fading veut dire évanouissement. Le backscatter est un "
                     "retour en arrière de l'onde.",
            'EH202': "Les deux ondes s'ajoutent ou se contrarient, et cela "
                     "change sans cesse.",
        },
        'figures': {},
        'essentiel': [
            "Deux ondes en phase se renforcent, deux ondes en opposition "
            "s'annulent.",
            "Le fading vient d'ondes arrivées par des chemins différents.",
            "QSB : « la force de vos signaux varie ».",
        ],
    },
    'mehrwegeausbreitung': {
        'niveau': 'A', 'duree': 6,
        'titre': 'Les trajets multiples',
        'objectif': "Savoir d'où viennent les interférences.",
        'etapes': ['Plusieurs chemins', 'Les interférences'],
        'retirer': [
            ["Dans la classe E, nous avons déjà", "Lorsqu'un signal radio "
             "parvient", ""],
            ["[include:applet_interferenz]", "Lorsque l'un des milieux", ""],
        ],
        'remplacer': [
            ["soit affaibli — dans le cas extrême, jusqu'à l'extinction",
             "soit affaibli, dans le cas extrême jusqu'à l'extinction"],
            ["*propagation par trajets multiples* (Mehrwegeausbreitung)",
             "*propagation par trajets multiples*"],
            ["(p. ex. bâtiments, avions, topographie) "
             "[ref:a_mehrwegeausbreitung_reflexion]", "(bâtiments, avions, "
             "relief), comme sur la figure "
             "[ref:a_mehrwegeausbreitung_reflexion]"],
            ["C'est ce qu'on appelle en langage technique *interférence*.",
             "C'est ce qu'on appelle une *interférence*."],
            ["(p. ex. lors du trafic", "(par exemple lors du trafic"],
        ],
        'corriges': {
            'AH222': "Deux ondes de même fréquence qui se superposent : ce "
                     "sont des interférences. La fréquence ne change pas.",
        },
        'figures': {
            '1064': "L'onde atteint le récepteur par deux chemins : en ligne "
                    "droite, et après une réflexion au sol qui tourne sa "
                    "phase de 180°.",
        },
        'essentiel': [
            "Une onde peut arriver par plusieurs chemins à la fois.",
            "Selon leur phase, les signaux se renforcent ou s'annulent.",
        ],
    },
    'langer_kurzer_weg_1': {
        'niveau': 'E', 'duree': 5,
        'titre': 'Chemin court, chemin long',
        'objectif': "Savoir qu'on peut joindre une station par l'autre côté "
                    "de la Terre.",
        'etapes': ['Deux directions possibles', 'Le court et le long'],
        'couper': ["L'un des deux chemins est"],
        'retirer': [
            ["La liaison radio ne passe alors pas", "[question:EH216]",
             "Par le chemin long, l'antenne vise à l'opposé du chemin le plus "
             "court.\n\n"],
            [" En classe A, nous examinerons", "\n\n[picture:873", ""],
        ],
        'remplacer': [
            ["Il est toutefois tout à fait possible — selon les conditions de "
             "propagation, l'heure de la journée et la fréquence utilisée — "
             "d'atteindre", "Selon les conditions de propagation, l'heure de "
             "la journée et la fréquence utilisée, il est toutefois possible "
             "d'atteindre"],
            ["[question:EH217]", "Dans la question suivante, « VK » est le "
             "préfixe des indicatifs australiens.\n\n[question:EH217]"],
        ],
        'corriges': {
            'EH216': "Le chemin long part à l'opposé du chemin le plus "
                     "court.",
            'EH217': "VK, c'est l'Australie. Le chemin court passe par "
                     "l'Asie, le chemin long par l'Amérique du Sud.",
        },
        'figures': {
            '873': "La Terre entourée de l'ionosphère. Entre TX et RX, le "
                   "trajet court compte trois sauts et le trajet long en "
                   "compte beaucoup plus.",
        },
        'essentiel': [
            "Deux chemins relient toujours deux stations : le court et le "
            "long.",
            "Le chemin long part dans la direction opposée.",
        ],
    },
    'langer_kurzer_weg_2': {
        'niveau': 'A', 'duree': 7,
        'titre': "Orienter une antenne directive",
        'objectif': "Lire une carte centrée sur sa station.",
        'etapes': ['Le grand cercle', 'La carte des directions',
                   "Un exemple : l'Australie"],
        'couper': ['De Paris à Sydney'],
        'retirer': [
            ["Dans la classe E, nous avons déjà", "Une liaison rectiligne",
             ""],
            ["Pour les antennes directives (en anglais beams)",
             "Il s'agit d'une projection azimutale", "Pour les antennes "
             "directives, il existe des cartes centrées sur la station, qui "
             "montrent la direction de chaque point du globe. "],
            ["Comme le montre la figure [ref:a_beam_karte], la distance de",
             "", "De Paris à Sydney, le chemin court passe par l'Asie. Il "
             "mesure environ 17 000 km, avec un azimut d'environ 69°. Par le "
             "chemin long, on ajoute 180° et l'on oriente l'antenne à 249°. "
             "Le signal parcourt alors environ 23 000 km, en passant par "
             "l'Amérique du Sud et le Pacifique Sud.\n\n"
             "<tip>\nRetenez les directions approximatives des continents. "
             "Depuis Paris : New York vers 290°, Tokyo vers 35°, Rio de "
             "Janeiro vers 220°.\n</tip>\n"],
        ],
        'remplacer': [
            ['qui fait une fois le tour complet du globe',
             "qui passe par l'autre côté du globe"],
            ['se voit sur la figure [ref:a_beam_karte_sydney],',
             'se voit sur la seconde carte,'],
            ["diffèrent donc exactement de $\\qty{180}{\\degree}$. La figure "
             "[ref:a_langer_kurzer_weg] montre le grand cercle sur le globe "
             "terrestre — en bleu", "diffèrent donc exactement de "
             "$\\qty{180}{\\degree}$. La figure [ref:a_langer_kurzer_weg] "
             "montre le grand cercle sur le globe terrestre : en bleu"],
            ["[question:AH216]", "Dans la question suivante, « PY » est le "
             "préfixe des indicatifs brésiliens.\n\n[question:AH216]"],
            ["montre une telle carte beam avec Berlin comme emplacement de la "
             "station radioamateur. Que", "montre une telle carte, centrée "
             "sur Paris. Que"],
            ["qui représente une carte beam pour Sydney en Australie",
             "centrée sur Sydney, en Australie"],
            ["Carte beam avec Berlin comme emplacement de la station "
             "radioamateur", "Carte centrée sur Paris"],
            ["Carte beam avec Sydney comme emplacement de la station "
             "radioamateur", "Carte centrée sur Sydney"],
        ],
        'corriges': {
            'AH216': "L'antenne visait à 180° de la direction la plus courte "
                     "vers le Brésil : c'est le chemin long.",
        },
        'figures': {
            '867': "Un globe avec deux points. En bleu, le trajet court entre "
                   "eux. En rouge, le trajet long, par l'autre côté du globe.",
            '1000': "Carte du monde ronde, centrée sur Paris et graduée de 0° "
                    "à 360°. Une flèche verte va vers Sydney par l'est, une "
                    "flèche orange part à l'opposé.",
            '1001': "Carte du monde ronde, centrée sur Sydney. Paris y est "
                    "vers 312°, près du bord.",
        },
        'essentiel': [
            "Le chemin le plus court sur une sphère suit un grand cercle.",
            "Azimut du chemin long = azimut du chemin court + 180°.",
            "Une carte des directions n'est juste que pour la station au "
            "centre.",
        ],
    },
    'troposphaere': {
        'niveau': 'N', 'duree': 5,
        'titre': "L'inversion de température",
        'objectif': "Savoir comment la météo allonge la portée en VHF.",
        'etapes': ['La couche de la météo', 'Des liaisons de 1 000 km'],
        'couper': ["Les portées exceptionnelles qui en résultent"],
        'remplacer': [
            ["Situation d'inversion — des couches",
             "Situation d'inversion : des couches"],
            ["jusqu'à environ $\\qty{15}{\\kilo\\meter}$ d'altitude",
             "jusqu'à une altitude de 10 km à 15 km environ"],
            ["[question:NH304]", "[question:NH304]\n\n[question:T1-009]"],
        ],
        'corriges': {
            'NH304': "La troposphère est la couche de la météo. Une inversion "
                     "de température y renvoie les ondes VHF.",
        },
        'figures': {
            '734': "Au-dessus d'une ville, une couche d'air froid, puis une "
                   "couche d'air chaud, puis de l'air très froid.",
        },
        'essentiel': [
            "Troposphère : la couche la plus basse, celle de la météo.",
            "Inversion : de l'air chaud au-dessus de l'air froid.",
            "En VHF, elle permet des liaisons de 800 km à plus de 1 000 km.",
        ],
    },
    'troposphaere_2': {
        'niveau': 'E', 'duree': 4,
        'titre': "Au-delà de l'horizon par la troposphère",
        'objectif': "Reconnaître la propagation troposphérique dans une "
                    "question.",
        'etapes': ['Diffraction, réflexion et diffusion'],
        'retirer': [
            ["En classe N, nous avons déjà", "la troposphère est la couche",
             "Rappel : "],
            [" Pour la classe E, ce sujet", "\n\n[question:EH301]", ""],
        ],
        'corriges': {
            'EH301': "« Tropo » n'a rien à voir avec les tropiques ici. La "
                     "couche E sporadique et les aurores sont bien plus haut.",
            'EH302': "Dans la troposphère, ce sont les écarts de température "
                     "et de densité qui comptent. La région D est bien plus "
                     "haut.",
            'EH303': "En VHF, l'ionosphère renvoie rarement les ondes. La "
                     "troposphère sert bien plus souvent.",
        },
        'figures': {},
        'essentiel': [
            "Diffraction, réflexion et diffusion dans la troposphère portent "
            "la VHF au-delà de l'horizon.",
            "C'est le chemin le plus courant pour les grandes distances en "
            "VHF.",
        ],
    },
    'troposphaere_3': {
        'niveau': 'A', 'duree': 4,
        'titre': 'Les conduits troposphériques',
        'objectif': "Comprendre le « duct », un guide d'ondes naturel.",
        'etapes': ["Un guide d'ondes naturel"],
        'retirer': [
            ["Comme nous l'avons déjà appris", "Aux transitions entre", "En "
             "VHF, une inversion de température allonge la portée. "],
            ["Un autre phénomène dans ce contexte", "Dans ce mode de "
             "propagation", "Il se forme parfois un véritable canal entre "
             "deux couches. On l'appelle *conduit*, ou « duct » en anglais. "],
        ],
        'corriges': {
            'AH309': "« Duct » : l'onde est guidée entre deux couches "
                     "d'inversion.",
        },
        'figures': {
            '987': "L'onde monte de l'émetteur, rebondit plusieurs fois entre "
                   "deux couches d'inversion, puis redescend vers le "
                   "récepteur.",
        },
        'essentiel': [
            "Entre deux couches d'air, l'onde peut être guidée comme dans un "
            "tube.",
            "Les distances dépassent alors nettement 1 000 km.",
        ],
    },
    'sporadic_e_1': {
        'niveau': 'N', 'duree': 4,
        'titre': 'La couche E sporadique',
        'objectif': "Connaître ce phénomène d'été en VHF.",
        'etapes': ['Des nuages très ionisés'],
        'remplacer': [
            ["les *conditions Sporadic-E*", "la *couche E sporadique*, en "
             "anglais *Sporadic-E*"],
            ["(donc « sporadiques »)", "(d'où le mot « sporadique »)"],
            ["[question:NH305]", "[question:NH305]\n\n[question:T1-008]"],
        ],
        'corriges': {
            'NH306': "Des zones très ionisées apparaissent en été vers 100 km "
                     "d'altitude, dans la région E.",
            'NH305': "Avec un saut par la région E, on atteint 1 000 km à "
                     "2 000 km.",
        },
        'figures': {
            '733': "Un signal VHF est renvoyé vers le sol par une petite zone "
                   "Sporadic-E de la région E. À côté de cette zone, les "
                   "signaux traversent et partent dans l'espace.",
        },
        'essentiel': [
            "Vers 100 km d'altitude, de petites zones très ionisées renvoient "
            "la VHF.",
            "C'est fréquent en été, mais imprévisible.",
            "Portée : 1 000 km à 2 000 km.",
        ],
    },
    'sporadic_e_2': {
        'niveau': 'E', 'duree': 4,
        'titre': 'Les sauts courts',
        'objectif': "Savoir ce que veut dire « short skip ».",
        'etapes': ['Une région plus basse, des sauts plus courts'],
        'retirer': [
            ["En classe N, nous avons déjà", "comme la réfraction lors du",
             ""],
        ],
        'remplacer': [
            ["comme la réfraction lors du", "Comme la réfraction lors du"],
            ["conditions *Short Skip* (de l'anglais *short skip* = « saut "
             "court »)", "conditions de *short skip*, « saut court » en "
             "anglais"],
        ],
        'corriges': {
            'EH218': "Des sauts très courts sur 10 m : c'est la couche E "
                     "sporadique.",
            'EH304': "Trois points : zones limitées, forte ionisation, région "
                     "E. Les traînées de météores sont un autre phénomène.",
        },
        'figures': {},
        'essentiel': [
            "Un saut par la région E fait au plus 2 200 km environ.",
            "La zone de silence est plus petite : des stations proches "
            "deviennent audibles sur 10 m.",
        ],
    },
    'sporadic_e_3': {
        'niveau': 'A', 'duree': 5,
        'titre': 'Sporadic-E sur les bandes hautes',
        'objectif': "Connaître l'effet de la couche E sporadique sur les "
                    "ondes courtes.",
        'etapes': ['Du haut des ondes courtes aux 2 m',
                   'Un obstacle devant la région F'],
        'couper': ["Plus la fréquence est élevée, plus"],
        'remplacer': [
            ["Dans les classes N et E, nous avons déjà appris que les "
             "liaisons", "Les liaisons"],
        ],
        'corriges': {
            'AH301': "La couche E sporadique se compose de zones très "
                     "ionisées. L'inversion est un phénomène de la "
                     "troposphère.",
            'AH214': "Par la région E, un saut fait au plus 2 200 km environ. "
                     "Par la région F2, 4 000 km.",
            'AH220': "L'onde est renvoyée plus tôt, dès la région E : elle "
                     "retombe plus près.",
        },
        'figures': {
            '733': "Un signal VHF est renvoyé vers le sol par une petite zone "
                   "Sporadic-E de la région E. À côté de cette zone, les "
                   "signaux partent dans l'espace.",
        },
        'essentiel': [
            "La couche E sporadique agit de la bande des 10 m à celle des "
            "2 m.",
            "Elle peut empêcher l'onde d'atteindre la région F.",
            "La zone de silence se réduit ou disparaît.",
        ],
    },
    'aurora_1': {
        'niveau': 'E', 'duree': 6,
        'titre': 'Les aurores polaires',
        'objectif': "Reconnaître un signal renvoyé par une aurore.",
        'etapes': ['Des particules venues du Soleil', 'Un signal rauque',
                   'Le report'],
        'retirer': [
            ["\nLa fin d'un QSO Aurora", "---\n\n[question", "\n"],
        ],
        'remplacer': [
            ["Aurore lors du week-end de formation à la radio d'urgence en mai "
             "2024", "Aurore polaire, photographiée en mai 2024"],
            ["raison pour laquelle, dans le rapport de signal RST, on omet "
             "complètement le « T » d'évaluation de la qualité de tonalité et "
             "on donne à la place la lettre « A » pour « Aurora ».",
             "presque comme un souffle.\n\n[question:T1-010]"],
            ["[question:EH305]", "En télégraphie, le report habituel, le RST, "
             "note la lisibilité (R), la force du signal (S) et la tonalité "
             "(T). La tonalité d'un signal d'aurore est trop rauque pour être "
             "notée. On remplace donc le T par la lettre A, comme "
             "« Aurora ».\n\n[question:EH305]"],
        ],
        'corriges': {
            'EH305': "R et S comme d'habitude, puis A à la place de T.",
        },
        'figures': {
            '217': "Lueur rouge dans un ciel étoilé, au-dessus d'une ligne d'arbres noirs.",
        },
        'essentiel': [
            "Des particules chargées du Soleil ionisent la région E près des "
            "pôles.",
            "Les liaisons se font surtout en VHF, sur 6 m et sur 2 m.",
            "La tonalité est rauque : la télégraphie passe mieux que la "
            "parole.",
        ],
    },
    'aurora_2': {
        'niveau': 'A', 'duree': 7,
        'titre': "Trafiquer par une aurore",
        'objectif': "Savoir où pointer l'antenne et quel mode choisir.",
        'etapes': ['Ce qui se passe près des pôles', 'En pratique'],
        'retirer': [
            ["Dans la classe E, nous avons déjà", "* L'aurora se produit",
             "Retenez les points suivants :\n\n"],
            ["\nLa fin d'un QSO aurora", "", "\n"],
        ],
        'remplacer': [
            ["[question:AH305]\n", "[question:AH305]\n\n---\n\nEn Europe, on "
             "pointe l'antenne vers le nord, et non vers la station à "
             "joindre. Les deux stations visent l'aurore. On choisit la "
             "télégraphie, qui reste lisible même avec une tonalité "
             "rauque.\n\n"],
            ["* L'aurora se produit", "* L'aurore se produit"],
            ["* C'est la CW qui convient le mieux pour l'aurora.",
             "* C'est la CW, la télégraphie, qui convient le mieux."],
        ],
        'corriges': {
            'AH302': "Les particules descendent près des pôles, jusque dans "
                     "la région E.",
            'AH303': "Ce sont des particules chargées, éjectées par le "
                     "Soleil. Les taches solaires n'en sont que le signe.",
            'AH304': "L'aurore ionise fortement l'air, et c'est l'air ionisé "
                     "qui renvoie les ondes.",
            'AH305': "Les ondes ont été renvoyées par l'air ionisé d'une "
                     "aurore boréale.",
            'AH306': "Depuis l'Europe, les aurores sont au nord.",
            'AH307': "En CW, il suffit d'entendre s'il y a un signal ou non.",
            'AH308': "Les zones ionisées bougent vite : la tonalité devient "
                     "rauque et flottante.",
        },
        'figures': {},
        'essentiel': [
            "Depuis l'Europe, l'antenne vise le nord.",
            "Le meilleur mode est la CW.",
            "Le signal est flottant et rauque.",
        ],
    },
    'scatter': {
        'niveau': 'A', 'duree': 8,
        'titre': 'Pluie, ionosphère et avions',
        'objectif': "Distinguer trois formes de « scatter ».",
        'etapes': ['Sur la pluie', 'En retour, par l\'ionosphère',
                   'Sur les avions'],
        'couper': ["Sur les ondes courtes, la zone"],
        'retirer': [
            ["[photo:331", "---\n\n", ""],
        ],
        'remplacer': [
            ['par aurora',
             'par aurore'],
            ["Avec le *scatter de pluie* (*rainscatter*), les ondes",
             "« Scatter » veut dire diffusion en anglais. Avec la *diffusion "
             "par la pluie* (« rainscatter »), les ondes"],
            ["(pour qui veut approfondir : physiquement, il s'agit d'une "
             "diffusion de Rayleigh). Comme la taille des gouttes doit ici "
             "correspondre à la longueur d'onde, on obtient",
             "(pour qui veut approfondir : c'est une diffusion de Rayleigh, "
             "car les gouttes sont petites devant la longueur d'onde). Elle "
             "augmente très vite avec la fréquence. On obtient"],
            ["[question:AH311]", "[photo:331:a_regenscatter:Diffusion par la "
             "pluie sur 10 GHz, en juin 2025]\n\n[question:AH311]"],
            ["(*Flatterfading*, évanouissement papillotant)",
             "(*évanouissement papillotant*)"],
        ],
        'corriges': {
            'AH311': "La pluie agit surtout sur les ondes de quelques "
                     "centimètres : bandes de 6 cm et de 3 cm.",
            'AH223': "Les zones de l'ionosphère bougent : le signal varie "
                     "vite et sans régularité.",
            'AH310': "L'avion sert de réflecteur, par hasard, entre deux "
                     "stations.",
        },
        'figures': {
            '331': "Une parabole et un émetteur-récepteur au bord d'un champ. "
                   "L'antenne vise des nuages sombres à l'horizon.",
        },
        'essentiel': [
            "Rainscatter : diffusion par la pluie, surtout sur 6 cm et 3 cm.",
            "Backscatter : retour vers l'émetteur, avec un signal qui varie "
            "très vite.",
            "Aircraft-scatter : réflexion sur un avion, pour une liaison "
            "brève.",
        ],
    },
}
