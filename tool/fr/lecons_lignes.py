"""Chapitre « Lignes et ROS » (options expliquées dans lecons.py)."""

CONNECTEURS = r'''
Pour relier des câbles coaxiaux, on emploie des *connecteurs coaxiaux* spéciaux. Comme les câbles, ils ont un conducteur intérieur et un conducteur extérieur. On distingue deux parties :

* la fiche (mâle), dont la broche de contact pointe vers l'extérieur ;
* le raccord (femelle), avec une ouverture de contact tournée vers l'intérieur.

Le boîtier métallique est relié au conducteur extérieur du câble, c'est-à-dire au blindage. Les conducteurs intérieurs du connecteur et du câble sont reliés entre eux, le plus souvent par soudure ou sertissage.

<attention>
Les connecteurs coaxiaux sont fragiles. Vissez toujours les fiches soigneusement et fermement.
</attention>

Le choix du connecteur dépend surtout de la fréquence et de la puissance d'émission, mais aussi du type de câble. Le connecteur devrait avoir la même *impédance caractéristique* que le câble, pour éviter des réflexions indésirables.

---

Pour l'ensemble des ondes décamétriques, et jusqu'à la bande des 2 m, on emploie fréquemment le connecteur *PL*. C'est une liaison vissée.

[photo:69:pl_fiche:Fiche PL]

[photo:70:pl_embase:Embase PL]

<attention>
Le connecteur PL est aussi appelé *connecteur UHF*. Ce nom est trompeur : il n'est pas du tout adapté aux fréquences UHF et au-delà.
</attention>

[question:NG202]

---

Les connecteurs PL ne conviennent ni aux fréquences au-dessus de la VHF, ni aux puissances particulièrement élevées. On emploie alors le plus souvent les connecteurs *N*, de qualité supérieure. Ils s'utilisent jusque dans le domaine du gigahertz et se vissent aussi. On les reconnaît aux contacts à ressort autour de la broche centrale.

[photo:73:n_embase:Embase N et fiche N]

<attention>
Ne confondez jamais les connecteurs PL et N. Une fiche PL enfoncée dans une embase N peut la détruire.
</attention>

[question:NG204]

[question:EG303]

---

Pour les postes de faible puissance, jusqu'à la bande des 70 cm, et sur les appareils de mesure, on emploie les connecteurs *BNC*. Leur particularité est le verrouillage à baïonnette. Pour l'ouvrir, on tourne simplement le verrou d'environ un quart de tour.

[photo:71:bnc:Adaptateur coudé BNC, fiche à gauche et raccord à droite]

[question:NG203]

---

Les connecteurs *SMA* sont de plus en plus employés. Ils sont petits et conviennent aux très hautes fréquences. On les trouve aussi sur les appareils de mesure haute fréquence.

[photo:74:sma:Fiche SMA, ici fortement agrandie]

<attention>
Il existe une variante, le connecteur *Reverse-SMA*. La broche centrale et l'ouverture y sont échangées. Les deux variantes se confondent facilement.
</attention>

[question:NG205]

Pour les fréquences hautes et très hautes, les connecteurs N et SMA sont les mieux adaptés.

[question:NG206]
'''

TOS = r'''
En France, on emploie deux grandeurs voisines, qu'il ne faut pas confondre : le ROS et le *TOS*, le taux d'ondes stationnaires.

Sur la ligne, l'onde directe a une tension $U_d$ et l'onde réfléchie une tension $U_r$. Le TOS est le rapport des deux, donné en pour cent :

$\textrm{TOS} = \frac{U_r}{U_d}$

Sans réflexion, le TOS est de 0 %. Si tout est réfléchi, il est de 100 %.

[question:R2-006]

<attention>
Dans la conversation, beaucoup de radioamateurs disent « TOS » pour parler du ROS. Regardez la valeur : un nombre à partir de 1 est un ROS, un pourcentage est un TOS.
</attention>

---

Le TOS et le ROS décrivent la même chose. On passe de l'un à l'autre :

$\textrm{ROS} = \frac{1 + \textrm{TOS}}{1 - \textrm{TOS}}$

$\textrm{TOS} = \frac{\textrm{ROS} - 1}{\textrm{ROS} + 1}$

Dans ces formules, le TOS s'écrit en nombre décimal : 20 % devient 0,2.

[question:R2-007]

[question:R2-008]

[question:R2-005]

---

Un wattmètre donne des puissances, pas des tensions. La puissance varie comme le carré de la tension. Il faut donc prendre une racine carrée :

$\textrm{TOS} = \sqrt{\frac{P_r}{P_d}}$

Exemple : pour un ROS de 3, le TOS est de 50 %. La puissance réfléchie est alors 0,5 × 0,5 = 0,25, soit 25 % de la puissance directe.

[question:R2-009]

La puissance que la charge reçoit est la différence entre la puissance directe et la puissance réfléchie.

[question:R2-010]
'''

VELOCITE = r'''
Dans un câble coaxial, l'onde électromagnétique se trouve pour l'essentiel dans le diélectrique, entre les deux conducteurs. Elle y avance moins vite que dans l'espace libre. Le *coefficient de vélocité* $k_v$ indique le rapport des deux vitesses.

[question:AG314]

[question:T1-027]

Seul le diélectrique joue un rôle. Le diamètre du câble n'en a pas. Avec la permittivité relative $\epsilon_r$ du diélectrique, on trouve :

$k_v = \frac{1}{\sqrt{\epsilon_r}}$

Pour le polyéthylène massif, la permittivité relative est de 2,29 :

$k_v = \frac{1}{\sqrt{2{,}29}} \approx 0{,}66$

[question:AG315]

---

Dans une ligne bifilaire à l'air, l'onde se trouve pour l'essentiel dans l'air, entre les conducteurs. Le coefficient de vélocité est donc voisin de 1, comme dans l'espace libre.

[question:AG313]

---

Le coefficient de vélocité donne aussi la longueur à laquelle il faut couper un câble. La longueur mécanique est la longueur électrique multipliée par $k_v$ :

$L_{\textrm{méc}} = k_v \cdot L_{\textrm{élec}}$

Exemple : on cherche un câble long d'une longueur d'onde électrique à 145 MHz. La longueur d'onde est de 300 / 145 ≈ 2,07 m. Le câble doit mesurer 0,66 × 2,07 ≈ 1,37 m.

[question:AG316]

Pour un quart d'onde, on divise encore par 4.

[question:AG317]

[question:T1-028]
'''

TROMPEUR = r'''
L'effet de l'atténuation de la ligne sur le ROS est trompeur. Plus une ligne a de pertes, plus le ROS mesuré à son entrée peut paraître petit, donc « bon ». Une ligne à pertes affaiblit en effet deux fois l'onde réfléchie : à l'aller, puis au retour.

Prenons une ligne dont l'extrémité est ouverte ou en court-circuit. *Là-bas*, 100 % de l'énergie est réfléchie et le ROS est infini. Si la moitié de la puissance se perd à l'aller, puis encore la moitié au retour, il n'en revient que le quart. Un ROS-mètre placé du côté de l'émetteur indique donc un ROS de 3, ce qui correspond à 25 % de puissance réfléchie.

[question:AG402]

[question:AG403]

---

Avec une atténuation de 5 dB, l'onde perd 5 dB à l'aller et 5 dB au retour, soit 10 dB en tout. La puissance réfléchie qui revient à l'entrée n'est plus que le dixième de la puissance directe :

$s = \frac{\sqrt{1} + \sqrt{0{,}1}}{\sqrt{1} - \sqrt{0{,}1}} \approx 1{,}92$

Le ROS paraît bon, alors qu'aucune antenne n'est raccordée !

[question:AG404]

[question:NG208]
'''

