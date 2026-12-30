"""Leçons du chapitre « Filtres et circuits oscillants ».

Les options sont expliquées en tête de lecons.py.
"""

LECONS = {
    'schwingkreis_1': {
        'niveau': 'E', 'duree': 16,
        'titre': 'Passe-bas et passe-haut',
        'objectif': "Reconnaître un passe-bas et un passe-haut sur un schéma "
                    "et sur une courbe.",
        'etapes': ['Des composants sensibles à la fréquence', 'Le passe-bas',
                   'Le passe-haut', 'Avec une bobine', 'Filtres en pi et en T',
                   'À quoi servent-ils ?'],
        'sans_separateurs': True,
        'retirer': [
            ["À partir de ces composants, on peut construire", "Nous commençons "
             "par la construction",
             "[picture:1019:e_frequenzabhängiger_widerstand:Résistance, "
             "condensateur et bobine : la résistance selon la fréquence]\n\n"
             "À partir de ces composants, on peut construire des filtres. "
             "Un *passe-bas* laisse passer les fréquences basses, un "
             "*passe-haut* les fréquences hautes. La limite s'appelle la "
             "*fréquence de coupure*.\n\n"],
            ["[picture:1019:e_frequenzabhängiger_widerstand:Dépendance",
             "Dans les chapitres consacrés", ""],
            ["Dans les chapitres consacrés", "La figure "
             "[ref:e_frequenzabhängiger_widerstand]",
             "Nous avons déjà vu que le condensateur et la bobine ont une "
             "résistance qui dépend de la fréquence, la *réactance*. "],
            ["[picture:1021:e_widerstaende_tiefpass", "[question:ED208]", ""],
            ["Dans un passe-haut, au contraire", "La réponse en fréquence d'un "
             "passe-haut",
             "Dans un passe-haut, au contraire, les basses fréquences sont "
             "fortement atténuées, tandis que les hautes fréquences traversent "
             "ce filtre presque sans atténuation. On y parvient en échangeant "
             "le condensateur et la résistance, comme sur la figure "
             "[ref:e_widerstaende_hochpass].\n\n"
             "[picture:1025:e_widerstaende_hochpass:Le passe-haut : "
             "condensateur en série, résistance vers la masse]\n\n"
             "[picture:1022:e_hochpass_frequenzgang:Tension de sortie du "
             "passe-haut selon la fréquence]\n\n"],
            ["La réponse en fréquence d'un passe-haut", "Un exemple "
             "d'application d'un passe-haut", ""],
            ["[picture:1025:e_widerstaende_hochpass:Comportement",
             "[question:ED211]", ""],
            ["<tip>\nPour les circuits comportant", "[picture:1023",
             "<tip>\nRegardez le composant placé en série, sur la ligne du "
             "haut. Le symbole du condensateur, avec ses deux fils, ressemble "
             "à un *H* : c'est un passe-*H*aut. Si c'est une résistance ou une "
             "bobine, c'est un passe-bas.\n"],
            ["Les questions suivantes portent sur", "[question:ED210]",
             "On peut utiliser plusieurs composants dépendants de la fréquence "
             "dans un même circuit. La transition au voisinage de la fréquence "
             "de coupure devient alors plus raide. L'astuce du *H* fonctionne "
             "toujours.\n\n"],
            ["Un autre exemple pratique d'enchaînement", "<indepth>\n*Exemple",
             "Un passe-bas placé derrière un émetteur retient ses harmoniques, "
             "dont les fréquences sont plus élevées que celle du signal. Un "
             "passe-haut placé devant un téléviseur retient les signaux "
             "décamétriques, plus bas en fréquence que la télévision.\n\n"
             "[question:T10-027]\n[question:T10-028]\n\n"],
            ["Les filtres mentionnés ci-dessus", "",
             "Ces filtres peuvent être calculés et construits soi-même. Il "
             "existe de nombreux plans et programmes de calcul. Pour les "
             "petites inductances, des bobines à air en fil de cuivre émaillé "
             "de 0,8 mm suffisent. Pour les bandes décamétriques, on bobine du "
             "fil plus fin sur un noyau, dont la valeur $A_L$ permet de "
             "calculer le nombre de spires.\n</indepth>\n"],
        ],
        'remplacer': [
            ["la résistance d'une résistance ohmique est indépendante",
             "la valeur d'une résistance est indépendante"],
            ["Nous commençons par la construction d'un passe-bas sous la forme "
             "d'une *cellule RC*. Le point de départ, à l'étape (1), est",
             "Le passe-bas le plus simple est la *cellule RC*, faite d'une "
             "résistance et d'un condensateur. Le point de départ, à l'étape "
             "(1), est"],
            ["de manière à obtenir la représentation habituelle d'un "
             "passe-bas.", "de manière à obtenir la représentation habituelle "
             "d'un passe-bas.\n\n[picture:1020:e_herleitung_tiefpass:Du "
             "diviseur de tension au passe-bas, en trois étapes]\n\nSur les "
             "schémas, $U_E$ est la tension d'entrée et $U_A$ la tension de "
             "sortie."],
            ["Nous nous rappelons que pour un diviseur de tension, la relation "
             "suivante s'applique : ", "Pour un diviseur de tension :"],
            ["Retenons : un passe-bas n'est d'abord rien d'autre qu'un "
             "diviseur de tension. C'est pourquoi nous pouvons, dans la suite, "
             "le considérer exactement comme tel. La figure "
             "[ref:e_widerstaende_tiefpass] présente à nouveau les courbes de "
             "résistance en fonction de la fréquence. Considérons",
             "[picture:1021:e_widerstaende_tiefpass:Le passe-bas : résistance "
             "en série, condensateur vers la masse]\n\nConsidérons"],
            ["On obtient ainsi la courbe de tension telle qu'elle est montrée "
             "sur la figure [ref:e_tiefpass_frequenzgang]. L'idée centrale du "
             "passe-bas est ainsi expliquée : les",
             "[picture:1024:e_tiefpass_frequenzgang:Tension de sortie du "
             "passe-bas selon la fréquence]\n\nLes"],
            [r"($f_\text{g}$)", "($f_g$)"],
            [r"($\qty{-3}{\dB}$)", "(−3 dB)"],
            ["dans un séparateur d'antenne, par exemple pour éliminer la gamme "
             "des ondes courtes en amont d'un récepteur VHF, afin d'éviter les "
             "perturbations dues au trafic en ondes courtes",
             "en amont d'un récepteur VHF, pour éviter les perturbations dues "
             "au trafic en ondes courtes"],
            [r"\text{L}$ est elle aussi", r"L$ est elle aussi"],
            ["[question:ED208]", "[question:ED208]\n[question:T10-012]"],
            ["[question:ED211]", "[question:ED211]\n[question:T10-013]"],
            ["[question:ED213]", "[question:ED213]\n[question:T10-014]\n"
             "[question:T10-015]"],
            ["*Exemple pratique : le diplexeur.* Les passe-haut et passe-bas "
             "passifs sont aussi utilisés dans les répartiteurs de fréquences. "
             "Dans l'exemple ci-dessous, on voit le circuit d'un diplexeur "
             r"pour $\qty{2}{\meter}$ et $\qty{70}{\centi\meter}$. Celui-ci",
             "Un *diplexeur* réunit un passe-bas et un passe-haut. L'exemple "
             "ci-dessous sépare les bandes des 2 m et des 70 cm. Il"],
            [r"2}{\meter}$/$\qty{70}{\centi\meter}$]", r"2}{\meter}$ et "
             r"$\qty{70}{\centi\meter}$]"],
            ["Exemple de réalisation]", "Un diplexeur réalisé dans un boîtier "
             "en métal, sur fond de courbes de mesure]"],
        ],
        'couper': ["[picture:1021:", "Dans un passe-haut, au contraire",
                   "Les cellules RC simples", "On peut utiliser plusieurs",
                   "Un passe-bas placé derrière"],
        'corriges': {
            'ED208': "Le condensateur envoie les fréquences élevées à la "
                     "masse : il reste les basses.",
            'ED201': "Les fréquences basses, à gauche, passent. Les hautes "
                     "sont affaiblies.",
            'ED211': "Le condensateur est en série : il arrête les fréquences "
                     "basses.",
            'ED202': "Les fréquences hautes, à droite, passent. Les basses "
                     "sont affaiblies.",
            'ED209': "La bobine en série retient les fréquences élevées et le "
                     "condensateur les envoie à la masse.",
            'ED212': "Le condensateur est en série et la bobine relie la "
                     "sortie à la masse : les basses fréquences sont "
                     "arrêtées.",
            'ED210': "Un passe-bas a une résistance ou une bobine en série et "
                     "des condensateurs vers la masse.",
            'ED213': "Un passe-haut a un condensateur en série et des bobines "
                     "vers la masse.",
        },
        'figures': {
            '1019': "Trois courbes selon la fréquence : la résistance reste "
                    "constante, la réactance du condensateur diminue, celle de "
                    "la bobine augmente.",
            '1020': "Un diviseur de deux résistances. R2 est remplacée par un "
                    "condensateur C1, puis le schéma est redessiné.",
            '1021': "Résistance en série et condensateur vers la masse, avec "
                    "la courbe de leur résistance selon la fréquence.",
            '1024': "La tension de sortie est constante aux basses fréquences, "
                    "puis elle chute après la fréquence de coupure fg.",
            '1025': "Condensateur en série et résistance vers la masse, avec "
                    "la courbe de leur résistance selon la fréquence.",
            '1022': "La tension de sortie est nulle aux basses fréquences, "
                    "monte, puis reste constante après la fréquence de "
                    "coupure fg.",
            '1023': "Passe-haut : le condensateur en série forme le H du mot "
                    "« passe-haut ».",
            '939': "Passe-bas en T vers la sortie 2 m : trois bobines en série "
                   "et deux condensateurs à la masse. Passe-haut vers la "
                   "sortie 70 cm : trois condensateurs en série et deux "
                   "bobines à la masse.",
            '171': "Boîtier métallique ouvert avec trois connecteurs coaxiaux "
                   "et des bobines à air en cuivre.",
            '320': "Trois bobines toriques et des condensateurs alignés sur "
                   "une plaque, entre deux connecteurs coaxiaux.",
        },
        'essentiel': [
            'Passe-bas : résistance ou bobine en série, condensateur vers la '
            'masse.',
            'Passe-haut : condensateur en série, résistance ou bobine vers la '
            'masse.',
            'À la fréquence de coupure, la puissance est divisée par 2 '
            '(−3 dB) et la tension vaut environ 70 %.',
        ],
    },
    'schwingkreis_1b': {
        'section': 'schwingkreis_1',
        'niveau': 'E', 'duree': 10,
        'titre': 'Le circuit oscillant',
        'objectif': "Savoir comment un circuit oscillant se comporte à la "
                    "résonance, en série et en parallèle.",
        'etapes': ['Une bobine et un condensateur', 'Un va-et-vient d\'énergie',
                   'En série : résistance minimale',
                   'En parallèle : résistance maximale'],
        'sans_separateurs': True,
        'retirer': [
            ["[picture:1019:e_frequenzabhängiger_widerstand", "[picture:1026",
             "On peut associer une bobine et un condensateur pour former un "
             "*circuit oscillant*, appelé aussi *circuit accordé*. Sa "
             "résistance devient très élevée ou très faible à une fréquence "
             "donnée. Il y a deux montages : en série (a) et en parallèle "
             "(b).\n\n"],
            ["Dans les circuits oscillants, la bobine et le condensateur sont "
             "disposés", "Si l'on connecte la bobine", ""],
            ["[include:applet_schwingkreis]", "C'est pour cette raison", ""],
            ["[picture:1037:e_rsk_frequenzgang", "Dans un *circuit oscillant "
             "série*", ""],
            ["La dérivation exacte", "</indepth>", ""],
            ["[picture:1036:e_psk_frequenzgang", "[question:ED206]", ""],
            ["Selon la façon dont les circuits oscillants", "", ""],
        ],
        'remplacer': [
            ["Si l'on connecte la bobine et le condensateur en parallèle et "
             "que l'on applique par exemple une impulsion rectangulaire à cet "
             "ensemble, celui-ci entre en oscillation. Le condensateur chargé "
             "a maintenant emmagasiné de l'énergie",
             "Appliquons une courte impulsion à une bobine et un condensateur "
             "montés en parallèle. L'ensemble se met à osciller. Le "
             "condensateur chargé a emmagasiné de l'énergie"],
            [", ce que nous étudierons plus en détail dans le chapitre sur les "
             "oscillateurs", " : ce sera le chapitre des oscillateurs"],
            [" D'autre part, ils peuvent aussi être employés comme filtres — "
             "et c'est précisément le sujet de ce chapitre.",
             " D'autre part, ils peuvent servir de filtres, comme nous le "
             "verrons à la leçon suivante."],
            [" (Serienschwingkreis ou Reihenschwingkreis), comme sur la figure "
             "[ref:e_rp_schwingkreis]a,", ","],
            ["La figure [ref:e_rsk_frequenzgang] montre la réponse en "
             "fréquence. Aux",
             "\n\n[picture:1037:e_rsk_frequenzgang:Circuit oscillant série : "
             "impédance selon la fréquence]\n\nAux"],
            [" (Parallelschwingkreis), comme sur la figure "
             "[ref:e_rp_schwingkreis]b,", ","],
            ["la résistance *$Z$* est très élevée à la fréquence de résonance, "
             "cf. figure [ref:e_psk_frequenzgang]. Aux",
             "la résistance est très élevée à la fréquence de résonance.\n\n"
             "[picture:1036:e_psk_frequenzgang:Circuit oscillant parallèle : "
             "impédance selon la fréquence]\n\nAux"],
            ["la réponse en fréquence de la figure [ref:e_rsk_frequenzgang]",
             "la courbe ci-dessus"],
            [r"\cdot L~-~\frac", r"\cdot L-\frac"],
            ["Le module de la réponse en fréquence d'un circuit oscillant",
             "L'impédance d'un circuit oscillant"],
            ["[question:ED205]", "[question:ED205]\n[question:T10-021]"],
            ["[question:ED207]", "[question:ED207]\n[question:T10-022]\n\n"],
        ],
        'couper': ["Appliquons une courte",
                   "Dans un *circuit oscillant série*",
                   "Si l'on assemble le condensateur"],
        'corriges': {
            'ED205': "L'impédance a un minimum à la résonance : c'est le "
                     "circuit série.",
            'ED206': "L'impédance a un maximum à la résonance : c'est le "
                     "circuit parallèle.",
        },
        'figures': {
            '1026': "(a) Bobine L et condensateur C l'un à la suite de "
                    "l'autre. (b) Bobine L et condensateur C côte à côte, "
                    "reliés aux deux bouts.",
            '1037': "Courbe en V : l'impédance est minimale et vaut R à la "
                    "fréquence de résonance f0.",
            '1036': "Courbe en cloche : l'impédance a un pic à la fréquence "
                    "de résonance.",
        },
        'essentiel': [
            'À la résonance, la bobine et le condensateur ont la même '
            'réactance.',
            'Circuit série : impédance minimale à la résonance.',
            'Circuit parallèle : impédance maximale à la résonance.',
        ],
    },
    'schwingkreis_1c': {
        'section': 'schwingkreis_1',
        'niveau': 'E', 'duree': 9,
        'titre': 'Coupe-bande et passe-bande',
        'objectif': "Reconnaître un circuit bouchon, un circuit d'absorption "
                    "et un passe-bande.",
        'etapes': ['Éliminer une bande', 'Garder une seule bande',
                   'Quel condensateur choisir ?'],
        'sans_separateurs': True,
        'retirer': [
            ["[picture:1019:e_frequenzabhängiger_widerstand",
             "Selon la façon dont les circuits oscillants", ""],
            ["Commençons d'abord par les circuits", "Une application des "
             "filtres coupe-bande",
             "Un *filtre coupe-bande* affaiblit une bande de fréquences et "
             "laisse passer le reste. Il existe deux façons de le "
             "construire.\n\n"
             "Le *circuit bouchon* est un circuit oscillant parallèle, placé "
             "en série sur le trajet du signal. À la résonance, sa résistance "
             "est très élevée : il bouche le passage.\n\n"
             "[picture:1040:e_sperrkreis:Circuit bouchon : impédance en bleu, "
             "tension de sortie en rouge]\n\n"
             "Le *circuit d'absorption* est un circuit oscillant série, placé "
             "entre la ligne et la masse. À la résonance, sa résistance est "
             "très faible : il envoie le signal à la masse.\n\n"
             "[picture:1038:e_saugkreis:Circuit d'absorption : impédance en "
             "bleu, tension de sortie en rouge]\n\n"
             "On combine souvent les deux. "],
            ["[picture:1038:e_saugkreis:Réponses", "La seconde catégorie", ""],
            ["La seconde catégorie", "[question:ED203]",
             "Un *passe-bande* fait l'inverse : il ne laisse passer qu'une "
             "bande de fréquences. On échange les places des deux circuits "
             "oscillants.\n\n"
             "Un circuit oscillant série, placé en série sur le trajet du "
             "signal, a une faible résistance à la résonance : seule cette "
             "fréquence passe bien. On l'appelle aussi *circuit passant*.\n\n"
             "[picture:1039:e_leitkreis:Circuit série sur le trajet du signal : "
             "impédance en bleu, tension de sortie en rouge]\n\n"
             "Un circuit oscillant parallèle, placé entre la ligne et la "
             "masse, a une faible résistance loin de la résonance : il envoie "
             "les autres fréquences à la masse.\n\n"
             "[picture:1041:e_bandpass:Circuit parallèle vers la masse : "
             "impédance en bleu, tension de sortie en rouge]\n\n"],
            ["[picture:1039:e_leitkreis:Réponses", "Un exemple d'application "
             "évident", ""],
            ["Pour construire des passe-bande et des", "Dans les filtres, "
             "seuls certains", ""],
        ],
        'remplacer': [
            [" Pour cela, nous voulons de nouveau utiliser notre approche du "
             "diviseur de tension.", " L'idée du diviseur de tension sert "
             "encore une fois."],
            ["[question:ED204]", "[question:ED204]\n[question:T10-029]"],
            ["par exemple lors de contests en commun ou de fielddays",
             "par exemple lors de concours en équipe"],
        ],
        'couper': ["Un *passe-bande* fait l'inverse",
                   "Dans les filtres, seuls certains"],
        'corriges': {
            'ED204': "Tout passe, sauf une bande étroite.",
            'ED214': "Bobine et condensateur en parallèle, placés en série sur "
                     "la ligne : ils bouchent le passage à la résonance.",
            'ED215': "Bobine et condensateur en série, placés vers la masse : "
                     "ils absorbent le signal à la résonance.",
            'ED203': "Une seule bande passe, tout le reste est affaibli.",
            'ED216': "Les condensateurs électrolytiques et à film ont trop de "
                     "pertes ou d'inductance en haute fréquence.",
        },
        'figures': {
            '1040': "Bobine et condensateur en parallèle, en série sur la "
                    "ligne. L'impédance a un pic, la tension de sortie un "
                    "creux.",
            '1038': "Bobine et condensateur en série, vers la masse. "
                    "L'impédance a un creux, la tension de sortie aussi.",
            '1039': "Bobine et condensateur en série sur la ligne. "
                    "L'impédance a un creux, la tension de sortie un pic.",
            '1041': "Bobine et condensateur en parallèle, vers la masse. "
                    "L'impédance a un pic, la tension de sortie aussi.",
        },
        'essentiel': [
            'Circuit bouchon : LC parallèle, en série sur la ligne.',
            'Circuit d\'absorption : LC série, vers la masse.',
            'Passe-bande : LC série sur la ligne, LC parallèle vers la masse.',
            'En haute fréquence : condensateurs céramique ou à air.',
        ],
    },
    'schwingkreis_2': {
        'niveau': 'A', 'duree': 11,
        'titre': 'Calculer la fréquence de coupure',
        'objectif': "Calculer la fréquence de coupure d'un filtre RC.",
        'etapes': ['La formule', 'Trouver les bons composants',
                   'La pente du filtre'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans le recueil de formules, nous trouvons", "$f_g = \\frac{1}{2 \\pi \\cdot R "
             "\\cdot C}$\n\nAvec",
             "La fréquence de coupure d'une cellule RC, passe-bas ou "
             "passe-haut, se calcule ainsi :\n\n"],
            ["Avec cette formule, nous pouvons résoudre", "<indepth>\nPour les "
             "lecteurs",
             "Avec $R$ en ohms et $C$ en farads, le résultat est en hertz. "
             "Prenons $R = \\qty{1}{\\kilo\\ohm}$ et $C = "
             "\\qty{100}{\\nano\\farad}$ : $R \\cdot C = 10^{3} \\cdot 10^{-7} "
             "= 10^{-4}$, donc $f_g = \\frac{10^{4}}{2\\pi} \\approx "
             "\\qty{1590}{\\hertz}$.\n\n"
             "[question:T10-016]\n[question:AD201]\n[question:AD202]\n\n"
             "À la fréquence de coupure, la tension de sortie vaut environ "
             "70 % de la tension d'entrée. C'est une baisse de 3 dB.\n\n"
             "[question:T10-017]\n\n"],
            ["[question:AD201] \n", "[question:AD203]",
             "Sur un schéma complet, il faut d'abord repérer la résistance et "
             "le condensateur qui forment le filtre. Les condensateurs placés "
             "sur l'alimentation servent au *découplage* : ils ne comptent "
             "pas.\n\n"],
            ["La réponse en fréquence en module d'un circuit oscillant série "
             "composé", "",
             "Loin de sa fréquence de coupure, une cellule RC affaiblit le "
             "signal de façon régulière. Quand la fréquence double, le signal "
             "perd 6 dB de plus : c'est une pente de *6 dB par octave*. Une "
             "octave est un doublement de la fréquence, comme en "
             "musique.\n\n"
             "[question:T10-018]\n\n"
             "Un filtre qui réunit une bobine et un condensateur a une pente "
             "deux fois plus forte, de 12 dB par octave.\n"],
        ],
        'remplacer': [
            ["de la valeur initiale. Cela correspond à environ "
             r"$\qty{70}{\percent}$ de la tension de sortie",
             "de la tension d'entrée. Cela correspond à environ 70 % de cette "
             "tension"],
            ["Pour les lecteurs intéressés par les mathématiques : la",
             "La"],
            ["[picture:175:a_rc_tiepass:Passe-bas RC comme diviseur de tension "
             "dépendant de la fréquence]", "[picture:175:a_rc_tiepass:"
             "Passe-bas RC]"],
        ],
        'couper': ["Sur un schéma complet", "Loin de sa fréquence"],
        'corriges': {
            'AD201': "f = 1 / (2π × 4 700 × 2,2·10⁻⁹) ≈ 15 400 Hz.",
            'AD202': "f = 1 / (2π × 10 000 × 47·10⁻⁹) ≈ 339 Hz.",
            'AD203': "Le filtre est formé de R1 et C1. C2 découple "
                     "l'alimentation. f = 1 / (2π × 4 700 × 6,8·10⁻⁹) ≈ "
                     "4 980 Hz.",
        },
        'figures': {
            '175': "Résistance en série, puis condensateur vers la masse. "
                   "Tension d'entrée UE à gauche, tension de sortie UA à "
                   "droite.",
        },
        'essentiel': [
            'Filtre RC : $f_g = \\frac{1}{2\\pi \\cdot R \\cdot C}$.',
            'À la fréquence de coupure : −3 dB.',
            'Au-delà : 6 dB de plus par octave.',
        ],
    },
    'schwingkreis_2b': {
        'section': 'schwingkreis_2',
        'niveau': 'A', 'duree': 18,
        'titre': 'La formule de Thomson',
        'objectif': "Calculer la fréquence de résonance d'un circuit "
                    "oscillant et savoir comment la modifier.",
        'etapes': ['À la résonance', 'Calculer la fréquence',
                   'En parallèle, la même formule', 'Changer la fréquence'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans le recueil de formules, nous trouvons la formule suivante",
             "La réponse en fréquence en module", ""],
            ["[picture:181:a_serienschwingkreis", "Lorsque la réactance", ""],
            ["La figure [ref:a_serienschwingkreis_frequenzgang] montre",
             "[question:AD206]",
             "\n\n[picture:1037:a_serienschwingkreis_frequenzgang:Impédance "
             "d'un circuit oscillant série selon la fréquence]\n\n"],
            ["Cette formule s'appelle", "<indepth>\nLes résistances ohmiques",
             "C'est la *formule de Thomson*. Elle vaut pour les circuits "
             "oscillants série et parallèle. La fréquence de résonance ne "
             "dépend que de l'inductance de la bobine et de la capacité du "
             "condensateur. La résistance ne la change pas.\n\n"
             "Prenons $L = \\qty{2}{\\micro\\henry}$ et $C = "
             "\\qty{50}{\\pico\\farad}$ : $L \\cdot C = 2 \\cdot 10^{-6} \\cdot "
             "50 \\cdot 10^{-12} = 10^{-16}$. La racine vaut $10^{-8}$. Donc "
             "$f_0 = \\frac{10^{8}}{2\\pi} \\approx "
             "\\qty{15,9}{\\mega\\hertz}$.\n\n[question:T10-019]\n\n"],
            ["<indepth>\nLes résistances ohmiques", "[question:AD208]", ""],
            ["Comme il ressort de la formule de Thomson", "L'inductance d'une "
             "bobine peut être augmentée",
             "Dans la formule, $L$ et $C$ sont au dénominateur. Si $L$ ou $C$ "
             "augmente, la fréquence diminue. Si $L$ ou $C$ diminue, la "
             "fréquence augmente.\n\n"
             "À cause de la racine carrée, il faut multiplier $C$ par 4 pour "
             "diviser la fréquence par 2.\n\n[question:T10-020]\n\n"],
            ["Fort de ces connaissances", "[question:AD213]", ""],
            ["Une combinaison de circuits oscillants", "", ""],
        ],
        'remplacer': [
            [", comme représenté sur la figure [ref:a_serienschwingkreis], se "
             "calcule d'après la formule suivante :",
             " se calcule ainsi :\n\n[picture:181:a_serienschwingkreis:Circuit "
             "oscillant série]\n"],
            ["La réponse en fréquence en module d'un circuit", "L'impédance "
             "d'un circuit"],
            [r"\sqrt{R^2+\left(0\right)^2}=\sqrt{R^2}=R", r"\sqrt{R^2}=R"],
            ["avec la formule de Thomson mentionnée précédemment.",
             "avec la formule de Thomson. Des condensateurs en parallèle "
             "s'additionnent."],
        ],
        'couper': ["Pour les circuits oscillants parallèles et série",
                   "La fréquence de résonance des circuits oscillants",
                   "Pour modifier la fréquence"],
        'corriges': {
            'AD207': "Les deux réactances s'annulent : il ne reste que R.",
            'AD204': "Un circuit série a une impédance minimale à la "
                     "résonance. Un circuit parallèle aurait une impédance "
                     "maximale.",
            'AD208': "L × C = 1,2·10⁻⁶ × 6,8·10⁻¹² = 8,16·10⁻¹⁸. La racine vaut "
                     "2,86·10⁻⁹. f = 1 / (2π × 2,86·10⁻⁹) ≈ 55,7 MHz.",
            'AD209': "L × C = 10⁻⁵ × 10⁻⁹ = 10⁻¹⁴. La racine vaut 10⁻⁷. "
                     "f = 10⁷ / 2π ≈ 1,592 MHz.",
            'AD210': "L × C = 10⁻⁴ × 10⁻⁸ = 10⁻¹². La racine vaut 10⁻⁶. "
                     "f = 10⁶ / 2π ≈ 159 kHz.",
            'AD211': "L × C = 2,2·10⁻⁶ × 56·10⁻¹² = 1,23·10⁻¹⁶. La racine vaut "
                     "1,11·10⁻⁸. f ≈ 14,34 MHz.",
            'AD212': "C = 0,1 + 1,5 + 0,22 = 1,82 nF. L × C = 1,2·10⁻³ × "
                     "1,82·10⁻⁹ = 2,18·10⁻¹². f ≈ 107,7 kHz.",
            'AD213': "Une inductance plus faible augmente la fréquence.",
            'AD214': "Moins de spires : l'inductance baisse et la fréquence "
                     "monte.",
            'AD215': "Une capacité plus grande diminue la fréquence.",
            'AD216': "Des spires plus serrées augmentent l'inductance et "
                     "diminuent la fréquence.",
            'AD217': "Le noyau de ferrite augmente l'inductance et diminue la "
                     "fréquence.",
        },
        'figures': {
            '181': "Une résistance, une bobine et un condensateur l'un à la "
                   "suite de l'autre.",
            '1037': "Courbe en V : l'impédance est minimale et vaut R à la "
                    "fréquence de résonance f0.",
        },
        'essentiel': [
            'Résonance : $X_L = X_C$.',
            'Formule de Thomson : $f_0 = \\frac{1}{2\\pi \\sqrt{L \\cdot C}}$.',
            'L ou C augmente : la fréquence diminue.',
            'La résistance ne change pas la fréquence de résonance.',
        ],
    },
    'schwingkreis_2c': {
        'section': 'schwingkreis_2',
        'niveau': 'A', 'duree': 16,
        'titre': 'Bande passante et facteur Q',
        'objectif': "Lire une bande passante et calculer un facteur de "
                    "qualité.",
        'etapes': ['La bande passante', 'Choisir un filtre', 'Le facteur Q',
                   'Q d\'un circuit série', 'Q d\'un circuit parallèle'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans le recueil de formules, nous trouvons la formule suivante",
             "Une combinaison de circuits oscillants", ""],
            ["La bande passante des filtres et des passe-bande", "Au point "
             "$\\qty{-3}{\\dB}$, on a :",
             "La *bande passante* est la largeur de la bande que le filtre "
             "laisse passer. On la mesure en général aux points à −3 dB, de "
             "chaque côté du maximum.\n\n"],
            ["La bande passante résulte de la différence entre", "La bande "
             "passante à $\\qty{-3}",
             "La bande passante est la différence entre ces deux fréquences, "
             "la plus haute $f_2$ et la plus basse $f_1$ :\n\n"
             "$B = f_2 - f_1$\n\n[question:AD220]\n\n"],
            ["Le facteur de qualité d'un circuit oscillant", "Pour le calcul "
             "du facteur Q",
             "Le *facteur de qualité* $Q$ indique si la résonance est étroite. "
             "Plus $Q$ est grand, plus la bande passante est étroite :\n\n"
             "$Q = \\frac{f_0}{B}$ et donc $B = \\frac{f_0}{Q}$\n\n"
             "[question:T10-001]\n[question:T10-025]\n\n"
             "Dans un circuit réel, les pertes de la bobine et du condensateur "
             "limitent le facteur $Q$. Un quartz en a très peu : son facteur "
             "$Q$ est très élevé. C'est pourquoi on utilise des *filtres à "
             "quartz* quand il faut une bande étroite et des flancs "
             "raides.\n\n[question:T10-026]\n\n"],
            ["Pour le calcul du facteur Q", "[question:AD225]",
             "Dans un circuit série, la résistance $R_S$ crée des pertes. Plus "
             "elle est faible, plus $Q$ est grand :\n\n"
             "$Q = \\frac{X_L}{R_S}$\n\n"
             "$X_L$ est la réactance de la bobine à la résonance. On calcule "
             "donc d'abord $f_0$, puis $X_L = 2\\pi f_0 L$.\n\n"
             "[question:T10-023]\n\n"],
            ["Conformément à l'exemple de calcul", "[question:AD226]",
             "[question:AD223]\n\n"
             "Dans un circuit parallèle, c'est l'inverse : plus la résistance "
             "$R_P$ est grande, moins elle prend de courant, et plus $Q$ est "
             "grand :\n\n"
             "$Q = \\frac{R_P}{X_L}$\n\n[question:T10-024]\n\n"],
            ["La bande passante des circuits oscillants parallèles",
             "[question:AD224]", ""],
            ["De la même façon, la question suivante", "", ""],
        ],
        'remplacer': [
            ["- Seule la moitié de la puissance passe encore le filtre\n",
             "- la puissance est divisée par 2 ;\n"],
            ["- La tension du signal représente encore environ $0{,}7$ fois la "
             "valeur maximale", "- la tension vaut environ 0,7 fois la valeur "
             "maximale."],
            [r"Au point $\qty{-3}{\dB}$, on a :", "Au point à −3 dB :"],
            [r"La bande passante à $\qty{-3}{\dB}$ est utilisée pour décrire "
             "l'aptitude d'un filtre à certains modes de trafic :",
             "La bande passante du filtre se choisit selon le mode de "
             "trafic :"],
            [r"- Filtre à bande étroite d'environ $\qty{500}{\hertz}$ de bande "
             "passante : adapté à la CW (télégraphie)",
             "- environ 500 Hz pour la télégraphie (CW) ;"],
            [r"- Filtre à bande plus large d'environ $\qty{2,7}{\kilo\hertz}$ "
             "de bande passante : adapté à la transmission de la parole en "
             "SSB", "- environ 2,7 kHz pour la parole en BLU (SSB)."],
            [r"ce n'est pas le point $\qty{-3}{\dB}$ qu'il faut relever, mais "
             r"la bande passante au point $\qty{-60}{\dB}$.",
             "la largeur se lit à −60 dB, beaucoup plus bas sur les flancs. "
             "Comptez les carreaux."],
        ],
        'couper': ["La bande passante du filtre se choisit",
                   "Le *facteur de qualité*", "Dans un circuit série, la",
                   "Dans un circuit parallèle, c'est"],
        'corriges': {
            'AD205': "Le circuit série laisse passer sa fréquence de "
                     "résonance. Les circuits parallèles envoient les autres "
                     "fréquences à la masse.",
            'AD220': "Une tension de 0,7 fois le maximum correspond à la "
                     "moitié de la puissance, soit −3 dB.",
            'AD221': "La parole en BLU occupe environ 2,7 kHz.",
            'AD222': "La télégraphie occupe une bande très étroite.",
            'AD219': "À −60 dB, soit 6 carreaux sous 0 dB, la courbe a une "
                     "largeur d'environ 4 carreaux de 1 kHz.",
            'AD225': "f0 ≈ 159 kHz. XL = 2π × 159 000 × 10⁻⁴ ≈ 100 Ω. "
                     "Q = 100 / 10 = 10.",
            'AD223': "Avec les mêmes valeurs, f0 ≈ 159 kHz et Q = 10. "
                     "B = 159 / 10 ≈ 15,9 kHz.",
            'AD226': "f0 ≈ 14,3 MHz. XL = 2π × 14,3·10⁶ × 2,2·10⁻⁶ ≈ 198 Ω. "
                     "Q = 1 000 / 198 ≈ 5.",
            'AD224': "Avec les mêmes valeurs, f0 ≈ 14,3 MHz et Q ≈ 5,05. "
                     "B = 14,34 / 5,05 ≈ 2,84 MHz.",
        },
        'essentiel': [
            'Bande passante : écart entre les deux points à −3 dB.',
            '$Q = \\frac{f_0}{B}$ : un grand Q donne une bande étroite.',
            'Circuit série : $Q = X_L / R_S$. Circuit parallèle : '
            '$Q = R_P / X_L$.',
            'Filtre de 500 Hz pour la CW, de 2,7 kHz pour la BLU.',
        ],
    },
    'schwingkreis_2d': {
        'section': 'schwingkreis_2',
        'niveau': 'A', 'duree': 7,
        'titre': 'Deux circuits couplés',
        'objectif': "Reconnaître un couplage critique et un couplage "
                    "surcritique.",
        'etapes': ['Le couplage', 'Lire les courbes'],
        'sans_separateurs': True,
        'retirer': [
            ["Dans le recueil de formules, nous trouvons la formule suivante",
             "Pour la transmission de signaux entre étages", ""],
            ["Le degré de couplage détermine", "Pour un couplage lâche et "
             "sous-critique",
             "Le couplage détermine la largeur et la forme de la courbe. "
             "Lisons-la.\n\n"],
        ],
        'remplacer': [
            ["entre étages de montage ainsi", "entre deux étages ainsi"],
            ["La figure [ref:a_gekoppelte_schwingkreise] montre un couplage "
             "inductif. Ce couplage peut, selon l'application, être ",
             "\n\n[picture:184:a_gekoppelte_schwingkreise:Couplage inductif de "
             "deux circuits oscillants, et courbes de transmission]\n\n"
             "Sur la figure, le couplage est inductif. Il peut être :"],
            ["il n'y a pratiquement pas d'influence mutuelle ; en revanche, "
             "l'atténuation d'insertion du dispositif est relativement élevée "
             "et la bande passante relativement faible",
             "les deux circuits s'influencent très peu. Le signal est "
             "nettement affaibli et la bande passante est étroite"],
            ["juste assez pour qu'il en résulte une courbe de transmission "
             "plate dans la bande passante, avec une faible atténuation, et "
             "parfaitement plane dans la bande passante souhaitée (plateau)",
             "juste assez pour que le sommet de la courbe soit plat, avec peu "
             "d'atténuation"],
            [" C'est aussi à cela qu'un couplage critique se reconnaît bien.",
             ""],
            ["ce qui conduit à une forte modification des deux fréquences de "
             "résonance et donc à une grande bande passante",
             "et la bande passante est encore plus grande"],
            ["De ce fait, la courbe de transmission est fortement déformée "
             "dans la bande passante et il se forme, à gauche et à droite de "
             "la fréquence centrale, deux points de résonance. La courbe de "
             "transmission présente un « creux ». C'est à cela que le couplage "
             "surcritique se reconnaît bien.",
             "Deux bosses se forment de chaque côté de la fréquence centrale, "
             "avec un creux au milieu. C'est à ce creux qu'on le reconnaît."],
        ],
        'couper': ["Le couplage détermine la largeur"],
        'corriges': {
            'AD227': "Plus le couplage est lâche, plus la courbe est basse et "
                     "étroite. Dans l'ordre, du plus lâche au plus serré : d, "
                     "c, b, a.",
            'AD228': "Sommet plat pour b : couplage critique. Deux bosses pour "
                     "a : couplage surcritique.",
            'AD229': "Un peu plus de couplage, et un creux apparaîtrait au "
                     "milieu.",
        },
        'figures': {
            '184': "Deux circuits oscillants parallèles dont les bobines sont "
                   "couplées. En dessous, quatre courbes : d basse et étroite, c "
                   "plus haute, b au sommet plat, a avec deux bosses.",
        },
        'essentiel': [
            'Couplage critique : courbe la plus large avec un sommet plat.',
            'Couplage surcritique : deux bosses et un creux.',
        ],
    },
}
