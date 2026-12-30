"""Réglementation, indicatifs et bandes : leçons écrites pour l'app.

Le texte allemand des manuels n'est pas repris ici : le droit est français.
Sources : arrêté du 21 septembre 2000 modifié ; décision ARCEP n° 2012-1241
modifiée par la décision n° 2019-1412 ; arrêté du 17 décembre 2007 modifié ;
code des postes et des communications électroniques ; Règlement des
radiocommunications de l'UIT ; recommandations CEPT T/R 61-01 et T/R 61-02 ;
encarts « En France » des manuels 50ohm-fr. État vérifié le 30/12/2026.
"""

LECONS = {
    # ------------------------------------------------------ Réglementation
    'reg_textes': {
        'niveau': 'N', 'duree': 6,
        'titre': 'Qui fixe les règles ?',
        'objectif': "Savoir quels textes et quels organismes encadrent le "
                    "service d'amateur.",
        'etapes': ['Du monde à la France', "L'ARCEP et l'ANFR",
                   'Les textes à connaître'],
        'texte': r'''
Les ondes ne s'arrêtent pas aux frontières. Les règles sont donc fixées à trois niveaux.

- *Le monde.* L'UIT, l'Union internationale des télécommunications, publie le *Règlement des radiocommunications*, ou RR. Il répartit les fréquences entre les services et définit le service d'amateur.
- *L'Europe.* La CEPT réunit les administrations européennes des postes et télécommunications. Ses recommandations facilitent les voyages des radioamateurs et la reconnaissance des certificats.
- *La France.* Des lois, des arrêtés et des décisions appliquent ces règles sur le territoire français.

Les dispositions générales du Règlement des radiocommunications s'appliquent aussi aux radioamateurs. Ils doivent par exemple s'identifier et éviter les brouillages, comme les autres services.

[question:VA301]

---

En France, deux organismes sont à distinguer :

- l'*ARCEP* fixe les conditions d'utilisation des fréquences : bandes, puissances, règles de trafic ;
- l'*ANFR* organise l'examen, délivre les certificats et les indicatifs, et contrôle les stations.

L'ARCEP est l'Autorité de régulation des communications électroniques, des postes et de la distribution de la presse. Ses décisions sont homologuées par le ministre avant d'être appliquées.

L'ANFR est l'Agence nationale des fréquences. C'est à elle que vous aurez affaire : pour l'examen, pour l'indicatif, pour un déménagement ou pour un brouillage.

<tip>
Pour ne pas les confondre : l'ARCEP écrit les règles d'utilisation, l'ANFR gère les fréquences et les personnes au quotidien.
</tip>

---

Trois textes français reviennent souvent :

- le *code des postes et des communications électroniques*, qui contient les principes et les sanctions pénales ;
- l'*arrêté du 21 septembre 2000 modifié*, sur l'examen, le certificat et les indicatifs ;
- la *décision ARCEP n° 2012-1241 modifiée*, sur les bandes, les puissances, l'identification et le journal de bord.

L'utilisation des fréquences du service d'amateur n'est pas soumise à une autorisation individuelle. Personne ne vous attribue une fréquence à votre nom. Il faut en revanche un certificat d'opérateur et un indicatif, et il faut respecter les règles communes.

<france>
Les leçons de ce chapitre décrivent les textes en vigueur fin décembre 2026. En cas de doute, le site de l'ANFR et Légifrance font foi.
</france>
''',
        'corriges': {
            'VA301': "Le service d'amateur est un service de "
                     "radiocommunication parmi d'autres. Les règles générales "
                     "du RR, comme l'identification des stations, le "
                     "concernent donc aussi.",
        },
        'essentiel': [
            "UIT : règles mondiales, dans le Règlement des radiocommunications.",
            "CEPT : recommandations européennes.",
            "ARCEP : conditions d'utilisation des fréquences.",
            "ANFR : examen, certificats, indicatifs et contrôle.",
        ],
    },
    'reg_service': {
        'niveau': 'N', 'duree': 8,
        'titre': "Le service d'amateur",
        'objectif': "Connaître la définition officielle du service d'amateur "
                    "et de la station d'amateur.",
        'etapes': ['Une définition mondiale', 'Personnel et sans argent',
                   'Et par satellite ?', 'La station'],
        'texte': r'''
Le Règlement des radiocommunications de l'UIT définit le *service d'amateur*. C'est un service de radiocommunication qui a trois objectifs :

- l'instruction individuelle, c'est-à-dire apprendre par soi-même ;
- l'intercommunication, c'est-à-dire communiquer entre radioamateurs ;
- les études techniques.

La France ne réécrit pas cette définition : elle renvoie au Règlement des radiocommunications.

[question:VA101]

[question:R10-005]

[question:VA102]

---

Selon la même définition, les radioamateurs sont des personnes *dûment autorisées*, qui s'intéressent à la technique de la radio *à titre uniquement personnel et sans intérêt pécuniaire*. *Pécuniaire* veut dire « qui concerne l'argent ».

Vous ne pouvez donc pas être payé pour transmettre un message, ni utiliser votre station pour votre commerce.

[question:VA104]

[question:R10-004]

---

Le Règlement définit aussi le *service d'amateur par satellite*. Il a les mêmes objectifs que le service d'amateur. La seule différence est qu'il utilise des stations placées sur des satellites de la Terre.

[question:VA103]

---

Une *station* se compose d'un ou plusieurs émetteurs ou récepteurs, avec les appareils accessoires nécessaires pour assurer le service en un endroit donné. L'alimentation et l'antenne en font donc partie. L'opérateur, lui, n'en fait pas partie.

Une *station d'amateur* est tout simplement une station du service d'amateur.

[question:VA201]

[question:VA202]
''',
        'corriges': {
            'VA101': "La définition se trouve dans le Règlement des "
                     "radiocommunications de l'UIT. L'IARU est une union "
                     "d'associations de radioamateurs, sans pouvoir "
                     "réglementaire.",
            'VA102': "Trois objectifs : s'instruire, communiquer entre "
                     "radioamateurs et mener des études techniques.",
            'VA104': "Il faut retenir trois idées : autorisés, à titre "
                     "personnel, sans intérêt pécuniaire.",
            'VA103': "Les objectifs sont les mêmes. Seul le moyen change : un "
                     "satellite relaie les signaux.",
            'VA201': "Les équipements auxiliaires, par exemple "
                     "l'alimentation, font partie de la station. L'opérateur "
                     "n'en fait pas partie.",
            'VA202': "C'est le service qui compte. Ni l'opérateur, ni la "
                     "fréquence, ni l'indicatif ne suffisent à définir une "
                     "station d'amateur.",
        },
        'essentiel': [
            "Définition dans le Règlement des radiocommunications de l'UIT.",
            "Trois objectifs : instruction individuelle, intercommunication "
            "et études techniques.",
            "À titre personnel et sans intérêt pécuniaire.",
            "Service d'amateur par satellite : mêmes objectifs.",
        ],
    },
    'reg_contenu': {
        'niveau': 'N', 'duree': 8,
        'titre': "Ce que l'on peut transmettre",
        'objectif': "Savoir de quoi on peut parler, avec qui, et pourquoi le "
                    "codage secret est interdit.",
        'etapes': ['De quoi parler ?', 'Les messages pour les autres',
                   'Pas de code secret', 'Ce que vous entendez par hasard'],
        'texte': r'''
Les échanges entre stations d'amateur se limitent à deux sortes de sujets :

- ce qui est en rapport avec l'objet du service d'amateur : la technique, l'antenne, la propagation, les essais ;
- des remarques d'un caractère purement personnel : la santé, le temps qu'il fait, les vacances.

La publicité, le commerce et la diffusion de programmes pour le public sont donc exclus.

[question:VA302]

[question:R10-002]

---

Une station d'amateur ne transmet pas de messages pour des *tiers*, c'est-à-dire pour des personnes qui ne sont pas radioamateurs.

Il existe une exception : les situations d'urgence et les secours en cas de catastrophe.

[question:R10-003]

---

Il est interdit de coder une transmission *pour en obscurcir le sens*. Tout le monde doit pouvoir comprendre ce qui est transmis.

Le Morse, le code Q et les modes numériques restent autorisés : leurs règles sont publiques, et chacun peut les décoder. Un chiffrement avec une clé secrète est interdit.

Il n'y a qu'une exception : les signaux de commande échangés entre une station terrienne de commande et une station spatiale du service d'amateur. Ils peuvent être codés, pour que personne d'autre ne prenne la main sur le satellite.

[question:R10-001]

[question:VA303]

---

En France, l'écoute des bandes d'amateur est libre. Mais en cherchant une station, vous pouvez tomber sur une communication privée d'un autre service.

Dans ce cas, le *secret des correspondances* s'applique. Vous ne devez ni l'enregistrer, ni l'utiliser, ni en révéler le contenu, ni même révéler qu'elle existe.

[question:R10-006]
''',
        'corriges': {
            'VA302': "Le Règlement autorise les sujets liés à l'objet du "
                     "service d'amateur et les remarques personnelles. Le "
                     "contenu n'est donc pas limité à la technique.",
            'VA303': "Seuls les signaux de commande des satellites d'amateur "
                     "peuvent être rendus incompréhensibles aux autres.",
        },
        'essentiel': [
            "Sujets autorisés : l'activité d'amateur et les remarques "
            "personnelles.",
            "Messages pour des tiers : seulement en cas d'urgence ou de "
            "catastrophe.",
            "Codage secret interdit, sauf pour commander un satellite "
            "d'amateur.",
            "Communication privée entendue par hasard : ne pas l'utiliser, ne "
            "pas la révéler.",
        ],
    },
    'reg_examen': {
        'niveau': 'N', 'duree': 9,
        'titre': "L'examen de l'ANFR",
        'objectif': "Connaître le déroulement de l'examen et la façon dont il "
                    "est noté.",
        'etapes': ['Deux épreuves', 'La note', 'En cas d\'échec',
                   'Un certificat reconnu en Europe'],
        'texte': r'''
L'examen comporte deux épreuves indépendantes, sous forme de questionnaires à choix multiple :

| l: Épreuve | r: Questions | r: Durée |
| Réglementation | 20 | 15 minutes |
| Technique | 20 | 30 minutes |
[table:epreuves:Les deux épreuves]

Un candidat dont le taux d'incapacité permanente est d'au moins 70 % dispose du triple du temps. L'épreuve est alors passée sous une forme adaptée à son handicap.

[question:R8-002]

[question:R8-003]

[question:R8-004]

[question:R8-010]

---

Le barème est simple :

- une bonne réponse rapporte un point ;
- une mauvaise réponse vaut zéro ;
- une absence de réponse vaut zéro aussi.

Une erreur ne coûte donc rien de plus qu'un oubli. Répondez à toutes les questions, même quand vous hésitez.

Pour être reçu, il faut au moins 10 sur 20 *à chacune* des deux épreuves. On ne fait pas la moyenne.

[question:R8-009]

[question:R8-007]

[question:R8-005]

---

Si vous réussissez une seule des deux épreuves, vous en gardez le bénéfice pendant *un an*. Vous n'avez alors que l'autre à repasser.

Il faut attendre *deux mois* avant de se présenter de nouveau.

[question:R8-006]

[question:R8-008]

---

Depuis 2012, la France n'a plus qu'une seule classe de certificat. Elle est équivalente à la classe *HAREC* de la recommandation CEPT T/R 61-02. HAREC est l'abréviation anglaise de « certificat d'examen harmonisé de radioamateur ». Les autres pays participants reconnaissent donc votre certificat.

L'examen français ne comporte plus d'épreuve de Morse. Le Règlement des radiocommunications laisse chaque pays décider s'il en veut une.

[question:R8-011]

[question:R10-025]

[question:VA304]
''',
        'corriges': {
            'VA304': "Le Règlement n'impose plus le Morse. Chaque "
                     "administration nationale décide. La France a supprimé "
                     "cette épreuve.",
        },
        'essentiel': [
            "Réglementation : 20 questions en 15 minutes.",
            "Technique : 20 questions en 30 minutes.",
            "Il faut 10 sur 20 à chaque épreuve ; aucun point en moins pour "
            "une erreur.",
            "Épreuve réussie gardée un an ; nouvelle tentative après deux "
            "mois.",
            "Certificat équivalent à la classe HAREC (T/R 61-02).",
        ],
    },
    'reg_droit_emettre': {
        'niveau': 'N', 'duree': 6,
        'titre': "Avoir le droit d'émettre",
        'objectif': "Savoir ce qu'il faut posséder et déclarer avant "
                    "d'émettre.",
        'etapes': ['Certificat et indicatif', 'Déclarer et signaler',
                   "L'annuaire"],
        'texte': r'''
Pour émettre avec votre station, il vous faut deux choses :

- un *certificat d'opérateur*, qui prouve vos connaissances. Vous ne repassez pas l'examen ensuite ;
- un *indicatif d'appel personnel*, qui vous identifie sur l'air. L'ANFR vous l'attribue après l'examen.

L'adhésion à une association ou à un radio-club est facultative.

L'indicatif est attribué pour l'année civile, puis reconduit automatiquement.

[question:R10-013]

---

Une station dont la puissance apparente rayonnée (PAR) dépasse *5 W* doit être déclarée à l'ANFR, dans les deux mois qui suivent son installation.

L'indicatif dépend de l'adresse de la station. Vous devez donc signaler toute modification, par exemple un déménagement, dans un délai de *deux mois*.

[question:R8-020]

---

L'ANFR publie sur son site l'annuaire officiel des radioamateurs : indicatif, nom, prénom et adresse.

Vous pouvez vous opposer à la publication de vos données personnelles, à tout moment. Vous figurez alors sur la liste dite *orange*. Seul votre indicatif reste publié.

[question:R10-014]
''',
        'essentiel': [
            "Pour émettre : un certificat d'opérateur et un indicatif "
            "personnel.",
            "Station de plus de 5 W de PAR : à déclarer à l'ANFR.",
            "Changement à signaler dans les deux mois.",
            "Liste orange : seul l'indicatif est publié.",
        ],
    },
    'reg_exploiter': {
        'niveau': 'N', 'duree': 10,
        'titre': 'Exploiter sa station',
        'objectif': "Connaître les obligations de chaque jour : écouter, "
                    "s'identifier et tenir son journal de bord.",
        'etapes': ["Écouter d'abord", "S'identifier", 'Le journal de bord',
                   'Contrôler et arrêter'],
        'texte': r'''
Avant d'émettre, vérifiez que vous ne brouillerez pas une émission déjà en cours. Il suffit d'écouter un moment, puis de demander si la fréquence est libre.

Personne ne possède une fréquence. Vous ne devez pas non plus utiliser la même en permanence.

[question:R8-022]

---

Une station doit pouvoir être reconnue. Vous transmettez donc votre indicatif :

- au début et à la fin de toute période d'émission ;
- toutes les *15 minutes* si l'émission dure plus longtemps sur une même fréquence ;
- au début de l'émission, chaque fois que vous changez de fréquence.

[question:R8-030]

[question:R10-011]

---

En France, le *journal de bord* est obligatoire. Dans certains pays, comme l'Allemagne, il ne l'est pas. Pour chaque liaison, vous notez :

- la date et l'heure ;
- les indicatifs des opérateurs et des correspondants ;
- la fréquence ;
- la classe d'émission ;
- le lieu d'émission.

Un cahier convient, un logiciel aussi. Les autorités chargées du contrôle peuvent demander à voir le journal. Il faut le conserver au moins *un an* après la dernière inscription.

[question:R10-008]

[question:R10-007]

[question:R10-009]

---

Votre station doit disposer d'un *indicateur de puissance*. Il permet de vérifier que vous restez en dessous de la limite autorisée.

Les relais et les balises fonctionnent sans opérateur. Leur responsable doit pouvoir *arrêter immédiatement leurs émissions par télécommande*, pour faire cesser un brouillage.

[question:R10-010]

[question:R10-012]
''',
        'essentiel': [
            "Écouter avant d'émettre.",
            "Indicatif au début, à la fin, toutes les 15 minutes et à chaque "
            "changement de fréquence.",
            "Journal de bord obligatoire, conservé au moins un an.",
            "Un indicateur de puissance dans la station.",
            "Station automatique : arrêt immédiat par télécommande.",
        ],
    },
    'reg_sanctions': {
        'niveau': 'N', 'duree': 9,
        'titre': 'Les sanctions',
        'objectif': "Distinguer la peine pénale, la sanction administrative "
                    "et la suspension volontaire.",
        'etapes': ['Devant le juge', 'Suspendre ou révoquer',
                   'Une décision encadrée', 'La suspension volontaire'],
        'texte': r'''
Émettre sans le certificat ou l'autorisation nécessaire est une *infraction pénale*. La puissance et l'heure n'y changent rien : même avec 1 W, même la nuit.

La loi prévoit jusqu'à *six mois d'emprisonnement et 30 000 € d'amende*. La même peine vise la personne qui perturbe un service autorisé en utilisant une fréquence sans autorisation.

[question:R8-013]

[question:R8-012]

---

L'administration peut aussi agir sur l'indicatif d'un radioamateur qui ne respecte pas la réglementation :

- la *suspension* dure trois ans au maximum ;
- la *révocation* est définitive. La personne ne pourra plus jamais recevoir d'indicatif personnel.

[question:R8-001]

[question:R8-014]

[question:R8-015]

---

La décision est prise par l'autorité qui a délivré l'indicatif. Elle peut agir d'elle-même, ou sur proposition de l'ANFR, de l'ARCEP ou de certains ministères.

La décision doit être *motivée*, c'est-à-dire expliquée, et proportionnée à la gravité du manquement. La procédure est *contradictoire* : l'intéressé peut présenter sa défense.

[question:R8-017]

[question:R8-016]

---

Tout autre chose : un radioamateur peut demander lui-même la suspension de son indicatif, par exemple s'il arrête la radio pour un temps. Il s'adresse à l'*ANFR*. Cette suspension dure *dix ans* au plus. Ensuite, l'indicatif peut être supprimé ou donné à quelqu'un d'autre.

<attention>
Trois ans : sanction. Dix ans : suspension volontaire. Les deux durées se confondent facilement.
</attention>

[question:R8-018]

[question:R8-019]
''',
        'essentiel': [
            "Émettre sans certificat ou sans autorisation : jusqu'à six mois "
            "de prison et 30 000 € d'amende.",
            "Sanction : suspension de trois ans au plus, ou révocation "
            "définitive.",
            "Décision motivée, après une procédure contradictoire.",
            "Suspension volontaire : dix ans au plus, demandée à l'ANFR.",
        ],
    },
    'reg_etranger': {
        'niveau': 'N', 'duree': 11,
        'titre': "Voyager avec sa radio",
        'objectif': "Savoir émettre à l'étranger, et comment un visiteur émet "
                    "en France.",
        'etapes': ['Moins de trois mois', "Construire l'indicatif",
                   'Des visiteurs en France', 'Dans les autres pays'],
        'texte': r'''
La recommandation CEPT *T/R 61-01* permet d'émettre pendant de courts séjours dans les pays qui l'appliquent, sans demander de licence sur place. Un séjour peut durer jusqu'à *trois mois*.

Vous emportez votre certificat HAREC et votre indicatif. Vous respectez les règles du pays visité : ses bandes, ses puissances, ses modes. En cas de contrôle, vous présentez vos documents.

<attention>
Ne confondez pas les deux recommandations. T/R 61-*01* : les voyages. T/R 61-*02* : l'examen HAREC.
</attention>

[question:R10-024]

[question:VB109]

---

À l'étranger, on place le préfixe du pays visité *devant* son indicatif, avec une barre de fraction. On ajoute au besoin /P ou /M à la fin.

| l: Situation | l: Indicatif |
| F4ABC en Belgique | ON/F4ABC |
| F4ABC en voiture en Belgique | ON/F4ABC/M |
| F4ABC en Suisse | HB9/F4ABC |
[table:indicatifsvoyage:Exemples d'indicatifs à l'étranger]

[question:R10-026]

[question:BD214]

[question:BD212]

---

La règle fonctionne aussi dans l'autre sens. Un radioamateur étranger en séjour de moins de trois mois en France place *F/* devant son indicatif.

Au-delà de trois mois, il doit demander à l'ANFR un indicatif français temporaire.

[question:R6-028]

[question:R10-027]

---

Certains pays n'appliquent pas la recommandation T/R 61-01. Renseignez-vous avant de partir. S'il n'existe pas non plus d'accord avec la France, il faut demander une autorisation à l'administration de ce pays. Le délai peut être long.

[question:VB113]
''',
        'corriges': {
            'VB109': "La recommandation T/R 61-01 couvre les séjours de trois "
                     "mois au plus.",
            'BD214': "On place devant l'indicatif le préfixe du pays visité. "
                     "Celui de la Suisse est HB9. HB3 est réservé à une "
                     "licence suisse de niveau inférieur.",
            'BD212': "G est un préfixe anglais et DL celui de l'Allemagne. "
                     "G3MM émet donc temporairement depuis l'Allemagne, grâce "
                     "à la recommandation CEPT.",
            'VB113': "Sans la recommandation CEPT, c'est l'administration du "
                     "pays visité qui décide. L'ANFR ne peut pas donner "
                     "d'autorisation pour un autre pays.",
        },
        'essentiel': [
            "T/R 61-01 : courts séjours, trois mois au plus, sans licence "
            "locale.",
            "Préfixe du pays visité devant l'indicatif : ON/F4ABC.",
            "On respecte les règles du pays visité.",
            "Étranger en France : F/ jusqu'à trois mois, puis un indicatif "
            "français temporaire.",
        ],
    },
    # ---------------------------------------------------------- Indicatifs
    'ind_lire': {
        'niveau': 'N', 'duree': 8,
        'titre': 'Lire un indicatif français',
        'objectif': "Découper un indicatif français et comprendre chaque "
                    "partie.",
        'etapes': ['Trois morceaux', 'Le chiffre', 'Le suffixe'],
        'texte': r'''
Prenons l'indicatif *F4ABC*. Il se lit en trois morceaux :

| l: Partie | l: Exemple | X: Signification |
| Préfixe | F | la France |
| Chiffre | 4 | la classe du certificat |
| Suffixe | ABC | la station |
[table:decoupage:Les trois parties de F4ABC]

Outre-mer, une lettre s'ajoute après le F. En Corse, le préfixe est TK. C'est l'objet de la leçon suivante.

Vous ne choisissez pas votre indicatif. Il est attribué par informatique, à partir de l'adresse de la station. Il reste la *propriété de l'État* : vous ne pouvez ni le vendre, ni le donner.

[question:R6-018]

---

Dans un indicatif personnel, le chiffre indique la classe du certificat.

| l: Chiffre | X: Certificat |
| 0 | ancienne classe 3 |
| 1 | ancienne classe 2 |
| 4 | HAREC, ou ancienne classe 2 |
| 2, 3, 5, 6, 8, 9 | ancienne classe 1 |
[table:chiffres:Le chiffre d'un indicatif personnel]

Aujourd'hui, un nouveau radioamateur de France continentale reçoit un indicatif en F4 suivi de trois lettres.

[question:R6-014]

[question:R6-015]

---

La première lettre du suffixe indique le type de station. En France continentale :

| l: Suffixe | X: Station |
| AAA à UZZ | station individuelle |
| KAA à KZZ | radio-club |
| VAA à VZZ | étranger, Union européenne |
| WAA à WZZ | étranger, autre pays |
| ZAA à ZZZ | relais ou balise |
[table:suffixes:La première lettre du suffixe]

Les suffixes personnels peuvent aussi comporter quatre lettres si besoin. Les suffixes de deux lettres ne sont plus attribués en France continentale.

Les suffixes en V et W sont attribués aux radioamateurs étrangers installés en France pour plus de trois mois. Moyen de les retenir : V pour les voisins de l'Union européenne, W pour le reste du monde.

[question:R6-011]

[question:R6-012]

[question:R6-013]
''',
        'essentiel': [
            "Préfixe, chiffre, suffixe.",
            "Chiffre 4 : HAREC ou ancienne classe 2. Chiffre 0 : ancienne "
            "classe 3.",
            "Suffixe en K : radio-club. En Z : relais ou balise.",
            "Suffixe en V : Union européenne. En W : autre pays.",
            "L'indicatif appartient à l'État.",
        ],
    },
    'ind_territoires': {
        'niveau': 'N', 'duree': 8,
        'titre': "Les préfixes de l'outre-mer",
        'objectif': "Reconnaître le territoire français d'une station à son "
                    "préfixe.",
        'etapes': ['Une lettre par territoire', "L'Amérique et l'océan Indien",
                   'Le Pacifique et le Sud', 'La Corse et les satellites'],
        'texte': r'''
La lettre placée après le F désigne le territoire de la station. Sans cette lettre, la station se trouve en France continentale.

Cette lettre est parfois la première du nom du territoire, comme M pour la Martinique. Souvent, elle ne l'est pas. Il faut donc apprendre la liste.

---

| l: Préfixe | X: Territoire |
| FG | Guadeloupe |
| FY | Guyane |
| FM | Martinique |
| FJ | Saint-Barthélemy |
| FS | Saint-Martin |
| FP | Saint-Pierre-et-Miquelon |
| FH | Mayotte |
| FR | La Réunion et les îles Éparses |
[table:prefixesatlantique:Amérique et océan Indien]

<attention>
G est la lettre de la Guadeloupe. Pour la Guyane, pensez au y de son nom : Gu*y*ane, FY.
</attention>

[question:R6-002]

[question:R6-003]

[question:R6-005]

Outre-mer et en Corse, les radio-clubs ont un suffixe de deux lettres seulement, de KA à KZ.

[question:R6-010]

---

| l: Préfixe | X: Territoire |
| FK | Nouvelle-Calédonie |
| FO | Polynésie française et Clipperton |
| FW | Wallis-et-Futuna |
| FT | Terres australes et antarctiques |
[table:prefixespacifique:Pacifique et Sud]

Pour les retenir : FK comme les Kanaks de Nouvelle-Calédonie, FW comme Wallis, FT comme Terres australes.

[question:R6-004]

[question:R6-008]

[question:R6-006]

---

La Corse fait exception. Son préfixe est *TK*, par exemple TK4KS. C'est le seul territoire français dont les indicatifs personnels ne commencent pas par F.

Enfin, la lettre X est réservée aux stations en orbite autour de la Terre. *FX* désigne donc un satellite français du service d'amateur.

[question:R6-007]

[question:R6-009]
''',
        'essentiel': [
            "FG Guadeloupe, FY Guyane, FM Martinique, FP "
            "Saint-Pierre-et-Miquelon.",
            "FJ Saint-Barthélemy, FS Saint-Martin, FH Mayotte, FR Réunion.",
            "FK Nouvelle-Calédonie, FO Polynésie, FW Wallis-et-Futuna, FT "
            "Terres australes et antarctiques.",
            "TK Corse, FX satellites.",
        ],
    },
    'ind_ajouts': {
        'niveau': 'N', 'duree': 7,
        'titre': "Mobile, portable, en mer",
        'objectif': "Comprendre et utiliser les ajouts placés à la fin d'un "
                    "indicatif.",
        'etapes': ['Trois ajouts français', 'En avion'],
        'texte': r'''
Votre indicatif est lié à l'adresse de votre station. Ailleurs, vous le complétez :

| l: Ajout | X: Situation |
| /P | portable, à l'arrêt |
| /M | mobile, dans un véhicule |
| /MM | maritime mobile, en mer |
[table:ajouts:Les ajouts prévus en France]

Le critère entre /P et /M est simple. Vous roulez : /M. Vous avez posé votre station au sommet d'une colline : /P.

[question:R6-029]

[question:R6-030]

[question:BD203]

[question:BD206]

[question:BD205]

---

Sur l'air, vous entendrez aussi */AM*. L'abréviation signifie *aeronautical mobile*, mobile aéronautique : la station se trouve à bord d'un avion, d'un ballon ou d'un planeur. L'ajout n'a aucun rapport avec la modulation d'amplitude.

La réglementation française ne prévoit pas cet ajout. D'autres pays l'utilisent.

[question:BD201]

[question:BD202]
''',
        'corriges': {
            'BD203': "M comme mobile : la station se trouve dans un véhicule "
                     "terrestre. En mer, l'ajout serait /MM.",
            'BD206': "P comme portable : la station a été déplacée, mais elle "
                     "ne fonctionne pas en roulant.",
            'BD205': "MM signifie « maritime mobile » : la station se trouve "
                     "sur un navire en mer. Elle reste une station d'amateur, "
                     "et ne fait pas partie du service maritime.",
            'BD201': "AM signifie « aeronautical mobile » : la station est à "
                     "bord d'un aéronef, par exemple un avion.",
            'BD202': "VE est un préfixe du Canada. /AM indique que la station "
                     "se trouve à bord d'un aéronef.",
        },
        'essentiel': [
            "/P : portable, à l'arrêt.",
            "/M : mobile, dans un véhicule.",
            "/MM : en mer, à bord d'un navire.",
            "/AM : à bord d'un aéronef, dans certains pays.",
        ],
    },
    'ind_speciaux': {
        'niveau': 'N', 'duree': 5,
        'titre': 'Les indicatifs spéciaux',
        'objectif': "Reconnaître un indicatif spécial temporaire et connaître "
                    "ses conditions.",
        'etapes': ['Un préfixe à part', 'Quinze jours sur six mois'],
        'texte': r'''
Pour un événement, par exemple un anniversaire ou une exposition, l'ANFR peut attribuer un *indicatif spécial temporaire*. Son préfixe est différent des indicatifs habituels :

| l: Préfixe | X: Territoire |
| TM | France continentale |
| TO | Amérique et océan Indien |
| TX | Pacifique et Terres australes |
| TK | Corse |
[table:speciaux:Les préfixes des indicatifs spéciaux]

Le préfixe TO couvre la Guadeloupe, la Martinique, la Guyane, La Réunion, Mayotte, Saint-Barthélemy, Saint-Martin et Saint-Pierre-et-Miquelon.

Le préfixe TX couvre la Polynésie française, la Nouvelle-Calédonie, Wallis-et-Futuna, Clipperton et les Terres australes et antarctiques françaises (TAAF).

[question:R6-001]

---

Après le préfixe viennent un à trois chiffres, puis un à quatre caractères. *Le dernier caractère est toujours une lettre.* TM2026A et TX2F sont donc possibles. TM2026 ne l'est pas.

L'utilisation est limitée à *quinze jours sur une période de six mois*. La demande est motivée. Elle est déposée au moins vingt jours ouvrables à l'avance, par une personne qui possède déjà un indicatif personnel.

[question:R6-017]

[question:R6-016]
''',
        'essentiel': [
            "TM : France continentale. TO et TX : outre-mer. TK : Corse.",
            "Le dernier caractère est toujours une lettre.",
            "Quinze jours au plus sur six mois.",
        ],
    },
    'ind_europe': {
        'niveau': 'N', 'duree': 10,
        'titre': "Les préfixes d'Europe",
        'objectif': "Reconnaître le pays d'une station européenne à son "
                    "préfixe.",
        'etapes': ['Nos voisins', 'Un peu plus loin',
                   'Encore quelques pays'],
        'texte': r'''
L'UIT attribue à chaque pays une ou plusieurs séries de lettres. Le préfixe ne correspond pas toujours aux initiales du pays : il faut l'apprendre.

| l: Préfixe | X: Pays |
| ON | Belgique |
| LX | Luxembourg |
| DL | Allemagne (série DA à DR) |
| HB9 | Suisse |
| I | Italie |
| 3A | Monaco |
| EA | Espagne |
| G | Angleterre |
[table:voisins:Les pays voisins de la France]

[question:R6-020]

[question:R6-019]

[question:R6-022]

[question:R6-023]

[question:R6-021]

[question:R6-027]

---

| l: Préfixe | X: Pays |
| PA | Pays-Bas |
| CT | Portugal |
| EI | Irlande |
| OE | Autriche |
| OZ | Danemark |
| SM | Suède |
| OH | Finlande |
| SP | Pologne |
| OK | République tchèque |
[table:europe:D'autres pays d'Europe]

Quelques repères : PA comme *Pa*ys-Bas, SP avec le P de *P*ologne, et OE comme *Oe*sterreich, le nom allemand de l'Autriche. L'Espagne n'utilise pas SP, mais EA.

[question:R6-024]

[question:R6-025]

[question:R6-026]

[question:BD303]

[question:BD304]

[question:BD305]

---

Le tableau se complète avec la Grèce (SV), la Roumanie (YO), la Hongrie (HA), l'Estonie (ES) et l'Ukraine (série EM à EO). L'Arménie utilise EK.

Les questions traduites emploient aussi le mot *indicateur* pour préfixe. Cherchez d'abord le préfixe que vous connaissez le mieux. Il élimine souvent plusieurs réponses.

[question:BD310]

[question:BD311]

[question:BD308]
''',
        'corriges': {
            'BD303': "OE : Autriche. ON : Belgique. OK : République tchèque. "
                     "Le Danemark utilise OZ et la Finlande OH.",
            'BD304': "OE : Autriche. PA : Pays-Bas. SM : Suède. La Pologne "
                     "utilise SP et la Suisse HB9.",
            'BD305': "F : France. PA : Pays-Bas. SP : Pologne.",
            'BD310': "HB9 : Suisse. EA : Espagne. ON : Belgique. SP est la "
                     "Pologne, pas l'Espagne.",
            'BD311': "EA : Espagne. LX : Luxembourg. SP : Pologne.",
            'BD308': "EA : Espagne. EI : Irlande. EK : Arménie. EM : Ukraine. "
                     "ES : Estonie, et non Espagne.",
        },
        'essentiel': [
            "ON Belgique, LX Luxembourg, DL Allemagne, HB9 Suisse.",
            "I Italie, 3A Monaco, EA Espagne, CT Portugal.",
            "PA Pays-Bas, OE Autriche, OZ Danemark, SM Suède.",
            "SP Pologne, OK République tchèque, EI Irlande, OH Finlande.",
        ],
    },
    'ind_monde': {
        'niveau': 'N', 'duree': 9,
        'titre': 'Les préfixes du monde',
        'objectif': "Reconnaître les principaux pays hors d'Europe.",
        'etapes': ['Les Amériques', "L'Asie, l'Océanie et l'Afrique",
                   'Par continent'],
        'texte': r'''
| l: Préfixe | X: Pays |
| K, N, W, AA à AL | États-Unis |
| VE | Canada |
| XE | Mexique |
| PY | Brésil |
| LU | Argentine |
| CE | Chili |
[table:ameriques:Les Amériques]

Un indicatif des États-Unis commence toujours par K, N, W ou par une série de AA à AL. K3LR et W3DZZ sont donc américains. UA3RUS est russe, et VE5VK canadien.

[question:BD315]

---

| l: Préfixe | X: Pays |
| JA | Japon |
| BY | Chine |
| VU | Inde |
| DS | Corée du Sud (série DS à DT) |
| DU | Philippines (série DU à DZ) |
| 4X | Israël |
| VK | Australie |
| ZL | Nouvelle-Zélande |
| ZS | Afrique du Sud |
[table:resteaumonde:Asie, Océanie et Afrique]

<attention>
VE, VK et VU se ressemblent : Canada, Australie, Inde. La série D ne désigne pas seulement l'Allemagne : elle va de DA à DR.
</attention>

[question:BD302]

[question:BD309]

[question:BD313]

[question:BD312]

[question:BD306]

[question:BD307]

---

Ces questions demandent de regrouper les préfixes par continent. Repérez l'intrus dans chaque réponse.

[question:BD316]

[question:BD317]

[question:BD318]
''',
        'corriges': {
            'BD315': "Les États-Unis utilisent K, N, W et AA à AL. Les autres "
                     "réponses contiennent VE5VK, du Canada, US2ABC, "
                     "d'Ukraine, ou UA3RUS, de Russie.",
            'BD302': "La série D est partagée entre trois pays : Allemagne "
                     "jusqu'à DR, Corée du Sud avec DS et DT, Philippines à "
                     "partir de DU.",
            'BD309': "VE : Canada. VK : Australie. PY : Brésil.",
            'BD313': "BY : Chine. VE : Canada. VK : Australie. JA est le "
                     "Japon.",
            'BD312': "W : États-Unis. ZL : Nouvelle-Zélande. LU : Argentine. "
                     "ZS est l'Afrique du Sud et PY le Brésil.",
            'BD306': "SM : Suède. SP : Pologne. ZS : Afrique du Sud.",
            'BD307': "4X : Israël. F : France. OZ : Danemark.",
            'BD316': "W : États-Unis. VE : Canada. XE : Mexique. Les trois "
                     "sont en Amérique du Nord.",
            'BD317': "PY : Brésil. CE : Chili. LU : Argentine. BY est la "
                     "Chine, JA le Japon et VE le Canada.",
            'BD318': "BY : Chine. JA : Japon. VU : Inde. K, PY et LU sont en "
                     "Amérique.",
        },
        'essentiel': [
            "K, N, W : États-Unis. VE : Canada. XE : Mexique.",
            "PY Brésil, LU Argentine, CE Chili.",
            "JA Japon, BY Chine, VU Inde, 4X Israël.",
            "VK Australie, ZL Nouvelle-Zélande, ZS Afrique du Sud.",
        ],
    },
    # ------------------------------------------------- Bandes et puissances
    'bandes_regions': {
        'niveau': 'N', 'duree': 7,
        'titre': "Les trois régions de l'UIT",
        'objectif': "Situer un pays ou un territoire français dans les "
                    "régions de l'UIT.",
        'etapes': ['Pourquoi des régions ?', 'Trois régions',
                   'La France dans les trois'],
        'texte': r'''
Les besoins ne sont pas les mêmes partout dans le monde. L'UIT a donc partagé la Terre en régions. Une même bande de fréquences peut y être attribuée à des services différents.

[question:VA401]

---

Il y a *trois* régions :

| l: Région | X: Elle comprend |
| 1 | Europe, Afrique, Proche-Orient |
| 2 | Amériques et Groenland |
| 3 | reste de l'Asie et Océanie |
[table:regions:Les régions de l'UIT]

La Russie est en région 1 tout entière, avec sa partie asiatique.

[question:VA402]

[question:R7-002]

[question:VA403]

[question:VA404]

[question:VA405]

---

La France possède des territoires dans les trois régions :

- *région 1* : France continentale, Corse, La Réunion et Mayotte ;
- *région 2* : Guadeloupe, Martinique, Guyane, Saint-Barthélemy, Saint-Martin, Saint-Pierre-et-Miquelon ;
- *région 3* : Nouvelle-Calédonie, Polynésie française, Wallis-et-Futuna.

Les limites de bandes changent avec la région. En Martinique, la bande des 40 m va jusqu'à 7 300 kHz. En France continentale, elle s'arrête à 7 200 kHz.

[question:R7-003]

[question:R7-004]

[question:R7-005]
''',
        'corriges': {
            'VA401': "Les régions permettent d'attribuer les bandes "
                     "différemment selon les continents. Les liaisons entre "
                     "régions restent bien sûr autorisées.",
            'VA402': "Trois régions : Europe et Afrique, Amériques, Asie et "
                     "Océanie.",
            'VA403': "L'Allemagne est en Europe, donc en région 1, comme la "
                     "France continentale.",
            'VA404': "Le Canada est en Amérique, donc en région 2.",
            'VA405': "L'Australie est en Océanie, donc en région 3.",
        },
        'essentiel': [
            "Région 1 : Europe, Afrique, Proche-Orient.",
            "Région 2 : Amériques.",
            "Région 3 : Asie et Océanie.",
            "Réunion : région 1. Antilles et Guyane : région 2. Polynésie : "
            "région 3.",
        ],
    },
    'bandes_statuts': {
        'niveau': 'N', 'duree': 8,
        'titre': 'Primaire ou secondaire ?',
        'objectif': "Comprendre les statuts A, B et C et savoir réagir en cas "
                    "de brouillage.",
        'etapes': ['Des priorités', 'Les lettres du tableau',
                   'Le statut de quelques bandes'],
        'texte': r'''
Plusieurs services peuvent se partager une bande. Le statut indique qui a la priorité.

- Un service *primaire* est protégé contre les brouillages.
- Un service *secondaire* ne doit pas brouiller un service primaire. Il ne peut pas non plus demander à être protégé contre lui.

Sur une bande où nous sommes secondaires, c'est donc à nous de céder la place.

[question:R8-023]

---

Le tableau officiel français note le statut du service d'amateur par une lettre :

| l: Lettre | X: Statut |
| A | primaire |
| B | primaire, en partage |
| C | secondaire |
| D | cas particulier |
[table:statuts:Les statuts des bandes]

Avec le statut B, nous partageons la bande avec d'autres services primaires, à égalité de droits. Aucun n'a la priorité sur l'autre.

Le statut D ne concerne qu'une seule bande, de 10,45 à 10,50 GHz : secondaire au niveau mondial, primaire en France.

[question:R7-015]

[question:R7-016]

[question:R7-017]

---

Presque toutes nos bandes HF ont le statut A. Les exceptions sont à retenir. En région 1 :

- 80 m : statut B ;
- 60 m et 30 m : statut C ;
- 6 m (50 à 52 MHz) : statut C ;
- 2 m (144 à 146 MHz) : statut A ;
- 70 cm : statut C jusqu'à 434 MHz, puis B.

[question:R7-014]

[question:R7-018]

[question:R7-030]
''',
        'essentiel': [
            "A : primaire. B : primaire partagé. C : secondaire.",
            "Secondaire : ne pas brouiller, et aucune protection contre les "
            "services primaires.",
            "30 m et 6 m : secondaire en région 1.",
            "2 m : primaire.",
        ],
    },
    'bandes_hf': {
        'niveau': 'N', 'duree': 10,
        'titre': "Jusqu'à 30 MHz",
        'objectif': "Connaître les limites des bandes décamétriques en "
                    "région 1.",
        'etapes': ['Les bandes basses', 'De 14 à 30 MHz',
                   'De la fréquence à la bande'],
        'texte': r'''
On nomme une bande par sa longueur d'onde approchée. Ses limites sont fixées en kilohertz. Voici les bandes basses en région 1 :

| l: Bande | r: De (kHz) | r: À (kHz) |
| 160 m | 1 810 | 1 850 |
| 80 m | 3 500 | 3 800 |
| 60 m | 5 351,5 | 5 366,5 |
| 40 m | 7 000 | 7 200 |
| 30 m | 10 100 | 10 150 |
[table:bandesbasses:Les bandes basses en région 1]

Il existe aussi deux petites bandes sous 1 MHz : 135,7 à 137,8 kHz et 472 à 479 kHz.

La largeur d'une bande se calcule par une soustraction. Pour le 40 m : 7 200 − 7 000 = 200 kHz.

[question:R7-001]

[question:R7-006]

[question:R7-007]

[question:R7-012]

[question:R7-028]

---

| l: Bande | r: De (kHz) | r: À (kHz) |
| 20 m | 14 000 | 14 350 |
| 17 m | 18 068 | 18 168 |
| 15 m | 21 000 | 21 450 |
| 12 m | 24 890 | 24 990 |
| 10 m | 28 000 | 29 700 |
[table:bandeshautes:De 14 à 30 MHz]

Les bandes des 17 m et des 12 m sont étroites : 100 kHz chacune. Celle des 10 m est de loin la plus large.

[question:R7-008]

[question:R7-009]

[question:R7-013]

---

Vous connaissez une fréquence et vous cherchez la bande ? Calculez la longueur d'onde : 300 divisé par la fréquence en mégahertz. Puis prenez le nom de bande le plus proche.

Pour 21,2 MHz : 300 / 21,2 ≈ 14,2 m. C'est la bande des 15 m.

[question:R7-029]
''',
        'essentiel': [
            "160 m : 1 810 à 1 850 kHz. 80 m : 3 500 à 3 800 kHz.",
            "40 m : 7 000 à 7 200 kHz. 30 m : 10 100 à 10 150 kHz.",
            "20 m : 14 000 à 14 350 kHz. 17 m : 18 068 à 18 168 kHz.",
            "15 m : 21 000 à 21 450 kHz. 12 m : 24 890 à 24 990 kHz.",
            "10 m : 28 à 29,7 MHz.",
        ],
    },
    'bandes_vhf': {
        'niveau': 'N', 'duree': 7,
        'titre': 'Au-dessus de 30 MHz',
        'objectif': "Connaître les bandes VHF et UHF, et celles des "
                    "satellites d'amateur.",
        'etapes': ['Du 6 m aux hyperfréquences', 'Les bandes des satellites'],
        'texte': r'''
Voici les premières bandes au-dessus de 30 MHz, en région 1 :

| l: Bande | X: Limites |
| 6 m | 50 à 52 MHz |
| 2 m | 144 à 146 MHz |
| 70 cm | 430 à 440 MHz |
| 23 cm | 1 240 à 1 300 MHz |
| 13 cm | 2 300 à 2 450 MHz |
| 6 cm | 5 650 à 5 850 MHz |
| 3 cm | 10 à 10,5 GHz |
[table:bandesvhf:Les premières bandes VHF, UHF et SHF]

D'autres bandes suivent, de 24 GHz jusqu'à 250 GHz. En région 2, le 6 m va jusqu'à 54 MHz et le 2 m jusqu'à 148 MHz.

La bande des 4 m, vers 70 MHz, est ouverte dans plusieurs pays d'Europe. Elle ne l'est pas en France.

[question:R7-010]

[question:R7-011]

---

Le *service d'amateur par satellite* a sa propre liste de bandes. Elle est plus courte. On y trouve notamment, en région 1 :

- 7 000 à 7 100 kHz et 14 000 à 14 250 kHz ;
- les bandes des 17 m, 15 m, 12 m et 10 m en entier ;
- 144 à 146 MHz ;
- 435 à 438 MHz, à titre secondaire.

Les bandes des 80 m et des 30 m n'y figurent pas.

[question:R7-026]

[question:R7-027]
''',
        'essentiel': [
            "6 m : 50 à 52 MHz. 2 m : 144 à 146 MHz.",
            "70 cm : 430 à 440 MHz. 23 cm : 1 240 à 1 300 MHz.",
            "Satellites : 144 à 146 MHz et 435 à 438 MHz.",
            "Pas de satellite d'amateur sur 30 m.",
        ],
    },
    'bandes_puissances': {
        'niveau': 'N', 'duree': 6,
        'titre': 'La puissance maximale',
        'objectif': "Connaître la puissance autorisée sur chaque bande.",
        'etapes': ['500, 250, 120', "S'entraîner pour l'examen français"],
        'texte': r'''
Avec un certificat HAREC, la puissance maximale dépend de la fréquence. C'est la puissance *en crête, à la sortie de l'émetteur*.

| l: Fréquences | r: Puissance |
| de 1,8 à 25 MHz | 500 W |
| de 28 à 29,7 MHz | 250 W |
| à partir de 50 MHz | 120 W |
[table:puissances:Les trois paliers]

Trois petites bandes suivent une autre règle. La limite y concerne la puissance isotrope rayonnée équivalente (PIRE), qui tient compte de l'antenne :

- 135,7 à 137,8 kHz : 1 W ;
- 472 à 479 kHz : 1 W ;
- 60 m (5 351,5 à 5 366,5 kHz) : 15 W.

<tip>
Plus la fréquence monte, plus la limite descend : 500, 250, 120.
</tip>

---

Pour chaque question, trouvez d'abord la fréquence de la bande, puis le palier.

[question:R7-022]

[question:R7-019]

[question:R7-021]

[question:R7-020]
''',
        'essentiel': [
            "En dessous de 28 MHz : 500 W.",
            "Bande des 10 m : 250 W.",
            "Au-dessus de 30 MHz : 120 W.",
            "60 m : 15 W de PIRE.",
        ],
    },
    'bandes_largeur': {
        'niveau': 'N', 'duree': 9,
        'titre': "Rester dans la bande",
        'objectif': "Vérifier qu'une émission respecte la largeur autorisée "
                    "et ne dépasse pas de la bande.",
        'etapes': ['La largeur autorisée', 'Une moitié de chaque côté',
                   "Les classes d'émission autorisées"],
        'texte': r'''
Une émission occupe une certaine largeur autour de sa fréquence. La réglementation française la limite :

| l: Fréquences | r: Largeur maximale |
| moins de 28 MHz | 6 kHz |
| 28 à 144 MHz | 12 kHz |
| 144 à 225 MHz | 20 kHz |
[table:largeurs:La largeur de bande maximale]

[question:R8-027]

---

En AM et en FM, l'émission s'étend de façon égale des deux côtés de la fréquence centrale. Il faut donc compter *la moitié* de la largeur de chaque côté.

Prenons une émission de 12 kHz de large, centrée sur 29,600 MHz. La moitié vaut 6 kHz, soit 0,006 MHz. L'émission va de 29,594 à 29,606 MHz.

Au bord d'une bande, c'est toute l'émission qui doit rester à l'intérieur, et pas seulement sa fréquence centrale.

[question:R8-028]

[question:R8-029]

---

Le titulaire d'un certificat HAREC peut utiliser toutes les classes d'émission, dans la limite de la largeur autorisée.

L'ancien certificat de classe 3 n'est plus délivré. Ses titulaires gardent leurs droits, mais ils sont limités :

- à la bande 144 à 146 MHz ;
- à 10 W ;
- à six classes d'émission : A1A, A2A, A3E, F3E, G3E et J3E.

[question:R4-029]

[question:R4-028]
''',
        'essentiel': [
            "Moins de 28 MHz : 6 kHz. De 28 à 144 MHz : 12 kHz. De 144 à 225 "
            "MHz : 20 kHz.",
            "La moitié de la largeur de chaque côté du centre.",
            "Toute l'émission doit rester dans la bande.",
            "HAREC : toutes les classes d'émission.",
        ],
    },
    # -------------------------------- Entraînements des chapitres techniques
    'gammes_entrainement': {
        'niveau': 'N', 'duree': 6,
        'titre': "S'entraîner : les gammes d'ondes",
        'objectif': "Retrouver une gamme à partir de sa fréquence, de sa "
                    "longueur d'onde ou de son nom.",
        'etapes': ['Un seul tableau à retenir',
                   "S'entraîner pour l'examen français"],
        'texte': r'''
Chaque gamme va de 3 à 30, ou de 30 à 300. La longueur d'onde lui donne son nom français.

| l: Gamme | l: Fréquences | l: Ondes |
| MF | 300 kHz à 3 MHz | hectométriques |
| HF | 3 à 30 MHz | décamétriques |
| VHF | 30 à 300 MHz | métriques |
| UHF | 300 MHz à 3 GHz | décimétriques |
| SHF | 3 à 30 GHz | centimétriques |
[table:gammes:Les gammes utiles]

Un seul repère suffit : la gamme HF va de 3 à 30 MHz. On passe à la suivante en multipliant par 10.

---

[question:R5-002]

[question:R5-003]

[question:R5-007]

[question:R5-004]

[question:R5-005]

[question:R5-006]
''',
        'essentiel': [
            "HF : 3 à 30 MHz, de 100 à 10 m.",
            "VHF : 30 à 300 MHz, de 10 à 1 m.",
            "UHF : 300 MHz à 3 GHz, de 1 m à 10 cm.",
            "MF : ondes hectométriques. SHF : ondes centimétriques.",
        ],
    },
    'db_entrainement': {
        'niveau': 'N', 'duree': 7,
        'titre': "S'entraîner : dB et rendement",
        'objectif': "Passer des décibels aux watts, et calculer un "
                    "rendement.",
        'etapes': ['Les valeurs à connaître', 'Des décibels aux watts',
                   'Rendement et adaptation'],
        'texte': r'''
Le programme de l'examen demande de connaître ces rapports de puissance :

| r: dB | r: Gain | r: Perte |
| 0 | × 1 | ÷ 1 |
| 3 | × 2 | ÷ 2 |
| 6 | × 4 | ÷ 4 |
| 10 | × 10 | ÷ 10 |
| 20 | × 100 | ÷ 100 |
[table:rapports:Décibels et rapports de puissance]

[question:R5-012]

[question:R5-008]

[question:R5-009]

---

Avancez étape par étape, et calculez la puissance après chaque appareil.

[question:R5-010]

[question:R5-011]

---

Le rendement est la puissance de sortie divisée par la puissance consommée. Il se donne en pour cent.

L'adaptation, elle, compare deux résistances : celle du générateur et celle de la charge.

[question:R5-013]

[question:R5-014]
''',
        'essentiel': [
            "3 dB : × 2. 6 dB : × 4. 10 dB : × 10. 20 dB : × 100.",
            "Rendement : puissance de sortie divisée par puissance consommée.",
            "Puissance maximale transmise quand la charge est égale à la "
            "résistance interne.",
        ],
    },
    'antennes_entrainement_1': {
        'niveau': 'N', 'duree': 10,
        'titre': "S'entraîner : longueurs d'antennes",
        'objectif': "Calculer la longueur d'un doublet ou d'une antenne quart "
                    "d'onde.",
        'etapes': ["Fréquence et longueur d'onde", 'Le doublet demi-onde',
                   "Le quart d'onde"],
        'texte': r'''
Tout part de la même formule : la longueur d'onde en mètres est égale à 300 divisé par la fréquence en mégahertz.

[question:R3-002]

[question:R3-003]

---

Le *doublet* est l'autre nom du dipôle. Il mesure une demi-longueur d'onde. On peut donc diviser directement 150 par la fréquence en mégahertz.

Si la question donne un coefficient de raccourcissement, multipliez le résultat par ce nombre.

[question:R3-004]

[question:R3-005]

[question:R3-007]

---

Une antenne quart d'onde est deux fois plus courte qu'un doublet : 75 divisé par la fréquence en mégahertz.

[question:R3-006]

[question:R3-001]
''',
        'essentiel': [
            "Longueur d'onde : 300 / f, avec f en MHz.",
            "Doublet demi-onde : 150 / f.",
            "Quart d'onde : 75 / f.",
            "Coefficient de raccourcissement : à multiplier à la fin.",
        ],
    },
    'antennes_entrainement_2': {
        'niveau': 'N', 'duree': 13,
        'titre': "S'entraîner : connaître les antennes",
        'objectif': "Réviser les impédances, les diagrammes et les types "
                    "d'antennes de l'examen.",
        'etapes': ['Les impédances', "L'antenne verticale",
                   'Rayonnement et polarisation', 'Les antennes directives',
                   'Les trappes'],
        'texte': r'''
Trois impédances sont à connaître par cœur :

| l: Antenne | r: Impédance |
| doublet demi-onde | 73 Ω |
| quart d'onde verticale | 36 Ω |
| doublet replié | 300 Ω |
[table:impedances:Les impédances théoriques]

[question:R3-008]

[question:R3-009]

[question:R3-010]

[question:R3-011]

---

L'antenne GPA, de l'anglais *ground plane antenna*, est une verticale quart d'onde. Ses radians forment un plan de sol artificiel.

[question:R3-012]

[question:R3-013]

---

La polarisation est la direction du champ électrique. Sur une antenne filaire, elle est parallèle au fil.

[question:R3-016]

[question:R3-017]

[question:R3-018]

[question:R3-019]

---

Une antenne directive concentre la puissance dans une direction.

[question:R3-014]

[question:R3-024]

[question:R3-029]

[question:R3-025]

[question:R3-026]

---

Une trappe, ou *trap* en anglais, est un circuit bouchon placé dans le fil de l'antenne.

[question:R3-027]

[question:R3-028]
''',
        'essentiel': [
            "73 Ω au centre du doublet, 36 Ω pour le quart d'onde, 300 Ω pour "
            "le doublet replié.",
            "Polarisation : direction du champ électrique.",
            "Yagi : réflecteur plus long, à l'arrière ; directeurs plus "
            "courts, à l'avant.",
            "Angle d'ouverture : mesuré à −3 dB.",
            "Trappe : bobine et condensateur en parallèle, pour plusieurs "
            "bandes.",
        ],
    },
}
