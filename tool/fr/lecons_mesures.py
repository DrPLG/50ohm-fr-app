"""Chapitre « Mesures » (options expliquées dans lecons.py)."""

SONDE = ("Schéma : l'entrée E aboutit à deux résistances de 110 ohms en "
         "parallèle, puis à un diviseur de deux fois 330 ohms. Une diode part "
         "du milieu du diviseur vers la sortie A. Un condensateur de "
         "4,7 nanofarads relie la sortie à la masse.")

LECONS = {
    'strom_spannung_messung_2': {
        'niveau': 'E', 'duree': 6,
        'titre': 'Mesurer sans perturber',
        'objectif': "Comprendre pourquoi un ampèremètre a une faible "
                    "résistance interne, et un voltmètre une forte.",
        'etapes': ['Une résistance dans chaque appareil',
                   'Faible en série, forte en parallèle'],
        'remplacer': [
            ["Dans la classe N, nous avons déjà fait connaissance avec les "
             "appareils de mesure du courant et de la tension ainsi qu'avec "
             "leurs symboles. Une mesure", "Une mesure"],
            [" C'est précisément ce que nous examinerons d'un peu plus près "
             "en classe A.", ""],
            [r"une résistance de $\qty{0}{\ohm}$ et un voltmètre une "
             r"résistance de $\qty{\infty}{\ohm}$",
             "une résistance nulle, et un voltmètre une résistance infinie"],
        ],
        'corriges': {
            'EI101': "En parallèle, l'appareil dérive un peu de courant. Plus "
                     "sa résistance est forte, moins il perturbe le circuit.",
            'EI102': "L'ampèremètre est en série avec la résistance, et le "
                     "voltmètre en parallèle. On calcule ensuite R = U / I.",
        },
        'figures': {
            '238': "Une pile alimente une résistance R. Un ampèremètre A est "
                   "en série dans le circuit, un voltmètre V est en "
                   "parallèle.",
        },
        'essentiel': [
            "Ampèremètre : en série, faible résistance interne.",
            "Voltmètre : en parallèle, forte résistance interne.",
        ],
    },
    'zeigerinstrumente_ablesen': {
        'niveau': 'E', 'duree': 9,
        'titre': 'Lire un appareil à aiguille',
        'objectif': "Choisir le calibre et la bonne échelle.",
        'etapes': ["L'intérêt de l'aiguille", 'Choisir le calibre',
                   'Choisir l\'échelle'],
        'couper': ["La figure [ref:e_zeigerinstrument_strom]",
                   "Avant de lire, il faut d'abord"],
        'remplacer': [
            ["ou logiciels SDR misent encore sur",
             "et logiciels SDR ont encore"],
            [r"trop bas — par exemple sur $\qty{10}{\volt}$ alors que la "
             r"tension réelle est de $\qty{100}{\volt}$ — l'aiguille",
             r"trop bas, par exemple sur $\qty{10}{\volt}$ alors que la "
             r"tension réelle est de $\qty{100}{\volt}$, l'aiguille"],
            ["angle de vue défavorable sur une échelle",
             "Angle de vue défavorable sur une échelle"],
            ["des questions d'examen suivantes possède",
             "des deux questions suivantes possède"],
        ],
        'corriges': {
            'EI103': "Sur l'échelle de 100, l'aiguille indique 29. Le calibre "
                     "est de 10 V : on divise par dix.",
            'EI104': "Sur l'échelle de 30, l'aiguille indique 8,8. Le calibre "
                     "est de 300 V : on multiplie par dix.",
        },
        'figures': {
            '197': "Un multimètre à aiguille, avec plusieurs échelles noires "
                   "et rouges, un gros commutateur de calibre et deux fils.",
            '196': "Une échelle vue de côté : l'aiguille semble juste à gauche "
                   "de 70. Un afficheur vert indique 7,00.",
        },
        'essentiel': [
            "On commence toujours par le calibre le plus élevé.",
            "On lit sur l'échelle qui correspond au calibre.",
            "On regarde l'aiguille bien en face.",
        ],
    },
    'galvanometre': {
        'niveau': 'A', 'duree': 8,
        'titre': "Étendre le calibre d'un galvanomètre",
        'objectif': "Calculer la résistance à ajouter pour mesurer un courant "
                    "ou une tension plus élevés.",
        'etapes': ["Le galvanomètre", 'Un shunt pour le courant',
                   'Une résistance série pour la tension'],
        'texte': r'''
Dans un appareil à aiguille, c'est un *galvanomètre* qui fait tourner l'aiguille. Un petit courant traverse une bobine placée dans un aimant, et la bobine pivote. Il est caractérisé par deux valeurs :

* le courant qui amène l'aiguille au bout de l'échelle, par exemple 1 mA ;
* la résistance de sa bobine, par exemple 45 Ω.

On en déduit la tension à ses bornes quand l'aiguille est au bout de l'échelle :

$U = R \cdot I = \qty{45}{\ohm} \cdot \qty{0,001}{\ampere} = \qty{0,045}{\volt}$

Seul, ce galvanomètre ne mesure donc que des courants et des tensions très faibles.

---

Pour mesurer un courant plus fort, on fait passer l'excédent à côté du galvanomètre. On monte pour cela une petite résistance *en parallèle* : le *shunt*.

Exemple : le galvanomètre a une résistance de 45 Ω et dévie à fond pour 1 mA. On veut mesurer jusqu'à 10 mA.

1. La tension au bout de l'échelle est de 45 × 0,001 = 0,045 V.
2. Le shunt reçoit 10 − 1 = 9 mA.
3. Sa résistance est de 0,045 / 0,009 = 5 Ω.

[question:T6-025]

---

Pour mesurer une tension plus forte, on ajoute une résistance *en série*. Elle prend l'excédent de tension.

Exemple : le galvanomètre a une résistance de 500 Ω et dévie à fond pour 100 µA. On veut mesurer jusqu'à 1 V.

1. La résistance totale doit être de 1 / 0,0001 = 10 000 Ω.
2. On retire celle du galvanomètre : 10 000 − 500 = 9 500 Ω.

[question:T6-026]
''',
        'corriges': {},
        'figures': {},
        'essentiel': [
            "Courant plus fort : shunt en parallèle, de faible valeur.",
            "Tension plus forte : résistance en série, de forte valeur.",
            "On part toujours du courant qui amène l'aiguille au bout de "
            "l'échelle.",
        ],
    },
    'strom_spannung_messung_3a': {
        'section': 'strom_spannung_messung_3',
        'niveau': 'A', 'duree': 5,
        'titre': "Mesurer la puissance consommée",
        'objectif': "Placer le voltmètre et l'ampèremètre au bon endroit.",
        'etapes': ['Seul compte le courant de cet appareil'],
        'retirer': [
            ["Dans les classes N et E", "Nous connaissons déjà la relation",
             ""],
            ["---\n\nDans ce qui suit, nous voulons", "", ""],
        ],
        'remplacer': [
            ["Nous connaissons déjà la relation $P = U \\cdot I$ : la "
             "puissance peut se déterminer",
             "La puissance vaut $P = U \\cdot I$ : on la détermine"],
            ["Sur la figure [ref:a_strom_spannung_messung], l'alimentation en "
             "tension sous forme d'un bloc d'alimentation est raccordée",
             "Sur la figure, l'alimentation est raccordée"],
            ["la PA se trouve au milieu", "un amplificateur de puissance (PA) "
             "se trouve au milieu"],
            ["la puissance de la PA, seul le courant qui entre dans la PA",
             "la puissance que consomme l'amplificateur, seul le courant qui "
             "y entre"],
            ["rappelons-nous les règles de la classe E", "rappelons-nous les "
             "règles"],
        ],
        'corriges': {
            'AI101': "Le voltmètre est en parallèle sur l'alimentation. En 2, "
                     "l'ampèremètre mesurerait aussi le courant de l'émetteur. "
                     "En 3, il ne mesure que celui de l'amplificateur.",
            'AI102': "Les appareils 2, 3 et 4 sont en série dans un fil. Seul "
                     "le 1 relie les deux fils : c'est le voltmètre.",
        },
        'figures': {
            '1003': "Deux fils vont de l'alimentation vers l'émetteur. Un "
                    "voltmètre les relie. L'ampèremètre est en série avec "
                    "l'amplificateur PA, dans sa branche.",
        },
        'essentiel': [
            "Puissance consommée : P = U × I.",
            "L'ampèremètre se place dans la branche de l'appareil, et non "
            "avant.",
        ],
    },
    'strom_spannung_messung_3b': {
        'section': 'strom_spannung_messung_3',
        'niveau': 'A', 'duree': 13,
        'titre': "Résolution et précision",
        'objectif': "Distinguer la résolution et la précision, et suivre une "
                    "erreur dans un calcul.",
        'etapes': ['Deux notions à ne pas confondre', 'Le voltmètre réel',
                   "L'ampèremètre réel", 'Les erreurs dans un calcul'],
        'retirer': [
            ["Dans les classes N et E", "- la résolution\n", "Deux "
             "caractéristiques d'une mesure sont souvent confondues :\n\n"],
            ["Dans la classe E, nous avons appris", "La valeur mesurée "
             "affichée", ""],
            ["---\n\n[question:AI104]", "---\n\nQu'en est-il maintenant", ""],
        ],
        'remplacer': [
            ["(aussi erreur de mesure ou tolérance) ", ""],
            ["réelle — aussi bien vers le haut que vers le bas, par exemple",
             "réelle, vers le haut comme vers le bas, par exemple"],
            ["en règle générale de la valeur réelle — et cela tient",
             "en règle générale de la valeur réelle. Cela tient"],
            ["réel sur la figure [ref:a_reale_spannungsmessung] pour la "
             "question d'examen suivante", "réel, sur la figure"],
            ["En plus de l'ampèremètre idéal", "En plus du voltmètre idéal"],
            ["p. ex. de", "par exemple de"],
            ["elle n'existerait pratiquement pas — et nous aurions un appareil "
             "de mesure idéal", "nous aurions un appareil de mesure idéal"],
            ["qu'un appareil de mesure idéal afficherait. ",
             "qu'un appareil de mesure idéal afficherait."],
            ["voltmètre réel]\n", "voltmètre réel]\n\n"
             "La loi d'Ohm donne ce courant. Pour 2 V et 10 MΩ, il vaut "
             "2 / 10 000 000 = 0,0000002 A, soit 200 nA.\n\n[question:AI104]"],
            ["elle n'existerait pratiquement pas — et nous aurions de nouveau "
             "l'appareil de mesure idéal", "nous aurions de nouveau "
             "l'appareil de mesure idéal"],
            ["calculées à partir de valeurs mesurées — comme la puissance "
             "dans notre exemple du début ($P = U \\cdot I$) après une mesure "
             "de courant et de tension ?", "calculées à partir de valeurs "
             "mesurées, comme la puissance $P = U \\cdot I$ ?"],
            ["formule bien connue", "formule"],
            [r"car $1-0,9025 \equiv \qty{9,75}{\percent}$. Avec ces "
             "connaissances, la question d'examen suivante peut être "
             "résolue ; les valeurs concrètes", "car 1 − 0,9025 = 0,0975. "
             "Les valeurs exactes"],
            ["pertinentes pour la solution", "utiles pour répondre"],
        ],
        'corriges': {
            'AI104': "I = U / R = 0,5 / 10 000 000 = 0,00000005 A, soit 50 nA. "
                     "La résolution ne sert pas ici.",
            'AI103': "0,95 × 0,95 = 0,9025 : il manque 9,75 %. Les 10 V et les "
                     "10 A ne servent pas.",
        },
        'figures': {
            '1004': "Dans un cadre « Voltmètre réel », une résistance Ri "
                    "en parallèle sur le voltmètre. Un courant I la traverse.",
            '1007': "Dans un cadre « Ampèremètre réel », une résistance "
                    "Ri en série avec l'ampèremètre. La tension Ui est à ses "
                    "bornes.",
        },
        'essentiel': [
            "Résolution : la plus petite variation affichée.",
            "Précision : l'écart possible avec la valeur réelle.",
            "Dans un produit, deux erreurs de −5 % donnent −9,75 %.",
        ],
    },
    'oszilloskop_1': {
        'niveau': 'E', 'duree': 15,
        'titre': "L'oscilloscope",
        'objectif': "Lire une période, une amplitude et une fréquence sur un "
                    "écran d'oscilloscope.",
        'etapes': ['La tension au cours du temps', "Compter les carreaux",
                   'De la période à la fréquence', 'Voir une distorsion'],
        'remplacer': [
            ["affichées une indication de temps et "
             "une indication de tension — dans l'exemple "
             r"$\qty{50,0}{\nano\second}$ et $\qty{500}{\milli\volt}$.",
             "affichées une indication de temps et une indication de "
             r"tension : ici $\qty{50,0}{\nano\second}$ et "
             r"$\qty{500}{\milli\volt}$."],
            [r", d'où aussi la notation $\qty{500}{\milli\volt\per\oszidiv}$",
             ", d'où la notation « 500 mV/div »"],
            [r"($T$, $\hat{U}$, $U_\text{SS}$ et "
             r"$U_\text{eff}$)", r"($T$, $\hat{U}$, $U_\text{CC}$ et "
             r"$U_\text{eff}$)"],
            ["En classe N, nous avons déjà découvert la relation "
             "qualitative : la fréquence", "La fréquence"],
            ["une demi-seconde, deux oscillations tiennent dans une seconde — "
             "la fréquence", "une demi-seconde, deux oscillations tiennent "
             "dans une seconde : la fréquence"],
            ["En classe E, nous considérons désormais cette relation sous "
             "forme de formule :\n  ", "Cette relation s'écrit :\n"],
            ["Le signal de la figure [ref:e_oszilloskop_bildschirmfoto_sinus]",
             "Le signal de l'étape 1"],
            ["Dans l'exemple, une période fait", "Dans l'exemple de l'étape 1, "
             "une période fait"],
            ["une tension sinusoïdale représentée", "Une tension sinusoïdale "
             "représentée"],
            [r"= \qty{4}{\mega\hertz}$.", r"= \qty{4}{\mega\hertz}$"],
            ["signal d'entrée sinusoïdal", "Signal d'entrée sinusoïdal"],
            ["[question:EI304]", "[question:EI304]\n"],
        ],
        'partout': [[r"\dfrac", r"\frac"]],
        'corriges': {
            'EI301': "Une période occupe 8 divisions : 8 × 0,5 ms = 4 ms.",
            'EB408': "1 / 0,00005 s = 20 000 Hz, soit 20 kHz.",
            'EB409': "Une période occupe 4 divisions de 3 µs, soit 12 µs. "
                     "1 / 12 µs ≈ 83,3 kHz.",
            'EB411': "Une période occupe 4 divisions de 0,03 µs, soit 0,12 µs. "
                     "1 / 0,12 µs ≈ 8,33 MHz.",
            'EB410': "Une période occupe 4 divisions de 5 ms, soit 20 ms. "
                     "1 / 0,02 s = 50 Hz.",
            'EI302': "Une période occupe 8 divisions de 0,5 ms, soit 4 ms. "
                     "1 / 0,004 s = 250 Hz.",
            'EI304': "L'oscilloscope montre la forme du signal, donc aussi ses "
                     "déformations.",
        },
        'figures': {
            '212': "Un oscilloscope numérique. L'écran montre une sinusoïde "
                   "jaune en haut et un signal en triangle bleu en bas.",
            '214': "Une sinusoïde sur un quadrillage. En haut : 50,0 ns. En "
                   "bas : 500 mV. Une période occupe 5 carreaux, la crête est "
                   "à 3 carreaux du milieu.",
            '215': "En haut, une sinusoïde. En bas, le même signal amplifié : "
                   "ses crêtes sont coupées à plat.",
        },
        'essentiel': [
            "Horizontalement le temps, verticalement la tension.",
            "Période = nombre de divisions × temps par division.",
            "f = 1 / T.",
        ],
    },
    'oszilloskop_2': {
        'niveau': 'A', 'duree': 15,
        'titre': "Oscilloscope : impulsions et sondes",
        'objectif': "Mesurer une impulsion, obtenir une image stable et "
                    "choisir une sonde.",
        'etapes': ['Vérifier une forme de signal', "La largeur d'une "
                   'impulsion', 'Le déclenchement', 'Les sondes'],
        'couper': ["Les oscilloscopes peuvent représenter",
                   "Toute ligne ne convient pas"],
        'retirer': [
            ["[picture:1005", "---", "\n"],
        ],
        'remplacer': [
            ["Dans la classe E, nous avons appris qu'un oscilloscope "
             "représente l'évolution temporelle de tensions. Nous pouvons "
             "donc", "L'oscilloscope montre l'évolution d'une tension au "
             "cours du temps. Nous pouvons donc"],
            ["au même résultat de mesure.\n", "au même résultat de mesure.\n\n"
             "[picture:1005:a_impulsbreite:Détermination de la largeur "
             "d'impulsion d'un signal rectangulaire non idéal]\n"],
            ["est remplie — par exemple lorsque", "est remplie, par exemple "
             "lorsque"],
            ["aux signaux haute fréquence — cela vaut", "aux signaux haute "
             "fréquence. Cela vaut"],
            ["des sondes de mesure (Tastköpfe)", "des *sondes de mesure*"],
            ["(voir figure [ref:a_oszilloskop_messung])",
             "(première figure)"],
            ["La figure [ref:a_oszilloskop_tastkoepfe] montre",
             "La deuxième figure montre"],
            ["(p. ex. dans un rapport", "(par exemple dans un rapport"],
            ["un dispositif dit de déclenchement (en anglais trigger = "
             "« déclencher »)", "un dispositif de *déclenchement*, en anglais "
             "« trigger »"],
        ],
        'corriges': {
            'AI301': "L'oscilloscope est le seul à dessiner la tension au "
                     "cours du temps.",
            'AI303': "Les flancs ne sont jamais verticaux. À mi-hauteur, tout "
                     "le monde mesure la même durée.",
            'EI303': "À mi-hauteur, l'impulsion occupe 4 divisions : "
                     "4 × 50 µs = 200 µs.",
            'AI302': "Le déclenchement fait commencer chaque image au même "
                     "point du signal.",
        },
        'figures': {
            '1005': "Une impulsion aux flancs obliques. Une flèche mesure sa "
                    "durée à 50 % de la hauteur : 4 divisions de "
                    "50 microsecondes.",
            '224': "Une pointe de sonde touche un petit circuit imprimé vert, "
                   "entre deux diodes. Une pince noire est accrochée à la "
                   "masse.",
            '223': "Trois sondes noires posées côte à côte, avec des pointes "
                   "différentes.",
        },
        'essentiel': [
            "Largeur d'impulsion : à 50 % de la hauteur.",
            "Image stable : déclenchement.",
            "Sonde 10:1 : l'écran affiche un dixième de la tension, si l'on "
            "n'a pas réglé le rapport.",
        ],
    },
    'frequenzmessung_1': {
        'niveau': 'E', 'duree': 10,
        'titre': 'Le fréquencemètre',
        'objectif': "Lire un fréquencemètre et tenir compte d'un diviseur.",
        'etapes': ['Compter une fréquence', 'Le poids de chaque chiffre',
                   'Diviser pour mesurer plus haut'],
        'couper': ["Les fréquencemètres sont construits"],
        'remplacer': [
            ["mesure donc la fréquence $\\qty{455}\\cdot "
             "\\qty{10^3}{\\hertz}$, soit", "mesure donc 455 000 Hz, soit"],
            [r"représente, comme sur certaines calculatrices, $\num{10^3}$",
             "représente, comme sur certaines calculatrices, dix puissance "
             "trois, soit 1 000"],
            ["indiquant $\\qty{455}\\cdot \\qty{10^3}{\\hertz}$]",
             "indiquant 455 kHz]"],
            [r"c'est-à-dire pour $\qty{455}{\kilo\hertz}$ la valeur "
             r"$\num{10^3}$ ou $\num{1000}$, s'applique",
             "ici mille, s'applique"],
            [r"$\qty{10}{\kilo\hertz}$ ou $\qty{10^4}{\hertz}$",
             r"$\qty{10}{\kilo\hertz}$"],
            [r"$\qty{100}{\kilo\hertz}$ ou $\qty{10^5}{\hertz}$",
             r"$\qty{100}{\kilo\hertz}$"],
            ["\n La figure", "\nLa figure"],
            [r"une fréquence en $\unit{\mega\hertz}$. C'est",
             "une fréquence en mégahertz. C'est"],
        ],
        'corriges': {
            'EI501': "Compter les périodes pendant un temps connu donne "
                     "directement la fréquence.",
            'EI504': "Le diviseur a divisé par dix : on multiplie l'affichage "
                     "par dix.",
            'EI502': "L'affichage est en mégahertz. Après la virgule viennent "
                     "100 kHz, 10 kHz, puis 1 kHz.",
            'EI503': "Après la virgule viennent 100 kHz, 10 kHz, 1 kHz, 100 Hz, "
                     "puis 10 Hz.",
        },
        'figures': {
            '187': "Un afficheur rouge à sept segments : 455.000, puis un 3 "
                   "tout à droite.",
            '793': "Un afficheur : 433.175000 MHz. Au-dessus de chaque "
                   "chiffre, son poids : 100 M, 10 M, 1 M, 100 k, 10 k, 1 k, "
                   "100, 10 et 1.",
        },
        'essentiel': [
            "Le fréquencemètre mesure un signal non modulé.",
            "Affichage en MHz : la troisième décimale vaut 1 kHz.",
            "Avec un diviseur 10:1, on multiplie l'affichage par dix.",
        ],
    },
    'frequenzgenauigkeit': {
        'niveau': 'A', 'duree': 14,
        'titre': "L'erreur sur une fréquence",
        'objectif': "Passer d'une précision en ppm ou en pour cent à une "
                    "erreur en hertz.",
        'etapes': ['Des millionièmes', "Calculer l'écart",
                   'Rester dans la bande'],
        'texte': r'''
La *précision de fréquence* indique de combien une fréquence générée, réglée ou mesurée peut s'écarter de sa valeur réelle. On l'exprime en pour cent ou en *parties par million*, notées *ppm*.

* 1 % est un centième.
* 1 ppm est un millionième.

Pour un fréquencemètre, la précision dépend surtout de sa *base de temps*, c'est-à-dire de son oscillateur de référence interne. Si cette référence s'écarte de sa valeur, le résultat de la mesure s'écarte d'autant.

On utilise donc des oscillateurs très stables, par exemple un TCXO ou un OCXO. On peut aussi raccorder une référence externe, comme un oscillateur synchronisé par GPS.

---

Pour calculer l'écart maximal, on multiplie la fréquence par la précision :

$\Delta f = f \cdot a$

<tip>
Avec des ppm, le calcul se fait de tête : 1 ppm vaut 1 Hz par mégahertz. Pour 50 MHz et 3 ppm, l'écart est de 50 × 3 = 150 Hz.
</tip>

[question:AA115]

[question:T6-028]

[question:AI508]

[question:AA116]

[question:AI509]

Avec des pour cent, on passe par la fréquence en hertz. Exemple : 0,001 % de 7 MHz, c'est 7 000 000 × 0,00001 = 70 Hz.

[question:AI506]

[question:AI507]

---

Cet écart compte aussi au bord d'une bande. Une émission en SSB occupe une certaine largeur à côté de la porteuse supprimée : en bande latérale supérieure (USB), elle se trouve au-dessus de la fréquence affichée.

Pour ne pas dépasser une limite, on s'en éloigne donc de deux valeurs ajoutées : la fréquence audio la plus haute, et l'erreur possible de l'affichage.

Exemple : en USB, la voix monte jusqu'à 3 kHz et l'affichage peut se tromper de 100 Hz. Il faut rester à 3,1 kHz au moins au-dessous de la limite.

[question:AI510]
''',
        'corriges': {
            'AA115': "1 ppm vaut 1 Hz par mégahertz : 435 × 1 = 435 Hz.",
            'AA116': "14,2 × 10 = 142 Hz. On retire puis on ajoute 142 Hz, soit "
                     "0,000142 MHz, à 14,2 MHz.",
            'AI508': "Au bout de la plage, la fréquence est de 100 MHz : "
                     "100 × 1 = 100 Hz.",
            'AI509': "145 × 10 = 1 450 Hz, soit 0,00145 MHz de part et "
                     "d'autre de 145 MHz.",
            'AI506': "0,01 % est un dix-millième : 29 000 000 / 10 000 = "
                     "2 900 Hz.",
            'AI507': "0,00001 % est un dix-millionième : "
                     "14 100 000 / 10 000 000 = 1,41 Hz.",
            'AI510': "La voix occupe 2,7 kHz au-dessus de la porteuse. "
                     "L'erreur possible est de 144,4 × 1 ≈ 144 Hz. Au total : "
                     "2,7 + 0,144 = 2,844 kHz.",
        },
        'figures': {},
        'essentiel': [
            "1 ppm = 1 Hz par mégahertz.",
            "Écart maximal = fréquence × précision.",
            "Au bord d'une bande : largeur du signal + erreur d'affichage.",
        ],
    },
    'frequenzmessung_2': {
        'niveau': 'A', 'duree': 15,
        'titre': 'Vérifier un récepteur, un émetteur',
        'objectif': "Choisir la bonne méthode et le bon temps de porte.",
        'etapes': ["L'affichage d'un récepteur", "La fréquence d'un émetteur",
                   'Le temps de porte'],
        'remplacer': [
            ["Exemple — avec un temps de porte d'une seconde, "
             "la détermination de la fréquence est particulièrement simple :",
             "Avec un temps de porte d'une seconde, le calcul est "
             "particulièrement simple :"],
            [r"[picture:1126:a_frequenzmessung_torzeit:Comptage d'un signal "
             r"de fréquence $\qty{1,1}{\kilo\hertz}$ pendant",
             "[picture:1126:a_frequenzmessung_torzeit:Comptage d'un signal de "
             "1,1 kHz pendant"],
        ],
        'corriges': {
            'AI511': "Il faut une référence connue avec précision. Un quartz "
                     "gardé à température constante ou le GPS la donnent.",
            'AI504': "La base de temps du compteur est un oscillateur. S'il ne "
                     "dérive pas avec la température, la mesure est plus "
                     "exacte.",
            'AI502': "En télégraphie, touche appuyée, l'émetteur fournit une "
                     "porteuse pure. L'atténuateur protège le "
                     "fréquencemètre.",
            'AI501': "Une modulation change sans cesse le signal : le "
                     "comptage ne donnerait plus la fréquence de la "
                     "porteuse.",
            'AI503': "Le fréquencemètre est plus exact que l'oscilloscope, et "
                     "sans modulation la porteuse FM ne bouge pas.",
            'AI505': "On compte dix fois plus de périodes : la résolution "
                     "passe de 1 Hz à 0,1 Hz. L'exactitude, elle, dépend de la "
                     "base de temps.",
        },
        'figures': {
            '1126': "Le même signal compté pendant 1 milliseconde : une "
                    "période, donc 1 kilohertz. Puis pendant "
                    "10 millisecondes : onze périodes, donc 1,1 kilohertz.",
        },
        'essentiel': [
            "Récepteur : on lui envoie une référence de fréquence connue.",
            "Émetteur : fréquencemètre, atténuateur et porteuse non modulée.",
            "Temps de porte plus long : meilleure résolution.",
        ],
    },
    'analyseur_spectre': {
        'niveau': 'A', 'duree': 6,
        'titre': "L'analyseur de spectre",
        'objectif': "Savoir quel appareil montre un signal selon la "
                    "fréquence.",
        'etapes': ['Temps ou fréquence', "Un ancêtre : l'ondemètre"],
        'texte': r'''
L'oscilloscope montre une tension selon le *temps*. L'*analyseur de spectre* montre l'amplitude du même signal selon la *fréquence*.

Sur son écran, une porteuse pure donne une seule raie. Un émetteur qui produit des harmoniques donne plusieurs raies : une sur 7 MHz, une sur 14 MHz, une sur 21 MHz, et ainsi de suite. On voit d'un coup d'œil les émissions non désirées, ce que l'oscilloscope montre mal.

[question:T6-027]

<attention>
L'entrée d'un analyseur de spectre est fragile. On ne lui raccorde jamais un émetteur directement : il faut un atténuateur suffisant.
</attention>

---

Avant l'analyseur de spectre, on utilisait l'*ondemètre à absorption*. C'est un simple circuit oscillant, dont on règle la fréquence de résonance avec un condensateur variable gradué.

On l'approche d'un circuit où circule de la haute fréquence. Quand les deux fréquences sont égales, l'ondemètre absorbe un peu d'énergie. Son indicateur dévie, et l'on lit la fréquence sur la graduation. La mesure est peu précise, mais elle permet de distinguer la fréquence voulue d'une harmonique.

[question:T6-029]
''',
        'corriges': {},
        'figures': {},
        'essentiel': [
            "Oscilloscope : amplitude selon le temps.",
            "Analyseur de spectre : amplitude selon la fréquence.",
            "Ondemètre à absorption : estimation de la fréquence d'un signal "
            "HF.",
        ],
    },
    'dummy_load_2': {
        'niveau': 'A', 'duree': 13,
        'titre': "Construire une charge fictive",
        'objectif': "Calculer une charge fictive faite de plusieurs "
                    "résistances.",
        'etapes': ['Répartir la chaleur', 'Une sortie de mesure',
                   'Mélanger série et parallèle', 'Une prise de mesure'],
        'couper': ["La charge fictive 50ohm.de comporte en outre",
                   "Une charge fictive peut aussi",
                   "Une autre possibilité pour déterminer"],
        'retirer': [
            ["Dans la classe E, nous avons déjà", "Une charge fictive est une "
             "résistance", ""],
            [" Dans la classe A, nous allons", "\n\nUne charge fictive pour",
             ""],
            ["[photo:340", "Dans la question d'examen suivante", ""],
            ["Si toutes les résistances sont chargées", "[question:AI601]",
             "Si toutes les résistances sont chargées de façon identique, "
             "leurs puissances admissibles s'ajoutent.\n\nExemple : on "
             "dispose de résistances de 100 Ω et 2 W. On en met 2 en série "
             "dans chaque branche, soit 200 Ω. Il faut 4 branches en parallèle "
             "pour obtenir 50 Ω. Il y a donc 2 × 4 = 8 résistances, et la "
             "charge supporte 8 × 2 = 16 W.\n\n"],
        ],
        'remplacer': [
            ["La figure [ref:dummy_load_aufbau1] montre une charge fictive de "
             "50ohm.de entièrement assemblée. On y trouve par exemple "
             "$\\num{20}$ résistances", "[photo:341:dummy_load_aufbau2:"
             "Montage de la charge fictive 50ohm.de]\n[photo:340:"
             "dummy_load_aufbau1:La charge fictive 50ohm.de terminée]\n\n"
             "Les photos montrent une charge fictive de 50ohm.de, pendant le "
             "montage et terminée. On y trouve 20 résistances"],
            ["Dans la question d'examen suivante, la charge fictive est "
             "constituée d'une combinaison", "Une charge fictive peut aussi "
             "être faite d'une combinaison"],
        ],
        'corriges': {
            'AI602': "La tension redressée est proportionnelle à la tension de "
                     "crête HF. On en déduit la puissance.",
            'AI601': "Chaque branche compte 4 résistances : 600 Ω. Il faut "
                     "600 / 50 = 12 branches, donc 48 résistances, de 1 W "
                     "chacune.",
            'AI603': "La sonde HF redresse la petite tension de la prise, et "
                     "le multimètre la mesure en continu.",
        },
        'figures': {
            '340': "La charge fictive terminée : deux plaques bleues reliées "
                   "par une vingtaine de résistances, et une prise BNC.",
            '341': "Une charge fictive pendant le montage : les résistances sont "
                   "debout sur la première plaque, à côté de la prise BNC.",
        },
        'essentiel': [
            "Résistances identiques : les puissances admissibles "
            "s'ajoutent.",
            "Plusieurs branches : résistance d'une branche divisée par le "
            "nombre de branches.",
            "Une sortie de mesure sert à calculer la puissance HF.",
        ],
    },
    'sender_messungen_a': {
        'section': 'sender_messungen',
        'niveau': 'A', 'duree': 13,
        'titre': "La sonde HF",
        'objectif': "Reconnaître une sonde HF et savoir l'employer "
                    "correctement.",
        'etapes': ['Redresser pour mesurer', 'Protéger la sonde',
                   'Étalonner'],
        'couper': ["Pour les puissances HF plus élevées"],
        'retirer': [
            ["[photo:339:", "[question:AI608]", "\n"],
            [" La figure [ref:hf_messkopf_1] montre", "\n\n[picture:576", ""],
            ["\nExaminons maintenant en détail", "", ""],
            ["| c: Fréquence", "[question:AI612]",
             "| r: Fréquence | r: Valeur affichée |\n"
             "| 10 MHz | −40,24 dBm |\n| 100 MHz | −40,26 dBm |\n"
             "| 500 MHz | −40,84 dBm |\n| 1 000 MHz | −40,33 dBm |\n"
             "| 1 500 MHz | −40,13 dBm |\n| 1 900 MHz | −43,1 dBm |\n"
             "[table:a_frequenzgang_messwerte:Sonde HF de DL3JOP, pour un "
             "signal réel de −40 dBm]\n\n"
             "Exemple : à 500 MHz, la sonde affiche −40,84 dBm pour un signal "
             "de −40 dBm. La valeur de correction est de + 0,84 dB. Si elle "
             "affiche plus tard −35 dBm à cette fréquence, le niveau réel est "
             "de −35 + 0,84 = −34,16 dBm.\n\n"],
        ],
        'remplacer': [
            ["La figure [ref:hf_messkopf_0] montre le principe d'une sonde HF "
             "à redressement simple et lissage de la tension continue.",
             "La figure en montre le principe."],
            ["conservées dans un tableau tel que "
             "[ref:a_frequenzgang_messwerte]", "conservées dans un tableau"],
            ["[question:AI609]", "Exemple : un émetteur de 50 W et un "
             "atténuateur de 20 dB. La puissance est divisée par 100 : la "
             "sonde ne reçoit que 0,5 W. L'atténuateur, lui, doit supporter "
             "50 W.\n\n[question:AI609]"],
        ],
        'corriges': {
            'AI608': "Des résistances de terminaison, une diode et un "
                     "condensateur : c'est une sonde pour mesurer une "
                     "puissance HF.",
            'AI609': "Les résistances ne supportent qu'environ 1,2 W. 20 dB "
                     "divisent 15 W par 100. L'atténuateur doit supporter les "
                     "15 W.",
            'AI612': "Les composants ne sont pas parfaits. L'étalonnage donne "
                     "les corrections à appliquer.",
        },
        'figures': {
            '576': SONDE,
            '338': "Un petit circuit imprimé vert dans un boîtier étroit, avec "
                   "une prise BNC d'un côté et un long câble gris de l'autre.",
        },
        'essentiel': [
            "Sonde HF : résistance de terminaison, diode, condensateur.",
            "Puissance trop forte : atténuateur devant la sonde.",
            "Mesure précise : corrections issues d'un étalonnage.",
        ],
    },
    'sender_messungen_b': {
        'niveau': 'A', 'duree': 14,
        'titre': "Calculer avec une sonde HF",
        'objectif': "Passer de la puissance à la tension mesurée, et "
                    "inversement.",
        'etapes': ['De la puissance à la tension', 'De la tension à la '
                   'puissance'],
        'texte': r'''
La sonde de la figure se calcule en quatre temps. Sa résistance d'entrée est d'environ 50 Ω.

[picture:576:hf_messkopf_b:Une sonde HF à une diode, avec un diviseur par deux]

1. La tension de crête à l'entrée est la racine de 2 × P × R.
2. Le diviseur de deux résistances égales la divise par 2.
3. La diode retire sa tension directe.
4. Le condensateur garde cette valeur : c'est la tension de sortie.

Exemple : 0,25 W à l'entrée et une diode de 0,3 V. La tension de crête est √(2 × 0,25 × 50) = 5 V. Après le diviseur, il reste 2,5 V. La sortie donne 2,5 − 0,3 = 2,2 V.

[question:AI610]

---

Dans l'autre sens, on remonte les mêmes étapes, de la sortie vers l'entrée.

Exemple : on mesure 4,3 V avec une diode de 0,7 V. Avant la diode, la crête était de 5 V. Avant le diviseur, elle était de 10 V. La puissance est de :

$P = \frac{\hat{U}^2}{2 \cdot R} = \frac{10^2}{2 \cdot 50} = 1\ \mathrm{W}$

<attention>
La diode donne la valeur de crête, et non la valeur efficace. C'est pourquoi la formule contient un 2.
</attention>

[question:AI611]
''',
        'corriges': {
            'AI610': "Crête : √(2 × 1 × 50) = 10 V. Après le diviseur : 5 V. "
                     "Après la diode : 5 − 0,23 ≈ 4,8 V.",
            'AI611': "Avant la diode : 14,9 + 0,7 = 15,6 V. Avant le "
                     "diviseur : 31,2 V. Avec le diviseur, la résistance "
                     "d'entrée est de 50 Ω. P = 31,2² / 100 ≈ 9,7 W.",
        },
        'figures': {'576': SONDE},
        'essentiel': [
            "Crête à l'entrée : Û = √(2 × P × R).",
            "Une diode retire environ 0,2 V (Schottky) ou 0,7 V (silicium).",
            "Puissance : P = Û² / (2 × R).",
        ],
    },
    'sender_messungen_c': {
        'section': 'sender_messungen',
        'niveau': 'A', 'duree': 14,
        'titre': "Deux diodes, deux crêtes",
        'objectif': "Calculer avec une sonde à deux diodes et reconnaître un "
                    "indicateur de champ.",
        'etapes': ['Une tension deux fois plus grande', 'Calculer la '
                   'puissance', "L'indicateur de champ"],
        'couper': ["La crête positive et la crête négative du signal HF sont",
                   "Pour indiquer qu'un émetteur"],
        'retirer': [
            ["Les mesures importantes", "Outre les sondes HF", ""],
            ["\nÀ partir de la valeur de crête, on peut", "[question:AI607]",
             "\nExemple : on mesure 9,6 V avec deux diodes de 0,2 V. On ajoute "
             "0,4 V, soit 10 V, et l'on divise par 2 : la crête est de 5 V. "
             "Sur 50 Ω, la puissance est de 5² / (2 × 50) = 0,25 W.\n\n"],
        ],
        'remplacer': [
            ["[question:AI606]", "La sonde peut aussi être reliée à une prise "
             "de la charge fictive, où la tension est plus faible. Une prise "
             "à 5 Ω sur une charge de 50 Ω donne un dixième de la tension. On "
             "multiplie donc la crête trouvée par dix avant de calculer la "
             "puissance.\n\n[question:AI606]"],
        ],
        'partout': [["U_\\mathrm{S}", "U_\\mathrm{A}"]],
        'corriges': {
            'AI605': "Pas de résistance de terminaison ni d'appareil à "
                     "aiguille : deux diodes et des condensateurs forment une "
                     "sonde HF.",
            'AI604': "Elle transforme une tension HF en tension continue, que "
                     "l'on surveille pendant le réglage.",
            'AI607': "Crête : (15,3 + 0,46) / 2 = 7,88 V. La résistance "
                     "d'entrée, 56 Ω et 470 Ω en parallèle, est de 50 Ω. "
                     "P = 7,88² / 100 ≈ 0,62 W.",
            'AI606': "Crête à la prise : (15,3 + 0,46) / 2 = 7,88 V. Sur toute "
                     "la charge : dix fois plus, 78,8 V. "
                     "P = 78,8² / 100 ≈ 62 W.",
            'AI613': "Une antenne, une diode et un microampèremètre : l'aiguille "
                     "indique la force du champ.",
        },
        'figures': {},
        'essentiel': [
            "Deux diodes : la tension crête à crête, moins deux tensions de "
            "diode.",
            "Prise à 5 Ω sur 50 Ω : tension divisée par dix, puissance "
            "divisée par cent.",
            "Antenne, diode et microampèremètre : indicateur de champ.",
        ],
    },
}
