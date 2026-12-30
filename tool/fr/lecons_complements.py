"""Leçons ajoutées après coup dans les premiers chapitres (voir lecons.py).

LECONS : leçons entières. AJOUTS : étapes ajoutées à des leçons existantes.
"""

LECONS = {
    'physikalische_stromrichtung': {
        'niveau': 'A', 'duree': 4,
        'titre': 'Dans quel sens va le courant ?',
        'objectif': "Distinguer le sens conventionnel du courant et le sens "
                    "de déplacement des électrons.",
        'etapes': ['Deux sens opposés'],
        'retirer': [["Nous avons déjà appris", "Mais si l'on regarde",
                     "Dans un schéma, le courant va du plus vers le moins, à "
                     "l'extérieur de la pile. C'est une convention, choisie "
                     "avant la découverte des électrons. On l'appelle le "
                     "*sens conventionnel du courant*, et c'est celui des "
                     "calculs. "]],
        'remplacer': [
            ["— à savoir les électrons — se déplacent",
             ", les électrons, se déplacent"],
            ["porteurs de charge ,", "porteurs de charge,"],
        ],
        'corriges': {
            'AB601': "Les électrons quittent le pôle moins, le trait court et "
                     "épais du symbole de la pile. Ils traversent la "
                     "résistance et reviennent au pôle plus.",
        },
        'figures': {
            '1002': "Une pile alimente un conducteur. Les électrons vont du "
                    "pôle moins vers le pôle plus. Le sens conventionnel du "
                    "courant est à l'opposé.",
        },
        'essentiel': [
            "Sens conventionnel : du plus vers le moins.",
            "Sens physique, celui des électrons : du moins vers le plus.",
        ],
    },
    'widerstand_toleranz': {
        'niveau': 'E', 'duree': 9,
        'titre': "La tolérance d'une résistance",
        'objectif': "Calculer entre quelles valeurs se situe une résistance.",
        'etapes': ['Une valeur jamais exacte', 'Calculer les deux limites',
                   "S'entraîner pour l'examen français"],
        'texte': r'''
La tolérance d'une résistance décrit de combien sa valeur réelle peut s'écarter de la valeur nominale, c'est-à-dire de la valeur indiquée. Elle s'exprime en pour cent.

Les tolérances les plus courantes sont ± 1 %, ± 2 %, ± 5 % et ± 10 %. Les résistances les plus précises sont souvent aussi les plus chères. On les emploie surtout dans les appareils de mesure.

L'anneau de tolérance est le dernier :

| l: Couleur | r: Tolérance |
| Argent | ± 10 % |
| Or | ± 5 % |
| Rouge | ± 2 % |
| Marron | ± 1 % |
[table:tolerances:Les tolérances à connaître]

[question:T2-021]

[question:T2-022]

---

Une tolérance de ± 5 % signifie que la valeur réelle se situe entre 95 % et 105 % de la valeur indiquée.

<exemple>
Une résistance de 2,2 kΩ a un anneau or.

1. L'écart possible est de 5 % de 2200 Ω, soit 110 Ω.
2. La limite basse est de 2200 − 110 = 2090 Ω.
3. La limite haute est de 2200 + 110 = 2310 Ω.

</exemple>

<tip>
Pour trouver 10 %, on décale la virgule d'un rang. Pour 5 %, on prend la moitié de ces 10 %.
</tip>

[question:EC112]

[question:EC113]

---

On vérifie une résistance à l'ohmmètre. Si la valeur mesurée sort de l'intervalle, la résistance est défectueuse.

[question:T2-001]

[question:T2-024]

[question:T2-026]
''',
        'corriges': {
            'EC112': "10 % de 5600 Ω font 560 Ω. La valeur va de 5600 − 560 = "
                     "5040 Ω à 5600 + 560 = 6160 Ω.",
            'EC113': "Vert 5, bleu 6, rouge deux zéros : 5600 Ω. Argent : "
                     "± 10 %, soit 560 Ω d'écart.",
        },
        'essentiel': [
            "Or : ± 5 %. Argent : ± 10 %.",
            "Calculer l'écart, puis le retrancher et l'ajouter à la valeur "
            "indiquée.",
        ],
    },
    'couleurs_entrainement': {
        'niveau': 'N', 'duree': 15,
        'titre': "S'entraîner : le code couleur",
        'objectif': "Lire une résistance et retrouver ses couleurs, comme à "
                    "l'examen français.",
        'etapes': ['Une couleur, un chiffre', 'Lire une résistance',
                   'Trouver les couleurs', 'Cinq bagues, deux résistances'],
        'texte': r'''
Les questions parlent d'anneaux ou de *bagues* : c'est la même chose.

Rappel, de 0 à 9 : noir, marron, rouge, orange, jaune, vert, bleu, violet, gris, blanc.

<tip>
Du rouge au violet, l'ordre est celui de l'arc-en-ciel. Le noir et le marron viennent avant, le gris et le blanc après.
</tip>

[question:T2-017]

[question:T2-018]

[question:T2-019]

[question:T2-020]

[question:T2-030]

---

Pour lire une résistance à quatre bagues :

1. Placez la bague de tolérance, or ou argent, à droite.
2. Notez les deux premiers chiffres.
3. Ajoutez autant de zéros que l'indique la troisième bague.

<attention>
Une troisième bague noire n'ajoute aucun zéro. Une troisième bague or ne donne pas de zéros non plus : on divise par 10.
</attention>

[question:T2-029]

[question:T2-003]

[question:T2-006]

[question:T2-008]

[question:T2-005]

[question:T2-009]

[question:T2-007]

[question:T2-010]

---

Dans l'autre sens, on écrit d'abord la valeur en ohms. Les deux premiers chiffres donnent les deux premières bagues. Le nombre de zéros qui restent donne la troisième.

<exemple>
Quelles sont les couleurs d'une résistance de 6,8 kΩ ?

1. 6,8 kΩ = 6800 Ω.
2. 6 : bleu. 8 : gris.
3. Il reste deux zéros : rouge.

</exemple>

[question:T2-011]

[question:T2-013]

[question:T2-015]

[question:T2-016]

[question:T2-014]

---

Avec *cinq* bagues, les trois premières sont des chiffres. La quatrième donne le nombre de zéros et la cinquième la tolérance.

[question:T2-027]

On peut aussi vous demander de lire deux résistances, puis de les grouper. En série, leurs valeurs s'ajoutent.

[question:T2-028]
''',
        'essentiel': [
            "Noir 0, marron 1, rouge 2, orange 3, jaune 4, vert 5, bleu 6, "
            "violet 7, gris 8, blanc 9.",
            "Quatre bagues : deux chiffres, le nombre de zéros, la tolérance.",
            "Cinq bagues : trois chiffres, le nombre de zéros, la tolérance.",
        ],
    },
    'leiterwiderstand': {
        'niveau': 'A', 'duree': 11,
        'titre': "La résistance d'un fil",
        'objectif': "Calculer la résistance d'un fil selon sa longueur, sa "
                    "section et sa matière.",
        'etapes': ['Longueur, section, matière', 'Calculer',
                   "L'effet de la température"],
        'texte': r'''
Un fil conduit bien le courant, mais pas parfaitement. Les électrons y rencontrent des atomes, qui les freinent.

[picture:713:a_leitermodell:Atomes (+) et électrons mobiles (−) dans un conducteur métallique]

La résistance du fil dépend de trois choses :

* sa *longueur* $l$ : si le fil est deux fois plus long, sa résistance double ;
* sa *section* $A$, c'est-à-dire la surface de sa coupe : si elle double, la résistance est divisée par deux ;
* sa *matière*, décrite par la *résistivité* $\rho$ (lire « rô »).

$R = \frac{\rho \cdot l}{A}$

[question:T6-011]

Attention au *diamètre*. La section est un disque : $A = \pi \cdot \frac{d^2}{4}$. Avec un diamètre trois fois plus grand, la section est neuf fois plus grande, et la résistance neuf fois plus petite.

[question:T6-012]

---

Voici les résistivités de quelques métaux. L'unité est pratique : c'est la résistance, en ohms, d'un fil de 1 m de long et de 1 mm² de section.

| l: Matériau | r: $\rho$ |
| Argent | 0,016 |
| Cuivre | 0,018 |
| Or | 0,022 |
| Aluminium | 0,028 |
| Laiton | 0,07 |
| Fer | 0,1 |
| Étain | 0,11 |
[table:a_spezifischer_widerstand:Résistivité de quelques métaux, en Ω·mm²/m]

<exemple>
Un fil de cuivre a une longueur de 10 m et une section de 1,5 mm².

$R = \frac{0,018 \cdot 10}{1,5} = \qty{0,12}{\ohm}$

</exemple>

[question:AB101]

Pour trouver la longueur, on retourne la formule :

$l = \frac{R \cdot A}{\rho}$

[question:AB102]

---

Quand un métal chauffe, ses atomes s'agitent davantage et gênent plus les électrons. Sa résistance augmente. On dit que son *coefficient de température* est positif.

Beaucoup de semi-conducteurs font l'inverse : ils conduisent mieux à chaud.

[question:AB103]
''',
        'corriges': {
            'AB101': "Section : π × 0,2² / 4 = 0,0314 mm². Résistance : "
                     "0,018 × 1,8 / 0,0314 ≈ 1,03 Ω. La réponse la plus "
                     "proche est 1,02 Ω.",
            'AB102': "l = 1,5 × 0,5 / 0,018 ≈ 41,7 m.",
            'AB103': "Dans un métal chaud, les électrons sont plus freinés.",
        },
        'figures': {
            '713': "Des atomes marqués plus, rangés sur deux lignes. Des "
                   "électrons marqués moins se trouvent entre eux.",
        },
        'essentiel': [
            "Plus un fil est long, plus il résiste. Plus il est gros, moins "
            "il résiste.",
            "Diamètre double : section quatre fois plus grande.",
            "Un métal chaud résiste plus.",
        ],
    },
    'widerstand_materialien': {
        'niveau': 'E', 'duree': 11,
        'titre': 'Les familles de résistances',
        'objectif': "Choisir le bon type de résistance, en particulier pour "
                    "une charge fictive.",
        'etapes': ['Trois familles à connaître', 'Pour une charge fictive'],
        'texte': r'''
Les résistances sont fabriquées avec différents matériaux. Chaque famille a son usage.

| l: Résistances | l: Usage |
| bobinées | forte puissance |
| à couche métallique | précision |
| à couche d'oxyde métallique | hautes fréquences |
| à couche de carbone | usage courant |
[table:e_eigenschaften_widerstaende:Les familles de résistances]

Les *résistances bobinées* sont faites d'un fil résistif enroulé sur un corps en céramique. Elles supportent une forte puissance. Mais un fil enroulé est aussi une bobine : elles ont une *inductance*. Elles conviennent donc au courant continu et aux basses fréquences.

[question:EC101]

Les *résistances à couche d'oxyde métallique* n'ont presque pas d'inductance et supportent bien la chaleur. Elles conviennent aux fréquences élevées.

[question:EC103]

Les *résistances à couche métallique* sont fabriquées avec une faible tolérance. Leur valeur change peu avec la température. Ce sont les résistances de précision.

[question:EC102]

Les *résistances à couche de carbone* sont bon marché, mais moins précises. Elles ont peu d'inductance.

---

Une *charge fictive* remplace l'antenne pendant un réglage. Elle transforme en chaleur la puissance de l'émetteur. Elle doit garder la même valeur, en général 50 Ω, à toutes les fréquences.

Il faut donc des résistances sans enroulement, avec le moins possible d'inductance et de capacité :

* en VHF et au-dessus, de préférence des résistances à couche d'oxyde métallique ;
* jusqu'à 50 MHz environ, des résistances à couche de carbone conviennent aussi.

Une résistance bobinée ne convient jamais.

[question:EC107]

[question:EC104]

Une seule résistance ne supporte souvent pas toute la puissance. On en monte alors plusieurs en parallèle. Dix résistances de 500 Ω en parallèle donnent 500 / 10 = 50 Ω, et chacune ne reçoit qu'un dixième de la puissance.

[question:EC106]

[question:EC105]
''',
        'corriges': {
            'EC101': "Un fil enroulé supporte une forte puissance. Son "
                     "inductance ne gêne pas en basse fréquence.",
            'EC103': "La couche d'oxyde métallique n'a presque pas "
                     "d'inductance.",
            'EC102': "Précision et stabilité : couche métallique, sans le mot "
                     "« oxyde ».",
            'EC107': "Pas d'enroulement, donc pas d'inductance.",
            'EC104': "Une inductance ou une capacité ferait varier la valeur "
                     "avec la fréquence.",
            'EC106': "500 / 10 = 50 Ω, sans enroulement. Les autres réponses "
                     "contiennent toutes un enroulement.",
            'EC105': "Montées en parallèle, elles donnent 50 Ω. Les autres "
                     "réponses emploient des résistances bobinées.",
        },
        'essentiel': [
            "Bobinée : forte puissance en basse fréquence.",
            "Couche métallique : précision. Oxyde métallique : hautes "
            "fréquences.",
            "Charge fictive : jamais de résistance bobinée.",
        ],
    },
    'widerstand_ntc_ptc': {
        'niveau': 'E', 'duree': 6,
        'titre': 'Les thermistances CTN et CTP',
        'objectif': "Reconnaître une résistance sensible à la température.",
        'etapes': ['Plus chaud, plus ou moins résistant', 'Lire le symbole'],
        'texte': r'''
La valeur d'une *thermistance* change fortement avec la température. Il en existe deux sortes :

* la *CTN* (coefficient de température négatif), ou *NTC* en anglais : quand la température monte, sa résistance *diminue* ;
* la *CTP* (coefficient de température positif), ou *PTC* en anglais : quand la température monte, sa résistance *augmente*.

On les utilise pour mesurer une température, ou pour limiter le courant à la mise en marche d'un appareil.

[question:EC108]

---

[picture:9102:e_schaltbildNtcPtc:Symboles d'une thermistance CTP et d'une thermistance CTN]

La lettre grecque $\vartheta$ (thêta) représente la température. Les deux flèches se lisent dans l'ordre :

1. La première montre la température, qui monte.
2. La seconde montre la résistance. Vers le haut, elle augmente : CTP. Vers le bas, elle diminue : CTN.

[question:EC109]

[question:EC110]

[question:EC111]

<indepth>
Deux autres symboles leur ressemblent. Avec un U à la place du $\vartheta$, la résistance dépend de la tension : c'est une *varistance* (VDR). Avec deux flèches qui arrivent sur le rectangle, elle dépend de la lumière : c'est une *photorésistance* (LDR).
</indepth>
''',
        'corriges': {
            'EC108': "Le T de NTC est celui de « température ». Une LDR est "
                     "sensible à la lumière.",
            'EC109': "Flèches opposées : la température monte, la résistance "
                     "diminue. C'est une NTC, ou CTN.",
            'EC110': "Il faut le thêta et deux flèches opposées.",
            'EC111': "Il faut le thêta et deux flèches de même sens.",
        },
        'figures': {
            '9102': "Deux rectangles barrés d'un trait oblique, marqués thêta. "
                    "CTP : deux flèches vers le haut. CTN : une flèche vers "
                    "le haut, une vers le bas.",
        },
        'essentiel': [
            "CTN (NTC) : plus chaud, moins de résistance. Flèches opposées.",
            "CTP (PTC) : plus chaud, plus de résistance. Flèches de même "
            "sens.",
        ],
    },
    'bauelemente': {
        'niveau': 'N', 'duree': 7,
        'titre': 'Reconnaître les symboles',
        'objectif': "Nommer les symboles les plus courants d'un schéma.",
        'etapes': ['Le condensateur', 'La bobine', 'Le transistor',
                   'Tous les symboles'],
        'couper': ["La figure [ref:n_bauelemente_bauteile]"],
        'remplacer': [
            ["Dans ce chapitre, nous avons déjà fait connaissance avec une "
             "grande partie des composants fondamentaux d'un schéma "
             "électrique. Il manque encore trois composants importants, dont "
             "il faut savoir reconnaître les symboles à l'examen. Le "
             "fonctionnement précis de ces composants n'est toutefois traité "
             "que dans les classes E et A.",
             "Nous connaissons déjà la pile, la résistance et l'interrupteur. "
             "Voici trois autres composants importants. Les chapitres "
             "suivants expliquent comment ils fonctionnent. Ici, il suffit "
             "de reconnaître leur symbole."],
            [" Le symbole du transistor est, dans les questions de la classe "
             "N, le seul composant à trois connexions.",
             " On le reconnaît à ses trois connexions."],
            ["récapitule tous les symboles électriques que nous avons déjà "
             "rencontrés.",
             "récapitule les symboles les plus courants."],
            ["[question:NB202]\n\n[picture:694:n_bauelemente_bauteile:"
             "Composants électriques, appareils de mesure et leurs symboles]",
             "[picture:694:n_bauelemente_bauteile:Composants électriques, "
             "appareils de mesure et leurs symboles]\n\nLa *masse* est le "
             "point de référence des tensions d'un appareil, souvent son "
             "boîtier métallique. La *terre* est une liaison avec le "
             "sol.\n\n[question:NB202]"],
        ],
        'corriges': {
            'NC201': "Deux traits parallèles : les deux plaques d'un "
                     "condensateur.",
            'NC301': "Une suite de boucles : le fil enroulé d'une bobine.",
            'NC501': "Trois connexions dans un cercle : un transistor.",
            'NB202': "Un trait qui finit sur une barre : la masse. La terre a "
                     "plusieurs barres.",
        },
        'figures': {
            '206': "Condensateurs de plusieurs formes et tailles, avec leur "
                   "symbole.",
            '207': "Bobines de plusieurs formes et tailles, avec leur "
                   "symbole.",
            '208': "Le symbole du transistor et quatre transistors, d'un "
                   "minuscule composant de surface à un gros boîtier de "
                   "puissance.",
            '694': "Douze symboles avec leur nom : batterie, résistance, "
                   "condensateur, bobine, diode, LED, interrupteur, "
                   "transistor, antenne, masse et terre, voltmètre, "
                   "ampèremètre.",
        },
        'essentiel': [
            "Condensateur : deux traits parallèles.",
            "Bobine : des boucles.",
            "Transistor : trois connexions.",
            "Masse : une seule barre.",
        ],
    },
    'lois_kirchhoff': {
        'niveau': 'N', 'duree': 6,
        'titre': 'Loi des nœuds, loi des mailles',
        'objectif': "Trouver un courant ou une tension qui manque.",
        'etapes': ['Les courants à un nœud', 'Les tensions dans une maille'],
        'texte': r'''
Un *nœud* est un point où plusieurs fils se rejoignent. Le courant ne peut ni s'y accumuler ni s'y perdre.

*Loi des nœuds* : la somme des courants qui arrivent est égale à la somme des courants qui repartent.

[picture:9103:loi_noeuds:Un nœud et quatre courants]

Ici, 6 A et 1 A arrivent, soit 7 A. Il repart 5 A et 2 A, soit 7 A également.

[question:T6-014]

---

Une *maille* est un chemin fermé dans un circuit.

*Loi des mailles* : dans une maille avec un seul générateur, les tensions aux bornes des résistances s'ajoutent pour donner la tension du générateur.

<exemple>
Une pile de 12 V alimente trois résistances en série. Deux ont à leurs bornes 4 V et 5 V. La troisième a donc 12 − 4 − 5 = 3 V.
</exemple>

[question:T6-015]

<indepth>
Ces deux lois s'appellent les lois de Kirchhoff. Les règles des montages en série et en parallèle en découlent.
</indepth>
''',
        'figures': {
            '9103': "Quatre fils se rejoignent en un point. Des courants de 6 "
                    "ampères et 1 ampère arrivent, des courants de 5 ampères "
                    "et 2 ampères repartent.",
        },
        'essentiel': [
            "Nœud : courants entrants = courants sortants.",
            "Maille : la tension du générateur est la somme des tensions des "
            "résistances.",
        ],
    },
    'groupements_entrainement': {
        'niveau': 'N', 'duree': 10,
        'titre': "S'entraîner : série et parallèle",
        'objectif': "Traiter les questions de l'examen français sur les "
                    "groupements.",
        'etapes': ['Trouver la résistance qui manque', 'Partager un courant',
                   'Quand un fil se coupe'],
        'texte': r'''
Des résistances *identiques* en parallèle se calculent de tête : on divise la valeur par leur nombre. Dans l'autre sens, le nombre de résistances est le quotient des deux valeurs.

[question:T7-008]

Si les résistances sont différentes, on passe par les inverses :

$\frac{1}{R_2} = \frac{1}{R} - \frac{1}{R_1}$

<exemple>
Que faut-il mettre en parallèle avec 60 Ω pour obtenir 40 Ω ?

1. $\frac{1}{40} - \frac{1}{60} = \frac{3}{120} - \frac{2}{120} = \frac{1}{120}$
2. Il faut donc 120 Ω.

</exemple>

[question:T7-007]

---

En parallèle, toutes les résistances ont la *même tension*. On calcule le courant de chacune avec la loi d'Ohm, puis on additionne.

[question:T7-023]

Si l'on connaît seulement le courant total, on calcule d'abord la résistance équivalente, puis la tension, puis chaque courant. Pour deux résistances, une formule va plus vite :

$I_1 = I \cdot \frac{R_2}{R_1 + R_2}$

La plus petite résistance reçoit le plus de courant.

[question:T7-021]

[question:T7-025]

---

Imaginez une guirlande de lampes.

* En *série*, une lampe grillée ouvre le circuit : tout s'éteint.
* En *parallèle*, les autres lampes restent allumées. Le courant a un chemin de moins, donc la résistance totale augmente.

[question:T7-027]

[question:T7-028]

[question:T7-030]
''',
        'essentiel': [
            "Série : même courant, les tensions et les résistances "
            "s'ajoutent.",
            "Parallèle : même tension, les courants s'ajoutent.",
            "En parallèle, la plus petite résistance reçoit le plus de "
            "courant et chauffe le plus.",
        ],
    },
    'signaux_entrainement': {
        'niveau': 'N', 'duree': 10,
        'titre': "S'entraîner : lire un signal",
        'objectif': "Traiter les questions de l'examen français sur les "
                    "signaux alternatifs.",
        'etapes': ['La tension du secteur', 'Carré et triangle',
                   'La composante continue', 'La pulsation'],
        'texte': r'''
Pour une *sinusoïde*, la valeur maximale est 1,41 fois la valeur efficace :

$U_\text{max} = \sqrt{2} \cdot U_\text{eff}$

Les 230 V du secteur sont une valeur efficace.

[question:T4-003]

---

Le facteur 1,41 ne vaut que pour une sinusoïde.

Un signal *carré* symétrique garde toujours la même valeur, tantôt positive, tantôt négative. Il chauffe une résistance autant qu'une tension continue de cette valeur. Sa valeur efficace est donc égale à sa valeur maximale.

[question:T4-015]

La valeur *crête à crête* se lit de la même façon sur tous les signaux : du point le plus bas au point le plus haut.

[question:T4-016]

---

La *composante continue* d'un signal est sa valeur moyenne. Elle est nulle pour un signal symétrique, qui passe autant de temps en positif qu'en négatif.

Le *rapport cyclique* indique quelle part de la période le signal passe à l'état haut.

<exemple>
Un signal vaut 8 V pendant un quart de la période, et 0 V le reste du temps. Son rapport cyclique est de 25 %. Sa composante continue est de 8 × 0,25 = 2 V.
</exemple>

[question:T4-023]

---

La *pulsation* ω (lire « oméga ») est une autre façon d'exprimer la fréquence. Elle compte l'angle parcouru en une seconde, en radians. Un tour vaut 2π radians, donc :

$\omega = 2\pi \cdot f$

$f = \frac{\omega}{2\pi} \approx \frac{\omega}{6,28}$

[question:T4-010]

On écrit souvent une tension sinusoïdale ainsi :

$u = U_\text{max} \cdot \sin(\omega t)$

Le nombre placé devant le sinus est la valeur maximale. Celui qui multiplie le temps est la pulsation.

[question:T4-011]
''',
        'essentiel': [
            "Sinusoïde : valeur maximale = 1,41 × valeur efficace.",
            "Carré symétrique : valeur efficace = valeur maximale.",
            "Composante continue : la valeur moyenne.",
            "Pulsation : ω = 2πf, en rad/s.",
        ],
    },
    'rauschen': {
        'niveau': 'A', 'duree': 5,
        'titre': 'Bruit et largeur de bande',
        'objectif': "Calculer de combien un filtre plus étroit réduit le "
                    "bruit.",
        'etapes': ['Moins de bande, moins de bruit'],
        'texte': r'''
Le bruit blanc est réparti également sur toutes les fréquences. Un filtre large en laisse donc entrer davantage. La puissance du bruit est *proportionnelle à la largeur de bande* : si l'on double la largeur de bande, la puissance de bruit double aussi.

[question:AB408]

En décibels, la différence entre deux largeurs de bande $B_1$ et $B_2$ est :

$\Delta P = 10 \cdot \log_{10}\left(\frac{B_1}{B_2}\right)$

<exemple>
On remplace un filtre de 2,4 kHz par un filtre de 240 Hz. Le rapport est de 10. Le bruit baisse de 10 dB.
</exemple>

[question:AB409]

<tip>
C'est pourquoi un filtre étroit aide à recevoir la télégraphie : le signal passe en entier, et une grande partie du bruit disparaît.
</tip>
''',
        'corriges': {
            'AB408': "Deux fois plus de bande laisse entrer deux fois plus de "
                     "bruit.",
            'AB409': "Le rapport des largeurs est de 2,5 / 0,5 = 5. "
                     "10 × log(5) ≈ 7 dB. Le filtre est plus étroit, donc le "
                     "bruit diminue.",
        },
        'essentiel': [
            "La puissance du bruit est proportionnelle à la largeur de bande.",
            "Bande divisée par 10 : 10 dB de bruit en moins.",
        ],
    },
    'skineffekt': {
        'niveau': 'A', 'duree': 4,
        'titre': "L'effet de peau",
        'objectif': "Comprendre pourquoi un conducteur résiste plus en haute "
                    "fréquence.",
        'etapes': ['Le courant fuit le centre'],
        'remplacer': [
            ["[question:AG319]",
             "[question:AG319]\n\n<tip>\nC'est pourquoi on emploie en haute "
             "fréquence des conducteurs de grande surface : de gros fils, des "
             "tubes ou du cuivre argenté. L'intérieur d'un tube ne manque "
             "pas, puisque le courant n'y passerait pas.\n</tip>"],
        ],
        'corriges': {
            'AG318': "« Peau » désigne la surface du conducteur.",
            'AG319': "Le courant n'utilise plus que la surface. La section "
                     "utile diminue, donc la résistance augmente.",
        },
        'essentiel': [
            "Effet de peau : en haute fréquence, le courant circule en "
            "surface.",
            "La section utile diminue, et la résistance augmente.",
        ],
    },
}