QUART_ONDE = r'''
Toutes les antennes n'ont pas à leur point d'alimentation l'impédance voulue. Si elle s'écarte par exemple des 50 Ω usuels, il faut l'adapter pour transmettre la puissance avec le moins de pertes possible. On *transforme* alors l'impédance existante en une autre. On emploie souvent :

* des transformateurs ;
* des lignes quart d'onde ;
* des réseaux d'adaptation à bobines et condensateurs.

Une ligne quart d'onde *inverse* l'impédance. Une résistance plus petite que l'impédance caractéristique de la ligne devient plus grande, et une résistance plus grande devient plus petite. Un court-circuit devient une très haute impédance. Une extrémité ouverte devient presque un court-circuit.

[question:AG410]

[question:AG409]

---

Avec une ligne demi-onde, l'effet se produit deux fois et s'annule. On retrouve à l'entrée l'impédance placée au bout, *quelle que soit* l'impédance caractéristique de la ligne.

[question:AG412]

[question:AG416]

[question:T1-026]

---

Rappel : un dipôle demi-onde est alimenté en courant, donc à basse impédance. Un dipôle onde entière est alimenté en tension, donc à haute impédance.

[question:AG413]

[question:AG414]

[question:AG415]

---

Pour obtenir une valeur précise, on choisit l'impédance caractéristique de la ligne quart d'onde. C'est la moyenne géométrique de la résistance de charge $Z_A$ et de la résistance voulue à l'entrée $Z_E$ :

$Z = \sqrt{Z_E \cdot Z_A}$

[question:AG417]

[question:AG418]

[question:R2-001]

[question:R2-016]

On peut aussi chercher l'impédance d'entrée, quand la ligne est connue :

$Z_E = \frac{Z^2}{Z_A}$

[question:R2-015]
'''

BOITE = r'''
Des bobines et des condensateurs servent souvent à adapter une impédance. On rencontre fréquemment le *filtre en pi*. Il transforme l'impédance et agit en même temps comme un passe-bas, qui affaiblit les harmoniques. Il peut servir de *boîte d'accord* d'antenne.

<indepth>
Le nom « filtre en pi » vient de la disposition des composants sur le schéma, qui rappelle la lettre grecque π. Il n'a rien à voir avec le nombre π.
</indepth>

[question:AG406]

---

Une boîte d'accord placée près de l'émetteur lui présente l'impédance qu'il attend, en général 50 Ω. L'émetteur peut alors fournir toute sa puissance.

[question:R2-019]

Sans cette adaptation, un étage final à transistors est en danger. Beaucoup d'émetteurs réduisent d'eux-mêmes leur puissance quand le ROS est élevé.

[question:R2-029]

<attention>
La boîte d'accord n'agit que du côté de l'émetteur. Entre elle et l'antenne, le ROS sur le câble ne change pas, et les pertes qu'il entraîne non plus. Pour les supprimer, il faut adapter l'antenne elle-même.
</attention>

[question:R2-020]
'''

COURANTS_ALT = ("Coupe d'un câble coaxial relié à un dipôle. Le courant I1 "
                "circule dans le conducteur intérieur et, en sens opposé, sur "
                "la face interne du blindage. Sur la face externe descend le "
                "courant de gaine I3. Le second brin ne reçoit que "
                "I2 = I1 − I3.")
CROISEES_ALT = ("Appareil à deux aiguilles qui se croisent sur un cadran. Des "
                "courbes vertes donnent le ROS.")
ECHELLE_ALT = ("Un mât au coucher du soleil, avec une longue échelle à "
               "grenouilles qui monte en oblique vers l'antenne.")

