"""Leçons du cours reprises dans l'application, et leurs adaptations.

Le texte vient de 50ohm-fr. Tout ce qui s'en écarte est écrit ici :
- « remplacer » : [passage d'origine, nouveau texte]. Le passage doit être
  présent, sinon la construction échoue ;
- « couper » : débuts de paragraphe où commence une nouvelle étape, en plus des
  séparations « --- » d'origine ;
- « ajouter » : étapes propres à l'application (DARCdown).
"""

CHAPITRES = [
    {
        'titre': 'Électricité de base',
        'icone': 'power',
        'lecons': ['ohmsches_gesetz'],
    },
]

LECONS = {
    'ohmsches_gesetz': {
        'niveau': 'N',
        'duree': 8,
        'objectif': 'Calculer une tension, une intensité ou une résistance '
                    'quand on connaît les deux autres.',
        'etapes': [
            'Trois grandeurs à connaître',
            'Que se passe-t-il si la tension double ?',
            'La résistance, lien entre tension et courant',
            "La loi d'Ohm",
            'Trouver le courant ou la tension',
            'Reconnaître la bonne formule',
        ],
        'couper': [
            "Mais si l'on ne connaît que la résistance et la tension",
            'Il suffit de retenir une seule formule',
        ],
        'remplacer': [
            # Règles de l'examen allemand (formulaire fourni).
            ["Il n'est pas indispensable de mémoriser ces formules. Elles "
             "figurent aussi dans le formulaire mis à disposition comme "
             "document d'aide lors de l'examen. Pour les calculs, on peut "
             "utiliser une calculatrice à l'examen.",
             "Il suffit de retenir une seule formule, $U = R \\cdot I$. En "
             "divisant par $R$ on trouve $I$, en divisant par $I$ on trouve "
             "$R$."],
        ],
        'figures': {
            '664': "Une pile de 10 V alimente une résistance. Le courant "
                   "dans le circuit est de 1 mA.",
        },
        'corriges': {
            'NA203': "Le volt mesure la tension, l'ampère l'intensité et le "
                     "watt la puissance.",
            'NB505': "$R = \\dfrac{U}{I} = \\dfrac{12}{0,3} = 40$, soit "
                     "$\\qty{40}{\\ohm}$. Les zéros après la virgule n'y "
                     "changent rien : 40,000 ohms, c'est 40 ohms.",
            'NB504': "On convertit d'abord : $\\qty{90}{\\milli\\ampere} = "
                     "\\qty{0,09}{\\ampere}$. Puis "
                     "$U = R \\cdot I = 100 \\cdot 0,09 = 9$, soit "
                     "$\\qty{9}{\\volt}$.",
            'NB501': "La tension est le produit de la résistance par le "
                     "courant.",
            'NB502': "On part de $U = R \\cdot I$ et on divise par $R$.",
            'NB503': "On part de $U = R \\cdot I$ et on divise par $I$.",
        },
        'ajouter': [
            ("S'entraîner pour l'examen français", '''
Avant de calculer, mettez toutes les valeurs dans les *unités de base* : volts, ampères et ohms.

* $\\qty{1}{\\kilo\\ohm} = \\qty{1000}{\\ohm}$
* $\\qty{1}{\\milli\\ampere} = \\qty{0,001}{\\ampere}$

<exemple>
Quel courant traverse une résistance de $\\qty{1,5}{\\kilo\\ohm}$ sous $\\qty{12}{\\volt}$ ?

1. Convertir : $\\qty{1,5}{\\kilo\\ohm} = \\qty{1500}{\\ohm}$
2. Choisir la formule : $I = \\dfrac{U}{R}$
3. Calculer : $I = \\dfrac{12}{1500} = \\qty{0,008}{\\ampere}$, soit $\\qty{8}{\\milli\\ampere}$

</exemple>

À vous :

[question:T6-002]
[question:T6-003]
'''),
        ],
        'essentiel': [
            'La tension $U$ se mesure en volts, le courant $I$ en ampères, la '
            'résistance $R$ en ohms.',
            "Loi d'Ohm : $U = R \\cdot I$, donc $I = \\dfrac{U}{R}$ et "
            "$R = \\dfrac{U}{I}$.",
            'À résistance égale, doubler la tension double le courant.',
            'Convertir les kΩ en Ω et les mA en A avant de calculer.',
        ],
    },
}
