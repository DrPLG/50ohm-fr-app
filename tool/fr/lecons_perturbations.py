"""Chapitre « Perturbations » (options expliquées dans lecons.py)."""

LECONS = {
    'elektromagnetische_vertraeglichkeit': {
        'niveau': 'N', 'duree': 9,
        'titre': 'La compatibilité électromagnétique',
        'objectif': "Comprendre ce qu'est la CEM, et les deux mesures de "
                    "base : blinder et mettre à la terre.",
        'etapes': ['Des perturbations sans antenne',
                   'Ne pas perturber, ne pas être perturbé',
                   'Blinder et mettre à la terre', 'Les règles en France'],
        'retirer': [
            ["La loi allemande sur la compatibilité", "Parmi les mesures les "
             "plus importantes",
             "---\n\nLa *compatibilité électromagnétique* (CEM) a deux "
             "côtés. D'une part, un appareil ne doit pas produire des "
             "perturbations si fortes que d'autres appareils ne puissent plus "
             "fonctionner. D'autre part, il doit présenter une certaine "
             "*immunité* : il doit rester insensible aux perturbations "
             "auxquelles on peut s'attendre.\n\n[question:R5-016]\n\n---\n\n"],
            ["<france>", "",
             "Un métal conducteur relié à la masse arrête bien les champs "
             "électriques et la haute fréquence. Un champ magnétique à basse "
             "fréquence, par exemple celui d'un transformateur, traverse en "
             "revanche l'aluminium ou le cuivre. Il faut alors un matériau "
             "*ferromagnétique*, comme l'acier ou le mu-métal.\n\n"
             "[question:T6-022]\n\n---\n\n"
             "Un décret transpose en France les règles européennes de "
             "compatibilité électromagnétique (décret n° 2015-1084). Il ne "
             "s'applique pas aux équipements utilisés par les radioamateurs, "
             "sauf s'ils sont vendus sur le marché. Un émetteur construit "
             "par vous-même, un kit que vous assemblez ou un appareil du "
             "commerce que vous modifiez n'ont donc pas à suivre cette "
             "procédure.\n\n"
             "Cette exception porte sur le matériel, et non sur ses effets. "
             "Vos émissions doivent rester propres, et vous ne devez pas "
             "brouiller les autres.\n\n"
             "En France, c'est l'*Agence nationale des fréquences* (ANFR) "
             "qui s'occupe des brouillages.\n"],
        ],
        'remplacer': [
            ["Mais les perturbations ne sont pas seulement causées par les "
             "émissions non désirées rayonnées par les antennes.",
             "Les perturbations ne viennent pas seulement de l'antenne."],
            ["De ce fait — même si l'antenne est éloignée — des appareils",
             "De ce fait, même si l'antenne est éloignée, des appareils"],
            ["compatibilité électromagnétique (CEM) prescrite figurent",
             "compatibilité électromagnétique figurent"],
            ["[question:NJ101]", "[question:NJ101]\n\n[question:R5-020]"],
        ],
        'corriges': {
            'NK101': "Le blindage retient la haute fréquence dans l'étage, et "
                     "empêche celle des autres d'y entrer.",
            'NJ101': "Un boîtier en plastique n'arrête pas la haute fréquence. "
                     "Le métal, si.",
            'NK102': "Une conduite d'eau n'est pas une prise de terre. Et une "
                     "liaison de terre doit rester en place : on l'améliore, "
                     "on ne la supprime pas.",
        },
        'figures': {},
        'essentiel': [
            "CEM : fonctionner sans perturber les autres ni être perturbé.",
            "Deux mesures de base : le blindage et la mise à la terre.",
            "En France, l'ANFR s'occupe des brouillages.",
        ],
    },
    'stoerungen_vermeiden': {
        'niveau': 'N', 'duree': 9,
        'titre': 'Quand un voisin se plaint',
        'objectif': "Savoir réagir à une plainte, et qui doit corriger quoi.",
        'etapes': ["D'où vient la perturbation ?", 'Proposer son aide',
                   'Trois chemins possibles', 'Qui doit agir ?'],
        'retirer': [
            ["On distingue les perturbations (Störungen)",
             "Il y a perturbation lorsque", ""],
            ["Dans le cas des influences perturbatrices, en revanche",
             "Les influences perturbatrices peuvent pénétrer", ""],
            ["Connaître ces voies facilite", "[picture:744", ""],
            ["Il convient alors de rechercher la cause", "",
             "On recherche d'abord la cause, et l'on vérifie si l'on peut "
             "résoudre le problème soi-même. Pour préserver la paix du "
             "voisinage, il peut être judicieux de réduire sa puissance "
             "pendant ce temps. Trois cas sont possibles :\n\n"
             "* *Votre station n'est pas en ordre.* Elle rayonne par exemple "
             "une harmonique trop forte. C'est à vous de corriger.\n"
             "* *Votre station est en ordre, mais l'appareil du voisin est "
             "trop sensible.* Son immunité est insuffisante. Le problème "
             "vient de l'appareil.\n"
             "* *Les deux sont en ordre.* Le champ est simplement très fort à "
             "cet endroit. Il faut chercher une solution ensemble.\n\n"
             "Si vous ne trouvez pas de solution, l'ANFR peut examiner la "
             "situation. Une association de radioamateurs peut aussi vous "
             "aider à trouver la cause.\n"],
        ],
        'remplacer': [
            ["des perturbations ou des influences perturbatrices sur des "
             "appareils électroniques peuvent survenir. Elles",
             "des appareils électroniques peuvent être perturbés. Les "
             "perturbations"],
            ["Les perturbations ou influences perturbatrices "
             "sur des appareils", "Les perturbations"],
            ["<indepth>\nLes influences perturbatrices peuvent pénétrer",
             "---\n\nLa haute fréquence peut pénétrer"],
            ["l'appareil concerné par trois voies différentes, ces voies "
             "pouvant se présenter isolément ou combinées :",
             "l'appareil par trois chemins, seuls ou combinés :"],
            ["réception DVB-T2 d'un", "réception d'un"],
            ["raccordement]\n</indepth>", "raccordement]"],
            ["trois causes :\n\n* des", "trois causes :\n* des"],
            ["insuffisamment mis à la "
             "terre \n", "insuffisamment mis à la terre\n"],
            ["ondes courtes dans la bande de radiodiffusion FM.",
             "ondes courtes dans la bande de radiodiffusion FM. Sur la "
             "figure, c'est l'harmonique 4 de 145,9 MHz, soit 583,6 MHz, qui "
             "tombe dans un canal de télévision."],
        ],
        'corriges': {
            'NJ102': "On propose de vérifier, sans se déclarer coupable et "
                     "sans accuser l'appareil du voisin.",
        },
        'figures': {
            '745': "Un émetteur sur 145,9 MHz. À côté, l'antenne d'un "
                   "téléviseur réglé sur le canal 35, de 582 à 590 MHz.",
            '744': "Un émetteur sur 21 MHz. L'onde atteint l'antenne d'un "
                   "téléviseur qui reçoit de 470 à 690 MHz.",
            '746': "Un émetteur sur 145 MHz. L'onde atteint directement un "
                   "téléviseur, sans antenne.",
            '747': "Un émetteur. L'onde atteint un haut-parleur relié par un "
                   "câble à un téléviseur.",
        },
        'essentiel': [
            "Un voisin se plaint : proposez poliment de vérifier.",
            "Trois chemins : l'antenne, le boîtier, les câbles.",
            "Une station propre peut gêner un appareil trop sensible.",
        ],
    },
    'stoerungen_1a': {
        'section': 'stoerungen_elektronischer_geraete_1',
        'niveau': 'E', 'duree': 9,
        'titre': 'Rayonnement, conduction, saturation',
        'objectif': "Nommer la façon dont un appareil est perturbé.",
        'etapes': ['Par le boîtier ou par les câbles', 'La saturation'],
        'couper': ["Même lors d'une exploitation"],
        'retirer': [
            ["Lors de l'exploitation d'émetteurs", "- Il y a *pénétration par "
             "rayonnement*", "Un émetteur, surtout s'il est puissant, peut "
             "influencer les appareils électroniques du voisinage. La haute "
             "fréquence y entre de deux manières :\n\n"],
            ["Souvent, des influences perturbatrices dans le voisinage", "",
             ""],
        ],
        'partout': [[" (Einstrahlung)", ""], [" (Einströmung)", ""],
                    [" (Übersteuerung)", ""]],
        'remplacer': [
            ["conforme à la loi", "conforme aux règles"],
            ["(figure [ref:e_antenne_einstrahlung])", "(première figure)"],
            ["(figure [ref:e_direkteinstrahlung])", "(deuxième figure)"],
            ["(figure [ref:e_einstroemung])", "(troisième figure)"],
        ],
        'corriges': {
            'EJ102': "Rayonnement : l'onde traverse le boîtier mal blindé. "
                     "Par les câbles, on parle de conduction.",
            'EJ101': "Conduction : la haute fréquence suit les lignes et les "
                     "câbles.",
            'EJ106': "Avec un gain élevé et l'antenne pointée droit dessus, "
                     "le champ est très fort : le récepteur sature.",
            'EJ107': "Un récepteur saturé devient sourd aux signaux faibles.",
            'EJ103': "Seul le signal utile est émis : il n'y a pas d'émission "
                     "non désirée. C'est le récepteur qui ne supporte pas la "
                     "force du signal.",
            'EJ112': "Seule la lampe à LED contient de l'électronique. Les "
                     "trois autres appareils n'en ont pas.",
        },
        'figures': {
            '744': "Un émetteur sur 21 MHz. L'onde atteint l'antenne d'un "
                   "téléviseur qui reçoit de 470 à 690 MHz.",
            '746': "Un émetteur sur 145 MHz. L'onde atteint directement un "
                   "téléviseur, sans antenne.",
            '747': "Un émetteur. L'onde atteint un haut-parleur relié par un "
                   "câble à un téléviseur.",
        },
        'essentiel': [
            "Par le boîtier ou l'antenne : pénétration par rayonnement.",
            "Par les câbles : pénétration par conduction.",
            "Un récepteur saturé perd en sensibilité, ou se bloque.",
        ],
    },
    'stoerungen_1b': {
        'section': 'stoerungen_elektronischer_geraete_1',
        'niveau': 'E', 'duree': 11,
        'titre': "Chercher la cause",
        'objectif': "Procéder dans l'ordre, et reconnaître "
                    "l'intermodulation et la détection.",
        'etapes': ['Le journal de trafic', 'La puissance nécessaire, pas plus',
                   "L'intermodulation", 'Des sons dans la chaîne hi-fi'],
        'couper': ["Pour que des influences perturbatrices",
                   "Si plusieurs signaux reçus puissants",
                   "Même dans une chaîne stéréo"],
        'retirer': [
            ["Lors de l'exploitation d'émetteurs", "Souvent, des influences "
             "perturbatrices dans le voisinage", ""],
            ["Parmi ces efforts comptent", "Pour que des influences", ""],
            ["Toutes les influences perturbatrices ne peuvent", "", ""],
        ],
        'remplacer': [
            ["ne devrait toujours utiliser", "ne devrait utiliser"],
            ["l'antenne régionale compétente de la Bundesnetzagentur peut être "
             "priée", "l'ANFR peut être priée"],
            ["exclure ainsi que des influences supposées dans le voisinage "
             "soient imputables à la station d'amateur.",
             "montrer ainsi que la station n'est pas en cause."],
            ["[question:EJ120]", "Le calcul est simple. Deux signaux sur "
             "*f*₁ et *f*₂ donnent des produits du troisième ordre sur "
             "2 *f*₁ − *f*₂ et 2 *f*₂ − *f*₁. Ce sont les plus gênants, car ils "
             "tombent tout près des deux signaux. Exemple : 7,05 MHz et "
             "7,08 MHz donnent 7,02 MHz et 7,11 MHz.\n\n"
             "[question:EJ120]\n\n[question:R5-019]"],
            ["[question:EJ113]", "[question:EJ113]\n\n[question:R5-017]"],
        ],
        'corriges': {
            'EJ122': "Si la gêne apparaît aussi quand vous n'émettez pas, la "
                     "cause est ailleurs.",
            'EJ124': "On a tout essayé : on s'adresse à l'ANFR, qui s'occupe "
                     "des brouillages.",
            'EJ104': "Moins de puissance, moins de risques de gêner.",
            'EJ105': "La règle est la même à toute heure : la puissance "
                     "nécessaire, pas plus.",
            'EJ120': "Il faut deux signaux pour créer le signal fantôme. Si "
                     "l'un des deux s'arrête, le fantôme disparaît.",
            'EJ113': "L'étage final est relié aux câbles des haut-parleurs, "
                     "qui servent d'antenne. Ses transistors redressent la "
                     "haute fréquence, même sans alimentation.",
            'EJ121': "Un contact corrodé se comporte comme une diode : il "
                     "mélange les signaux forts.",
        },
        'figures': {},
        'essentiel': [
            "Première vérification : la gêne coïncide-t-elle avec vos "
            "émissions ?",
            "Intermodulation du troisième ordre : 2 f₁ − f₂ et 2 f₂ − f₁.",
            "Un transistor ou un contact corrodé peut redresser la haute "
            "fréquence.",
        ],
    },
    'stoerungen_1c': {
        'section': 'stoerungen_elektronischer_geraete_1',
        'niveau': 'E', 'duree': 15,
        'titre': 'Blinder, filtrer, bloquer',
        'objectif': "Choisir le bon remède selon le chemin de la "
                    "perturbation.",
        'etapes': ['Un boîtier fermé', 'Loin du réseau électrique',
                   'Le bon filtre', 'Les courants de gaine',
                   "Une meilleure antenne"],
        'couper': ["Si une antenne d'émission décamétrique",
                   "Une autre possibilité est l'*installation",
                   "Souvent, le signal d'émission d'une station",
                   "De mauvaises conditions de réception"],
        'retirer': [
            ["Lors de l'exploitation d'émetteurs", "Toutes les influences "
             "perturbatrices ne peuvent", ""],
            ["<france>", "", ""],
        ],
        'partout': [["TV — dans cet exemple donc les ondes courtes — sont",
                     "TV, donc ici les ondes courtes, sont"],
                    [" sur la gaine et le conducteur intérieur de l'appareil "
                     "influencé", " qui circulent le long du câble"],
                    [" (Mantelwellen-Sperren, par selfs de choc)", ""],
                    [" (Mantelwellensperre)", ""]],
        'remplacer': [
            ["(TV, récepteur DVB-T2, récepteur DAB, etc.)",
             "(téléviseur, récepteur de radio)"],
            ["(par exemple antenne TV d'intérieur pour la réception)",
             "(par exemple une antenne de télévision d'intérieur)"],
            ["[question:EJ117]", "[question:EJ117]\n\n[question:R5-021]"],
            ["[question:EJ114]", "[question:EJ114]\n\n[question:R5-018]"],
            ["[question:EJ109]\n[question:EJ111]",
             "[question:EJ109]\n\nPour la même raison, on tend une antenne "
             "filaire à angle droit des lignes électriques et des maisons "
             "voisines, et non le long de celles-ci.\n\n[question:EJ110]\n\n"
             "[question:EJ111]"],
        ],
        'corriges': {
            'EJ108': "Une tôle d'un seul côté ou du plastique laissent "
                     "passer la haute fréquence.",
            'EJ109': "Deux fils parallèles et proches forment un couplage, "
                     "comme dans un transformateur.",
            'EJ110': "À angle droit de la rangée de maisons, le fil s'éloigne "
                     "des voisins et de leurs câbles.",
            'EJ111': "Le conducteur de protection fait le tour de la maison : "
                     "il distribuerait la haute fréquence partout.",
            'EJ116': "La télévision est au-dessus de 470 MHz, le "
                     "perturbateur à 28 MHz. On laisse passer le haut.",
            'EJ117': "Il faut un filtre passe-haut : il laisse passer la "
                     "télévision et arrête les ondes courtes.",
            'EJ118': "Elle bloque le courant qui circule à l'extérieur du "
                     "câble. Le signal utile, à l'intérieur, passe.",
            'EJ119': "Le signal arrive par le blindage du câble. Un filtre "
                     "passe-bas sur l'émetteur ne retient pas les 144 MHz.",
            'EJ115': "Un câble blindé ne sert plus d'antenne.",
            'EJ114': "La haute fréquence entre par les câbles des "
                     "haut-parleurs : ce sont eux qu'il faut blinder.",
            'EJ123': "Une antenne extérieure reçoit la télévision plus fort, "
                     "et elle est plus loin des appareils.",
        },
        'figures': {},
        'essentiel': [
            "Télévision gênée par les ondes courtes : filtre passe-haut à "
            "l'entrée d'antenne.",
            "Courants de gaine : ferrites ou tores sur les câbles.",
            "Une antenne filaire se tend loin du réseau électrique, et non "
            "parallèle à lui.",
        ],
    },
    'stoerungen_2a': {
        'section': 'stoerungen_elektronischer_geraete_2',
        'niveau': 'A', 'duree': 13,
        'titre': 'Filtrer le secteur et la télévision',
        'objectif': "Placer le bon filtre au bon endroit.",
        'etapes': ['Le blindage du récepteur', 'Le filtre secteur',
                   'Les modulations les plus gênantes',
                   'Le filtre du téléviseur'],
        'couper': ["Les différents procédés de transmission",
                   "Pour protéger les récepteurs TNT"],
        'retirer': [
            ["Dans les leçons des classes N et E", "[question:AJ105]",
             "Un signal très fort peut entrer directement dans un appareil, à "
             "travers son boîtier, jusque dans l'un de ses étages.\n\n"],
            ["En classe E, nous nous sommes déjà occupés",
             "Si des perturbations pénètrent", ""],
            ["D'une manière générale, il est judicieux", "", ""],
        ],
        'partout': [["DVB-T", "TNT"]],
        'remplacer': [
            [" Ces filtres sont disponibles sous forme d'appareils tout "
             "faits, conformes aux prescriptions VDE.",
             " Ces filtres s'achètent tout faits. N'en construisez pas "
             "vous-même : ils sont reliés au secteur.\n\n"
             "[question:R5-022]\n"],
            ["(cf. figure [ref:a_netzfilter] et figure [ref:a_netzfilter_draw])",
             "(photo et schéma ci-dessous)"],
        ],
        'corriges': {
            'AJ105': "Le signal n'est pas passé par l'antenne : il est entré "
                     "directement dans l'étage FI.",
            'AJ103': "Seul un boîtier métallique relié à la terre fait "
                     "blindage.",
            'AJ116': "Sans antenne, la gêne continue : elle n'entre donc pas "
                     "par l'antenne, mais sans doute par le secteur.",
            'AJ117': "On filtre le chemin par lequel la perturbation arrive.",
            'AJ118': "Un filtre secteur est un passe-bas : des bobines en "
                     "série, des condensateurs en parallèle.",
            'AJ107': "En SSB et en CW, l'amplitude varie. Une fois redressée, "
                     "elle donne un signal audible. En FM, elle est "
                     "constante.",
            'AJ106': "La jonction base-émetteur est une diode : elle "
                     "redresse.",
            'AJ113': "La télévision est au-dessus, le perturbateur à "
                     "144 MHz au-dessous : filtre passe-haut.",
            'AJ114': "Dans sa bande passante, un filtre doit perdre le moins "
                     "possible.",
            'AJ108': "Un amplificateur non sélectif amplifie tout, y compris "
                     "le signal voisin très fort : il sature.",
        },
        'figures': {
            '244': "Un filtre secteur : petit boîtier métallique avec une "
                   "prise d'un côté et trois fils de l'autre.",
            '367': "Schéma : condensateur C1 entre L et N, deux bobines "
                   "couplées en série dans L et N, puis deux condensateurs C2 "
                   "et C3 vers la terre.",
        },
        'essentiel': [
            "La gêne reste sans antenne : pensez au secteur, donc au filtre "
            "secteur.",
            "SSB et CW gênent le plus les amplificateurs audio.",
            "Le filtre du téléviseur se place avant le préamplificateur, et "
            "perd 2 dB à 3 dB au plus.",
        ],
    },
    'stoerungen_2b': {
        'section': 'stoerungen_elektronischer_geraete_2',
        'niveau': 'A', 'duree': 14,
        'titre': "Soigner l'émetteur",
        'objectif': "Réduire les perturbations à la source.",
        'etapes': ["Un filtre après l'émetteur", 'Radio et télévision '
                   'numériques', 'La puissance minimale',
                   'Écouler la haute fréquence', 'Les selfs de choc'],
        'couper': ["Les signaux d'émission puissants",
                   "Pour éviter les problèmes précités",
                   "Pour découpler les perturbations HF",
                   "Dans les lignes d'alimentation des étages"],
        'retirer': [
            ["Dans les leçons des classes N et E", "D'une manière générale, "
             "il est judicieux", ""],
            ["<france>", "", ""],
        ],
        'partout': [["DAB/DVB-T", "DAB et TNT"]],
        'remplacer': [
            ["[question:AJ112]\n[question:AJ104]",
             "[question:AJ104]\n\n[question:R5-001]\n\nLes harmoniques sont "
             "l'exemple le plus courant des *rayonnements non essentiels* : "
             "des émissions inutiles, en dehors de la bande "
             "nécessaire.\n\n[question:R5-023]"],
            ["comprise entre $\\qtyrange{30}{40}{\\mega\\hertz}$",
             "comprise entre 30 et 40 MHz"],
            ["[question:AJ110]", "[question:AJ110]\n\n[question:AJ112]"],
            ["ne devrait donc toujours travailler qu'avec",
             "ne devrait travailler qu'avec"],
        ],
        'corriges': {
            'AJ112': "Côté antenne, on laisse passer ce qui est au-dessus des "
                     "ondes courtes. Côté câbles, une ferrite bloque les "
                     "courants de gaine.",
            'AJ104': "Une boîte d'accord en passe-bas et un filtre affaiblissent "
                     "les harmoniques.",
            'AJ110': "L'émetteur VHF et la radio numérique sont proches en "
                     "fréquence : l'entrée du récepteur sature.",
            'AJ111': "En numérique, on n'entend pas la modulation "
                     "perturbatrice. Le son se coupe ou se dégrade.",
            'AJ109': "Une puissance de 1,8 kW dirigée vers l'antenne du "
                     "voisin : l'étage d'entrée sature.",
            'AJ101': "La puissance nécessaire, pas plus.",
            'AJ119': "Leur structure en couches a très peu d'inductance. Un "
                     "condensateur bobiné se comporte comme une bobine à "
                     "haute fréquence.",
            'AJ102': "Une faible impédance laisse la haute fréquence "
                     "s'écouler vers la terre.",
            'AJ214': "Une self de choc a aussi une capacité propre : ensemble, "
                     "elles forment un circuit oscillant.",
        },
        'figures': {},
        'essentiel': [
            "Après un émetteur d'ondes courtes : filtre passe-bas, coupure "
            "entre 30 MHz et 40 MHz.",
            "Pour découpler la haute fréquence : condensateur céramique.",
            "Terre HF : une faible impédance.",
        ],
    },
}
