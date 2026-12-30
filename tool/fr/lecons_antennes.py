"""Chapitre « Antennes » (options expliquées dans lecons.py)."""

REPLIE = r'''---

Le *dipôle replié* est une boucle d'une longueur d'onde entière, aplatie jusqu'à former deux fils parallèles. D'un bout à l'autre, il mesure donc une demi-longueur d'onde, mais il faut deux fois plus de fil.

[picture:562:e_antenne_laenge_resonanz:Un dipôle replié et sa boucle de câble coaxial]

[question:EG110]

Pour une même puissance, la tension au point d'alimentation y est deux fois plus grande que dans un dipôle simple, et le courant deux fois plus petit. L'impédance est donc multipliée par quatre. C'est pourquoi un dipôle replié a une impédance au point d'alimentation de 240 à 300 Ω.

<indepth>
Sur la figure, une boucle de câble coaxial relie les deux côtés de l'antenne. Elle mesure une demi-longueur d'onde dans le câble. Elle divise l'impédance par quatre, de 240 Ω à 60 Ω, et raccorde un câble asymétrique à une antenne symétrique. C'est un *symétriseur*, ou *balun*.
</indepth>

[question:EG210]

'''

CINQ_HUITIEMES = r'''---

Le fait qu'une antenne soit résonante ne signifie pas encore qu'elle rayonne dans la bonne direction. On souhaite souvent un rayonnement aussi rasant que possible. Pour les antennes verticales alimentées par rapport à la terre, une longueur d'environ 5/8 λ constitue l'optimum.

[picture:1134:a_5_8_lambda_strahlung:Diagrammes de rayonnement et répartitions du courant d'antennes verticales sur une terre idéale]

<attention>
L'optimum de 5/8 λ ne vaut que pour les antennes alimentées par rapport à la terre, et le calcul suppose un sol parfaitement conducteur. Pour un dipôle vertical alimenté au centre, l'optimum se situe à 5/4 λ.
</attention>

[question:AG223]
'''

OFFSET = r'''---

L'antenne d'excitation se trouve devant le réflecteur, donc dans le faisceau de rayonnement. Elle masque une partie de l'onde rayonnée.

Le *réflecteur offset* (aussi appelé antenne offset) évite ce défaut. L'antenne d'excitation y est placée en dehors du faisceau, le plus souvent en dessous. Le réflecteur est une portion de paraboloïde choisie en conséquence. Beaucoup d'antennes de télévision par satellite sont construites ainsi.

[picture:1104:a_offset:Réflecteur offset avec antenne d'excitation]

[question:AG127]
'''

ALLONGEMENT = r'''---

La longueur mécanique d'un cadre onde entière diffère elle aussi de sa longueur électrique. Mais ici, le facteur de correction est de façon surprenante un *facteur d'allongement* : le cadre doit être de quelques pour cent plus long qu'une longueur d'onde dans l'espace libre. On compte souvent avec 1,02.

<indepth>
Un facteur supérieur à 1 ne signifie pas que l'onde va *plus vite que la lumière*. C'est une grandeur de calcul, qui tient compte de la forme du cadre.
</indepth>

[question:AG118]

---

'''

DIAGRAMME_ALT = ("Deux cercles de part et d'autre d'un trait vertical, "
                 "le dipôle : le rayonnement est maximal perpendiculairement "
                 "au fil et nul dans son axe.")
VERTICALES_ALT = ("Quatre antennes verticales sur le sol, avec leur courant "
                  "et leur diagramme. Quart d'onde et demi-onde : un seul "
                  "lobe bas. 5/8 λ : un lobe très rasant et un petit lobe "
                  "vers le haut. Onde entière : le lobe se relève.")
MULTIPLES_ALT = ("Répartition du courant sur un dipôle, de f à 4 f. À f et "
                 "3 f, un ventre de courant est au centre : basse impédance. "
                 "À 2 f et 4 f, c'est un nœud : haute impédance.")
FUCHS_ALT = ("Un câble coaxial alimente une petite bobine. Elle est couplée "
             "à un circuit oscillant parallèle, relié à la terre d'un côté "
             "et au fil d'antenne de l'autre.")
DELTA_ALT = ("Triangle de fil, l = 43,18 m pour 7,1 MHz, alimenté au milieu "
             "de la base par un quart d'onde de câble 75 Ω, puis un câble "
             "50 Ω.")
CINQ_ALT = ("Brin vertical long de 5/8 λ, avec une bobine à sa base et "
            "quatre radians d'un quart d'onde.")
PARABOLE_ALT = ("Des rayons parallèles se réfléchissent sur une surface "
                "courbe et se rejoignent sur une antenne placée devant elle, "
                "reliée à un poste.")
IMPEDANCE_ALT = ("Impédance en ohms selon la hauteur en longueurs d'onde. La "
                 "courbe vaut 50 Ω à 0,17 λ, monte à 95 Ω, puis oscille de "
                 "moins en moins autour de 73 Ω.")

