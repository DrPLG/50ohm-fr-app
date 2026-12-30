"""Trafic : leçons écrites pour l'app (code Q, épellation, report, détresse).

Sources : annexe I de l'arrêté du 21 septembre 2000 modifié (programme),
appendice 14 du Règlement des radiocommunications et recommandation UIT-R
M.1172 (code Q et table d'épellation), manuels 50ohm-fr (N).
"""

LECONS = {
    'traf_alphabet': {
        'niveau': 'N', 'duree': 12,
        'titre': "L'alphabet international",
        'objectif': "Connaître le mot de code de chaque lettre.",
        'etapes': ['Pourquoi épeler ?', 'De A à M', 'De N à Z',
                   'Du mot à la lettre'],
        'texte': r'''
À la radio, « B », « D », « P » et « T » se ressemblent beaucoup. Le bruit et les accents n'arrangent rien. On remplace donc chaque lettre par un mot.

La table internationale d'épellation est la même dans le monde entier. Elle figure au programme de l'examen français.

Quelques mots s'écrivent d'une façon inattendue : *Alfa* avec un f, *Juliett* avec deux t, *Uniform* sans e final. Ces mots sont anglais, ou écrits pour être lus de la même façon par tous.

<attention>
L'épellation « Anatole, Berthe, Célestin » existe en français. Elle ne fait pas partie de la table internationale. Un correspondant étranger ne la comprendrait pas.
</attention>

---

| l: Lettre | l: Mot |
| A | Alfa |
| B | Bravo |
| C | Charlie |
| D | Delta |
| E | Echo |
| F | Foxtrot |
| G | Golf |
| H | Hotel |
| I | India |
| J | Juliett |
| K | Kilo |
| L | Lima |
| M | Mike |
[table:alphabet1:De A à M]

[question:R9-002]

[question:R9-003]

[question:R9-004]

[question:R9-005]

[question:R9-006]

[question:R9-007]

---

| l: Lettre | l: Mot |
| N | November |
| O | Oscar |
| P | Papa |
| Q | Quebec |
| R | Romeo |
| S | Sierra |
| T | Tango |
| U | Uniform |
| V | Victor |
| W | Whiskey |
| X | X-ray |
| Y | Yankee |
| Z | Zulu |
[table:alphabet2:De N à Z]

[question:R9-008]

[question:R9-009]

[question:R9-010]

[question:R9-011]

[question:R9-012]

[question:R9-013]

[question:R9-014]

---

En réception, il faut faire le chemin inverse. Le plus simple : retenez la première lettre du mot.

[question:R9-015]

[question:R9-016]

[question:R9-029]

[question:R9-030]
''',
        'essentiel': [
            "Alfa, Bravo, Charlie, Delta, Echo, Foxtrot, Golf.",
            "Hotel, India, Juliett, Kilo, Lima, Mike, November.",
            "Oscar, Papa, Quebec, Romeo, Sierra, Tango, Uniform.",
            "Victor, Whiskey, X-ray, Yankee, Zulu.",
        ],
    },
    'traf_epeler': {
        'niveau': 'N', 'duree': 9,
        'titre': 'Épeler et comprendre',
        'objectif': "Passer d'une abréviation à son épellation, et "
                    "inversement.",
        'etapes': ['Comprendre une épellation', 'Épeler soi-même'],
        'texte': r'''
Votre correspondant dit « Charlie Quebec ». Notez la première lettre de chaque mot : C et Q. *CQ* est l'appel général, adressé à toutes les stations.

Certaines abréviations de ces questions reviennent ailleurs dans le cours : MUF, la plus haute fréquence utilisable, et TOS, le taux d'ondes stationnaires.

[question:R9-018]

[question:R9-017]

[question:R9-019]

[question:R9-020]

---

Dans l'autre sens, méfiez-vous des mots qui sonnent juste, mais qui ne sont pas dans la table : Radio, Watt, Paris, London, Yokohama. Une seule erreur suffit à rendre une réponse fausse.

[question:R9-001]

[question:R9-021]

[question:R9-022]

[question:R9-023]

[question:R9-024]
''',
        'essentiel': [
            "Première lettre du mot : la lettre cherchée.",
            "Un seul mot hors de la table rend l'épellation fausse.",
            "CQ : appel général à toutes les stations.",
        ],
    },
    'traf_epeler_indicatif': {
        'niveau': 'N', 'duree': 10,
        'titre': 'Épeler un indicatif',
        'objectif': "Donner et comprendre un indicatif épelé.",
        'etapes': ['Les indicatifs français', 'Des indicatifs allemands'],
        'texte': r'''
Dans un indicatif, les lettres s'épellent et les chiffres se disent normalement. F4DKE se dit « Foxtrot quatre Delta Kilo Echo ».

[question:R9-025]

[question:R9-026]

[question:R9-027]

[question:R9-028]

---

Les questions traduites du catalogue allemand utilisent des indicatifs allemands. La méthode est la même. Cherchez le mot qui n'est pas dans la table : il élimine la réponse.

La barre de fraction se dit « Stroke », un mot anglais. En français, on dit aussi « barre ».

[question:BA102]

[question:BA103]

[question:BA104]

[question:BA105]

[question:BA106]

[question:BA101]

[question:BA108]

[question:BA109]

[question:BA107]

[question:BA110]
''',
        'corriges': {
            'BA101': "D : Delta. U : Uniform. Q : Quebec. « Denmark », "
                     "« Uruguay » et « Queen » ne sont pas dans la table.",
            'BA102': "D : Delta. K : Kilo. C : Charlie. « Kilowatt » et "
                     "« Caesar » ne sont pas dans la table.",
            'BA103': "W : Whiskey. P : Papa. « William » et « Paris » ne sont "
                     "pas dans la table.",
            'BA104': "L : Lima. F : Foxtrot. O : Oscar. « London », "
                     "« Florida » et « Oslo » ne sont pas dans la table.",
            'BA105': "Y : Yankee. B : Bravo. Z : Zulu. « Ypsilon », "
                     "« Baker » et « Zebra » ne sont pas dans la table.",
            'BA106': "M : Mike. E : Echo. A : Alfa. X : X-ray. "
                     "« Madagascar », « Ecuador » et « Amerika » ne sont pas "
                     "dans la table.",
            'BA107': "N : November. R : Romeo. O : Oscar. La fin de "
                     "l'indicatif indique une station portable.",
            'BA108': "S : Sierra. T : Tango. V : Victor. « Santiago », "
                     "« Texas » et « Vulcano » ne sont pas dans la table.",
            'BA109': "X : X-ray. J : Juliett. Z : Zulu. « Xavier », "
                     "« Japan » et « Zebra » ne sont pas dans la table.",
            'BA110': "I : India. G : Golf. H : Hotel. R : Romeo. Le préfixe "
                     "du pays visité précède l'indicatif.",
        },
        'essentiel': [
            "Les lettres s'épellent, les chiffres se disent normalement.",
            "F4DKE : Foxtrot quatre Delta Kilo Echo.",
            "La barre de fraction se dit « barre », ou « Stroke » en "
            "anglais.",
        ],
    },
    'traf_q_principe': {
        'niveau': 'N', 'duree': 10,
        'titre': 'Le code Q : les bases',
        'objectif': "Comprendre le principe du code Q et les abréviations "
                    "sur la puissance.",
        'etapes': ['Une phrase en trois lettres', 'Question ou réponse ?',
                   'Puissance, début et fin'],
        'texte': r'''
Le *code Q* remplace des phrases entières par trois lettres, dont la première est toujours un Q. Il a été créé pour la télégraphie. Il se comprend dans toutes les langues.

Sa signification officielle est liée au Règlement des radiocommunications de l'UIT. Un extrait du code Q figure au programme de l'examen français.

En phonie, les radioamateurs l'emploient aussi dans leurs phrases : « je suis QRV » veut dire « je suis prêt ».

[question:VA407]

---

La même abréviation sert à demander et à répondre. **Le point d'interrogation fait la différence.**

- QRV ? : êtes-vous prêt ?
- QRV : je suis prêt.

[question:R1-026]

[question:R1-011]

---

| l: Code | l: Signification |
| QRO | augmentez la puissance |
| QRP | diminuez la puissance |
| QRT | cessez la transmission |
| QRV | je suis prêt |
[table:qpuissance:Puissance, début et fin]

Pour les retenir : QR**O** avec le O de « oser plus fort », QR**P** avec le P de « petit », QR**T** avec le T de « terminé ».

Dans les messages, *PSE* est l'abréviation du mot anglais *please*, s'il vous plaît.

[question:R1-008]

[question:R1-001]

[question:R1-028]

[question:BB205]

[question:R1-009]
''',
        'corriges': {
            'VA407': "Le code Q relève du Règlement des radiocommunications "
                     "de l'UIT, et non des associations ou des organismes de "
                     "normalisation.",
            'BB205': "PSE : s'il vous plaît. QRP : diminuez la puissance.",
        },
        'essentiel': [
            "Avec un point d'interrogation : une question. Sans : une "
            "réponse ou une demande.",
            "QRO : plus de puissance. QRP : moins de puissance.",
            "QRT : arrêt de la transmission. QRV : je suis prêt.",
        ],
    },
    'traf_q_frequence': {
        'niveau': 'N', 'duree': 12,
        'titre': 'Le code Q : fréquence et brouillage',
        'objectif': "Employer les abréviations qui décrivent la fréquence et "
                    "la qualité de la liaison.",
        'etapes': ['La fréquence', 'Une fréquence occupée', 'QRM ou QRN ?'],
        'texte': r'''
| l: Code | l: Signification |
| QRG | fréquence exacte |
| QRH | la fréquence varie |
| QSY | changez de fréquence |
[table:qfrequence:La fréquence]

Sans autre précision, la fréquence est en kilohertz. « QRG 7050 » veut donc dire 7 050 kHz.

Sur une fréquence d'appel comme 145,500 MHz, on ne reste pas pour discuter. On propose vite un QSY.

[question:R1-003]

[question:R1-027]

[question:R1-004]

[question:R1-018]

[question:BB206]

[question:BE107]

---

*QRL* veut dire « je suis occupé ». Avant d'appeler en télégraphie, on envoie souvent « QRL ? » pour savoir si la fréquence est libre.

[question:R1-005]

[question:R1-029]

---

| l: Code | l: Signification |
| QRM | brouillage par une station |
| QRN | parasites atmosphériques |
| QSB | la force des signaux varie |
[table:qbrouillage:La qualité de la liaison]

Pour les retenir : QR**N** avec le N de « naturel », comme l'orage. QR**M** avec le M de « monde » : il y a du monde sur la fréquence. QS**B** avec le B de « balancer » : le signal monte et descend.

[question:R1-006]

[question:R1-007]

[question:R1-030]

[question:R1-014]

[question:BB201]
''',
        'corriges': {
            'BB206': "PSE : s'il vous plaît. QSY : changez de fréquence.",
            'BE107': "145,500 MHz est la fréquence d'appel en FM. On y prend "
                     "contact, puis on propose un changement de fréquence : "
                     "QSY.",
            'BB201': "QRM : je suis brouillé. QRN : parasites "
                     "atmosphériques. « QSB ? » porte un point "
                     "d'interrogation : c'est une question sur la variation "
                     "de vos propres signaux.",
        },
        'essentiel': [
            "QRG : fréquence exacte. QRH : fréquence qui varie. QSY : "
            "changement de fréquence.",
            "QRL : je suis occupé.",
            "QRM : brouillage par une autre station.",
            "QRN : parasites atmosphériques.",
            "QSB : force des signaux qui varie.",
        ],
    },
    'traf_q_liaison': {
        'niveau': 'N', 'duree': 15,
        'titre': "Le code Q : la liaison",
        'objectif': "Employer les abréviations utiles du début à la fin d'une "
                    "liaison.",
        'etapes': ['Qui, où, quand ?', 'Messages et confirmation',
                   'Trois à la fois'],
        'texte': r'''
| l: Code | l: Signification |
| QRA | nom de la station |
| QTH | position de la station |
| QTR | heure exacte |
| QRX | je vous rappellerai à… |
| QRZ ? | par qui suis-je appelé ? |
[table:qquiou:Qui, où, quand]

*QTR* et *QRX* parlent tous deux d'une heure. QTR donne l'heure qu'il est. QRX fixe un rendez-vous.

[question:R1-002]

[question:R1-019]

[question:R1-020]

[question:R1-012]

[question:R1-013]

[question:BE115]

---

| l: Code | l: Signification |
| QSL | je donne accusé de réception |
| QSO | je peux communiquer avec… |
| QSP | je peux retransmettre à… |
| QRU | je n'ai rien pour vous |
[table:qmessages:Messages et confirmation]

Deux de ces abréviations sont devenues des mots courants. Un *QSO* est une liaison entre radioamateurs. Une *carte QSL* confirme cette liaison par écrit.

[question:R1-015]

[question:R1-016]

[question:R1-017]

[question:R1-010]

---

Ces questions demandent trois abréviations d'un coup. Commencez par celle que vous connaissez le mieux et éliminez les réponses fausses. Regardez bien les points d'interrogation.

[question:BB202]

[question:BB203]

[question:BB204]
''',
        'corriges': {
            'BE115': "« QRZ ? » demande : par qui suis-je appelé ? Quand "
                     "beaucoup de stations appellent en même temps (un "
                     "pile-up), l'opérateur invite ainsi la suivante.",
            'BB202': "« QRO ? » : dois-je augmenter ma puissance ? « QSO ? » : "
                     "pouvez-vous communiquer directement avec… ? « QRX ? » : "
                     "quand me rappellerez-vous ?",
            'BB203': "QRT : cessez la transmission. « QRZ ? » : par qui "
                     "suis-je appelé ? « QSL ? » : pouvez-vous accuser "
                     "réception ?",
            'BB204': "QRV : je suis prêt. « QRM ? » : êtes-vous brouillé ? "
                     "QTH : ma position est…",
        },
        'essentiel': [
            "QRA : nom. QTH : position. QTR : heure exacte.",
            "QRX : heure de rappel. QRZ ? : par qui suis-je appelé ?",
            "QSL : accusé de réception. QSO : liaison directe.",
            "QSP : je peux retransmettre. QRU : je n'ai rien pour vous.",
        ],
    },
    'traf_q_notes': {
        'niveau': 'N', 'duree': 7,
        'titre': 'Le code Q : les notes de 1 à 5',
        'objectif': "Ajouter un chiffre de 1 à 5 à une abréviation du code Q.",
        'etapes': ['La note monte avec la grandeur',
                   "S'entraîner pour l'examen français"],
        'texte': r'''
Dans le code officiel, quatre abréviations peuvent être suivies d'une note de 1 à 5 :

| l: Code | l: Mesure | l: 1 | l: 5 |
| QRK | intelligibilité | mauvaise | excellente |
| QSA | force | très faible | très bonne |
| QRM | brouillage | aucun | très fort |
| QRN | parasites | aucun | très forts |
[table:qnotes:Les notes de 1 à 5]

La note 5 n'est pas toujours une bonne nouvelle. QRK 5 et QSA 5 décrivent une liaison excellente. QRM 5 et QRN 5 décrivent une liaison presque impossible.

<tip>
QRK : la compréhension. QSA : la force, avec le S comme *signal*.
</tip>

---

[question:R1-021]

[question:R1-022]

[question:R1-025]

[question:R1-023]

[question:R1-024]
''',
        'essentiel': [
            "QRK : intelligibilité, de 1 à 5.",
            "QSA : force des signaux, de 1 à 5.",
            "QRM 1 : aucun brouillage. QRM 5 : très fort brouillage.",
            "QRN 5 : très forts parasites.",
        ],
    },
    'traf_liaison': {
        'niveau': 'N', 'duree': 6,
        'titre': 'Une première liaison',
        'objectif': "Savoir comment se déroule une liaison en phonie.",
        'etapes': ['Avant de parler', 'Un exemple', 'Après la liaison'],
        'texte': r'''
Une liaison suit presque toujours le même plan. Avant de lancer un appel :

- vérifiez que la fréquence est dans la bande autorisée ;
- écoutez un moment ;
- demandez si la fréquence est libre, et attendez une réponse.

Parlez calmement. Laissez une seconde de silence avant de répondre : une autre station peut ainsi s'annoncer.

---

F4ABC lance un appel général. F4XYZ lui répond. Les indicatifs sont inventés pour l'exemple.

- « CQ CQ CQ, ici Foxtrot quatre Alfa Bravo Charlie, appel général, à l'écoute. »
- « F4ABC, ici Foxtrot quatre X-ray Yankee Zulu, à vous. »
- « F4XYZ de F4ABC, bonjour. Je vous reçois 59. Mon prénom est Camille, mon QTH est Lyon. À vous. »
- « F4ABC de F4XYZ, bonjour Camille. Vous êtes aussi 59, à Nantes. Mon prénom est Sacha. À vous. »
- « F4XYZ de F4ABC, merci pour cette liaison, 73 et à bientôt. »

*73* veut dire « amitiés ». C'est la formule de fin habituelle. *59* est un rapport d'écoute. La leçon suivante l'explique.

---

Notez la liaison dans votre journal de bord : date, heure, indicatifs, fréquence, classe d'émission et lieu d'émission. En général, on note l'heure en temps universel (UTC), le même pour tous.

Si vous le souhaitez, vous pouvez confirmer la liaison par une carte QSL, sur papier ou en ligne. Ce n'est pas obligatoire.

<france>
En France, le service de cartes QSL est assuré par le REF, le Réseau des Émetteurs Français, pour ses membres.
</france>
''',
        'essentiel': [
            "Écouter, demander si la fréquence est libre, puis appeler.",
            "CQ, les deux indicatifs, le report, le prénom et la ville.",
            "73 : amitiés.",
            "Noter la liaison dans le journal de bord.",
        ],
    },
    'traf_report': {
        'niveau': 'N', 'duree': 7,
        'titre': "Donner un rapport d'écoute",
        'objectif': "Lire un S-mètre et donner un rapport d'écoute.",
        'etapes': ['Trois chiffres', 'Le S-mètre'],
        'texte': r'''
Votre correspondant veut savoir comment vous le recevez. Vous lui donnez un *rapport d'écoute*, ou *report*. Les radioamateurs utilisent le système **RST** :

| l: Lettre | l: Mesure | l: Échelle |
| R | lisibilité | 1 à 5 |
| S | force du signal | 1 à 9 |
| T | tonalité | 1 à 9 |
[table:rst:Le système RST]

Le T ne sert qu'en télégraphie. En phonie, on ne donne donc que deux chiffres. Le meilleur rapport courant est *59* : parfaitement lisible, signal fort.

- 59 : parfaitement lisible, signal fort.
- 53 : parfaitement lisible, signal faible.
- 33 : lisible avec difficulté, signal faible.

<attention>
Ne confondez pas avec QSA et QRK, les notes du code Q officiel. Elles vont toutes les deux de 1 à 5.
</attention>

---

La lisibilité s'apprécie à l'oreille. La force du signal, elle, se lit sur le *S-mètre* du récepteur. Il est gradué de S1 à S9. Au-delà, il indique les décibels au-dessus de S9, par exemple S9 + 20 dB.

En réception, le S-mètre affiche le niveau du signal reçu. Il n'indique ni la puissance d'émission, ni le volume du haut-parleur.

[question:NF103]

[question:NF301]
''',
        'corriges': {
            'NF103': "Le repère 2 désigne une barre graduée de 1 à 9, puis en "
                     "décibels au-dessus de 9. C'est la graduation typique "
                     "d'un S-mètre.",
            'NF301': "S comme signal : le S-mètre indique la force du signal "
                     "reçu.",
        },
        'essentiel': [
            "R : lisibilité, de 1 à 5. S : force, de 1 à 9. T : tonalité, en "
            "télégraphie.",
            "59 : parfaitement lisible et fort.",
            "Le S-mètre affiche le niveau de réception.",
        ],
    },
    'traf_relais': {
        'niveau': 'N', 'duree': 9,
        'titre': 'Les relais',
        'objectif': "Comprendre à quoi sert un relais et comment on "
                    "l'utilise.",
        'etapes': ['Passer par-dessus la montagne', 'Deux fréquences',
                   'La voix sur un relais'],
        'texte': r'''
En VHF et en UHF, une montagne suffit à bloquer une liaison. Un *relais* placé au sommet résout le problème. Il reçoit votre signal et le réémet aussitôt.

[picture:648:traf_relais:Un relais au sommet relie deux stations séparées par une montagne]

Un relais est une station automatique. En France, la première lettre de son suffixe est un Z, comme dans F1ZAB. Il transmet régulièrement son indicatif.

---

Un relais reçoit et émet en même temps. Il utilise donc deux fréquences :

- la fréquence d'*entrée*, sur laquelle vous émettez ;
- la fréquence de *sortie*, sur laquelle vous écoutez.

L'écart entre les deux s'appelle le *décalage*, ou *shift* en anglais. Sur la bande des 2 m, il vaut en général 600 kHz. Vous le réglez une fois, et votre émetteur-récepteur change de fréquence tout seul quand vous parlez.

Beaucoup de relais demandent aussi une tonalité grave, trop faible pour gêner l'écoute. On l'appelle *CTCSS*. Sans elle, le relais ne se déclenche pas.

Un relais est partagé. Laissez un court silence entre deux passages, pour qu'une autre station puisse intervenir.

---

Les relais analogiques transmettent la voix en **FM**. D'autres relais utilisent la voix numérique : *DMR* ou *D-STAR*, par exemple.

[question:NE309]

[question:NE308]

En FM, un récepteur suit le signal le plus fort. Si deux stations arrivent sur le relais avec la même force et en même temps, aucune ne l'emporte. On n'entend plus qu'un mélange illisible.

[question:NE310]
''',
        'corriges': {
            'NE309': "Les relais analogiques VHF et UHF transmettent la voix "
                     "en FM. Le DMR est un mode numérique.",
            'NE308': "La FM est analogique ; le DMR et le D-STAR sont "
                     "numériques. Les trois transmettent la voix. La CW, le "
                     "FT8 et le RTTY n'en transmettent pas.",
            'NE310': "Les deux signaux ont la même force : aucun ne prend le "
                     "dessus. Ils se perturbent et deviennent illisibles.",
        },
        'figures': {
            '648': "Une montagne avec une antenne au sommet. De chaque côté, "
                   "une personne émet vers le sommet avec une radio "
                   "portative.",
        },
        'essentiel': [
            "Un relais reçoit un signal et le réémet aussitôt sur une autre "
            "fréquence.",
            "On émet sur l'entrée, on écoute la sortie.",
            "Voix : FM, DMR ou D-STAR.",
            "Deux stations de même force en même temps : illisibles.",
        ],
    },
    'traf_detresse': {
        'niveau': 'N', 'duree': 10,
        'titre': 'Entendre un appel de détresse',
        'objectif': "Reconnaître un appel de détresse et savoir réagir.",
        'etapes': ['Les signaux', 'Écouter et noter', 'Aider',
                   'Les radioamateurs dans les secours'],
        'texte': r'''
Le signal de détresse annonce un danger **grave et immédiat** :

- en téléphonie : *MAYDAY*, répété trois fois ;
- en télégraphie : *SOS*, trois points, trois traits, trois points, envoyés d'un seul bloc.

*PAN PAN* annonce un message d'urgence, sans danger immédiat pour la vie.

Ces signaux ne servent jamais à un essai ou à une plaisanterie.

[question:R10-028]

[question:R10-029]

[question:BF101]

---

Vous entendez un appel de détresse ? **Cessez d'émettre et écoutez.** La liaison en cours, quelle qu'elle soit, passe après.

Notez tout ce que vous comprenez : l'heure, la fréquence, qui appelle, où, quel danger, combien de personnes.

[question:R10-030]

[question:BF104]

Si un service de secours répond, ne transmettez plus rien. Restez à l'écoute.

[question:BF105]

---

Personne ne répond ? Alors c'est à vous d'agir :

- répondez à la station en détresse ;
- prévenez les secours par téléphone : 112, ou 196 pour une urgence en mer ;
- restez joignable et transmettez les informations jusqu'à l'arrivée des secours.

[question:BF106]

[question:BF107]

---

Le service d'amateur n'est pas un service de secours. Mais ses opérateurs savent établir une liaison quand les réseaux habituels ne marchent plus.

<france>
Dans chaque département, une ADRASEC réunit des radioamateurs bénévoles au service de la sécurité civile. Leur fédération est la FNRASEC. Ils participent par exemple à la recherche de balises de détresse, à la demande des autorités.
</france>
''',
        'corriges': {
            'BF101': "Mayday en téléphonie et SOS en télégraphie sont les "
                     "deux signaux de détresse internationaux.",
            'BF104': "On écoute d'abord et on note. Émettre tout de suite "
                     "pourrait couvrir le message.",
            'BF105': "Les secours ont répondu : toute émission de votre part "
                     "pourrait les gêner.",
            'BF106': "Vous êtes peut-être la seule personne à avoir entendu "
                     "l'appel. Répondez, puis prévenez les secours.",
            'BF107': "Les secours peuvent avoir besoin de précisions. Vous "
                     "restez le lien avec la station en détresse.",
        },
        'essentiel': [
            "MAYDAY en téléphonie, SOS en télégraphie.",
            "Cesser d'émettre, écouter, noter.",
            "Si les secours répondent : ne rien transmettre.",
            "Si personne ne répond : répondre, prévenir le 112 ou le 196 en "
            "mer, rester joignable.",
        ],
    },
}
for _l in LECONS.values():
    _l['texte'] = _l['texte'].replace('**', '*')