LECONS = {
    'uebertragungsleitungen': {
        'niveau': 'N', 'duree': 5,
        'titre': 'Le câble coaxial',
        'objectif': "Connaître la constitution d'un câble coaxial et ses deux "
                    "caractéristiques principales.",
        'etapes': ["De l'émetteur à l'antenne", 'Les pertes',
                   "L'impédance caractéristique"],
        'couper': ['Mais même dans le meilleur câble',
                   'Une autre caractéristique importante'],
        'remplacer': [
            ["appelés dans le langage technique des lignes de transmission",
             "appelés *lignes de transmission*"],
            ["* épais ou fins", "\n* épais ou fins"],
        ],
        'corriges': {
            'NG207': "Un câble court et de bonne qualité compte d'autant plus "
                     "que la fréquence est élevée.",
            'NG201': "50 Ω pour la radio, 75 Ω pour la télévision, plus "
                     "rarement 60 Ω. Les valeurs de 240 Ω, 300 Ω ou 600 Ω "
                     "sont celles de lignes bifilaires.",
        },
        'figures': {
            '65': "Câble coaxial ouvert : gaine noire, tresse de cuivre, "
                  "isolant translucide et conducteur central en cuivre.",
            '66': "Cinq câbles coaxiaux dénudés, de 16,4 mm à 2,8 mm de "
                  "diamètre, dont le RG213, le RG223, le RG58 et le RG174.",
        },
        'essentiel': [
            "Un câble coaxial a un conducteur intérieur et un conducteur "
            "extérieur, le blindage.",
            "Les pertes augmentent avec la longueur et avec la fréquence.",
            "L'impédance caractéristique ne dépend pas de la longueur. En "
            "radio, elle est de 50 Ω.",
        ],
    },
    'koaxsteckverbinder': {
        'niveau': 'N', 'duree': 8,
        'titre': 'Les connecteurs coaxiaux',
        'objectif': "Reconnaître les connecteurs PL, N, BNC et SMA.",
        'etapes': ['Fiche et raccord', 'Le connecteur PL',
                   'Le connecteur N', 'Le connecteur BNC',
                   'Le connecteur SMA'],
        'texte': CONNECTEURS,
        'corriges': {
            'NG202': "Fiche PL : grosse broche pleine au centre et bague "
                     "vissée. L'embase a un bord cranté.",
            'NG204': "Connecteur N : bague vissée et contacts à ressort "
                     "autour de la broche.",
            'EG303': "Le connecteur N tient les fortes puissances jusqu'aux "
                     "gigahertz. Le SMA monte aussi en fréquence, mais il est "
                     "trop petit pour les fortes puissances.",
            'NG203': "Les deux ergots du raccord et la bague à encoches : "
                     "c'est la baïonnette du BNC.",
            'NG205': "Un petit connecteur, avec un écrou à six pans : c'est "
                     "le SMA.",
            'NG206': "PL, aussi appelé « UHF », ne convient pas au-dessus de "
                     "la bande des 2 m, malgré son nom.",
        },
        'figures': {
            '69': "Fiche PL : bague moletée et grosse broche centrale.",
            '70': "Embase PL : filetage extérieur et bord cranté.",
            '73': "À gauche une embase N, à droite une fiche N avec ses "
                  "contacts à ressort autour de la broche.",
            '71': "Adaptateur BNC coudé, avec sa bague à baïonnette.",
            '74': "Petite fiche SMA dorée avec un écrou à six pans.",
        },
        'essentiel': [
            "PL : vissé, jusqu'à la bande des 2 m.",
            "N : vissé, fortes puissances, jusqu'aux gigahertz.",
            "BNC : baïonnette, faibles puissances et mesure.",
            "SMA : petit, vissé, très hautes fréquences.",
        ],
    },
    'uebertragungsleitungen_2': {
        'niveau': 'E', 'duree': 7,
        'titre': 'Coaxial ou bifilaire',
        'objectif': "Comparer le câble coaxial et la ligne bifilaire.",
        'etapes': ["Ce qui fixe l'impédance", 'Deux sortes de lignes',
                   'Symétrique ou asymétrique', 'Pertes et tension'],
        'couper': ['Des lignes HF importantes'],
        'retirer': [
            ["---\n\n\n[photo:73", "", ""],
        ],
        'remplacer': [
            ["[question:EG301]", "[question:EG301]\n\n[question:R2-024]"],
            ["présentes (le blindage ne présente pas de tension par rapport à "
             "la terre).\n\n---\n\n[question:EG304]",
             "présentes (le blindage ne présente pas de tension par rapport à "
             "la terre). La ligne est *asymétrique*. Dans une ligne "
             "bifilaire, les deux conducteurs sont identiques : elle est "
             "*symétrique*.\n\n[question:EG304]\n\n[question:R2-021]\n\n---"],
            ["Dans les câbles coaxiaux, les deux conducteurs ont",
             "---\n\nDans les câbles coaxiaux, les deux conducteurs ont"],
            ["[question:EG305]", "[question:EG305]\n\n[question:R2-022]"],
            ["et une partie de la puissance peut être découplée",
             "et une partie de la puissance peut s'échapper"],
        ],
        'corriges': {
            'EG301': "Elle dépend de la forme de la ligne, vue en coupe, et "
                     "de l'isolant. La longueur et la charge n'y changent "
                     "rien.",
            'EG302': "Le blindage garde l'énergie à l'intérieur du câble.",
            'EG304': "Un conducteur au centre, l'autre autour : la ligne est "
                     "asymétrique.",
            'EG306': "Un câble HF peut rayonner un peu. Tout près des câbles "
                     "du secteur, il peut y injecter de la haute fréquence.",
            'EG305': "Il y a surtout de l'air entre les deux fils : peu de "
                     "pertes, et une bonne tenue aux tensions élevées.",
        },
        'figures': {
            '65': "Câble coaxial ouvert : gaine, blindage tressé, "
                  "diélectrique et conducteur intérieur.",
            '324': ECHELLE_ALT,
        },
        'essentiel': [
            "L'impédance caractéristique dépend de la section de la ligne, "
            "pas de sa longueur ni de ce qu'on y raccorde.",
            "Coaxial : asymétrique et blindé.",
            "Bifilaire : symétrique, moins de pertes, meilleure tenue en "
            "tension.",
        ],
    },
    'kabeldaempfung_1': {
        'niveau': 'E', 'duree': 9,
        'titre': "L'atténuation d'un câble",
        'objectif': "Calculer les pertes d'un câble en décibels.",
        'etapes': ['Des pertes en décibels', 'La somme des pertes',
                   'La longueur du câble', 'Les lignes qui perdent le moins'],
        'couper': ['Par pertes de câble, on entend'],
        'retirer': [
            ["On peut ensuite convertir ce facteur", "[question:EG309]",
             "On convertit ensuite ce facteur en décibels : 2 donne 3 dB, 4 "
             "donne 6 dB et 10 donne 10 dB.\n\n"],
            ["[picture:202", "L'atténuation est souvent indiquée",
             "Les fiches techniques des câbles donnent leur atténuation à "
             "plusieurs fréquences. "],
            ["[question:EG312]", "",
             "[question:EG311]\n\n[question:R2-011]\n\nL'atténuation peut "
             "aussi être donnée par mètre. On la multiplie alors par la "
             "longueur.\n\n[question:R2-013]\n\n[question:R2-012]\n\n"
             "[question:R2-014]\n\n---\n\nCe sont surtout les isolants et "
             "les gaines en plastique qui atténuent la haute fréquence. Une "
             "ligne bifilaire avec le moins d'isolant possible entre ses "
             "conducteurs a donc très peu de pertes.\n\n[question:AG311]\n"],
        ],
        'corriges': {
            'EG309': "Un quart, c'est la moitié de la moitié : "
                     "3 dB + 3 dB = 6 dB.",
            'EG310': "Un dixième de la puissance : 10 dB.",
            'EG308': "De 100 W à 50 W, la puissance est divisée par 2 : 3 dB. "
                     "Une atténuation s'écrit sans signe moins.",
            'EG307': "On n'additionne que les câbles : 2 dB + 3 dB = 5 dB. "
                     "L'amplificateur et l'antenne ne comptent pas.",
            'EG311': "20 m, c'est un cinquième de 100 m : 20 dB / 5 = 4 dB.",
            'AG311': "Il faut un grand écartement et le moins de plastique "
                     "possible, donc des entretoises étroites.",
        },
        'figures': {},
        'essentiel': [
            "Moitié de la puissance : 3 dB. Quart : 6 dB. Dixième : 10 dB.",
            "Les pertes en décibels sont proportionnelles à la longueur.",
            "Elles augmentent avec la fréquence.",
        ],
    },
    'uebertragungsleitungen_3': {
        'niveau': 'A', 'duree': 8,
        'titre': 'Mode différentiel et mode commun',
        'objectif': "Comprendre pourquoi une ligne rayonne ou non.",
        'etapes': ['Deux courants opposés', 'Le mode commun',
                   'Une ligne blindée', "Les propriétés d'un câble"],
        'couper': ["Si la ligne d'alimentation n'est en revanche",
                   "Dans le champ proche d'autres lignes",
                   'Le câble blindé le plus courant'],
        'retirer': [
            ["Dans la classe E, nous avons déjà fait connaissance",
             "Elle est constituée de deux conducteurs",
             "La ligne à conducteurs parallèles s'appelle aussi échelle à "
             "grenouilles. "],
            ["[photo:324", "Les courants des deux conducteurs", ""],
            ["Le coefficient de vélocité résulte du diélectrique",
             "Les matériaux usuels du diélectrique",
             "L'isolant placé entre les deux conducteurs s'appelle le "
             "*diélectrique*. C'est là que se trouve la plus grande partie de "
             "l'onde. "],
            ["[question:AG314]", "", "[question:AG302]\n"],
        ],
        'remplacer': [
            ["Comme câble blindé, le câble coaxial s'impose, que nous avons "
             "également déjà découvert dans la classe E. Les câbles",
             "Le câble blindé le plus courant est le câble coaxial. Les "
             "câbles"],
            ["* l'atténuation de câble et le\n* coefficient de vélocité,\n\n"
             "que nous allons examiner sous peu de plus près.",
             "* l'atténuation de câble ;\n* le coefficient de vélocité.\n\n"],
            ["* l'impédance caractéristique,", "* l'impédance "
             "caractéristique ;"],
        ],
        'corriges': {
            'AG312': "Même valeur et signe opposé partout : les deux champs "
                     "s'annulent au loin.",
            'AG301': "Le blindage évite que la ligne rayonne dans la maison.",
            'AG303': "Le rayon de courbure est une propriété mécanique. "
                     "L'affaiblissement de réflexion dépend de la charge.",
            'AG302': "Le pertinax et l'époxy servent aux circuits imprimés, "
                     "pas aux câbles.",
        },
        'figures': {
            '1107': "Deux fils parallèles entre un générateur et une "
                    "résistance. Sur chacun, une courbe de tension U et une "
                    "courbe de courant I. À chaque endroit, elles sont "
                    "opposées d'un fil à l'autre.",
        },
        'essentiel': [
            "Mode différentiel : deux courants égaux et opposés. La ligne "
            "rayonne peu.",
            "Mode commun : une partie du courant va dans le même sens. La "
            "ligne rayonne.",
            "Un câble coaxial se décrit par son impédance caractéristique, "
            "son atténuation et son coefficient de vélocité.",
        ],
    },
    'wellenwiderstand': {
        'niveau': 'A', 'duree': 9,
        'titre': "Calculer l'impédance caractéristique",
        'objectif': "Trouver l'impédance d'une ligne à partir de ses "
                    "dimensions ou de sa fiche technique.",
        'etapes': ['Bobines et condensateurs répartis', 'La ligne bifilaire',
                   'Le câble coaxial', "L'adaptation"],
        'couper': ["Si ces capacités et inductances",
                   "L'impédance caractéristique $Z_0$ d'une ligne coaxiale",
                   "Lorsqu'une ligne est fermée"],
        'retirer': [
            ["\n| X: Propriété", "Le tableau [ref:a_rg58] donne",
             "\n| l: Propriété | X: Valeur |\n"
             "| Impédance | 50 Ω |\n"
             "| Capacité par mètre | 100 pF |\n"
             "| Inductance par mètre | 0,25 µH |\n"
             "| Vitesse de l'onde | 66 % de celle de la lumière |\n"
             "[table:a_rg58:Données techniques d'un câble coaxial RG-58]\n\n"],
        ],
        'remplacer': [
            ["le recueil de formules propose des formules fondées",
             "on emploie des formules fondées"],
            ["L'équation donnée dans le recueil de formules vaut pour",
             "L'équation suivante vaut pour"],
            ["Le recueil de formules nous donne :", "La formule est :"],
            ["dépend p. ex. de l'entraxe", "dépend de l'entraxe"],
            ["Ici, $\\ln$ est le logarithme népérien.\n",
             "Ici, ln est le logarithme népérien.\n"],
            ["Ici, $\\ln$ est le logarithme népérien et",
             "Ici, ln est le logarithme népérien et"],
            ["[question:AG306]\n[question:AG307]",
             "[question:R2-023]\n\n[question:AG306]\n\n[question:AG307]"],
            ["[question:AG304]", "[question:AG304]\n\n[question:R2-026]"],
            ["= \\sqrt{2500} = \\qty{50}{\\ohm}$",
             "= \\sqrt{2500} = \\qty{50}{\\ohm}$\n\n[question:T1-029]"],
        ],
        'corriges': {
            'AG305': "a / d = 200 / 2 = 100. "
                     "120 Ω × ln(2 × 100) = 120 Ω × 5,3 ≈ 635 Ω.",
            'AG306': "Dans l'air, la permittivité relative est de 1. "
                     "60 Ω × ln(5 / 1) = 60 Ω × 1,61 ≈ 97 Ω.",
            'AG307': "D est le diamètre de l'isolant : 4,4 mm. Le diamètre "
                     "extérieur de 7,4 mm est un piège. "
                     "60 / √2,29 × ln(4,4 / 0,7) ≈ 73 Ω, donc environ 75 Ω.",
            'AG304': "L'adaptation compare la charge à la ligne. 50 Ω n'est "
                     "juste que pour une ligne de 50 Ω.",
        },
        'figures': {
            '1108': "Une ligne dessinée comme une suite de petites bobines "
                    "L′ en série et de petits condensateurs C′ vers le "
                    "conducteur de retour.",
        },
        'essentiel': [
            "Impédance caractéristique : racine de L′ / C′.",
            "Coaxial : elle dépend du rapport des diamètres et de l'isolant.",
            "Adaptation : la charge est égale à l'impédance caractéristique. "
            "Rien n'est réfléchi.",
        ],
    },
    'vitesse_dans_le_cable': {
        'niveau': 'A', 'duree': 8,
        'section': 'verkuerzungsfaktor_2',
        'titre': "La vitesse de l'onde dans un câble",
        'objectif': "Calculer la longueur à laquelle couper un câble.",
        'etapes': ['Le coefficient de vélocité', 'La ligne à air',
                   'Couper à la bonne longueur'],
        'texte': VELOCITE,
        'corriges': {
            'AG314': "Le diélectrique ralentit l'onde.",
            'AG315': "1 / √2,29 ≈ 0,66 pour le polyéthylène massif.",
            'AG313': "Il n'y a presque que de l'air entre les fils : le "
                     "coefficient est voisin de 1.",
            'AG316': "300 / 145 ≈ 2,07 m, puis 2,07 m × 0,66 ≈ 1,37 m.",
            'AG317': "2,07 m / 4 ≈ 51,7 cm, puis 51,7 cm × 0,66 ≈ 34,2 cm.",
        },
        'figures': {},
        'essentiel': [
            "Dans un câble, l'onde va moins vite que dans l'espace libre.",
            "Coefficient de vélocité : 0,66 avec du polyéthylène massif, "
            "environ 1 pour une ligne à air.",
            "Longueur à couper = longueur électrique × coefficient de "
            "vélocité.",
        ],
    },
    'swr': {
        'niveau': 'N', 'duree': 10,
        'titre': "L'adaptation et le ROS",
        'objectif': "Comprendre ce que dit un ROS-mètre.",
        'etapes': ["L'adaptation", 'Mesurer le ROS', "Le ROS à l'écran",
                   'Brancher un ROS-mètre', 'Un mauvais ROS'],
        'couper': ["La qualité de l'adaptation de l'antenne se mesure"],
        'retirer': [
            ["Comme nous l'avons appris, les postes",
             "Les antennes possèdent elles aussi",
             "Les postes radioamateur et leurs lignes ont le plus souvent une "
             "impédance caractéristique de 50 Ω. Quand deux impédances "
             "différentes se rencontrent, une partie de l'onde est "
             "réfléchie.\n\n"],
            ["On utilise le plus souvent l'abréviation",
             "Pour déterminer le ROS",
             "On l'abrège *ROS*. Sur les appareils, on lit en général "
             "« SWR », pour « standing wave ratio » en anglais. "],
            ["<indepth>\nUn ROS-mètre mesure simultanément", "[photo:143", "<indepth>\nUn ROS-mètre mesure en même temps la "
             "puissance directe, qui va vers l'antenne, et la puissance "
             "réfléchie, qui en revient. L'appareil à aiguilles croisées les "
             "affiche séparément.\n</indepth>\n\n"],
            ["<attention>\nROS-mètre et S-mètre", "[question:NF101]",
             "<attention>\nNe confondez pas le ROS-mètre (« SWR ») et le "
             "S-mètre (« S »). Le premier mesure le rapport d'ondes "
             "stationnaires à l'émission, le second la force du signal à la "
             "réception.\n</attention>\n\n"],
            ["Si une antenne mal adaptée est raccordée à un poste", "", ""],
        ],
        'remplacer': [
            ["(p. ex. le câble coaxial)", "(par exemple un câble coaxial)"],
            ["Schéma de principe — ROS-mètre entre", "Le ROS-mètre se place "
             "entre"],
            ["appelé en abrégé *ROS-mètre* ou *ROS-mètre*",
             "appelé *ROS-mètre*"],
            ["on suit la ligne verte vers le bas depuis l'intersection des "
             "deux aiguilles", "on suit la courbe verte depuis le croisement "
             "des aiguilles"],
            ["Outre les deux valeurs de *ROS* $\\num{1}$ et infini "
             "($\\infty$), les valeurs $\\num{2}$ et $\\num{3}$ sont "
             "marquantes.", "Deux autres valeurs sont utiles à retenir."],
            ["(par exemple un câble coaxial), le ROS-mètre affiche",
             "(par exemple un câble coaxial), le ROS-mètre affiche"],
        ],
        'corriges': {
            'NI201': "Le ROS-mètre compare l'onde directe et l'onde "
                     "réfléchie.",
            'NF101': "L'écran indique « SWR », de 1 à l'infini : c'est le "
                     "ROS. L'échelle « S » est celle du S-mètre.",
            'NI202': "Le ROS-mètre se place entre l'émetteur-récepteur et "
                     "l'antenne.",
            'NG301': "1 est la meilleure valeur possible. Un ROS ne peut pas "
                     "être inférieur à 1.",
            'NI203': "Rien n'est réfléchi : le ROS vaut 1.",
            'NG302': "« SWR » est le nom anglais du ROS. L'affichage est "
                     "presque à l'infini : l'antenne est mal adaptée, ou la "
                     "ligne est abîmée.",
            'NG303': "Une partie du signal revient vers l'émetteur, et le ROS "
                     "augmente.",
        },
        'figures': {
            '144': "Boîtier noir avec un cadran gradué en watts et en « SWR », "
                   "deux commutateurs et un bouton d'étalonnage.",
            '143': CROISEES_ALT,
            '67': "Écran d'un émetteur-récepteur sur 144,315 MHz. Sous "
                  "l'échelle « S », une échelle « SWR » va de 1 à l'infini.",
            '670': "Un émetteur-récepteur, un ROS-mètre, puis l'antenne. Une "
                   "flèche « Incident » va vers l'antenne, une flèche "
                   "« Réfléchi » en revient.",
        },
        'essentiel': [
            "Antenne et ligne de même impédance : adaptation, ROS de 1.",
            "Ligne ouverte ou en court-circuit : tout est réfléchi, ROS "
            "infini.",
            "Le ROS-mètre se place entre l'émetteur et l'antenne.",
        ],
    },
    'swr_2': {
        'niveau': 'E', 'duree': 6,
        'titre': 'ROS et puissance réfléchie',
        'objectif': "Relier le ROS à la part de puissance réfléchie.",
        'etapes': ['Calculer le ROS', 'Le cas à retenir : un ROS de 3'],
        'partout': [["P_\\text{V}", "P_d"], ["P_\\text{R}", "P_r"]],
        'retirer': [
            ["Dans la classe N, nous avons appris",
             "Le rapport d'ondes stationnaires (ROS), de symbole",
             "Un ROS de 1 signifie que rien n'est réfléchi. Un ROS infini "
             "signifie que tout est réfléchi. Voyons les valeurs comprises "
             "entre les deux.\n\n"],
        ],
        'remplacer': [
            ["Nous trouvons la relation correspondante dans le recueil de "
             "formules :", "La formule est :"],
            ["<tip>\nPour répondre aux questions suivantes, il suffit de "
             "savoir qu'un rapport", "Pour répondre aux questions suivantes, "
             "il suffit de savoir qu'un rapport"],
            ["(donc non réfléchis). \n</tip>", "(donc non réfléchis)."],
        ],
        'corriges': {
            'EG401': "ROS de 3 : 25 % de la puissance est réfléchie, soit "
                     "25 W sur 100 W.",
            'EG402': "ROS de 3 : un quart de la puissance est réfléchi.",
            'EG403': "25 % est réfléchi, donc 75 % est délivré.",
        },
        'figures': {},
        'essentiel': [
            "ROS de 1 : rien n'est réfléchi.",
            "ROS de 2 : 11 % de la puissance est réfléchie.",
            "ROS de 3 : 25 % est réfléchi, 75 % est délivré.",
        ],
    },
    'ros_et_tos': {
        'niveau': 'E', 'duree': 9,
        'section': 'swr_2',
        'titre': 'Le TOS',
        'objectif': "Distinguer le TOS du ROS et passer de l'un à l'autre.",
        'etapes': ['Un pourcentage', 'Du TOS au ROS', 'Avec des puissances'],
        'texte': TOS,
        'corriges': {},
        'figures': {},
        'essentiel': [
            "TOS : tension réfléchie sur tension directe, en pour cent.",
            "ROS = (1 + TOS) / (1 − TOS).",
            "Avec des puissances, on prend la racine carrée du rapport.",
        ],
    },
    'swr_3': {
        'niveau': 'A', 'duree': 9,
        'titre': "Trouver le ROS à partir de l'impédance",
        'objectif': "Calculer un ROS à partir de la résistance de l'antenne.",
        'etapes': ["Les ondes stationnaires", 'Le rapport des résistances',
                   'À vous de calculer'],
        'retirer': [
            ["Dans les classes N et E", "La figure [ref:a_swr] montre", ""],
            ["Exprimé mathématiquement", "[picture:978", "$s = "
             "\\frac{U_{\\textrm{max}}}{U_{\\textrm{min}}}$\n\n"],
            ["Une antenne présentant une résistance d'alimentation de "
             "$\\qty{100}",
             "Pour répondre à la question suivante",
             "[question:R2-028]\n\n---\n\nSouvent, on trouve le ROS plus "
             "simplement encore. Si l'antenne se comporte comme une "
             "résistance pure, sans effet de bobine ni de condensateur, on "
             "compare cette résistance à l'impédance caractéristique de la "
             "ligne. On divise *la plus grande valeur par la plus petite* : "
             "un ROS est toujours supérieur ou égal à 1.\n\nAvec un câble de "
             "50 Ω, une antenne de 100 Ω donne un ROS de 100 / 50 = 2. Une "
             "antenne de 10 Ω donne un ROS de 50 / 10 = 5.\n\n"
             "[question:R2-004]\n\n[question:R2-002]\n\n[question:R2-003]\n\n"
             "[question:R2-030]\n\n---\n\n"],
            ["L'effet de l'atténuation de ligne", "", "[question:R2-027]\n"],
        ],
        'remplacer': [
            ["nous devons en outre nous souvenir que la résistance d'un "
             "dipôle replié vaut un peu moins de $\\qtyrange{240}{300}"
             "{\\ohm}$", "souvenez-vous que la résistance d'un dipôle replié "
             "est de 240 Ω à 300 Ω"],
        ],
        'corriges': {
            'AG405': "Un dipôle replié a 240 Ω à 300 Ω. 240 / 75 = 3,2 et "
                     "300 / 75 = 4.",
            'AI403': "150 Ω / 50 Ω = 3.",
        },
        'figures': {
            '978': "Tension le long d'une ligne : l'enveloppe passe par des "
                   "maximums Umax et des minimums Umin. Deux maximums voisins "
                   "sont distants de λ/2.",
        },
        'essentiel': [
            "ROS = tension maximale / tension minimale sur la ligne.",
            "Avec une résistance pure : la plus grande des deux impédances "
            "divisée par la plus petite.",
            "Deux maximums de tension voisins sont distants de λ/2.",
        ],
    },
    'ros_trompeur': {
        'niveau': 'A', 'duree': 8,
        'section': 'swr_3',
        'titre': 'Un bon ROS peut tromper',
        'objectif': "Tenir compte des pertes du câble pour lire un ROS.",
        'etapes': ['Une ligne qui cache le défaut', 'Le calcul'],
        'texte': TROMPEUR,
        'corriges': {
            'AG402': "La ligne retire 3 dB à l'aller : 50 W arrivent au bout. "
                     "Tout y est réfléchi, que la ligne soit ouverte ou en "
                     "court-circuit.",
            'AG403': "Un ROS de 3 à l'entrée : 25 % de la puissance revient. "
                     "Avec 3 dB de pertes à l'aller et 3 dB au retour, cela "
                     "veut dire que tout est réfléchi à l'antenne. La ligne "
                     "est bonne, puisque la charge fictive donne 1.",
            'AG404': "5 dB à l'aller et 5 dB au retour : il revient un "
                     "dixième de la puissance, d'où un ROS d'environ 1,92.",
            'NG208': "Le câble plus long affaiblit davantage l'onde "
                     "réfléchie. L'antenne n'est pas mieux adaptée pour "
                     "autant.",
        },
        'figures': {},
        'essentiel': [
            "Les pertes du câble font paraître le ROS meilleur qu'il n'est.",
            "L'onde réfléchie est affaiblie à l'aller et au retour.",
            "Pour juger l'antenne, mesurez près d'elle.",
        ],
    },
    'swr_meter_1': {
        'niveau': 'E', 'duree': 7,
        'titre': 'Où placer le ROS-mètre',
        'objectif': "Choisir l'endroit de la mesure selon ce que l'on "
                    "cherche.",
        'etapes': ["À quoi sert l'appareil", "Pour juger l'antenne",
                   "Pour juger toute l'installation"],
        'remplacer': [
            ["l'adaptation de l'antenne, respectivement de la ligne",
             "l'adaptation de l'antenne et de la ligne"],
            ["Cela permet de répondre facilement aux questions suivantes :",
             ""],
            ["Un ROS-mètre est souvent appelé, conformément à sa "
             "construction, pont de mesure ROS.",
             "D'après sa construction, on l'appelle aussi *pont de ROS*."],
            ["[question:EI403]\n\n---\n\nComme", "[question:EI403]\n\n"
             "[question:R2-025]\n\nComme"],
            ["on suit vers le bas la ligne verte au point d'intersection des "
             "deux aiguilles", "on suit la courbe verte depuis le croisement "
             "des aiguilles"],
        ],
        'corriges': {
            'EI401': "Un ROS-mètre juge l'adaptation de l'antenne et de sa "
                     "ligne.",
            'EI402': "Le ROS-mètre compare l'onde directe et l'onde "
                     "réfléchie.",
            'EI403': "Le ROS se mesure avec un pont de ROS, c'est-à-dire un "
                     "ROS-mètre.",
            'EI404': "Placé juste avant l'antenne, il n'est pas trompé par "
                     "les pertes du câble.",
            'EI405': "Pour juger toute l'installation, il se place juste "
                     "après l'émetteur : au point 1.",
        },
        'figures': {
            '143': CROISEES_ALT,
            '1051': "Émetteur, filtre, câble de 15 m, boîte d'accord, "
                    "ROS-mètre, antenne.",
            '1052': "Émetteur, ROS-mètre, filtre, câble de 15 m, boîte "
                    "d'accord, antenne.",
        },
        'essentiel': [
            "Pour juger l'antenne : entre le câble et l'antenne.",
            "Pour juger toute l'installation : juste après l'émetteur.",
        ],
    },
    'swr_meter_2': {
        'niveau': 'A', 'duree': 9,
        'titre': "Dans un ROS-mètre",
        'objectif': "Comprendre le rôle des deux coupleurs directifs.",
        'etapes': ['Le coupleur directif', "Quand l'onde revient",
                   'Deux coupleurs opposés', 'Le schéma'],
        'couper': ["La figure [ref:a_rswr_meter] montre"],
        'partout': [['p. ex.', 'par exemple']],
        'retirer': [
            ["Dans la classe E, nous avons déjà fait connaissance",
             "Un ROS-mètre se compose en règle générale", ""],
        ],
        'remplacer': [
            ["comme le montre la figure [ref:a_richtkoppler_rechts_links], le "
             "sens du courant", "comme sur la figure ci-dessous, le sens du "
             "courant"],
            ["[picture:1110:a_richtkoppler_rechts_links:",
             "[picture:1110:a_richtkoppler_links:"],
            ["autrement dit un *ROS-mètre* :", "le *ROS-mètre* :"],
        ],
        'corriges': {
            'AI401': "Deux coupleurs, montés en sens opposés : l'un mesure "
                     "l'onde directe, l'autre l'onde réfléchie.",
            'AI402': "Une ligne traverse tout le montage, avec de chaque côté "
                     "une boucle de couplage, une diode et un indicateur : "
                     "c'est un ROS-mètre.",
        },
        'figures': {
            '1109': "Onde vers la droite. Une ligne est couplée à une ligne "
                    "voisine par trois condensateurs et par induction. À une "
                    "sortie, les tensions UC et UI s'ajoutent, à l'autre "
                    "elles s'opposent.",
            '1110': "Onde vers la gauche. Le courant est inversé, donc la "
                    "tension UI aussi. Les deux sorties échangent leur rôle.",
            '499': "Schéma d'un ROS-mètre : une ligne coaxiale, deux boucles "
                   "de couplage symétriques, chacune avec une diode, un "
                   "condensateur, une résistance, une résistance ajustable et "
                   "un indicateur.",
        },
        'essentiel': [
            "Un coupleur directif distingue le sens de l'onde.",
            "Un ROS-mètre en contient deux, montés en sens opposés.",
            "Des diodes redressent les tensions, qui sont ensuite affichées.",
        ],
    },
    'leitung_phasenverschiebung': {
        'niveau': 'A', 'duree': 5,
        'titre': "Le déphasage d'une ligne",
        'objectif': "Passer de la longueur d'une ligne au déphasage.",
        'etapes': ['Un retard dans la ligne', 'De la longueur aux degrés'],
        'couper': ["Dans les questions suivantes"],
        'retirer': [
            ["\n| X: Longueur de ligne", "À l'intérieur d'un conducteur",
             "\n"],
            ["Dans les sections suivantes", "", ""],
        ],
        'remplacer': [
            ["Dans les questions d'examen suivantes", "Dans les questions "
             "suivantes"],
            ["raison pour laquelle le câble peut être mécaniquement plus long",
             "alors que le câble est mécaniquement plus court"],
            ["Ainsi, $\\lambda / 2$ correspond par exemple exactement à "
             "$\\frac{\\qty{360}{\\degree}}{2} = \\qty{180}{\\degree}$, et "
             "$\\lambda / 4$ exactement à $\\frac{\\qty{360}{\\degree}}{4} = "
             "\\qty{90}{\\degree}$. Le tableau "
             "[ref:a_kabel_phasenverschiebung_table] donne le déphasage en "
             "fonction de la longueur de ligne.",
             "\n\n| l: Longueur | X: Déphasage |\n"
             "| $\\lambda/4$ | 90° |\n"
             "| $\\lambda/2$ | 180° |\n"
             "| $3/4\\,\\lambda$ | 270° |\n"
             "| $\\lambda$ | 360° |\n"
             "[table:dephasage:Déphasage selon la longueur de la ligne]\n"],
            [", comme nous l'avons appris, à la vitesse", " à la vitesse"],
        ],
        'corriges': {
            'AG407': "Un quart de longueur d'onde : 360° / 4 = 90°.",
            'AG408': "Une longueur d'onde entière : 360°, ce qui revient "
                     "à 0°.",
        },
        'figures': {
            '442': "Un câble coaxial de 50 Ω entre deux paires de bornes, a à "
                   "gauche et b à droite.",
        },
        'essentiel': [
            "Une longueur d'onde correspond à 360°.",
            "λ/2 : 180°. λ/4 : 90°.",
            "360° revient à 0°.",
        ],
    },
    'lecherleitung': {
        'niveau': 'A', 'duree': 9,
        'titre': 'La ligne de Lecher',
        'objectif': "Savoir ce que devient un court-circuit au bout d'une "
                    "ligne quart d'onde.",
        'etapes': ['Une ligne ouverte', 'Une ligne en court-circuit',
                   "Le quart d'onde ouvert", "Le quart d'onde en "
                   "court-circuit", "Les guides d'ondes"],
        'couper': ['Un cas particulier spécialement important'],
        'retirer': [
            ["Dans la section suivante, nous examinerons", "",
             "---\n\nAux très hautes fréquences, les pertes des lignes "
             "deviennent importantes. On emploie alors aussi des *guides "
             "d'ondes* : des tubes métalliques creux, dans lesquels l'onde se "
             "propage sans conducteur intérieur. La section du tube doit être "
             "comparable à la longueur d'onde. C'est pourquoi on les "
             "rencontre surtout à partir de quelques gigahertz.\n\n"
             "[question:T1-030]\n"],
        ],
        'remplacer': [
            [" (cf. figure [ref:a_lecherleitung_offen])", ""],
            [" (cf. figure [ref:a_lecherleitung_kurzgeschlossen])", ""],
            ["---\n\n[question:AG411]", "[question:AG411]\n\n"
             "[question:T1-025]\n\n---"],
            ["se comporte à la manière d'un *circuit oscillant parallèle à la "
             "résonance*.\n</indepth>", "se comporte à la manière d'un "
             "*circuit oscillant parallèle à la résonance*.\n</indepth>\n\n"
             "[question:T1-024]"],
        ],
        'corriges': {
            'AG320': "Plus la ligne est longue, plus la fréquence de "
                     "résonance est basse.",
            'AG411': "Le quart d'onde inverse l'impédance : une extrémité "
                     "ouverte devient presque un court-circuit.",
        },
        'figures': {
            '1112': "Ligne à deux fils ouverte au bout. La tension y est "
                    "maximale et le courant nul. Tous les quarts d'onde, "
                    "R = 0 et R = ∞ alternent.",
            '1111': "Ligne à deux fils en court-circuit au bout. Le courant y "
                    "est maximal et la tension nulle. Tous les quarts d'onde, "
                    "R = 0 et R = ∞ alternent.",
        },
        'essentiel': [
            "Tous les quarts d'onde, haute et basse impédance alternent.",
            "Quart d'onde ouvert : impédance presque nulle à l'entrée.",
            "Quart d'onde en court-circuit : impédance très élevée à "
            "l'entrée.",
        ],
    },
    'impedanztransformation': {
        'niveau': 'A', 'duree': 14,
        'titre': 'Adapter avec une ligne',
        'objectif': "Transformer une impédance avec une ligne quart d'onde.",
        'etapes': ["Le quart d'onde inverse", 'La demi-onde recopie',
                   "Le dipôle et sa ligne", 'Obtenir une valeur précise'],
        'texte': QUART_ONDE,
        'corriges': {
            'AG410': "La ligne est ouverte au bout. Un quart d'onde plus "
                     "loin, l'impédance est voisine de 0 Ω.",
            'AG409': "La ligne est en court-circuit au bout. Un quart d'onde "
                     "plus loin, l'impédance est très élevée.",
            'AG412': "Une demi-onde recopie l'impédance : 50 Ω.",
            'AG416': "Une demi-onde recopie l'impédance : 70 Ω. Les 300 Ω du "
                     "câble n'interviennent pas.",
            'AG413': "Dipôle demi-onde : basse impédance. La ligne demi-onde "
                     "la recopie.",
            'AG414': "Dipôle onde entière : haute impédance. La ligne "
                     "demi-onde la recopie.",
            'AG415': "Dipôle onde entière : haute impédance. La ligne quart "
                     "d'onde l'inverse.",
            'AG417': "√(60 × 240) = √14 400 = 120 Ω.",
            'AG418': "√(240 × 600) = √144 000 ≈ 380 Ω.",
        },
        'figures': {},
        'essentiel': [
            "Ligne quart d'onde : elle inverse l'impédance.",
            "Ligne demi-onde : elle la recopie.",
            "Impédance de la ligne quart d'onde : racine du produit des deux "
            "impédances à relier.",
        ],
    },
    'boite_accord': {
        'niveau': 'A', 'duree': 6,
        'section': 'impedanztransformation',
        'titre': "La boîte d'accord",
        'objectif': "Savoir ce que fait une boîte d'accord, et ce qu'elle ne "
                    "fait pas.",
        'etapes': ['Le filtre en pi', "Protéger l'émetteur"],
        'texte': BOITE,
        'corriges': {
            'AG406': "Une bobine en série et un condensateur variable de "
                     "chaque côté : c'est un filtre en pi, donc un passe-bas.",
        },
        'figures': {},
        'essentiel': [
            "Le filtre en pi transforme l'impédance et affaiblit les "
            "harmoniques.",
            "La boîte d'accord présente à l'émetteur l'impédance qu'il "
            "attend.",
            "Elle ne change pas le ROS entre elle et l'antenne.",
        ],
    },
    'mantelwellen_1': {
        'niveau': 'E', 'duree': 10,
        'titre': 'Les ondes de gaine',
        'objectif': "Savoir d'où viennent les ondes de gaine et comment les "
                    "éviter.",
        'etapes': ['Une ligne qui ne rayonne pas', 'Le courant de gaine',
                   "Trois surfaces dans un câble", 'Le symétriseur (balun)',
                   'La ferrite'],
        'couper': ['La figure [ref:e_mantelwellen] montre clairement'],
        'remplacer': [
            ["Mais si l'on raccorde une antenne symétrique",
             "Si l'on raccorde une antenne symétrique"],
            ["il peut néanmoins arriver que le câble coaxial rayonne malgré "
             "le blindage !", "il peut arriver que le câble coaxial rayonne "
             "malgré le blindage !"],
            ["autour de l'isolation extérieure (cf. figure "
             "[ref:e_mantelwellen])", "autour de l'isolation extérieure"],
            ["les courants dans le conducteur intérieur ne sont pas "
             "symétriques", "les courants dans les deux conducteurs ne sont "
             "pas égaux et opposés"],
            ["signe opposé, respectivement direction opposée",
             "signe opposé, donc sens opposé"],
            ["*effet de peau* (Skineffekt)", "*effet de peau*"],
            ["*bloqueur d'ondes de gaine* (Mantelwellensperre)",
             "*bloqueur d'ondes de gaine*"],
            ["[question:EG407]", "[question:EG407]\n\n[question:R2-017]"],
        ],
        'corriges': {
            'EG405': "Le câble devient une partie de l'antenne. Il rayonne "
                     "dans la maison et y capte des parasites.",
            'EG406': "Même avec la bonne impédance, il manque un symétriseur : "
                     "l'antenne est symétrique, le câble ne l'est pas.",
            'EG404': "I3 circule sur la face extérieure du blindage : c'est "
                     "le courant de gaine.",
            'EG407': "Il relie un câble asymétrique à une antenne symétrique.",
            'EG408': "La ferrite s'oppose au courant de gaine et laisse passer "
                     "le signal utile.",
        },
        'figures': {
            '633': COURANTS_ALT,
            '325': "Un câble coaxial dont quelques spires sont enroulées sur "
                   "un anneau de ferrite.",
        },
        'essentiel': [
            "Un courant sur la face extérieure du blindage fait rayonner le "
            "câble.",
            "Cela arrive quand une antenne symétrique est reliée directement "
            "au câble.",
            "Remèdes : un symétriseur (balun) ou du câble enroulé sur une "
            "ferrite.",
        ],
    },
    'mantelwellen_2': {
        'niveau': 'A', 'duree': 10,
        'titre': 'Bloquer les ondes de gaine',
        'objectif': "Comprendre la self à compensation de courant.",
        'etapes': ['Mode commun, donc onde de gaine',
                   'La self à compensation de courant',
                   "Le transformateur d'isolement",
                   "D'où viennent les ondes de gaine"],
        'couper': ["Un câble coaxial bobiné",
                   "Lorsqu'un câble coaxial est exempt"],
        'retirer': [
            ["[picture:633", "---\n\nUn transformateur", ""],
            ["Pour les antennes parfaitement symétriques, on peut employer",
             "", ""],
        ],
        'remplacer': [
            ["Nous avons déjà appris qu'un câble coaxial bobiné",
             "Un câble coaxial bobiné"],
            ["les signaux en mode différentiel — c'est-à-dire les signaux",
             "les signaux en mode différentiel, c'est-à-dire les signaux"],
            ["la même intensité — n'induisent", "la même intensité, "
             "n'induisent"],
            ["c'est-à-dire p. ex. les courants", "par exemple les courants"],
            ["C'est précisément de telles tensions sur le conducteur "
             "extérieur qui apparaissent, p. ex., lorsque nous raccordons",
             "De telles tensions apparaissent par exemple quand on raccorde"],
            ["p. ex. une antenne Groundplane", "par exemple une antenne "
             "ground-plane"],
            ["Les antennes Groundplane mal", "Les antennes ground-plane mal"],
        ],
        'corriges': {
            'AG425': "Un courant de mode commun circule toujours sur la face "
                     "extérieure du blindage.",
            'AG426': "Les courants opposés s'annulent dans le noyau et "
                     "passent. Les courants de mode commun rencontrent une "
                     "forte inductance.",
            'AJ115': "Les deux enroulements ne se touchent pas : le courant "
                     "de mode commun ne passe pas.",
            'AG427': "Trois causes : une antenne symétrique, une mauvaise mise "
                     "à la terre, ou un câble trop près de l'antenne.",
        },
        'figures': {},
        'essentiel': [
            "Onde de gaine : signal de mode commun sur le blindage.",
            "La self à compensation de courant bloque le mode commun et "
            "laisse passer le mode différentiel.",
            "Un transformateur d'isolement HF a le même effet.",
        ],
    },
    'balun_de_tension': {
        'niveau': 'A', 'duree': 7,
        'section': 'mantelwellen_2',
        'titre': 'Le balun de tension',
        'objectif': "Calculer l'impédance transformée par un balun 1:4.",
        'etapes': ["Un transformateur qui symétrise", 'Ses limites'],
        'couper': ["Cette forme de construction n'est cependant"],
        'retirer': [
            ["Idéalement, les courants circulant",
             "Pour les antennes parfaitement symétriques, on peut employer",
             ""],
        ],
        'remplacer': [
            ["Pour les antennes parfaitement symétriques, on peut employer ce "
             "que l'on appelle un balun de tension",
             "Pour les antennes parfaitement symétriques, on peut employer un "
             "*balun de tension*"],
            [" ; autrement dit, il convient de raccorder", ". Il convient "
             "donc de raccorder"],
            ["peut alors p. ex. être utile.\n\n[question:AG428]",
             "peut alors être utile.\n\n[question:AG428]"],
        ],
        'corriges': {
            'AG421': "Le câble est sur 8 spires, l'antenne sur 16. Rapport de "
                     "2, donc 4 en impédance : 50 Ω × 4 = 200 Ω.",
            'AG422': "Entre a et m, il y a la moitié des spires : l'impédance "
                     "est divisée par 4, soit 50 Ω.",
            'AG428': "I3 est un courant de gaine. Une self de mode commun le "
                     "freine.",
            'AG429': "Un arbre ou un mur près d'un seul brin rompt la "
                     "symétrie. Le câble peut aussi capter le champ de "
                     "l'antenne.",
        },
        'figures': {},
        'essentiel': [
            "Deux fois plus de spires : tension × 2, impédance × 4.",
            "Le balun de tension suppose une antenne bien symétrique.",
            "Le câble peut encore capter le champ de l'antenne : un second "
            "bloqueur aide parfois.",
        ],
    },
    'umwegleitung': {
        'niveau': 'A', 'duree': 7,
        'titre': 'La ligne de déphasage',
        'objectif': "Comprendre le symétriseur à ligne demi-onde.",
        'etapes': ['Une demi-onde de détour', 'Pourquoi un rapport de 4'],
        'couper': ['Il faut toutefois prendre garde aux impédances'],
        'retirer': [
            ["---\n\n<tip>\nPour les deux questions suivantes",
             "<indepth>", ""],
            ["---\n\n[question:AG424]", "", "[question:AG424]\n\n"
             "[question:R2-018]\n"],
        ],
        'remplacer': [
            ["Une autre possibilité de supprimer les ondes de gaine consiste "
             "à utiliser", "Une autre façon de supprimer les ondes de gaine "
             "est d'utiliser"],
            ["Il faut toutefois prendre garde",
             "[question:AG423]\n\nIl faut toutefois prendre garde"],
            ["il permet p. ex. de relier", "il permet par exemple de relier"],
        ],
        'corriges': {
            'AG420': "Une ligne de déphasage ou un balun rend l'alimentation "
                     "symétrique.",
            'AG423': "Un dipôle replié, avec une boucle de câble d'une "
                     "demi-onde. De 240 Ω à 60 Ω : l'impédance est divisée "
                     "par 4.",
            'AG424': "Chaque borne présente la moitié de 240 Ω, soit 120 Ω. "
                     "Les deux sont en parallèle sur le conducteur "
                     "intérieur : 60 Ω.",
        },
        'figures': {
            '562': "Un dipôle replié dont les deux bornes sont reliées par "
                   "une boucle de câble coaxial longue d'une demi-onde "
                   "électrique.",
        },
        'essentiel': [
            "Une ligne demi-onde déphase de 180° : les deux bornes de "
            "l'antenne reçoivent des tensions opposées.",
            "L'impédance est divisée par 4 : 240 Ω deviennent 60 Ω.",
        ],
    },
}