LECONS = {
    'antennen': {
        'niveau': 'N', 'duree': 2,
        'titre': "À quoi sert l'antenne",
        'objectif': "Connaître le rôle de l'antenne et son symbole.",
        'etapes': ['Des oscillations aux ondes'],
        'remplacer': [
            ["Voici ce que cela peut donner en pratique — portatif VHF/UHF "
             "avec antenne externe", "En pratique : un portatif VHF/UHF avec "
             "une antenne extérieure"],
            ["Représentation schématique d'une station radioamateur",
             "Schéma d'une station radioamateur"],
        ],
        'corriges': {
            'NG101': "Le triangle posé sur sa pointe est le symbole de "
                     "l'antenne.",
        },
        'figures': {
            '63': "Un poste portatif relié par un câble à une petite antenne "
                  "à deux tiges parallèles, montée sur un support en bois. "
                  "L'antenne d'origine est posée à côté.",
            '657': "Un émetteur-récepteur, un câble, puis le symbole de "
                   "l'antenne.",
        },
        'essentiel': [
            "À l'émission, l'antenne change les oscillations électriques en "
            "ondes radio.",
            "À la réception, elle fait l'inverse.",
            "Son symbole : un triangle posé sur sa pointe.",
        ],
    },
    'dipol': {
        'niveau': 'N', 'duree': 7,
        'titre': 'Le dipôle',
        'objectif': "Reconnaître un dipôle et savoir l'accorder.",
        'etapes': ['Deux fils', 'Une demi-longueur d\'onde', 'La résonance',
                   'Trop long ou trop court ?'],
        'couper': ['Si la fréquence de résonance est en dessous'],
        'retirer': [["Inversement, une fréquence de résonance trop haute", "[question:NG305]",
             "Inversement, une fréquence de résonance trop haute peut être abaissée en allongeant uniformément les deux côtés.\n\n"
             "<tip>\nUn fil se raccourcit bien plus facilement qu'il ne s'allonge. Prévoyez donc le dipôle un peu plus long que calculé, puis raccourcissez-le prudemment, pas à pas, jusqu'à la résonance.\n</tip>\n\n"]],
        'sans_separateurs': False,
        'remplacer': [
            ["Les radioamateurs l'appellent aussi simplement dipôle en "
             "abrégé.", "Les radioamateurs français l'appellent aussi "
             "*doublet*."],
            ["[question:NG304]\n\n---", "[question:NG304]"],
        ],
        'corriges': {
            'NG103': "Deux brins alignés, alimentés au milieu : c'est un "
                     "dipôle.",
            'NG304': "Fréquence trop basse : le dipôle est trop long. On le "
                     "raccourcit.",
            'NG305': "Fréquence trop haute : le dipôle est trop court. On "
                     "l'allonge.",
        },
        'figures': {
            '589': "Deux brins alignés, séparés au milieu. L'ensemble mesure "
                   "une demi-longueur d'onde.",
        },
        'essentiel': [
            "Un dipôle demi-onde a deux brins d'un quart d'onde.",
            'Résonance trop basse : raccourcir.',
            'Résonance trop haute : allonger.',
        ],
    },
    'rundstrahler': {
        'niveau': 'N', 'duree': 9,
        'titre': 'Les antennes omnidirectionnelles',
        'objectif': "Reconnaître une ground-plane et une antenne Marconi.",
        'etapes': ['Le brin et les radians', "L'antenne Marconi",
                   'Dans toutes les directions', 'Où la placer ?'],
        'couper': ["Les antennes ground-plane et Marconi rayonnent"],
        'remplacer': [
            [" ou *contrepoids*.", " ou *contrepoids*. On trouve aussi le mot "
             "« radial »."],
            [", souvent utilisée en radioamateurisme.", ", très courante chez "
             "les radioamateurs. Son nom s'écrit aussi « Groundplane »."],
            ["Le contrepoids — la deuxième partie de l'antenne — est "
             "maintenant constitué", "Le contrepoids, c'est-à-dire la "
             "deuxième partie de l'antenne, est maintenant constitué"],
            ["Un peu plus complexe — mais souvent plus efficace — est par "
             "exemple d'enterrer de nombreux fils dans le sol et de les "
             "disposer", "On peut aussi, et c'est souvent plus efficace, "
             "enterrer de nombreux fils et les disposer"],
            ["« antenne verticale $\\lambda{} / 4$ excitée contre terre »",
             "« antenne verticale $\\lambda{} / 4$ excitée contre terre », "
             "c'est-à-dire alimentée entre le brin et le sol"],
            ["Pour qu'une antenne omnidirectionnelle fonctionne bien",
             "[question:NG110]\n\n---\n\nPour qu'une antenne "
             "omnidirectionnelle fonctionne bien"],
            ["ou sur le toit de la maison.\n\n[question:NG110]\n\n---\n",
             "ou sur le toit de la maison.\n"],
            ["Le toit forme alors — comme la terre pour l'antenne Marconi — "
             "le contrepoids. Nous reviendrons plus en détail sur le trafic "
             "depuis les véhicules dans le chapitre Installation en "
             "véhicule.", "Le toit forme alors le contrepoids, comme la terre "
             "pour l'antenne Marconi."],
        ],
        'corriges': {
            'NG105': "Un brin vertical et des radians à sa base : une "
                     "ground-plane, ou « plan de sol ».",
            'NG106': "Réflecteurs et directeurs appartiennent aux antennes "
                     "directives.",
            'NG104': "Le sol remplace le second quart d'onde.",
            'NG102': "Trois barres de plus en plus courtes : la terre.",
            'NG110': "Les correspondants sont tout autour : il faut rayonner "
                     "dans toutes les directions.",
            'NG111': "Haut, dehors et sans direction privilégiée.",
        },
        'figures': {
            '659': "L'âme du câble coaxial est reliée à un brin vertical, le "
                   "radiateur. La tresse est reliée à un fil horizontal, le "
                   "radial.",
            '669': "L'âme du câble coaxial est reliée à un brin vertical, la "
                   "tresse à la terre.",
            '544': "Un trait vertical, puis trois barres horizontales de plus "
                   "en plus courtes.",
        },
        'essentiel': [
            "Ground-plane : un brin vertical d'un quart d'onde et des "
            "radians.",
            "Marconi : un brin vertical d'un quart d'onde alimenté contre la "
            "terre.",
            "Les deux rayonnent tout autour. On les place haut et dégagées.",
        ],
    },
    'endgespeiste_antennen': {
        'niveau': 'N', 'duree': 6,
        'titre': "Les antennes alimentées à une extrémité",
        'objectif': "Reconnaître une antenne alimentée en bout et une long "
                    "fil.",
        'etapes': ['Alimenter par un bout', "L'antenne long fil"],
        'couper': ['Dans le domaine des ondes courtes, on utilise'],
        'remplacer': [
            ["Nous verrons de quoi il s'agit dans la suite de ce chapitre. "
             "Le fonctionnement d'un dispositif d'adaptation est expliqué "
             "dans le cours pour la classe E.",
             "Les leçons suivantes expliquent de quoi il s'agit."],
            [" s'appelle une *antenne long fil* (Langdraht).",
             " s'appelle une *antenne long fil*."],
            ["\n[question:NG107]", "\n[question:NG107]\n[question:T1-020]"],
        ],
        'corriges': {
            'NG107': "Le fil n'est raccordé que d'un côté, par une boîte "
                     "d'accord.",
            'NG109': "En VHF, la longueur d'onde est courte : une long fil "
                     "n'y a guère d'intérêt.",
        },
        'figures': {
            '615': "Une prise, un adaptateur relié à la terre, puis un fil "
                   "horizontal d'une demi-longueur d'onde.",
        },
        'essentiel': [
            "Une demi-onde alimentée en bout a besoin d'un dispositif "
            "d'adaptation.",
            "À l'extrémité, l'impédance est élevée.",
            "Une long fil mesure plus d'une longueur d'onde.",
        ],
    },
    'yagi_uda_1': {
        'niveau': 'N', 'duree': 3,
        'titre': "L'antenne Yagi-Uda",
        'objectif': "Reconnaître une antenne directive.",
        'etapes': ['Concentrer les ondes'],
        'remplacer': [
            ["Si l'on dispose habilement des tiges conductrices",
             "Si l'on place des tiges conductrices, à des distances bien "
             "choisies,"],
        ],
        'corriges': {
            'NG108': "Plusieurs tiges parallèles sur un même support : une "
                     "Yagi-Uda.",
        },
        'figures': {},
        'essentiel': [
            "Une antenne directive concentre les ondes dans une direction.",
            "Elle reçoit aussi mieux dans cette direction.",
            "La Yagi-Uda en est l'exemple le plus courant.",
        ],
    },
    'verkuerzungsfaktor_1': {
        'niveau': 'E', 'duree': 5,
        'titre': 'Le coefficient de vélocité',
        'objectif': "Savoir pourquoi on raccourcit une antenne de 5 %.",
        'etapes': ["Plus lent que la lumière", 'Raccourcir de 5 %'],
        'remplacer': [
            [r"\lambda_\mathrm{Leitung}", r"\lambda_\mathrm{ligne}"],
            [", comme nous l'avons appris,", ""],
            ["le coefficient dit de vélocité (facteur de raccourcissement) "
             r"$k_\mathrm{v}$", "le *coefficient de vélocité* "
             r"$k_\mathrm{v}$, ou facteur de raccourcissement"],
            ["Celui-ci indique de combien la propagation *le long d'une ligne "
             "donnée* est plus lente par rapport à l'espace libre, et il est "
             "multiplié par la vitesse de la lumière dans le vide :",
             "Il compare la vitesse *le long d'une ligne donnée* à la vitesse "
             "dans l'espace libre. On le multiplie par la vitesse de la "
             "lumière dans le vide :"],
            ["<indepth>\nComme nous le verrons plus tard, seul le diélectrique "
             "utilisé joue un rôle pour", "<indepth>\nDans une ligne, c'est "
             "différent : seul le diélectrique utilisé joue un rôle pour"],
            [", et la géométrie du câble par ailleurs (par exemple le "
             "diamètre) peut être négligée.", ". Son diamètre ne compte "
             "pas."],
        ],
        'corriges': {
            'EG201': "Il compare une vitesse à celle de la lumière dans le "
                     "vide. Il est donc inférieur à 1.",
            'EG202': "66 % est la valeur de nombreux câbles coaxiaux, pas "
                     "celle d'un fil d'antenne.",
        },
        'figures': {},
        'essentiel': [
            "Le coefficient de vélocité compare la vitesse sur la ligne à "
            "celle dans le vide.",
            "Pour une antenne filaire, on prend 0,95.",
            "On coupe donc environ 5 % plus court.",
        ],
    },
    'verkuerzungsfaktor_2': {
        'niveau': 'A', 'duree': 14,
        'titre': "Calculer la longueur d'une antenne",
        'objectif': "Passer d'une fréquence à une longueur de fil.",
        'etapes': ['La méthode', 'À vous de calculer', 'Pourquoi 0,95 ?'],
        'couper': ['[question:AG101]'],
        'retirer': [
            ["---\n\nPour les antennes cadres électriques", "", ""],
        ],
        'remplacer': [
            ["[question:AG101]", "Prenons un dipôle demi-onde pour "
             "14,2 MHz. Avec la fréquence en mégahertz, on obtient la "
             "longueur d'onde en mètres :\n\n"
             r"$\lambda = \dfrac{300}{14{,}2} = \qty{21,13}{\meter}$" "\n\n"
             "La moitié vaut 10,56 m. On multiplie par 0,95 : le dipôle "
             "mesure 10,03 m en tout, soit 5,02 m pour chacun de ses deux "
             "fils.\n\nPour trouver la fréquence à partir de la longueur, on "
             "fait le calcul dans l'autre sens :\n\n"
             r"$f = \dfrac{300}{2 \cdot l} \cdot 0{,}95$" "\n\n"
             "Ici, $l$ est la longueur totale en mètres et $f$ la fréquence en "
             "mégahertz.\n\n<attention>\nLisez bien la question : demande-"
             "t-elle la longueur totale, ou celle d'un seul fil ? Les deux "
             "valeurs figurent souvent parmi les réponses.\n</attention>\n\n"
             "[question:AG101]"],
            ["Le coefficient de vélocité des antennes provient de ce que les "
             "fils ne sont pas infiniment fins et qu'il se forme donc une "
             "capacité supplémentaire entre le conducteur et son "
             "environnement.", "Pour une antenne, le facteur de "
             "raccourcissement a une cause simple. Le fil n'est pas "
             "infiniment fin, et il forme une petite capacité avec ce qui "
             "l'entoure. L'antenne se comporte comme si elle était plus "
             "longue. On la coupe donc un peu plus court."],
        ],
        'corriges': {
            'AG101': "300 / 14,2 = 21,13 m. Un quart : 5,28 m. Multiplié par "
                     "0,95 : 5,02 m.",
            'AG102': "300 / 7,1 = 42,25 m. Un quart : 10,56 m. Multiplié par "
                     "0,95 : 10,04 m.",
            'AG103': "20 m valent une demi-onde : 300 / 40 = 7,5 MHz. "
                     "Multiplié par 0,95 : 7,125 MHz.",
            'AG104': "Un quart d'onde : 10,56 m. Multiplié par 0,95 : "
                     "10,04 m, pour le brin comme pour les radians.",
            'AG105': "21,13 m × 5/8 = 13,20 m. Multiplié par 0,97 : 12,81 m. "
                     "La réponse la plus proche est 12,80 m.",
            'AG202': "L'environnement et l'épaisseur du fil l'allongent "
                     "électriquement : on compense en coupant plus court.",
        },
        'figures': {},
        'essentiel': [
            "λ en mètres = 300 / f en mégahertz.",
            "Un fil de dipôle : λ/4 × 0,95.",
            "Totale ou par brin : bien lire la question.",
        ],
    },
    'strom_spannung_speisung_1': {
        'niveau': 'E', 'duree': 13,
        'titre': "Courant et tension sur le dipôle",
        'objectif': "Distinguer l'alimentation en courant et en tension.",
        'etapes': ['Le rapport entre tension et courant', 'Ventres et nœuds',
                   "Au centre ou à l'extrémité", 'Basse ou haute impédance',
                   "Sur d'autres fréquences"],
        'remplacer': [
            ["Là où aucune charge n'est déplacée, nous parlons",
             "Là où le courant est nul, nous parlons"],
            [" Nous ne l'aborderons en détail que dans la classe A.",
             " Une autre leçon présente les montages possibles."],
            ["\n[question:EG203]\n", ""],
            ["répartition de la tension et du courant]", "répartition de la "
             "tension et du courant]\n\n[question:EG203]\n"
             "[question:T1-019]"],
            [", sur lesquels nous ne reviendrons plus en détail que dans la "
             "classe A.", "."],
            ["<indepth>\nLa répartition du courant sur un dipôle dépend",
             "La répartition du courant sur un dipôle dépend"],
            ["différentes fréquences fondamentales]\n</indepth>",
             "différents multiples de la fréquence fondamentale]"],
            ["comme sur la figure [ref:e_stromverteilungen]b (par exemple "
             "pour l'antenne Windom)", "comme pour l'antenne Windom"],
            ["(par exemple antenne EFHW ou Fuchs)", "(antenne Fuchs)"],
            ["Pour cette raison, un dipôle alimenté au centre n'est résonant "
             "que pour les multiples entiers impairs de la fréquence "
             "fondamentale.", "Pour cette raison, un dipôle alimenté au "
             "centre n'est facile à alimenter que sur les multiples impairs "
             "de la fréquence fondamentale."],
        ],
        'corriges': {
            'EG203': "Au bout du fil, le courant s'arrête et la tension est "
                     "maximale. Au point d'alimentation, tout dépend de la "
                     "fréquence.",
            'EG204': "Beaucoup de courant, peu de tension : U / I est "
                     "petit.",
            'EG205': "Beaucoup de tension, peu de courant : U / I est "
                     "grand.",
            'EG206': "Au centre se trouve le ventre de courant.",
        },
        'figures': {
            '787': "En haut, le courant I : maximal au centre, nul aux deux "
                   "bouts. En bas, la tension U : nulle au centre, maximale "
                   "aux bouts, avec des signes opposés.",
            '851': "Un adaptateur alimente un fil d'une demi-longueur "
                   "d'onde par un bout. La tension y est maximale.",
            '1050': MULTIPLES_ALT,
        },
        'essentiel': [
            "Au bout d'un dipôle : nœud de courant et ventre de tension.",
            "Alimenté en courant : basse impédance.",
            "Alimenté en tension : haute impédance.",
        ],
    },
    'strom_spannung_speisung_2': {
        'niveau': 'A', 'duree': 10,
        'titre': "Le dipôle sur plusieurs bandes",
        'objectif': "Prévoir l'impédance sur les multiples de la "
                    "fréquence.",
        'etapes': ['Multiples impairs et pairs', 'Compter les ventres'],
        'remplacer': [
            ["[question:AG207]", "\n[question:AG207]"],
            ["comme le montre la figure [ref:a_stromverteilungen].",
             "comme le montre la figure.\n\n[picture:1050:"
             "a_stromverteilungen:Répartitions du courant pour différents "
             "multiples de la fréquence fondamentale]\n"],
            ["\n[picture:1050:a_stromverteilungen:Répartitions du courant "
             "pour différentes fréquences fondamentales]", ""],
            ["Dans la section « Traps », nous découvrirons un moyen de "
             "produire délibérément des résonances supplémentaires sur de "
             "telles fréquences.", "La leçon « Les traps » montre comment y "
             "remédier."],
            ["La figure [ref:a_stromverteilungen_b] montre les répartitions "
             "du courant pour une fréquence fondamentale de "
             r"$\qty{3,5}{\mega\hertz}$ et ses multiples entiers. La figure "
             "[ref:a_stromverteilungen_c] montre les répartitions du courant "
             "pour la fréquence fondamentale et ses multiples impairs. Les "
             "figures représentent schématiquement le *module de la "
             "répartition du courant*.", "Les deux figures montrent le "
             "courant sur un dipôle de 40 m : à 3,5 MHz et sur des multiples "
             "pairs d'abord, puis sur les multiples impairs. Elles "
             "représentent la *valeur* du courant, sans son signe."],
            [r"une fréquence fondamentale de $\qty{3,5}{\mega\hertz}$ et ses "
             "multiples entiers]", r"$\qty{3,5}{\mega\hertz}$ et des "
             "multiples pairs]"],
            [r"une fréquence fondamentale de $\qty{3,5}{\mega\hertz}$ et ses "
             "multiples impairs]", r"$\qty{3,5}{\mega\hertz}$ et ses "
             "multiples impairs]"],
        ],
        'corriges': {
            'AG207': "Sur f, 3 f, 5 f, un ventre de courant tombe au centre.",
            'AG208': "Sur 2 f, 4 f, un nœud de courant tombe au centre.",
            'AG203': "Huit ventres : 8 × 3,5 = 28 MHz.",
            'AG204': "Quatre ventres : 4 × 3,5 = 14 MHz.",
            'AG205': "Deux ventres : 2 × 3,5 = 7 MHz.",
            'AG206': "Un seul ventre : la fréquence fondamentale, 3,5 MHz.",
        },
        'figures': {
            '1050': MULTIPLES_ALT,
            '1137': "Courant sur un dipôle de 40 m : un ventre à 3,5 MHz, "
                    "deux à 7 MHz, quatre à 14 MHz, huit à 28 MHz.",
            '1138': "Courant sur un dipôle de 40 m : un ventre à 3,5 MHz, "
                    "trois à 10,5 MHz, cinq à 17,5 MHz, sept à 24,5 MHz.",
        },
        'essentiel': [
            "Multiples impairs : basse impédance au centre.",
            "Multiples pairs : haute impédance au centre.",
            "Fréquence = nombre de ventres × fréquence fondamentale.",
        ],
    },
    'fusspunktimpedanz_1': {
        'niveau': 'E', 'duree': 11,
        'titre': "L'impédance au point d'alimentation",
        'objectif': "Connaître l'impédance des antennes courantes.",
        'etapes': ['Le dipôle demi-onde', 'Le dipôle replié',
                   'La ground-plane'],
        'retirer': [
            ["Si l'on réalise un dipôle sous forme", "---\n\nPour une "
             "antenne Groundplane", REPLIE],
        ],
        'remplacer': [
            ["respectivement un ROS aussi bas que possible",
             "c'est-à-dire pour un ROS (rapport d'ondes stationnaires) aussi "
             "bas que possible"],
            [", comme nous allons le voir", ""],
            ["une résistance d'alimentation d'exactement "
             r"$\qty{50}{\ohm}$", "une résistance d'alimentation proche de "
             r"$\qty{50}{\ohm}$"],
            ["(simulation avec NECPP)", "(simulation)"],
            [r"se situe entre $\qtyrange{30}{50}{\ohm}$",
             "se situe entre 30 et 50 Ω"],
            [r"une résistance d'alimentation de "
             r"$\frac{\qty{73,1}{\ohm}}{2} \approx \qty{37}{\ohm}$, ce qui "
             "correspond à la moitié", r"une résistance d'alimentation "
             r"d'environ $\qty{37}{\ohm}$, ce qui correspond à la moitié"],
        ],
        'corriges': {
            'EG207': "73 Ω en espace libre, soit environ 75 Ω.",
            'EG208': "La courbe varie autour de 73 Ω selon la hauteur.",
            'EG209': "C'est la même plage, quand la hauteur n'est pas "
                     "précisée.",
            'EG110': "Deux fils parallèles d'une demi-onde : une longueur "
                     "d'onde de fil.",
            'EG210': "Quatre fois l'impédance d'un dipôle simple.",
            'EG211': "37 Ω avec des radians horizontaux, 50 Ω avec des "
                     "radians inclinés.",
        },
        'figures': {
            '788': IMPEDANCE_ALT,
            '562': "Deux fils parallèles reliés aux bouts, longs d'une "
                   "demi-onde. Le fil du bas est coupé au milieu. Une boucle "
                   "de câble coaxial longue de λ/2 fois kv relie ses deux "
                   "côtés, avec un câble 60 Ω.",
        },
        'essentiel': [
            "Dipôle demi-onde : 40 à 90 Ω, environ 73 Ω en espace libre.",
            "Dipôle replié : 240 à 300 Ω.",
            "Ground-plane : 30 à 50 Ω.",
        ],
    },
    'fusspunktimpedanz_2': {
        'niveau': 'A', 'duree': 8,
        'titre': "L'impédance autour de la résonance",
        'objectif': "Savoir si une antenne est capacitive ou inductive.",
        'etapes': ['La hauteur compte', 'À la résonance',
                   'À côté de la résonance'],
        'couper': ["Lorsque le dipôle demi-onde est exploité en dehors"],
        'remplacer': [
            ["Comme nous l'avons déjà appris pour la classe E, un dipôle",
             "Un dipôle"],
            ["(simulé avec NECPP)", "(simulation)"],
            ["---\n\n[question:AG211]\n", "[question:AG211]\n\n---\n"],
            ["\n[question:AG210]", "\n[question:AG210]\n[question:T1-021]\n"
             "[question:T1-022]"],
            ["<tip>\nRappelons-nous :", "<tip>\nPour mémoire :"],
        ],
        'corriges': {
            'AG211': "À une longueur d'onde de hauteur, on est proche des "
                     "73 Ω de l'espace libre.",
            'AG209': "À la résonance, les effets capacitif et inductif "
                     "s'annulent.",
            'AG210': "Trop court : capacitif. Trop long : inductif.",
        },
        'figures': {'788': IMPEDANCE_ALT},
        'essentiel': [
            "À la résonance : une résistance pure, ou presque.",
            "Au-dessous (antenne trop courte) : capacitif.",
            "Au-dessus (antenne trop longue) : inductif.",
        ],
    },
    'antennenformen_2': {
        'niveau': 'E', 'duree': 12,
        'titre': "Symétriques, cadres et boucles",
        'objectif': "Reconnaître une Delta-Loop, une boucle magnétique et "
                    "une antenne Fuchs.",
        'etapes': ['Les antennes symétriques', 'Les cadres onde entière',
                   'Les boucles magnétiques', "L'antenne Fuchs"],
        'retirer': [
            ["---\n\nLa directivité d'une antenne peut être représentée",
             "", ""],
        ],
        'remplacer': [
            ["Dans la classe N, nous avons déjà fait connaissance avec "
             "quelques formes d'antennes. Dans la classe E, nous voulons "
             "maintenant examiner de plus près les propriétés des "
             "différentes antennes. Les dipôles", "Les dipôles"],
            ["Comme nous l'apprendrons plus tard, ces lignes", "Ces lignes"],
            [" (Magnetic-Loops)", " (en anglais « magnetic loops »)"],
            ["il est difficile d'obtenir un *rendement* élevé. Des rendements "
             r"entre $\qty{1}{\percent}$ et $\qty{10}{\percent}$ sont "
             "habituels pour les antennes magnétiques en émission. Ces "
             "Magnetic-Loops peuvent néanmoins", "il est difficile d'obtenir "
             "un *rendement* élevé. Plus la boucle est petite par rapport à "
             "la longueur d'onde, plus il baisse : il peut tomber à quelques "
             "pour cent sur les bandes basses. Ces boucles peuvent "
             "néanmoins"],
            ["Exemple d'antenne Magnetic-Loop", "Exemple de boucle "
             "magnétique"],
        ],
        'corriges': {
            'EG213': "Côté radians, la ground-plane est au potentiel de la "
                     "terre. Le brin seul porte la tension.",
            'EG101': "Trois côtés égaux : un triangle, comme la lettre "
                     "grecque delta.",
            'EG105': "La ferrite sert à la réception. Le dipôle replié et la "
                     "Cubical-Quad sont de grandes antennes.",
            'EG104': "Un fil alimenté en bout par un circuit oscillant "
                     "parallèle.",
            'EG103': "C'est la même antenne, décrite avec d'autres mots.",
        },
        'figures': {
            '311': DELTA_ALT,
            '977': "Une grande boucle fermée par un condensateur variable. "
                   "Une boucle plus petite, à l'intérieur, est reliée au "
                   "câble coaxial.",
            '310': FUCHS_ALT,
        },
        'essentiel': [
            "Dipôle et Yagi-Uda sont symétriques, la ground-plane ne l'est "
            "pas.",
            "Delta-Loop : un triangle d'une longueur d'onde de fil.",
            "Boucle magnétique : très petite, champ proche magnétique.",
            "Fuchs : une demi-onde alimentée en bout par un circuit "
            "oscillant.",
        ],
    },
    'antennenformen_extremite': {
        'section': 'antennenformen_3',
        'niveau': 'A', 'duree': 15,
        'titre': "Adapter une antenne alimentée en bout",
        'objectif': "Reconnaître les trois montages d'adaptation.",
        'etapes': ['Le circuit de Fuchs', 'Le transformateur',
                   'Le contrepoids', "L'antenne Zeppelin"],
        'couper': ["Comme contrepoids, on utilise souvent"],
        'retirer': [
            ["---\n\nTout comme pour un dipôle demi-onde alimenté", "", ""],
        ],
        'remplacer': [
            ["Comme nous l'avons déjà appris, un dipôle demi-onde peut aussi "
             "être alimenté", "Un dipôle demi-onde peut aussi être alimenté"],
            ["Comme la tension aussi bien que le courant sont multipliés ou "
             r"divisés par le facteur $\num{7}$, il en résulte pour la "
             r"résistance une transformation de $1:7^2 = 1:49$, soit "
             r"$(1 \cdot \qty{50}{\ohm}) : (49 \cdot \qty{50}{\ohm}) = "
             r"\qty{50}{\ohm} : \qty{2450}{\ohm}$.",
             "La tension est multipliée par 7 et le courant est divisé "
             "par 7. La résistance, qui est leur quotient, est donc "
             "multipliée par 7 × 7 = 49 :\n\n"
             r"$49 \cdot \qty{50}{\ohm} = \qty{2450}{\ohm}$"],
            ["Un bloqueur d'ondes de gaine (en abrégé MWS)",
             "Un *bloqueur d'ondes de gaine* (noté MWS sur les figures, une "
             "abréviation allemande)"],
            ["[picture:315:a_endspeisung_1:Dipôle demi-onde alimenté en "
             "extrémité avec pigtail]\n[picture:260:a_endspeisung_2:Dipôle "
             "demi-onde alimenté en extrémité avec câble coaxial comme "
             "contrepoids]", ""],
            ["[question:AG123]", "[picture:315:a_endspeisung_1:Contrepoids : "
             "un fil court]\n\n[picture:260:a_endspeisung_2:Contrepoids : un "
             "bout de câble coaxial]\n\n[question:AG123]"],
            [r"(au moins $\qty{0.05}{\lambda}$)", "(au moins 0,05 λ)"],
            ["La façon dont une ligne transforme une impédance sera examinée "
             "plus en détail dans une section ultérieure.",
             "Une ligne d'un quart d'onde change en effet l'impédance : une "
             "faible impédance à un bout devient une forte impédance à "
             "l'autre."],
            ["[ref:a_zeppelinantenn]", "[ref:a_zeppelinantenne]"],
            ["(image d'illustration)", "(photo d'illustration)"],
        ],
        'corriges': {
            'AG419': "Le circuit de Fuchs fournit une haute impédance : il "
                     "faut un ventre de tension au bout du fil.",
            'AG123': "MWS : bloqueur d'ondes de gaine. Un fil court sert de "
                     "contrepoids.",
            'AG124': "Ici, le contrepoids est un bout de câble coaxial de "
                     "0,05 λ.",
            'AG120': "Une ligne bifilaire d'un quart d'onde au bout d'un fil "
                     "d'une demi-onde.",
        },
        'figures': {
            '310': FUCHS_ALT,
            '332': "Boîtier transparent avec une prise coaxiale, un tore de "
                   "ferrite bobiné de fil de cuivre et un écrou papillon "
                   "pour le fil d'antenne.",
            '315': "Câble 50 Ω, bloqueur d'ondes de gaine, transformateur "
                   "de rapport 1 à 7, puis un fil d'environ λ/2. Un fil "
                   "court, d'au moins 0,05 λ, part du bas du transformateur.",
            '260': "Même montage, mais 0,05 λ de câble coaxial sépare le "
                   "bloqueur d'ondes de gaine du transformateur.",
            '314': "Un fil d'une demi-onde, relié à un seul conducteur d'une "
                   "ligne bifilaire d'un quart d'onde.",
            '336': "Un dirigeable en vol au-dessus de bâtiments, avec une "
                   "échelle de fils qui pend sous lui.",
        },
        'essentiel': [
            "Alimentée en bout, une demi-onde présente 2000 à 2500 Ω.",
            "Rapport de spires 1 à 7 : impédance multipliée par 49.",
            "Zeppelin : une ligne bifilaire d'un quart d'onde.",
            "Il faut toujours un contrepoids, même court.",
        ],
    },
    'antennenformen_cadres': {
        'section': 'antennenformen_3',
        'niveau': 'A', 'duree': 11,
        'titre': "Cadres et antennes multibandes",
        'objectif': "Dimensionner un cadre, reconnaître G5RV et Windom.",
        'etapes': ['La Delta-Loop', "L'antenne Quad", 'La longueur du fil',
                   'G5RV et Windom'],
        'retirer': [
            ["Comme nous l'avons déjà appris, un dipôle", "Tout comme pour "
             "un dipôle", ""],
            ["<attention>\nComme pour le dipôle, la longueur mécanique",
             "Comme les bandes de fréquences présentent", ALLONGEMENT],
            ["[question:AG122]", "", "[question:AG122]\n"],
        ],
        'couper': ["Si l'on réalise le cadre onde entière"],
        'remplacer': [
            ["Tout comme pour un dipôle demi-onde alimenté en extrémité, une "
             "ligne d'alimentation d'impédance caractéristique différente "
             "peut également servir à l'adaptation d'autres formes "
             "d'antennes. Pour la classe E, nous avons déjà découvert les "
             "antennes cadres onde entière, dont la Delta-Loop et l'antenne "
             "Quad.", "Une ligne d'un quart d'onde peut aussi adapter "
             "d'autres antennes, par exemple les cadres onde entière : la "
             "Delta-Loop en triangle ou l'antenne Quad en carré."],
            ["usuels dans le service amateur", "usuels chez les "
             "radioamateurs"],
            [r", soit $\sqrt{\qty{50}{\ohm} \cdot \qty{100}{\ohm}} \approx "
             r"\qty{70,7}{\ohm}$.", r" :" "\n\n"
             r"$\sqrt{50 \cdot 100} \approx \qty{70,7}{\ohm}$" "\n\n"
             "Un câble de 75 Ω convient donc bien."],
            ["les radioamateurs souhaitent volontiers pouvoir trafiquer",
             "les radioamateurs aiment pouvoir trafiquer"],
            ["\n[question:AG121]", "\nLa Windom est alimentée à environ un "
             "tiers de sa longueur. L'impédance y est plus élevée qu'au "
             "centre : un transformateur 1 à 6 l'adapte au câble.\n\n"
             "[question:AG121]"],
        ],
        'corriges': {
            'AG117': "Un triangle dont le fil mesure une longueur d'onde.",
            'AG119': "Quatre côtés pour une longueur d'onde : λ/4 chacun.",
            'AG118': "300 / 7,1 = 42,25 m. Multiplié par 1,02 : 43,10 m.",
            'AG121': "31,2 m de fil en deux brins égaux et 10,3 m de ligne "
                     "bifilaire : la G5RV.",
            'AG122': "Alimentation décalée, à 13,8 m d'un bout sur 41,5 m : "
                     "la Windom.",
        },
        'figures': {
            '311': DELTA_ALT,
            '313': "Deux brins égaux, 31,2 m en tout, alimentés au milieu par "
                   "10,3 m de ligne bifilaire, puis 75 Ω.",
            '309': "Un fil de 41,5 m alimenté à 13,8 m d'un bout, par un "
                   "transformateur 1 à 6 et un câble coaxial.",
        },
        'essentiel': [
            "Cadre onde entière : λ × 1,02 de fil en tout.",
            "Antenne Quad : quatre côtés d'un quart d'onde.",
            "G5RV : symétrique, avec une ligne bifilaire.",
            "Windom : alimentée hors du centre.",
        ],
    },
    'antennenformen_diagrammes': {
        'section': 'antennenformen_2',
        'niveau': 'E', 'duree': 13,
        'titre': "Les diagrammes de rayonnement",
        'objectif': "Reconnaître une antenne à son diagramme.",
        'etapes': ['Lire un diagramme', 'Le dipôle', 'Le dipôle vertical',
                   "L'antenne 5/8 λ", 'La ground-plane',
                   'Les antennes directives'],
        'couper': ["Un dipôle ne rayonne pas, comme on pourrait"],
        'retirer': [
            ["Dans la classe N, nous avons déjà", "La directivité d'une "
             "antenne", ""],
            ["---\n\nAux fréquences plus élevées", "", ""],
        ],
        'remplacer': [
            ["dans un diagramme dit de rayonnement. Pour un plan donné, on y "
             "reporte dans chaque direction le gain, respectivement "
             "l'intensité de champ ou la puissance rayonnée. Plus le tracé "
             "du graphe est éloigné du centre, plus le gain est grand, "
             "respectivement plus l'intensité de champ et la puissance "
             "rayonnée en champ lointain sont élevées.",
             "dans un *diagramme de rayonnement*. On se place dans un plan, "
             "par exemple vu de dessus. Pour chaque direction, on place un "
             "point d'autant plus loin du centre que l'antenne y rayonne "
             "fort. On obtient une courbe fermée. Ses renflements "
             "s'appellent des *lobes*.\n\nLe *gain* d'une antenne mesure "
             "cette concentration : une antenne qui a du gain envoie plus de "
             "puissance dans une direction et moins dans les autres."],
            ["Ici, la longueur de $\\qty{0.625}{\\lambda}$ en équivalent est "
             "choisie pour une raison bien précise. Le brin", "Le brin"],
            [r" ordinaire ($\qty{0.25}{\lambda}$)", " ordinaire"],
            ["excitée contre la terre (ou contre la carrosserie d'un "
             "véhicule)", "alimentée entre le brin et la terre, ou la "
             "carrosserie d'un véhicule"],
            ["Nous trouvons néanmoins dans les questions d'examen une "
             "représentation circulaire, qui n'est correcte "
             "qu'approximativement.", "Les questions montrent néanmoins des "
             "cercles : c'est une approximation."],
            ["Selon l'échelle, ces lobes peuvent paraître circulaires.",
             "Selon l'échelle, ces lobes peuvent paraître circulaires. Dans "
             "l'espace, le diagramme complet ressemble à un anneau dont le "
             "fil traverse le trou."],
        ],
        'corriges': {
            'EG215': "Deux lobes égaux, de part et d'autre du fil.",
            'EG214': "Rien dans l'axe du fil, le maximum perpendiculairement.",
            'EG219': "Le dipôle vertical rayonne perpendiculairement à lui-"
                     "même, donc vers l'horizon.",
            'EG108': "Elle concentre davantage la puissance vers l'horizon.",
            'EG216': "Presque un cercle : le rayonnement est le même tout "
                     "autour.",
            'EG217': "Un grand lobe d'un côté, un petit de l'autre.",
        },
        'figures': {
            '1045': DIAGRAMME_ALT,
            '316': "Une antenne verticale à deux brins, tenue à distance d'un "
                   "mât par un bras. Le câble arrive par le bras.",
            '1134': VERTICALES_ALT,
            '650': CINQ_ALT,
            '1046': "Vue de dessus : trois radians en étoile, entourés d'une "
                    "courbe presque circulaire, légèrement creusée près des "
                    "radians.",
            '1047': "Un petit lobe à gauche du trait vertical, un grand lobe "
                    "à droite.",
        },
        'essentiel': [
            "Dipôle : deux lobes perpendiculaires au fil.",
            "Ground-plane : presque un cercle, vue de dessus.",
            "Antenne directive : un grand lobe et un petit lobe arrière.",
            "Antenne verticale : rayonnement vers l'horizon.",
        ],
    },
    'antenne_laenge_resonanz': {
        'niveau': 'E', 'duree': 4,
        'titre': "Une antenne sans résonance ?",
        'objectif': "Savoir qu'une antenne filaire peut avoir une longueur "
                    "quelconque.",
        'etapes': ['Une longueur quelconque', 'Calculer 5/8 λ'],
        'retirer': [
            ["[picture:562", "[question:EG109]",
             "Calculons le brin d'une antenne 5/8 λ pour 145 MHz. "
             "Avec la fréquence en mégahertz, on obtient la longueur en "
             "mètres :\n\n"
             r"$l = \dfrac{300}{145} \cdot \dfrac{5}{8} \approx "
             r"\qty{1,29}{\meter}$" "\n\nLa question suivante demande la "
             "longueur *électrique*. Il n'y a donc pas de coefficient de "
             "vélocité à appliquer.\n\n"],
            [r"$\lambda = \frac{\qty{300}", "", ""],
        ],
        'corriges': {
            'EG102': "Avec un dispositif d'adaptation, toutes les longueurs "
                     "sont possibles.",
            'EG109': "300 / 28,5 = 10,53 m. Multiplié par 5/8 : 6,58 m.",
        },
        'figures': {},
        'essentiel': [
            "Une antenne filaire peut avoir une longueur quelconque.",
            "Il faut alors l'adapter à la ligne, avec une boîte d'accord.",
        ],
    },
    'elektrische_verlaengerung_verkuerzung': {
        'niveau': 'A', 'duree': 15,
        'titre': "Allonger ou raccourcir une antenne",
        'objectif': "Choisir entre une bobine et un condensateur.",
        'etapes': ['Longueur mécanique ou électrique',
                   "L'exemple de l'antenne 5/8 λ", 'Une antenne trop longue',
                   'Un dipôle trop court', 'Rayonner vers l\'horizon'],
        'retirer': [
            ["\n[picture:1134", "---", "\n[question:T1-023]\n\n"],
            ["Cette plus grande longueur de brin modifie", "Cette antenne "
             "n'est toutefois pas", "Il concentre mieux la puissance vers "
             "l'horizon, comme on l'a vu avec les diagrammes de "
             "rayonnement.\n\n"],
            [r"Pour obtenir la résonance, la longueur de brin devrait être",
             "L'une des possibilités pour cela est", "Pour obtenir la "
             r"résonance, on pourrait raccourcir le brin à λ/2, ou "
             "l'allonger à 3/4 λ. Dans les deux cas, moins de puissance "
             "irait vers l'horizon. On garde donc 5/8 λ et on allonge "
             "l'antenne *électriquement*. "],
        ],
        'remplacer': [
            [r"Un exemple intéressant est l'antenne verticale "
             r"$\frac{5}{8}\lambda$, d'une longueur de $\qty{0.625}{\lambda}$ "
             "en équivalent", "Un exemple intéressant est l'antenne verticale "
             r"$\frac{5}{8}\lambda$"],
            [r" ordinaire ($\qty{0.25}{\lambda}$)", " ordinaire"],
            [r"la longueur de brin $\frac{5}{8}\lambda=\qty{0.625}{\lambda}$",
             "cette longueur"],
            [r"$\frac{3}{4}\lambda=\qty{0.75}{\lambda}$.",
             r"$\frac{3}{4}\lambda$."],
            ["\n[question:AG108]", "\nLa longueur du dipôle doit valoir "
             "environ λ/2. À 3,6 MHz, c'est un peu plus de 40 m. Avec deux "
             "fois 15 m, il est trop court.\n\n[question:AG108]\n\n"
             + CINQ_HUITIEMES],
        ],
        'corriges': {
            'AG106': "Une bobine allonge électriquement l'antenne.",
            'AG107': "Un condensateur raccourcit électriquement l'antenne.",
            'AG108': "30 m au lieu de 40 m environ : trop court, donc une "
                     "bobine dans chaque brin.",
            'AG223': "Au-delà de 5/8 λ, le lobe se relève. C'est la réponse "
                     "attendue, bien que le résultat réel dépende beaucoup "
                     "du sol.",
        },
        'figures': {
            '650': CINQ_ALT,
            '563': "Brin vertical plus long qu'un quart d'onde, avec un "
                   "condensateur à sa base et quatre radians d'un quart "
                   "d'onde.",
            '1134': VERTICALES_ALT,
        },
        'essentiel': [
            "Trop courte : capacitive, on ajoute une bobine.",
            "Trop longue : inductive, on ajoute un condensateur.",
            "5/8 λ donne le rayonnement le plus rasant contre la terre.",
        ],
    },
    'traps': {
        'niveau': 'A', 'duree': 18,
        'titre': "Les traps",
        'objectif': "Comprendre le dipôle à circuits bouchons.",
        'etapes': ['Un circuit bouchon dans chaque brin', 'Trois cas',
                   'À la résonance du trap', 'Au-dessous de sa résonance',
                   'Au-dessus de sa résonance', 'Trois bandes et plus'],
        'couper': ["Le cas de la résonance est d'abord"],
        'retirer': [
            ["Nous avons déjà fait connaissance avec les antennes "
             "multibandes", "Aux multiples pairs de la fréquence",
             "Un dipôle demi-onde alimenté au centre fonctionne aussi sur les "
             "multiples impairs de sa fréquence. Prévu pour 3,5 MHz, il "
             "résonne ainsi vers 10,5 MHz et 17,5 MHz.\n\n"],
            ["Cet applet permet d'étudier", "Le cas de la résonance", ""],
        ],
        'remplacer': [
            ["il peut même être résonant à p. ex. "
             r"$\qty{14}{\mega\hertz}$.", "le dipôle peut même devenir "
             r"résonant sur une autre bande, p. ex. à "
             r"$\qty{14}{\mega\hertz}$."],
            [r"(p. ex. $\qty{7.05}{\mega\hertz}$ sur notre figure)",
             r"(p. ex. $\qty{7,05}{\mega\hertz}$ sur la figure de la "
             "question)"],
            [r"(p. ex. $\qty{3.5}{\mega\hertz}$ sur notre figure)",
             r"(p. ex. à $\qty{3,5}{\mega\hertz}$)"],
            ["Des paires de traps multiples permettent", "Plusieurs paires "
             "de traps permettent"],
            ["pour davantage de bandes de fréquences encore", "pour trois "
             "bandes ou plus"],
            ["\n[question:AG110]", "\n[question:AG110]\n\nLe plus connu des "
             "dipôles à traps est l'antenne *W3DZZ*, qui porte l'indicatif de "
             "son inventeur. Elle couvre plusieurs bandes, dont 80 m et "
             "40 m."],
            ["Réponse en fréquence qualitative d'un circuit",
             "Allure de l'impédance d'un circuit"],
        ],
        'corriges': {
            'AG109': "Un circuit oscillant parallèle dans chaque brin : des "
                     "circuits bouchons.",
            'AG110': "Selon la fréquence, l'antenne travaille avec toute sa "
                     "longueur ou avec sa partie centrale.",
            'AG112': "7 MHz est proche de 7,05 MHz, la résonance des traps : "
                     "ils bloquent le courant.",
            'AG116': "Entre les traps : une demi-onde pour 80 m, soit 40 m. "
                     "Les traps sont accordés sur 80 m, vers 3,65 MHz.",
            'AG111': "Au-dessous de la résonance, l'effet de la bobine "
                     "l'emporte.",
            'AG113': "Au-dessus de la résonance, l'effet du condensateur "
                     "l'emporte.",
            'AG115': "Les traps b, les plus proches du centre, bloquent la "
                     "bande la plus haute : 10 m.",
            'AG114': "Les traps a viennent ensuite : bande des 15 m, soit "
                     "21,2 MHz.",
        },
        'figures': {
            '1036': "Impédance en fonction de la fréquence : une pointe "
                    "étroite à la fréquence de résonance.",
        },
        'essentiel': [
            "Trap : un circuit oscillant parallèle, ou circuit bouchon.",
            "À sa résonance, il bloque le courant.",
            "Au-dessous, il allonge ; au-dessus, il raccourcit.",
            "Les traps de la bande la plus haute sont près du centre.",
        ],
    },
    'yagi_uda_2': {
        'niveau': 'E', 'duree': 8,
        'titre': "Comment fonctionne une Yagi-Uda",
        'objectif': "Nommer les éléments et expliquer la directivité.",
        'etapes': ['Réflecteur, radiateur, directeur',
                   "D'où vient la directivité"],
        'remplacer': [
            ["Dans la classe N, nous avons déjà fait connaissance avec "
             "l'antenne directive Yagi-Uda. Le principe de fonctionnement de "
             "ces antennes est le suivant : un signal est injecté",
             "Une antenne Yagi-Uda fonctionne ainsi : un signal est injecté"],
            ["[include:applet_interferenz]\n", ""],
            [" (diagramme de directivité)", ""],
            [", dans laquelle le signal, respectivement la sensibilité en "
             "réception, est pour l'essentiel concentré.", ". C'est là que "
             "l'antenne envoie l'essentiel du signal, et qu'elle reçoit le "
             "mieux."],
        ],
        'corriges': {
            'EG111': "Le plus long est le réflecteur, le plus court le "
                     "directeur. L'élément alimenté est entre les deux.",
            'EG212': "Seul le radiateur est relié au câble. Les autres "
                     "éléments sont parasites.",
            'EG218': "Un grand lobe vers l'avant, un petit vers l'arrière : "
                     "une antenne directive.",
        },
        'figures': {
            '1048': "Trois éléments parallèles : à gauche le réflecteur, le "
                    "plus long ; au milieu le radiateur, un dipôle replié ; à "
                    "droite le directeur. La flèche de rayonnement va vers le "
                    "directeur.",
            '1049': "Une antenne Yagi-Uda sur un mât, avec un grand lobe vers "
                    "l'avant et un petit lobe vers l'arrière.",
        },
        'essentiel': [
            "Réflecteur : plus long, derrière.",
            "Radiateur : le seul élément alimenté.",
            "Directeur : plus court, devant.",
            "Les ondes s'ajoutent vers l'avant et s'annulent ailleurs.",
        ],
    },
    'yagi_uda_3': {
        'niveau': 'A', 'duree': 8,
        'titre': "Yagi longues et Yagi croisées",
        'objectif': "Prévoir l'effet du nombre d'éléments, obtenir une "
                    "polarisation circulaire.",
        'etapes': ["Plus d'éléments", 'La Yagi croisée'],
        'remplacer': [
            ["la longueur du boom.", "la longueur du support, appelé *boom*."],
            ["un angle d'ouverture plus petit.", "un *angle d'ouverture* plus "
             "petit : le lobe principal est plus étroit."],
            ["Les deux antennes peuvent aussi, à défaut, être disposées en "
             "quinconce d'un quart", "On peut aussi décaler les deux antennes "
             "d'un quart"],
            ["La différence de trajet", "Une onde à polarisation circulaire "
             "tourne sur elle-même en avançant, un peu comme un "
             "tire-bouchon. La différence de trajet"],
        ],
        'corriges': {
            'AG212': "Les éléments parasites agissent en retour sur le "
                     "radiateur, d'autant plus qu'ils sont proches.",
            'AG222': "Plus de directeurs : plus de gain, donc un lobe plus "
                     "étroit.",
            'AG126': "Un quart d'onde de retard vaut 90° : la condition de la "
                     "polarisation circulaire.",
        },
        'figures': {
            '1103': "Deux antennes Yagi-Uda sur le même support, l'une "
                    "horizontale, l'autre verticale.",
        },
        'essentiel': [
            "Plus d'éléments : plus de gain et un lobe plus étroit.",
            "Les écartements entre éléments changent l'impédance.",
            "Yagi croisée et retard de λ/4 : polarisation circulaire.",
        ],
    },
    'parabolspiegel_1': {
        'niveau': 'E', 'duree': 6,
        'titre': "La parabole",
        'objectif': "Comprendre l'antenne des micro-ondes.",
        'etapes': ['Les micro-ondes', 'Un miroir pour les ondes',
                   'Assez grande'],
        'couper': ["Ce n'est que dans le modèle idéalisé"],
        'remplacer': [
            ["va donc de quelques millimètres à quelques décimètres.",
             "va donc de 30 cm environ à 1 mm."],
            ["\n[picture:850:e_parabolspiegel_funktion:Fonctionnement d'un "
             "réflecteur parabolique]", ""],
            ["en un point situé devant celui-ci\n", "en un point situé devant "
             "celui-ci, le *foyer*.\n\n[picture:850:e_parabolspiegel_funktion:"
             "Fonctionnement d'un réflecteur parabolique]\n\nOn place au "
             "foyer une petite antenne, l'*antenne d'excitation* (en anglais "
             "« feed »). À l'émission, elle éclaire le réflecteur. À la "
             "réception, elle recueille les ondes concentrées.\n"],
        ],
        'corriges': {
            'EG113': "Une antenne isotrope n'existe pas en pratique : elle ne "
                     "sert qu'aux calculs.",
            'EG114': "Au-dessous de quelques longueurs d'onde, la parabole "
                     "concentre mal.",
        },
        'figures': {'850': PARABOLE_ALT},
        'essentiel': [
            "Micro-ondes : environ 1 à 300 GHz.",
            "Le réflecteur concentre les ondes sur l'antenne d'excitation.",
            "Son diamètre : au moins cinq longueurs d'onde.",
        ],
    },
    'parbolspiegel_2': {
        'niveau': 'A', 'duree': 7,
        'titre': "L'antenne d'excitation",
        'objectif': "Choisir l'antenne placée au foyer.",
        'etapes': ['Cornet, hélice ou dipôle', 'Le réflecteur offset'],
        'retirer': [
            ["Pour répondre aux questions suivantes", "", OFFSET],
        ],
        'remplacer': [
            ["Comme les réflecteurs paraboliques sont, ainsi qu'on l'a déjà "
             "expliqué, employés avant tout pour les micro-ondes, on utilise "
             "principalement comme antennes d'excitation celles qui "
             "conviennent au domaine des micro-ondes.", "Les réflecteurs "
             "paraboliques servent avant tout aux micro-ondes. On choisit "
             "donc une antenne d'excitation adaptée à ce domaine."],
            ["\n[picture:850:a_parabol:Réflecteur parabolique avec antenne "
             "d'excitation]", ""],
        ],
        'corriges': {
            'AG225': "Le radiateur isotrope est théorique, et la "
                     "ground-plane rayonne tout autour.",
            'AG127': "Placée en dehors du faisceau, elle ne fait plus "
                     "d'ombre.",
        },
        'figures': {
            '1105': "Un tube de section rectangulaire, le guide d'ondes, qui "
                    "s'élargit en forme de cornet.",
            '1104': "Une portion de parabole renvoie les rayons parallèles "
                    "vers une antenne placée plus bas, hors du faisceau.",
        },
        'essentiel': [
            "Au foyer : dipôle, hélice ou cornet.",
            "L'hélice produit une polarisation circulaire.",
            "Réflecteur offset : rien ne masque le faisceau.",
        ],
    },
    'antennenformen_choix': {
        'section': 'antennenformen_2',
        'niveau': 'E', 'duree': 5,
        'titre': "Quelle antenne pour quelle bande ?",
        'objectif': "Écarter les antennes qui ne conviennent pas aux ondes "
                    "courtes.",
        'etapes': ['Une question de taille'],
        'retirer': [
            ["Dans la classe N, nous avons déjà", "Aux fréquences plus "
             "élevées", ""],
            ["L'antenne à pot de blocage (Sperrtopfantenne)",
             "[question:EG107]", "Dans la question suivante, l'antenne *à pot "
             "de blocage* est entourée à sa base d'un tube long d'un quart "
             "d'onde. Ce tube empêche le courant de redescendre sur le câble. "
             "Dans la bande des 80 m, il mesurerait vingt mètres. Une "
             "Yagi-Uda croisée ou une parabole seraient tout aussi peu "
             "maniables. Quant à la W3DZZ, c'est un dipôle à traps.\n\n"],
            ["[picture:850:e_parabolantenne", "Dans la question suivante, "
             "l'antenne", ""],
        ],
        'remplacer': [
            [" (cf. [ref:e_parabolantenne])", ""],
            ["Il ne reste donc, pour les questions suivantes, que l'antenne "
             "long-fil", "Pour les ondes courtes, les antennes habituelles "
             "sont l'antenne long-fil"],
        ],
        'corriges': {
            'EG106': "Parabole, patch, fente et cornet sont des antennes de "
                     "micro-ondes.",
            'EG107': "Trois antennes filaires, faciles à tendre même sur "
                     "80 m.",
        },
        'figures': {},
        'essentiel': [
            "Ondes courtes : long-fil, Yagi-Uda, dipôle, Windom, Delta-Loop.",
            "Micro-ondes : parabole, cornet, patch.",
            "La taille d'une antenne suit la longueur d'onde.",
        ],
    },
    'standortwahl': {
        'niveau': 'E', 'duree': 5,
        'titre': "Où installer son antenne",
        'objectif': "Limiter les perturbations dès l'installation.",
        'etapes': ['Loin des câbles de la maison'],
        'remplacer': [
            ["devrait autant que possible être installée",
             "devrait, autant que possible, être installée"],
            ["\n[question:EJ110]", "\n\n[question:EJ110]"],
            ["\n[question:EG112]", "\n<attention>\nHaut et loin, mais en "
             "sécurité : jamais à proximité d'une ligne électrique aérienne. "
             "L'antenne ne doit pas pouvoir la toucher, même en tombant.\n"
             "</attention>\n\n[question:EG112]"],
        ],
        'corriges': {
            'EG223': "Dehors, l'antenne est plus loin des câbles de la "
                     "maison. Les harmoniques, elles, ne dépendent pas de "
                     "son emplacement.",
            'EJ110': "Perpendiculaire aux maisons, le fil s'éloigne vite des "
                     "câbles et ne leur est pas parallèle.",
            'EG112': "Le champ diminue avec la distance.",
        },
        'figures': {},
        'essentiel': [
            "Une antenne d'émission se place à l'extérieur.",
            "Un fil se tend perpendiculairement à la maison.",
            "Une antenne directive se place haut et loin.",
        ],
    },
    'nvis': {
        'niveau': 'A', 'duree': 8,
        'titre': "Rayonner vers le ciel (NVIS)",
        'objectif': "Couvrir quelques centaines de kilomètres en ondes "
                    "décamétriques.",
        'etapes': ["Une liaison par le haut", "L'antenne qui convient"],
        'retirer': [
            ["Si une fréquence d'émission est inférieure", "<indepth>",
             "En ondes décamétriques, l'*ionosphère*, une couche de la haute "
             "atmosphère, renvoie les ondes vers le sol. D'habitude, on vise "
             "l'horizon pour aller loin. Mais entre la portée de l'onde de "
             "sol et le point où l'onde retombe, il reste une *zone morte*, "
             "où personne ne vous entend.\n\nSi la fréquence est assez basse, "
             "l'ionosphère renvoie même une onde envoyée à la verticale. "
             "L'onde retombe alors tout autour de l'émetteur, et la zone "
             "morte disparaît. La fréquence limite s'appelle la *fréquence "
             "critique*. Elle change selon l'heure et l'activité du "
             "Soleil.\n\nCette méthode s'appelle *NVIS*, de l'anglais « Near "
             "Vertical Incidence Skywave » : onde d'espace à incidence quasi "
             "verticale. Il faut une antenne décamétrique qui rayonne vers le "
             "haut.\n\n[question:AG224]\n\n"],
            ["<attention>\nLa NVIS peut jouer", "Les antennes NVIS sont donc",
             "La NVIS permet d'établir des liaisons régionales sur quelques "
             "centaines de kilomètres, sans relais ni autre infrastructure. "
             "C'est ce qui la rend utile en situation d'urgence.\n\n"],
        ],
        'remplacer': [["[question:AG125]\n[question:AG224]",
                       "[question:AG125]"]],
        'corriges': {
            'AG224': "L'onde part à la verticale et retombe tout autour : "
                     "plus de zone morte.",
            'AG125': "Près du sol, un fil horizontal rayonne surtout vers le "
                     "haut.",
        },
        'figures': {},
        'essentiel': [
            "NVIS : rayonner presque à la verticale.",
            "La fréquence doit être inférieure à la fréquence critique.",
            "Un fil horizontal, à un quart d'onde de hauteur au plus.",
        ],
    },
}