AJOUTS = {
    'innenwiderstand': [["S'entraîner pour l'examen français", r'''
Les questions françaises parlent souvent de *force électromotrice*, notée E. C'est la tension à vide d'une pile ou d'un générateur.

En charge, la résistance interne r fait perdre une partie de la tension :

$U = E - r \cdot I$

<exemple>
Une batterie a une force électromotrice de 12 V et une résistance interne de 0,1 Ω. Elle débite 5 A. La tension à ses bornes est de 12 − 0,1 × 5 = 11,5 V.
</exemple>

[question:T6-001]

[question:T6-019]
''']],
    'kondensator_1': [["S'entraîner pour l'examen français", r'''
Deux points reviennent souvent : l'effet de l'écartement des armatures, et la polarité.

[question:T3-015]

[question:T3-023]
''']],
    'phase': [["Avance ou retard ?", r'''
Pour savoir lequel de deux signaux est en retard, on cherche sur chacun un passage par zéro *en montant*. Le signal qui passe le second est en retard sur l'autre.

[question:T4-017]
''']],
    'kondensator_2': [["Bloquer le continu", r'''
Pour une tension continue, la fréquence est nulle. La réactance d'un condensateur est alors infinie : une fois chargé, il ne laisse plus passer aucun courant.

Un condensateur placé en série laisse donc passer un signal alternatif et bloque la tension continue. C'est une *liaison capacitive*. On en trouve entre les étages d'un amplificateur.

[question:T4-029]
''']],
}
