"""Chapitre « Sécurité » (options expliquées dans lecons.py)."""

FORMULE_D = r'$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{PIRE}}}{E}$'
FORMULE_E = r'$E = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{PIRE}}}{d}$'

LECONS = {
    'personenschutzabstand': {
        'niveau': 'N', 'duree': 9,
        'titre': 'Les champs et les personnes',
        'objectif': "Savoir pourquoi et comment on protège les personnes des "
                    "champs d'une antenne.",
        'etapes': ['Pourquoi se protéger ?', 'Mesurer un champ',
                   'Les règles en France', "Réduire l'exposition"],
        'retirer': [
            ["Le législateur a fixé, au titre", "",
             "---\n\nLe *champ électrique* s'exprime en volts par mètre, et le "
             "*champ magnétique* en ampères par mètre. Plus on s'éloigne de "
             "l'antenne, plus ils sont faibles.\n\n[question:T6-020]\n\n"
             "[question:T6-021]\n\n---\n\n"
             "En France, le décret n° 2002-775 du 3 mai 2002 fixe des "
             "*valeurs limites* pour l'exposition du public. Elles viennent "
             "d'une recommandation européenne. L'exploitant d'une station doit "
             "les respecter, et cela vaut aussi pour un radioamateur.\n\n"
             "* Ces limites s'appliquent partout où le public peut se "
             "trouver.\n"
             "* Si plusieurs émetteurs rayonnent au même endroit, c'est leur "
             "effet total qui compte.\n"
             "* Vous n'avez pas de dossier de calcul à envoyer avant "
             "d'émettre. Mais vous devez pouvoir justifier que votre station "
             "respecte les limites, si l'administration le demande.\n\n"
             "<attention>\nNe confondez pas avec la déclaration de la station. "
             "Une station de plus de 5 W de PAR doit être déclarée à l'ANFR. "
             "Dans le formulaire, vous vous engagez à respecter ces valeurs "
             "limites.\n</attention>\n\n---\n\n"
             "Trois moyens simples réduisent l'exposition : éloigner "
             "l'antenne des lieux occupés, réduire la puissance, émettre moins "
             "longtemps. Le premier est souvent le plus simple : une antenne "
             "haute et dégagée expose moins les personnes, et elle porte plus "
             "loin.\n\n[question:R10-021]\n"],
        ],
        'remplacer': [
            ["appartiennent — nous l'avons appris — aux ondes",
             "appartiennent aux ondes"],
        ],
        'corriges': {
            'NK201': "C'est une question de santé : un champ trop fort peut "
                     "nuire au corps humain.",
        },
        'figures': {},
        'essentiel': [
            "Des champs trop forts peuvent nuire au corps et gêner un "
            "stimulateur cardiaque.",
            "En France, le décret n° 2002-775 fixe les limites pour le "
            "public.",
            "Le plus simple : éloigner l'antenne des lieux occupés.",
        ],
    },
    'personenschutzabstand_grenzwerte': {
        'niveau': 'E', 'duree': 9,
        'titre': 'Les valeurs limites',
        'objectif': "Connaître la limite de 28 V/m et savoir pourquoi elle "
                    "change avec la fréquence.",
        'etapes': ["L'absorption par le corps", 'Les limites françaises',
                   'Calculer une limite'],
        'texte': r'''
L'effet des champs à haute fréquence sur le corps est connu :

* Le corps absorbe les champs électromagnétiques à haute fréquence.
* Cette absorption dépend de l'intensité et de la fréquence des champs.
* Les champs forts échauffent les tissus. C'est cet effet thermique qui est déterminant pour la santé.

Le point important est ici le deuxième : l'énergie absorbée par le corps humain dépend de la fréquence. Les limites changent donc elles aussi avec la fréquence.

[question:EK101]

---

Voici les limites françaises du champ électrique pour le public, avec la fréquence *f* en mégahertz :

| l: Fréquences | r: Champ électrique |
| 1 à 10 MHz | 87 / √f |
| 10 à 400 MHz | 28 V/m |
| 400 à 2 000 MHz | 1,375 × √f |
| 2 à 300 GHz | 61 V/m |
[table:e_limites:Limites d'exposition du public, en volts par mètre]

[picture:979:e_grenzwerte_avg:Limite du champ électrique selon la fréquence. Les bandes radioamateurs sont en gris]

La limite la plus basse, *28 V/m*, vaut de 10 MHz à 400 MHz : elle concerne un grand nombre de bandes radioamateurs. Le corps absorbe le mieux ces fréquences.

L'échauffement du corps demande du temps. On compare donc à la limite une moyenne du champ sur 6 minutes, et non la valeur d'un instant.

[question:R10-015]

<attention>
Un stimulateur cardiaque ou une pompe à insuline peut réagir à un champ très bref. Pour ces appareils, c'est la valeur instantanée la plus forte qui compte, et non la moyenne.
</attention>

---

Au-dessous de 10 MHz et entre 400 MHz et 2 000 MHz, la limite se calcule. Exemple pour 3,6 MHz : la racine de 3,6 est environ 1,9, et 87 / 1,9 ≈ 46 V/m.

Exemple pour 435 MHz : la racine de 435 est environ 20,9, et 1,375 × 20,9 ≈ 28,7 V/m.

[question:R10-020]
''',
        'corriges': {
            'EK101': "Le corps n'absorbe pas toutes les fréquences de la même "
                     "façon. La limite est plus sévère là où il absorbe le "
                     "mieux.",
        },
        'figures': {
            '979': "Limite selon la fréquence : 87 V/m jusqu'à 1 MHz, puis "
                   "une baisse jusqu'à 28 V/m à 10 MHz, un palier jusqu'à "
                   "400 MHz, une remontée jusqu'à 61 V/m à 2 000 MHz.",
        },
        'essentiel': [
            "Limite pour le public de 10 MHz à 400 MHz : 28 V/m.",
            "Au-dessus de 2 GHz : 61 V/m.",
            "La limite dépend de la fréquence, car l'absorption par le corps "
            "en dépend.",
        ],
    },
    'naeherungsformel_1': {
        'niveau': 'E', 'duree': 16,
        'titre': 'Calculer la distance de sécurité',
        'objectif': "Trouver à quelle distance d'une antenne le champ passe "
                    "sous la limite.",
        'etapes': ['La formule', 'Doubler la distance, quadrupler la '
                   'puissance', 'Pas trop près', 'Un calcul complet'],
        'texte': r'''
En champ lointain, une formule approchée donne le champ électrique *E* à la distance *d* de l'antenne :

''' + FORMULE_E + r'''

On la retourne pour trouver la *distance de sécurité*, celle où le champ atteint la limite :

''' + FORMULE_D + r'''

La puissance est la *PIRE*, en watts. Le champ est en volts par mètre, et la distance en mètres.

Exemple : la PIRE est de 200 W et la limite de 28 V/m. On calcule 30 × 200 = 6 000, dont la racine est environ 77,5. La distance de sécurité est de 77,5 / 28 ≈ 2,8 m.

[question:R10-016]

[question:R10-017]

---

La formule montre comment le champ varie :

* Le champ est divisé par 2 quand la distance double.
* Le champ est multiplié par 2 quand la PIRE est multipliée par 4, à cause de la racine carrée.

[question:R10-018]

[question:R10-019]

---

La formule n'est valable qu'à une certaine distance de l'antenne :

$d > \frac{\lambda}{2\pi}$

Plus près, dans le *champ proche réactif*, le champ électrique et le champ magnétique peuvent être localement très forts. La formule ne les prévoit pas. Il faut alors des mesures, des simulations ou des calculs de champ proche.

Pour 3,5 MHz, la longueur d'onde est de 85,7 m. La formule n'est valable qu'au-delà de 85,7 / (2 × 3,14) ≈ 13,6 m.

<indepth>
Entre cette limite et le champ lointain, on se trouve dans le *champ proche rayonnant*. La formule y donne en général un champ un peu trop fort, donc une distance un peu trop grande : on est du côté sûr. Il y a deux exceptions, les antennes magnétiques et les antennes très courtes.
</indepth>

[question:EK105]

[question:EK106]

---

Pour un calcul complet, on procède en trois temps.

1. Calculer la PIRE : la puissance, le gain, les pertes du câble, et 2,15 dB si le gain est en dBd.
2. Calculer la distance avec la formule.
3. Vérifier que cette distance est plus grande que λ / (2π).

Exemple sur la bande des 20 m : 50 W, une antenne de 5 dBd et un câble qui perd 2 dB. Le gain total est de 5 − 2 = 3 dB, soit un facteur 2. Les 2,15 dB donnent un facteur 1,64. La PIRE est de 50 × 2 × 1,64 = 164 W.

La distance de sécurité est de √(30 × 164) / 28 ≈ 70,1 / 28 ≈ 2,5 m. Or λ / (2π) = 20 / 6,28 ≈ 3,2 m. La distance trouvée est plus petite : la formule n'est pas valable ici. Il faudrait une autre méthode. Pour rester prudent, on tient les personnes au moins à 3,2 m, car la formule est valable à cette distance et y donne un champ inférieur à 28 V/m.

[question:EK108]
''',
        'corriges': {
            'EK105': r"$\frac{\lambda}{2\pi} \approx \qty{13,6}{\meter}$ pour "
                     r"3,5 MHz. Les 3,65 m calculés sont bien plus près : la "
                     r"formule n'est pas valable.",
            'EK106': "On divise la longueur d'onde par 2π ≈ 6,28. "
                     "160 / 6,28 ≈ 25,5 m et 80 / 6,28 ≈ 12,7 m.",
            'EK108': "7,5 − 1,5 = 6 dB, soit un facteur 4. PIRE : "
                     "100 × 4 × 1,64 = 656 W. Distance : √(30 × 656) / 28 ≈ "
                     "140,3 / 28 ≈ 5,0 m. C'est plus que 10 / 6,28 ≈ 1,6 m : "
                     "la formule est valable.",
        },
        'figures': {},
        'essentiel': [
            r'$d = \frac{\sqrt{30 \cdot P_\text{PIRE}}}{E}$, avec 28 V/m de '
            '10 MHz à 400 MHz.',
            "Distance doublée : champ divisé par 2.",
            "La formule n'est valable qu'au-delà de λ / (2π).",
        ],
    },
    'personenschutzabstand_2': {
        'niveau': 'E', 'duree': 4,
        'titre': "D'où mesurer la distance ?",
        'objectif': "Savoir à partir de quel point compter la distance de "
                    "sécurité.",
        'etapes': ["Toute l'antenne compte"],
        'texte': r'''
La distance de sécurité sépare l'antenne de la zone où les limites doivent être respectées. Il faut aussi tenir compte du champ des autres émetteurs fixes du voisinage.

Point important : cette distance ne se compte pas à partir d'un seul point, mais à partir de toute la structure de l'antenne. Pour chaque point de l'antenne, on vérifie que les limites sont respectées au-delà de la distance calculée.

Un dipôle pour la bande des 80 m mesure environ 40 m. Ses extrémités peuvent donc être tout près d'un jardin voisin, alors que le mât qui porte le centre en est loin.

[question:EK107]
''',
        'corriges': {
            'EK107': "Chaque point de l'antenne rayonne. On compte la "
                     "distance à partir du point le plus proche des "
                     "personnes.",
        },
        'figures': {},
        'essentiel': [
            "La distance de sécurité se compte à partir de chaque point de "
            "l'antenne.",
            "Pensez aux extrémités d'une antenne filaire.",
        ],
    },
    'strahlengang_aufenthalt': {
        'niveau': 'E', 'duree': 6,
        'titre': 'Devant une antenne parabolique',
        'objectif': "Comprendre pourquoi quelques watts suffisent à créer un "
                    "danger.",
        'etapes': ['Une puissance concentrée'],
        'retirer': [["---\n\n[question:EK201]", "", "[question:EK201]\n\n"
                     "[question:R10-022]\n"]],
        'remplacer': [
            ["Le recueil de formules contient la formule de calcul du gain "
             "d'antenne des antennes paraboliques :", "Voici la formule du "
             "gain d'une antenne parabolique :"],
            ["[Hamnet](https://50ohm.de/hamnet) sont exploitées dans la plage "
             "de fréquences $\\qtyrange{5650}{5850}{\\mega\\hertz}$",
             "réseau Hamnet se font entre 5 650 MHz et 5 850 MHz"],
            ["C'est pourquoi on interroge spécifiquement sur le maniement des "
             "micro-ondes, pour lesquelles le danger, en raison des antennes "
             "relativement petites, peut facilement être sous-estimé.",
             "Avec les micro-ondes, l'antenne est petite, et l'on "
             "sous-estime donc facilement le danger."],
        ],
        'corriges': {
            'EK201': "L'antenne concentre la puissance en un faisceau étroit. "
                     "Même avec quelques watts, le champ y est très fort.",
        },
        'figures': {},
        'essentiel': [
            "Une parabole de 30 dB transforme 1 W en 1 000 W rayonnés.",
            "Les yeux et le cerveau évacuent mal la chaleur.",
            "On ne se tient jamais devant une antenne parabolique en "
            "émission.",
        ],
    },
    'naeherungsformel_2': {
        'niveau': 'A', 'duree': 8,
        'titre': "D'où vient la formule ?",
        'objectif': "Connaître les limites de la formule approchée.",
        'etapes': ["L'impédance du vide", 'Quand ne pas s\'y fier'],
        'couper': ["Lorsque la formule approchée du champ lointain"],
        'retirer': [
            ["\nPour le calcul des distances de protection", "", "\n"],
        ],
        'partout': [["EIRP", "PIRE"],
                    [r"\qty{120\pi}{\ohm}", r"120\pi\ \Omega"]],
        'remplacer': [
            ["Dans la classe E, nous avons déjà rencontré une formule",
             "Vous connaissez déjà la formule"],
            ["permettant de calculer la distance de sécurité par rapport à "
             "une antenne :", "qui donne la distance de sécurité :"],
            ["Comme nous l'avons vu au chapitre précédent, celle-ci se "
             "rapproche", "Elle se rapproche"],
            ["la formule approchée connue depuis la classe E. On",
             "la formule approchée. On"],
            [" Cette manière de procéder est acceptée par la "
             "Bundesnetzagentur.", ""],
            ["La figure [ref:a_feldwellenwiderstand] montre par exemple que",
             "La figure de l'étape 1 montre par exemple que"],
        ],
        'corriges': {
            'AK103': "La condition porte sur la distance et sur la taille de "
                     "l'antenne, et non sur sa polarisation.",
        },
        'figures': {
            '1116': "Impédance d'onde selon la distance. Près de l'antenne, "
                    "elle est très élevée pour un dipôle et très faible pour "
                    "une boucle. Loin de l'antenne, les courbes "
                    "se rejoignent à 377 ohms.",
        },
        'essentiel': [
            "Les 30 Ω viennent de l'impédance du vide : 377 Ω / (4π).",
            "Formule valable au-delà de λ / (2π), avec la plupart des "
            "antennes.",
            "Antenne très courte ou boucle magnétique : mesurer ou simuler.",
        ],
    },
    'personenschutzabstand_3': {
        'niveau': 'A', 'duree': 20,
        'titre': "S'entraîner : la distance de sécurité",
        'objectif': "Enchaîner PIRE et distance sans se tromper.",
        'etapes': ['La méthode', 'Avec un dipôle', 'Avec une antenne '
                   'directive', 'Avec une parabole'],
        'texte': r'''
Dans ces exercices, la distance trouvée est toujours plus grande que λ / (2π) : la formule est donc valable. La puissance se calcule ainsi, avec le gain *g* en dBd et les pertes *a* en dB :

$P_\text{PIRE} = P \cdot 10^{\frac{g - a + 2{,}15}{10}}$

Puis on calcule la distance :

''' + FORMULE_D + r'''

<tip>
Un dipôle a un gain de 0 dBd. Il ne reste alors que les 2,15 dB, soit un facteur 1,64, et les pertes du câble.
</tip>

---

[question:AK106]

[question:AK108]

[question:AK109]

---

[question:AK110]

[question:AK111]

---

La bande des 13 cm se trouve au-dessus de 2 GHz. La limite y est donc de 61 V/m, et non de 28 V/m.

[question:AK112]

<indepth>
Les questions précisent le mode, RTTY ou FM, car la limite porte sur la puissance moyenne. Dans ces deux modes, l'émetteur fournit sa pleine puissance sans interruption : la puissance moyenne est égale à la puissance de crête.
</indepth>
''',
        'corriges': {
            'AK106': "PIRE : 100 × 1,64 = 164 W. Distance : "
                     "√(30 × 164) / 28 ≈ 70,1 / 28 ≈ 2,50 m.",
            'AK108': "2,15 − 0,5 = 1,65 dB, soit un facteur 1,46. PIRE : "
                     "300 × 1,46 ≈ 439 W. Distance : √(30 × 439) / 28 ≈ "
                     "4,10 m.",
            'AK109': "Même facteur : 700 × 1,46 ≈ 1 024 W. Distance : "
                     "√(30 × 1 024) / 28 ≈ 6,26 m.",
            'AK110': "11,5 − 1,5 + 2,15 = 12,15 dB, soit un facteur 16,4. "
                     "PIRE : 75 × 16,4 = 1 230 W. Distance : "
                     "√(30 × 1 230) / 28 ≈ 6,86 m.",
            'AK111': "10,5 − 1,5 + 2,15 = 11,15 dB, soit un facteur 13. "
                     "PIRE : 100 × 13 ≈ 1 303 W. Distance : "
                     "√(30 × 1 303) / 28 ≈ 7,1 m.",
            'AK112': "18 − 2 + 2,15 = 18,15 dB, soit un facteur 65,3. PIRE : "
                     "40 × 65,3 ≈ 2 613 W. Distance, avec 61 V/m : "
                     "√(30 × 2 613) / 61 ≈ 4,6 m.",
        },
        'figures': {},
        'essentiel': [
            "D'abord la PIRE, avec le gain, les pertes et les 2,15 dB.",
            "Ensuite la distance, avec 28 V/m de 10 MHz à 400 MHz.",
            "Au-dessus de 2 GHz, la limite est de 61 V/m.",
        ],
    },
    'personenschutzabstand_3b': {
        'niveau': 'A', 'duree': 12,
        'titre': "S'entraîner : puissance et champ",
        'objectif': "Retourner la formule pour trouver la puissance ou le "
                    "champ.",
        'etapes': ['La puissance maximale', 'Le champ à une distance donnée'],
        'texte': r'''
Souvent, la distance est fixée par les lieux et ne peut pas changer. C'est alors la puissance qu'il faut adapter. On retourne la formule :

$P_\text{PIRE} = \frac{E^2 \cdot d^2}{\qty{30}{\ohm}}$

On divise ensuite la PIRE par le facteur de gain de l'antenne pour trouver la puissance de l'émetteur.

Exemple : la distance disponible est de 3 m, la limite de 28 V/m, et l'antenne est un dipôle. La PIRE maximale est de 28² × 3² / 30 = 784 × 9 / 30 ≈ 235 W. L'émetteur peut donc fournir 235 / 1,64 ≈ 143 W.

[question:AK107]

---

Pour trouver le champ à une distance connue, on emploie la première forme de la formule :

''' + FORMULE_E + r'''

[question:AK113]

[question:AK114]

[question:AK115]
''',
        'corriges': {
            'AK107': "PIRE maximale : 28² × 5² / 30 ≈ 653 W. Le gain est de "
                     "6 dBd, soit un facteur 4 × 1,64 = 6,56. Puissance : "
                     "653 / 6,56 ≈ 100 W.",
            'AK113': "12,15 dBi = 10 dB + 2,15 dB, soit un facteur 16,4. PIRE : "
                     "250 × 16,4 = 4 100 W. Champ : √(30 × 4 100) / 30 ≈ "
                     "11,7 V/m.",
            'AK114': "PIRE : 10 × 1,64 = 16,4 W. Champ : √(30 × 16,4) / 10 ≈ "
                     "2,2 V/m.",
            'AK115': "La puissance est une PAR : on multiplie par 1,64 pour "
                     "avoir la PIRE, 164 W. Champ : √(30 × 164) / 100 ≈ "
                     "0,7 V/m.",
        },
        'figures': {},
        'essentiel': [
            "PIRE maximale = E² × d² / 30.",
            "Puissance de l'émetteur = PIRE / facteur de gain.",
            "PIRE = 1,64 × PAR.",
        ],
    },
    'personenschutzabstand_richtantennen': {
        'niveau': 'A', 'duree': 6,
        'titre': "Sous une antenne directive",
        'objectif': "Tenir compte de la direction du rayonnement.",
        'etapes': ["Moins de puissance vers le bas"],
        'partout': [["EIRP", "PIRE"], ["\\dfrac", "\\frac"]],
        'retirer': [
            ["$ E = \\dfrac", "La puissance rayonnée $P_", FORMULE_D + "\n\n"],
            ["$\\begin{split} d &=", "Si la puissance rayonnée est réduite",
             "Dans la formule, la puissance est sous une racine carrée. "
             "La racine de 1/4 est 1/2.\n\n"],
        ],
        'remplacer': [
            ["au-dessus de la zone <u>non</u> contrôlable, c'est-à-dire la "
             "zone dans laquelle les valeurs limites doivent impérativement "
             "être respectées.", "au-dessus des personnes. On appelle *zone "
             "non contrôlable* un lieu où des personnes peuvent passer sans "
             "que vous puissiez l'empêcher. Les limites doivent y être "
             "respectées."],
            ["(recueil de formules)", ""],
            ["À un angle de $\\qty{40}{\\degree}$ sous l'axe du lobe de "
             "rayonnement principal, la puissance rayonnée est inférieure de "
             "$\\qty{6}{\\decibel}$ à celle obtenue à l'angle "
             "$\\qty{0}{\\degree}$.", "À 40° sous l'axe du lobe principal, la "
             "puissance rayonnée est inférieure de 6 dB"],
        ],
        'corriges': {
            'AK105': "6 dB de moins : la puissance est divisée par 4, et la "
                     "distance par √4 = 2. 20 / 2 = 10 m.",
        },
        'figures': {
            '950': "Une antenne directive sur un mât et son lobe vers la "
                   "droite. Une personne se tient au sol, à 40° sous l'axe du "
                   "lobe, là où la courbe est à −6 dB.",
        },
        'essentiel': [
            "Vers le bas, une antenne directive rayonne moins.",
            "6 dB de moins : puissance divisée par 4, distance de sécurité "
            "divisée par 2.",
        ],
    },
    'securite_electrique': {
        'niveau': 'N', 'duree': 8,
        'titre': "L'électricité à la station",
        'objectif': "Connaître les protections d'une installation "
                    "électrique.",
        'etapes': ['Les tensions dangereuses', 'Les couleurs des fils',
                   'La terre et le disjoncteur différentiel'],
        'texte': r'''
C'est le courant qui traverse le corps qui est dangereux. Plus la tension est élevée, plus ce courant est fort. L'humidité augmente aussi le danger, car une peau mouillée conduit mieux.

On considère qu'une tension est sans danger au-dessous de 50 V en milieu sec, et de 24 V en milieu humide. Le secteur, à 230 V, est donc toujours dangereux. Une *électrisation* est le passage d'un courant dans le corps. Quand elle est mortelle, on parle d'*électrocution*.

[question:R5-024]

---

Dans une installation électrique, chaque fil a sa couleur :

* le *neutre* est bleu ;
* le fil de *terre* est jaune et vert, et cette couleur lui est réservée ;
* la *phase* est souvent rouge, marron ou noire.

[question:R5-026]

---

Les parties métalliques des appareils sont reliées à la *terre*. Si un fil de phase touche le boîtier à cause d'un défaut, le courant s'écoule vers la terre, et une protection coupe l'alimentation.

Cette protection est le *disjoncteur différentiel*. Il compare le courant qui entre et le courant qui sort. S'ils sont différents, c'est qu'une partie du courant fuit vers la terre, peut-être à travers une personne. Il coupe alors aussitôt.

[question:R5-029]

[question:R5-025]

<danger>
N'utilisez jamais une conduite de gaz, d'eau ou de chauffage comme prise de terre.
</danger>

[question:R5-030]
''',
        'corriges': {},
        'figures': {},
        'essentiel': [
            "Sans danger au-dessous de 50 V en milieu sec, 24 V en milieu "
            "humide.",
            "Neutre bleu, terre jaune et vert.",
            "Le disjoncteur différentiel coupe en cas de fuite vers la "
            "terre.",
        ],
    },
    'schutzerdung_1': {
        'niveau': 'E', 'duree': 4,
        'titre': 'Relier les masses entre elles',
        'objectif': "Éviter une tension entre deux objets métalliques.",
        'etapes': ['La liaison équipotentielle'],
        'corriges': {
            'EK208': "Des blindages reliés entre eux et à la terre sont tous "
                     "au même potentiel : on peut les toucher sans danger.",
        },
        'figures': {},
        'essentiel': [
            "On relie entre elles toutes les parties conductrices.",
            "Les blindages des câbles coaxiaux vont à la borne principale de "
            "terre.",
        ],
    },
    'schutzerdung_2': {
        'niveau': 'A', 'duree': 8,
        'titre': 'Un boîtier « chaud »',
        'objectif': "Comprendre comment un fil de terre peut amener de la "
                    "haute tension.",
        'etapes': ['Une liaison à basse impédance',
                   'Quand le fil de terre résonne'],
        'sans_separateurs': True,
        'couper': ["Nous mettons à la terre les appareils"],
        'partout': [["**", "*"]],
        'corriges': {
            'AK202': "Sans différence de potentiel entre deux boîtiers, on "
                     "peut les toucher tous les deux sans danger.",
            'AK203': "Un fil d'un quart d'onde relié à la terre a un ventre de "
                     "tension à l'autre bout : le boîtier de l'émetteur.",
        },
        'figures': {},
        'essentiel': [
            "La liaison équipotentielle protège les personnes. Elle doit "
            "avoir une basse impédance.",
            "Fil de terre de λ/4, ou d'un multiple impair : le boîtier devient "
            "« chaud ».",
            "Remède : changer la longueur du fil de terre.",
        ],
    },
    'blitzerdung': {
        'niveau': 'E', 'duree': 8,
        'titre': 'La foudre',
        'objectif': "Protéger la station et le bâtiment.",
        'etapes': ['Un impact proche suffit', 'Protéger la station',
                   'La protection du bâtiment'],
        'retirer': [
            [" (fil massif, pas de fil toronné fin)", "Toute mise à la terre "
             "de bâtiment", " massif, et non en fils fins, d'une section "
             "suffisante. "],
            ["Nous répétons ici encore une fois", "les travaux sur un "
             "système", ""],
            ["<indepth>\nLe VDE", "", ""],
        ],
        'remplacer': [
            ["les travaux sur un système", "Les travaux sur un système"],
            ["une antenne exposée existante en sera vraisemblablement la "
             "cible", "une antenne exposée en sera sans doute la cible"],
            ["[question:EK209]\n[question:EK210]", "Le plus sûr reste de "
             "tout arrêter à temps. Dès qu'un orage approche, on cesse "
             "d'émettre et l'on débranche les câbles d'antenne et le "
             "secteur.\n\n[question:R5-028]"],
        ],
        'corriges': {
            'EK211': "Une mauvaise liaison peut amener la foudre dans le "
                     "bâtiment. C'est au spécialiste de la prévoir.",
        },
        'figures': {
            '191': "Une carte électronique verte. À l'emplacement C65, "
                   "entouré de rouge, il ne reste que deux pastilles brûlées "
                   "à la place du condensateur.",
        },
        'essentiel': [
            "La foudre fait des dégâts même sans impact direct.",
            "Orage en approche : cessez d'émettre et débranchez les "
            "antennes.",
            "Seul un spécialiste modifie la protection contre la foudre d'un "
            "bâtiment.",
        ],
    },
    'statische_aufladung': {
        'niveau': 'E', 'duree': 4,
        'titre': 'Les charges statiques',
        'objectif': "Éviter qu'une antenne se charge toute seule.",
        'etapes': ['La pluie et la grêle'],
        'corriges': {
            'EK206': "Chaque goutte ou chaque grêlon apporte un peu de charge. "
                     "Sans liaison à la terre, la tension monte.",
            'EK207': "Une forte résistance laisse passer les charges lentes, "
                     "mais ne court-circuite pas la haute fréquence.",
        },
        'figures': {},
        'essentiel': [
            "Une antenne isolée se charge sous la pluie ou la grêle.",
            "Remède : des résistances d'environ 100 kΩ vers la terre.",
        ],
    },
    'antennen_beruehrung_1': {
        'niveau': 'E', 'duree': 4,
        'titre': "Ne pas toucher une antenne",
        'objectif': "Connaître le danger des tensions à haute fréquence.",
        'etapes': ['Des tensions élevées'],
        'remplacer': [
            ["comme nous l'avons déjà appris dans la section *« Dangers du "
             "courant électrique »*.", "c'est-à-dire un accident provoqué par "
             "la surprise."],
        ],
        'corriges': {
            'EK202': "L'effet de peau ne protège pas : la haute fréquence "
                     "brûle.",
        },
        'figures': {},
        'essentiel': [
            "On ne touche pas une antenne en émission : risque de brûlures "
            "et de chute.",
        ],
    },
    'antennen_beruehrung_2': {
        'niveau': 'A', 'duree': 5,
        'titre': 'Où la tension est la plus forte',
        'objectif': "Situer les ventres de tension d'une antenne.",
        'etapes': ['Les ventres de tension'],
        'remplacer': [
            ["intermédiaires]\nOn ne touche pas une antenne d'émission en "
             "service !\n", "intermédiaires]\n"],
            ["L'endroit où se forment les ventres de tension dépend du type "
             "d'antenne (antenne monobande, antenne multibande, etc.).",
             "L'endroit où se forment les ventres de tension dépend de "
             "l'antenne. Sur une antenne à plusieurs bandes, il peut y en "
             "avoir aussi au milieu du fil."],
            ["pour la bande des $\\qty{80}{\\meter}$ peut sans problème être "
             "utilisée aussi pour la bande des $\\qty{20}{\\meter}$. Dans ce "
             "cas, plusieurs ventres de tension se forment. C'est pourquoi le "
             "risque de blessure est particulièrement élevé non seulement aux "
             "extrémités de l'antenne, mais aussi au niveau des ventres de "
             "tension intermédiaires", "pour la bande des 80 m, utilisée sur "
             "20 m : des ventres de tension se forment aussi au milieu du fil"],
        ],
        'corriges': {
            'AK204': "Aux extrémités d'un dipôle, quelques watts donnent déjà "
                     "plusieurs dizaines de volts, ou plus.",
        },
        'figures': {
            '851': "Un fil d'une demi-onde alimenté à un bout par un "
                   "adaptateur. La tension est maximale aux deux extrémités "
                   "et nulle au milieu.",
            '852': "Le même fil sur 20 m : il mesure deux longueurs d'onde. La "
                   "tension est maximale aux extrémités et en trois points du "
                   "fil.",
        },
        'essentiel': [
            "La tension est toujours maximale aux extrémités d'un dipôle.",
            "Le danger existe dès quelques watts.",
        ],
    },
    'elektrische_geaete_oeffnen_1': {
        'niveau': 'E', 'duree': 5,
        'titre': 'Ouvrir un appareil',
        'objectif': "Savoir que le danger reste après la coupure.",
        'etapes': ['Les condensateurs restent chargés'],
        'corriges': {
            'EK203': "Un condensateur garde sa charge après la coupure. Un "
                     "transformateur, non.",
        },
        'figures': {},
        'essentiel': [
            "D'abord débrancher l'appareil du secteur.",
            "Les condensateurs de l'alimentation restent chargés : danger de "
            "mort.",
        ],
    },
    'elektrische_geaete_oeffnen_2': {
        'niveau': 'A', 'duree': 6,
        'titre': 'Décharger les condensateurs',
        'objectif': "Décharger un condensateur sans danger.",
        'etapes': ['Lentement, par une résistance'],
        'remplacer': [
            ["[question:AK201]", "[question:R5-027]\n\n[question:AK201]"],
        ],
        'corriges': {
            'AK201': "La résistance limite le courant. Un court-circuit "
                     "donnerait un courant énorme, et deux minutes d'attente "
                     "ne suffisent pas toujours.",
        },
        'figures': {},
        'essentiel': [
            "Jamais de court-circuit pour décharger un condensateur.",
            "On emploie une résistance de forte valeur, isolée et assez "
            "puissante.",
        ],
    },
    'antennen_energieleitungen': {
        'niveau': 'N', 'duree': 7,
        'titre': 'Installer une antenne',
        'objectif': "Éviter les lignes électriques et les chutes.",
        'etapes': ['Les lignes aériennes', 'Garder ses distances',
                   'Travailler en hauteur'],
        'remplacer': [
            ["ne se détachent — par exemple lors d'une tempête — et "
             "n'entrent", "ne se détachent, par exemple lors d'une tempête, "
             "et n'entrent"],
            ["[question:NK311]", "[question:NK311]\n\n---\n\nLe travail en "
             "hauteur est un autre danger. Sur un pylône ou sur un toit, on "
             "porte un *harnais de sécurité* attaché par une *longe*. Les "
             "personnes restées au pied portent un casque, car un outil peut "
             "tomber. On ne monte jamais seul, ni par vent fort, ni quand un "
             "orage menace, et l'émetteur est arrêté.\n\n"
             "[question:R10-023]"],
        ],
        'corriges': {
            'NK311': "Il faut penser à la chute : même cassée par une "
                     "tempête, l'antenne ne doit toucher aucune ligne "
                     "électrique.",
        },
        'figures': {
            '82': "Un toit de tuiles avec un mât métallique. Une dizaine de "
                  "câbles électriques y arrivent par des isolateurs.",
        },
        'essentiel': [
            "Une antenne ne doit jamais pouvoir toucher une ligne "
            "électrique, même en tombant.",
            "Sur un pylône : harnais et longe. En bas : casque.",
        ],
    },
    'einbau_kfz': {
        'niveau': 'N', 'duree': 9,
        'titre': 'Un poste dans la voiture',
        'objectif': "Installer un poste et son antenne sans danger.",
        'etapes': ['Prévoir le montage', "L'antenne et ses câbles",
                   'Le fusible'],
        'retirer': [
            [" Via les stations relais, on est bien connecté",
             "Pour trafiquer en conduisant", " "],
            [" Nous reviendrons sur la *différence", "\n\n", ""],
        ],
        'remplacer': [
            ["une décharge électrique — donc un passage de courant — à "
             "travers", "une décharge électrique, donc un passage de courant, "
             "à travers"],
            [", sous peine de compromettre l'homologation du véhicule", ""],
            ["Pour trafiquer en conduisant, un dispositif mains libres est "
             "nécessaire — comme pour le smartphone.", "La route reste "
             "toutefois la priorité : ne tenez pas d'appareil en main en "
             "conduisant, et arrêtez-vous pour les réglages."],
        ],
        'corriges': {
            'NK310': "Au milieu du toit, le métal forme un bon contrepoids "
                     "dans toutes les directions.",
            'NK309': "Deux câbles parallèles et proches sont couplés. "
                     "L'éloignement réduit ce couplage.",
            'NK307': "La tension est faible, mais la batterie peut fournir "
                     "des centaines d'ampères.",
        },
        'figures': {
            '75': "Un petit poste VHF et UHF fixé sous l'écran central d'une "
                  "voiture.",
            '64': "Une antenne fouet à embase magnétique, posée au milieu du "
                  "toit d'une voiture.",
            '76': "Un câble rouge et noir avec deux porte-fusibles ouverts. "
                  "L'un contient un fusible de 20 ampères.",
        },
        'essentiel': [
            "Antenne au milieu du toit, câbles loin de ceux du véhicule.",
            "Un fusible près de la batterie, dans le câble d'alimentation.",
            "12 V ne donnent pas de choc, mais peuvent mettre le feu.",
        ],
    },
}
