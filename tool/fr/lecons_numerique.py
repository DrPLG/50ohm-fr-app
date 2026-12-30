"""Chapitre « Numérique » (options expliquées dans lecons.py)."""

LECONS = {
    'digitale_signalverarbeitung_einleitung': {
        'niveau': 'E', 'duree': 6,
        'titre': 'Le traitement numérique du signal',
        'objectif': "Savoir ce qu'est un appareil SDR, et à quoi servent ses "
                    "deux convertisseurs.",
        'etapes': ['Le SDR', "De l'analogique au numérique, et retour"],
        'retirer': [
            ["[picture:911:", "Au cours des 25", ""],
            ["Au cours des 25 dernières années",
             "Dans le domaine de la radiotechnique, on parle",
             "Un signal *analogique* peut prendre n'importe quelle valeur, "
             "sans saut. Un signal *numérique* ne prend que certaines valeurs, "
             "que l'on peut écrire avec des nombres. Un processeur peut donc "
             "le filtrer, le démoduler ou l'enregistrer par un simple "
             "calcul.\n\nTéléphones, chaînes hi-fi, appareils d'imagerie "
             "médicale : la plupart des appareils modernes utilisent le "
             "*traitement numérique du signal*. Les appareils radio "
             "aussi.\n\n"],
        ],
        'remplacer': [
            ["Dans le domaine de la radiotechnique, on parle, pour les "
             "appareils qui traitent les signaux au moyen du traitement "
             "numérique du signal, d'appareils dits SDR. Dans",
             "On les appelle alors des appareils *SDR*, pour « Software "
             "Defined Radio » : une radio définie par logiciel. Dans"],
            ["Le signal analogique y est échantillonné",
             "[picture:911:e_digitale_signalverarbeitung_blockschaltbild:"
             "Principe du traitement numérique du signal]\n\nDans le "
             "convertisseur A/N, le signal analogique est échantillonné"],
            [" Dans la section suivante, nous examinerons ce processus d'un "
             "peu plus près.", ""],
            ["\n[question:EF601]",
             "\n[question:EF601]\n\n<tip>\nSur les schémas, le N de "
             "« numérique » devient souvent un D, comme « digital » en "
             "anglais. Un bloc marqué A puis D est donc un convertisseur A/N."
             "\n</tip>\n\n[question:T8-028]"],
        ],
        'corriges': {
            'EF603': "SDR signifie « Software Defined Radio », une radio "
                     "définie par logiciel.",
            'EF602': "Un processeur ne traite que des nombres. Le convertisseur "
                     "A/N transforme donc d'abord le signal en nombres.",
            'EF601': "Le signal entre sous forme analogique : A/N en premier. "
                     "Il ressort sous forme analogique : N/A en dernier.",
        },
        'figures': {
            '911': "Schéma : une antenne, un convertisseur A/N, un bloc de "
                   "traitement numérique du signal, un convertisseur N/A et "
                   "un haut-parleur.",
            '411': "Des points espacés régulièrement dessinent une sinusoïde. "
                   "Ils ne se placent que sur sept hauteurs possibles.",
        },
        'essentiel': [
            "SDR : au moins une partie du traitement du signal est faite par "
            "un logiciel.",
            "Convertisseur A/N à l'entrée, calcul, puis convertisseur N/A à "
            "la sortie.",
        ],
    },
    'sampling_quantisierung': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Échantillonner et quantifier',
        'objectif': "Distinguer les deux opérations qui transforment un signal "
                    "en nombres.",
        'etapes': ['Deux propriétés à examiner', "L'échantillonnage",
                   'La quantification'],
        'retirer': [["<indepth>\nVoici la possibilité", '', '']],
        'remplacer': [
            [" La figure [ref:a_wertkont_zeitkont] montre un tel signal.",
             "\n\n[picture:408:a_wertkont_zeitkont:Signal continu en valeur "
             "et à temps continu]"],
            ["[picture:408:a_wertkont_zeitkont:Signal continu en valeur et à "
             "temps continu]\n[picture:409:", "[picture:409:"],
            ["n'est pas encore discrétisé.",
             "n'est pas encore discrétisé.\n\n[picture:410:"
             "a_wertdisk_zeitkont:Signal discret en valeur et à temps "
             "continu]"],
            ["d'un signal auparavant analogique.",
             "d'un signal auparavant analogique.\n\n[picture:411:"
             "a_wertdisk_zeitdisk:Signal discret en valeur et à temps "
             "discret]"],
            ["[picture:410:a_wertdisk_zeitkont:Signal discret en valeur et à "
             "temps continu]\n[picture:411:a_wertdisk_zeitdisk:Signal discret "
             "en valeur et à temps discret]", ""],
            [r"$\num{44100}$ samples par seconde (unité $\unit{\sps}$), ou en "
             r"abrégé $\qty{44,1}{\kilo\sps}$",
             r"$\num{44100}$ échantillons par seconde"],
        ],
        'corriges': {
            'AF606': "On ne mesure le signal qu'à certains instants. C'est le "
                     "temps qui est découpé.",
            'AF615': "Elle compte les échantillons prélevés pendant une unité "
                     "de temps, en général une seconde.",
            'AF605': "On range chaque valeur mesurée sur l'échelon le plus "
                     "proche. C'est la valeur qui est découpée.",
        },
        'figures': {
            '408': "Une sinusoïde tracée d'un trait continu : une valeur "
                   "existe à chaque instant.",
            '409': "La même sinusoïde réduite à des points espacés "
                   "régulièrement dans le temps, à des hauteurs quelconques.",
            '410': "La sinusoïde devenue un escalier : le trait est continu, "
                   "mais il ne passe que par sept hauteurs.",
            '411': "Des points espacés régulièrement, placés seulement sur "
                   "sept hauteurs possibles.",
        },
        'essentiel': [
            "Échantillonner : mesurer à intervalles réguliers. Le temps "
            "devient discret.",
            "Quantifier : arrondir à un échelon. La valeur devient discrète.",
            "Fréquence d'échantillonnage : nombre d'échantillons par unité de "
            "temps.",
        ],
    },
    'abtasttheorem': {
        'niveau': 'A', 'duree': 9,
        'titre': "Le théorème d'échantillonnage",
        'objectif': "Choisir une fréquence d'échantillonnage suffisante.",
        'etapes': ['La caméra et la mouche', 'Plus du double',
                   'Le repliement'],
        'texte': r'''
Une caméra prend 24 images par seconde d'un coureur. Entre deux images, ses jambes ont bougé. Si l'on fait défiler les images rapidement, le mouvement paraît pourtant continu.

Que se passe-t-il si une mouche traverse le champ très vite, entre deux images ? Aucune image ne la montre. Cette information est perdue.

Il en va de même pour un signal. Si on le mesure trop rarement, ses variations rapides entre deux échantillons passent inaperçues. Pour décrire la course de la mouche, il faut la voir sur deux images au moins.

---

On peut montrer mathématiquement que la fréquence d'échantillonnage $f_\text{s}$ doit valoir *plus du double* de la plus haute fréquence $f_\text{max}$ présente dans le signal :

$f_\text{s} > 2 \cdot f_\text{max}$

C'est le *théorème d'échantillonnage*, aussi appelé théorème de Nyquist-Shannon. Il détermine la fréquence d'échantillonnage minimale théoriquement nécessaire à une reconstruction sans erreur du signal.

[question:AF618]

[question:AF616]

[question:T8-026]

[question:AF619]

<indepth>
Un CD contient 44 100 échantillons par seconde. Il peut donc représenter les fréquences inférieures à 22 050 Hz, soit tout ce que l'oreille humaine entend.
</indepth>

---

Si la fréquence d'échantillonnage est trop basse, des erreurs apparaissent : le *repliement*, ou *effet d'alias* (aliasing). Une fréquence trop élevée se retrouve, dans le signal numérique, sous la forme d'une fréquence plus basse qui n'existait pas.

Exemple : on prélève 8000 échantillons par seconde. Le signal contient un son de 5 kHz, au-dessus de la limite de 4 kHz. Une fois numérisé, il est impossible de le distinguer d'un son de 8 − 5 = 3 kHz.

[question:AF617]
''',
        'corriges': {
            'AF618': "Le double exact ne suffit pas à coup sûr. Il faut un peu "
                     "plus que le double.",
            'AF616': "Le théorème donne un minimum : plus du double de la plus "
                     "haute fréquence du signal.",
            'AF619': "Il faut plus de 2 × 4000 = 8000 échantillons par seconde. "
                     "Seul 9600 convient.",
            'AF617': "La limite est la moitié de la fréquence "
                     "d'échantillonnage. Au-dessus, la fréquence se replie.",
        },
        'essentiel': [
            "Échantillonner à plus du double de la plus haute fréquence du "
            "signal.",
            "Sinon, des fréquences qui n'existent pas apparaissent : c'est le "
            "repliement, ou effet d'alias.",
        ],
    },
    'anti_alias_rekonstruktionsfilter': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Les filtres des convertisseurs',
        'objectif': "Savoir quel filtre placer avant le convertisseur A/N et "
                    "après le convertisseur N/A.",
        'etapes': ['Deux filtres analogiques', 'Avant : anti-repliement',
                   "L'horloge", 'Après : reconstruction'],
        'remplacer': [
            ["signaux différents — y compris des",
             "signaux différents, y compris des"],
            [" Nous examinons dans la section suivante pourquoi ces deux "
             "filtres sont nécessaires.", ""],
        ],
        'corriges': {
            'AF622': "Il faut arrêter les fréquences trop élevées avant de les "
                     "mesurer. Après la conversion, il est trop tard.",
            'AF624': "Le convertisseur N/A sort un escalier. Un passe-bas placé "
                     "après lui arrondit les marches.",
        },
        'figures': {
            '1131': "Schéma : entrée, filtre anti-repliement, convertisseur "
                    "A/N, processeur de signal (DSP), convertisseur N/A, "
                    "filtre de reconstruction, sortie.",
            '1132': "Schéma : une antenne, un filtre passe-bas, un "
                    "convertisseur A/N, puis les autres parties du récepteur. "
                    "Une horloge commande le convertisseur.",
            '300': "Une sinusoïde en escalier, avec des marches bien visibles.",
            '299': "La même sinusoïde, presque lisse.",
        },
        'essentiel': [
            "Filtre anti-repliement : passe-bas, avant le convertisseur A/N.",
            "Filtre de reconstruction : passe-bas, après le convertisseur N/A.",
        ],
    },
    'dac_adc': {
        'niveau': 'A', 'duree': 10,
        'titre': 'La résolution en bits',
        'objectif': "Calculer combien de valeurs un convertisseur distingue.",
        'etapes': ["L'erreur de quantification", 'Compter les échelons',
                   'Le convertisseur N/A', "Rester dans la plage"],
        'partout': [[r' (unité $\unit{\bit}$)', ''],
                    [r'$\qty{4}{\bit}$', '4\u00a0bits'],
                    [r'$\qty{8}{\bit}$', '8\u00a0bits'],
                    [r'$\qty{12}{\bit}$', '12\u00a0bits'],
                    [r'$\qty{16}{\bit}$', '16\u00a0bits']],
        'remplacer': [
            ["Souvenons-nous à ce sujet de l'exemple, déjà employé, du "
             "variateur et du commutateur à crans. Si", "Si"],
            [r"$\num{2^4}=\num{16}$", r"$2^4 = 16$"],
            ["La figure [ref:a_adc_4bit] montre un signal",
             "La première figure montre un signal"],
            ["La figure [ref:a_adc_12bit] montre le même",
             "La seconde montre le même"],
            ["(soit, en gros, la gigue)", "(gigue, en français)"],
            [r"$\num{256}$ valeurs différentes. Un convertisseur de "
             "16\u00a0bits",
             r"$\num{256}$ valeurs différentes : $2^8 = 256$. Un "
             "convertisseur de 16\u00a0bits"],
            ["\n[question:AF609]",
             "\n[question:AF609]\n\n[question:T8-027]"],
        ],
        'corriges': {
            'AF607': "Une valeur située entre deux échelons est arrondie. "
                     "L'écart est l'erreur de quantification.",
            'AF608': "2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 = 256.",
            'AF609': "Chaque bit double le nombre de valeurs. 8 bits en donnent "
                     "256, 9 bits 512 et 10 bits 1024.",
        },
        'figures': {
            '1130': "Symboles : un convertisseur A/N, carré barré marqué A "
                    "puis D, et un convertisseur N/A, marqué D puis A.",
            '300': "Une sinusoïde de 2 volts d'amplitude, en escalier : on "
                   "voit nettement les seize niveaux.",
            '299': "La même sinusoïde, qui paraît lisse.",
        },
        'essentiel': [
            "n bits donnent 2ⁿ valeurs : 256 pour 8 bits, 1024 pour 10 bits.",
            "Plus il y a de bits, plus l'erreur de quantification est petite.",
        ],
    },
    'portes_logiques': {
        'niveau': 'N', 'duree': 6,
        'titre': 'Les circuits logiques',
        'objectif': "Trouver la sortie d'une porte ET, OU ou NON.",
        'etapes': ['Des 0 et des 1', 'Trois portes', 'Garder un état'],
        'texte': r'''
Un circuit numérique ne connaît que deux états, notés 0 et 1. En pratique, ce sont deux niveaux de tension. Par exemple, une tension proche de 0 V vaut 0, et une tension proche de 5 V vaut 1.

Les transistors y travaillent en interrupteurs : ils sont bloqués ou passants, jamais entre les deux.

---

Une *porte logique* combine ses entrées pour donner une sortie.

[picture:9101:portes_logiques:Les portes ET, OU et NON, avec les entrées A et B et la sortie S]

* Porte *ET* : la sortie vaut 1 si *toutes* les entrées valent 1.
* Porte *OU* : la sortie vaut 1 si *au moins une* entrée vaut 1.
* Porte *NON*, ou *inverseur* : la sortie est le contraire de l'entrée. Le petit rond du symbole indique l'inversion.

| c: A | c: B | c: ET | c: OU |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |
[table:table_verite:Table de vérité des portes ET et OU]

[question:T5-029]

<tip>
Deux interrupteurs en série se comportent comme une porte ET : la lampe ne s'allume que si les deux sont fermés. Deux interrupteurs en parallèle se comportent comme une porte OU.
</tip>

---

La sortie d'une porte ne dépend que des entrées du moment. Une *bascule*, elle, garde son état, 0 ou 1, jusqu'au prochain ordre. Elle mémorise un bit.

En reliant des bascules, on construit des mémoires, des compteurs et des diviseurs de fréquence.

[question:T5-030]
''',
        'figures': {
            '9101': "Trois carrés : la porte ET porte le signe &, la porte OU "
                    "le signe supérieur ou égal à 1, l'inverseur le chiffre 1 "
                    "et un petit rond en sortie.",
        },
        'essentiel': [
            "ET : 1 si toutes les entrées valent 1.",
            "OU : 1 dès qu'une entrée vaut 1.",
            "NON : le contraire de l'entrée. Bascule : garde un bit en "
            "mémoire.",
        ],
    },
    'fourier_transformation': {
        'niveau': 'A', 'duree': 9,
        'titre': 'Du signal à son spectre',
        'objectif': "Reconnaître une sinusoïde ou un signal rectangulaire à "
                    "son spectre.",
        'etapes': ['Deux façons de voir un signal', 'Chaque forme a son '
                   'spectre'],
        'retirer': [["<indepth>\nLes formes de signal non", "[question:AF630]",
                     "Tout signal périodique qui n'est pas une sinusoïde "
                     "contient plusieurs fréquences. Plus ses variations sont "
                     "brusques, plus il contient de fréquences élevées.\n\n"]],
        'remplacer': [
            [" Si des multiples impairs apparaissent, il s'agit toujours, dans "
             "les questions d'examen, d'un signal rectangulaire.",
             " Des multiples impairs qui diminuent lentement indiquent un "
             "signal rectangulaire.\n\nSur les spectres des questions, la "
             "fondamentale est notée $\\frac{1}{T}$, car $f = \\frac{1}{T}$. "
             "Les harmoniques sont $\\frac{2}{T}$, $\\frac{3}{T}$, et ainsi "
             "de suite."],
        ],
        'corriges': {
            'AB404': "Une sinusoïde pure ne contient que sa propre fréquence : "
                     "une seule raie.",
            'AB405': "Le signal est presque rectangulaire. Il contient la "
                     "fondamentale et ses multiples impairs : 1, 3, 5 et 7.",
            'AB406': "Une seule raie, donc une seule fréquence : une "
                     "sinusoïde.",
            'AB407': "Les raies 1, 3, 5 et 7 sont celles d'un signal "
                     "rectangulaire. Les bosses viennent des harmoniques "
                     "supérieures, qui manquent.",
        },
        'essentiel': [
            "Sinusoïde : une seule raie.",
            "Rectangle : la fondamentale et ses multiples impairs.",
            "Dent de scie : tous les multiples, pairs et impairs.",
            "La FFT est un calcul rapide du spectre.",
        ],
    },
    'psk': {
        'niveau': 'A', 'duree': 8,
        'titre': 'Moduler par sauts de phase',
        'objectif': "Reconnaître une modulation par déplacement de phase.",
        'etapes': ['La phase porte le message', 'Deux phases : la BPSK',
                   'Quatre phases : la QPSK'],
        'texte': r'''
Dans la modulation par déplacement de phase (Phase-Shift Keying, *PSK*), l'amplitude et la fréquence de la porteuse ne changent pas. C'est sa *phase* qui porte le message.

À chaque instant, l'émetteur envoie un *symbole*, c'est-à-dire un état de la porteuse que le récepteur sait reconnaître. Au passage d'un symbole au suivant, la phase peut sauter.

[picture:705:a_psk:Modulation par déplacement de phase (PSK)]

La figure montre des bits 0 et 1. Là où le bit change, la sinusoïde se brise et repart en sens inverse.

[question:AE401]

---

La forme la plus simple a deux phases, par exemple 0° et 180°. C'est la PSK binaire, ou *BPSK*. Chaque symbole transmet un bit.

On représente souvent ces symboles sur un cercle. La distance au centre indique l'amplitude, et l'angle indique la phase. Ce dessin s'appelle un *diagramme de constellation*.

[picture:1101:a_psk_mapping:BPSK dans le diagramme de constellation]

<indepth>
Le mode PSK31, utilisé sur ondes courtes pour des liaisons au clavier, est une BPSK. Il envoie environ 31 symboles par seconde et occupe une largeur de bande très étroite.
</indepth>

---

Avec quatre phases, on dispose de quatre symboles. Chacun transmet deux bits : 00, 01, 10 ou 11. C'est la *QPSK*.

[picture:1059:a_qpsk:Les quatre symboles de la QPSK]

* BPSK : 2 symboles, 1 bit par symbole ;
* QPSK : 4 symboles, 2 bits par symbole ;
* 8-PSK : 8 symboles, 3 bits par symbole.

Pour un même nombre de symboles par seconde, on transmet donc plus de bits. En contrepartie, les phases sont plus proches les unes des autres. Le récepteur les confond plus facilement quand il y a du bruit.
''',
        'corriges': {
            'AE401': "L'amplitude et la fréquence restent les mêmes, mais la "
                     "sinusoïde se brise à chaque saut de phase. Une fréquence "
                     "qui change est une FSK, une hauteur qui change une ASK.",
        },
        'figures': {
            '705': "Une sinusoïde d'amplitude et de fréquence constantes, "
                   "découpée en six symboles : 0, 0, 1, 0, 1, 1. Un saut de "
                   "phase apparaît à chaque changement de bit.",
            '1101': "Un cercle avec deux points opposés : 0 à droite, 1 à "
                    "gauche.",
            '1059': "Un cercle avec quatre points : 11 à 45 degrés, 01 à 135 "
                    "degrés, 00 à 225 degrés et 10 à 315 degrés.",
        },
        'essentiel': [
            "PSK : la phase change, l'amplitude et la fréquence restent.",
            "BPSK : 1 bit par symbole. QPSK : 2 bits par symbole.",
        ],
    },
    'afsk': {
        'niveau': 'E', 'duree': 5,
        'titre': "L'AFSK, des données en audio",
        'objectif': "Comprendre comment envoyer des données avec un simple "
                    "poste FM.",
        'etapes': ['Des sons pour des bits', 'Lent, mais simple'],
        'couper': ["L'AFSK n'atteint la plupart du temps"],
        'remplacer': [
            ["Contrairement à l'ASK, le « A »", "Le « A »"],
            [", cf. [APRS.fi](https://50ohm.de/aprs)", ""],
            ["les radioamateurs utilisent l'AFSK avec des postes FM pour les "
             "émissions APRS, qui sont relayées",
             "les émissions APRS se font en AFSK avec des postes FM. Elles sont relayées"],
        ],
        'corriges': {
            'EE408': "« Audio » : le déplacement de fréquence se fait sur un "
                     "signal BF. Ce signal module ensuite l'émetteur, comme "
                     "une voix.",
        },
        'essentiel': [
            "AFSK : un signal BF saute d'une fréquence à une autre, puis "
            "module l'émetteur.",
            "Débit faible, mais un poste ordinaire suffit.",
        ],
    },
    'symbolumschaltung_bandbreite': {
        'niveau': 'A', 'duree': 6,
        'titre': 'Des transitions douces',
        'objectif': "Comprendre pourquoi un changement brusque élargit le "
                    "signal.",
        'etapes': ['Vite ou doucement', 'Les clics de manipulation',
                   'Plus souvent, plus large'],
        'couper': ["Ce phénomène est également connu",
                   "Le nombre de symboles envoyés"],
        'retirer': [["[question:AE214]", "Par ailleurs", ""]],
        'remplacer': [
            ["\nPar ailleurs, la rapidité de modulation joue elle aussi un "
             "rôle sur la largeur de bande : plus",
             "\nLe nombre de symboles envoyés par seconde, ou *rapidité de "
             "modulation*, compte aussi : plus"],
            ["plus la largeur de bande est grande.",
             "plus la largeur de bande est grande.\n\nPour occuper peu de "
             "place, un signal doit donc changer rarement et en "
             "douceur.\n\n[question:AE214]"],
        ],
        'corriges': {
            'AJ221': "Le début et la fin sont arrondis. Tout front vertical "
                     "produit des perturbations à large bande.",
            'AJ220': "La porteuse est établie et coupée d'un seul coup. Chaque "
                     "front vertical produit un clic.",
            'AE214': "Ce signal varie lentement et sans angle. Des variations "
                     "plus rapides, ou des fronts verticaux, élargissent le "
                     "signal.",
        },
        'essentiel': [
            "Un changement brusque occupe une grande largeur de bande.",
            "En CW, on arrondit le début et la fin des signes pour éviter les "
            "clics de manipulation.",
        ],
    },
    'digital_voice': {
        'niveau': 'N', 'duree': 9,
        'titre': 'La voix numérique',
        'objectif': "Connaître les procédés utilisés sur les portatifs et les "
                    "relais.",
        'etapes': ['DMR, D-STAR et les autres', 'Partager une fréquence',
                   'Les réglages', 'La réglementation française'],
        'couper': ["<france>"],
        'retirer': [
            ["[picture:542", "La voix peut elle aussi", ""],
            [" Tant qu'aucune autorisation", " Sur ondes courtes", ""],
        ],
        'remplacer': [
            ["p. ex. le HAMNET ou Internet",
             "par exemple Internet ou le réseau radioamateur HAMNET"],
            ["# Numérique et passerelles, côté français\n", ""],
            ["par ce texte — ce qui explique",
             "par ce texte, ce qui explique"],
            ["les procédés numériques DMR, D-Star ou C4FM.",
             "les procédés numériques DMR, D-Star ou C4FM. Le FT8, la "
             "télégraphie et la BLU se rencontrent surtout sur des postes "
             "fixes."],
        ],
        'corriges': {
            'NE307': "Les autres réponses contiennent des modes que les "
                     "portatifs n'offrent pas d'ordinaire : CW, FT8, RTTY, "
                     "phonie SSB ou AM.",
        },
        'figures': {
            '474': "Trois liaisons A, B et C entrent dans un canal unique, où "
                   "leurs tranches se suivent : A, B, C, puis de nouveau A, "
                   "B, C. À la sortie, elles sont séparées.",
        },
        'essentiel': [
            "Sur les portatifs VHF et UHF : phonie FM, DMR, D-STAR et C4FM.",
            "TDMA : plusieurs liaisons se partagent une fréquence, chacune son "
            "tour.",
        ],
    },
}
