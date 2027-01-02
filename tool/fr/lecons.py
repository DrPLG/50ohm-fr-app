"""Leçons du cours reprises dans l'application, et leurs adaptations.

Le texte vient de 50ohm-fr. Tout ce qui s'en écarte est écrit ici :
- « section » : fichier d'origine, quand une section donne deux leçons ;
- « remplacer » : [passage d'origine, nouveau texte]. Le passage doit être
  présent, sinon la construction échoue ;
- « retirer » : [début, fin, nouveau texte]. Tout ce qui va du début à la fin
  (non comprise ; '' = jusqu'au bout) est remplacé ;
- « partout » : [mot, remplacement] sur tout le texte, avant le reste ;
- « couper » : débuts de paragraphe où commence une nouvelle étape, en plus des
  séparations « --- » d'origine ;
- « corriges » : corrections écrites pour l'application ; « corriges_suivants » :
  questions dont la correction est le texte qui les suit dans le livre ;
- « pastilles » : une pastille devant les noms de couleur des tableaux ;
- « ajouter » : étapes propres à l'application (DARCdown) ;
- « texte » : leçon entière écrite pour l'application (DARCdown).
"""

from lecons_alimentations import LECONS as ALIMENTATIONS
from lecons_amplis import LECONS as AMPLIS
from lecons_antennes import LECONS as ANTENNES
from lecons_complements import AJOUTS, LECONS as COMPLEMENTS
from lecons_composants import LECONS as COMPOSANTS
from lecons_emetteurs import LECONS as EMETTEURS
from lecons_filtres import LECONS as FILTRES
from lecons_lignes import LECONS as LIGNES
from lecons_mesures import LECONS as MESURES
from lecons_modulations import LECONS as MODULATIONS
from lecons_numerique import LECONS as NUMERIQUE
from lecons_reglementation import LECONS as REGLEMENTATION
from lecons_trafic import LECONS as TRAFIC
from lecons_pieges import CHAPITRE as CHAPITRE_PIEGES, LECONS as PIEGES
from lecons_oscillateurs import LECONS as OSCILLATEURS
from lecons_perturbations import LECONS as PERTURBATIONS
from lecons_propagation import LECONS as PROPAGATION
from lecons_rayonnement import LECONS as RAYONNEMENT
from lecons_recepteurs import LECONS as RECEPTEURS
from lecons_securite import LECONS as SECURITE
from lecons_semiconducteurs import LECONS as SEMICONDUCTEURS

# Passages d'origine déplacés ou retirés.
TABLEAU_PETITES_TENSIONS = r'''| l: Désignation | r: Abréviation | X: Valeur |
| 1 microvolt | $\qty{1}{\micro\volt}$ | $\qty{0,000001}{\volt}$ |
| 1 millivolt | $\qty{1}{\milli\volt}$ | $\qty{0,001}{\volt}$ |
| 1 volt | $\qty{1}{\volt}$ | $\qty{1}{\volt}$ |
[table:n_spannung_einheitenvorzeichen_2:Écritures abrégées des petites tensions]'''
PHOTO_RESISTANCES = ('[photo:203:n_stromkreis_widerstand:'
                     'Symbole électrique et formes de résistances]')
ENCART_VDE = '''<indepth>
Le VDE, c'est-à-dire le Verband der Elektrotechnik Elektronik und Informationstechnik e. V., est une organisation active dans le monde entier, regroupant des personnes et des entreprises travaillant dans les domaines de l'électrotechnique, de l'électronique ou des technologies de l'information. L'organisation poursuit l'objectif d'améliorer la prévention des accidents et de promouvoir le sens des responsabilités de ses membres. À cette fin, elle publie les normes VDE. Elle réalise aussi, par exemple, des certifications payantes.
</indepth>'''

TABLEAU_SPECTRE = r'''| r: | c: | r: | X: | l: |
| de | | à | Désignation | Abr. |
| $\qty{30}{\kilo\hertz}$ | - | $\qty{300}{\kilo\hertz}$ | Low Frequency | LF |
| | | | (ondes longues) | (LW) |
| $\qty{300}{\kilo\hertz}$ | - | $\qty{3000}{\kilo\hertz}$ | Medium Frequency | MF |
| | | | (ondes moyennes) | (MW) |
| $\qty{3}{\mega\hertz}$ | - | $\qty{30}{\mega\hertz}$ | *High Frequency* | *HF* |
| | | | Short Wave | SW |
| | | | (ondes courtes) | (KW) |
| $\qty{30}{\mega\hertz}$ | - | $\qty{300}{\mega\hertz}$ | *Very High Frequency* | *VHF* |
| | | | (ondes ultra-courtes) | (UKW) |
| $\qty{300}{\mega\hertz}$ | - | $\qty{3000}{\mega\hertz}$ | *Ultra High Frequency* | *UHF* |
| | | | (ondes décimétriques) | |
| $\qty{3}{\giga\hertz}$ | - | $\qty{30}{\giga\hertz}$ | Super High Frequency | SHF |
| $\qty{30}{\giga\hertz}$ | - | $\qty{300}{\giga\hertz}$ | Extremely High Frequency | EHF |
'''
TABLEAU_SPECTRE_FR = '''| l: Domaine | l: Fréquences | l: Longueurs d'onde |
| LF | 30 à 300 kHz | kilométriques |
| MF | 300 à 3000 kHz | hectométriques |
| *HF* | 3 à 30 MHz | décamétriques |
| *VHF* | 30 à 300 MHz | métriques |
| *UHF* | 300 à 3000 MHz | décimétriques |
| SHF | 3 à 30 GHz | centimétriques |
| EHF | 30 à 300 GHz | millimétriques |
'''

CHAPITRES = [
    {
        'titre': 'Électricité de base',
        'icone': 'power',
        'lecons': ['spannung', 'strom', 'physikalische_stromrichtung',
                   'leiter_nichtleiter', 'halbleiter',
                   'stromkreis', 'gefahren', 'spannungsmessung',
                   'strommessung', 'ohmsches_gesetz', 'widerstandsfarbcode',
                   'widerstand_toleranz', 'couleurs_entrainement',
                   'leiterwiderstand', 'widerstand_materialien',
                   'widerstand_ntc_ptc', 'leistung', 'zehnerpotenzen', 'leistung_2',
                   'ladung_energie', 'bauelemente'],
    },
    {
        'titre': 'Groupements de résistances',
        'icone': 'device_hub',
        'lecons': ['reihe_parallel_widerstand',
                   'reihe_parallel_widerstandsnetz_1',
                   'reihe_parallel_widerstandsnetz_2', 'lois_kirchhoff',
                   'groupements_entrainement', 'spannungsteiler_1',
                   'spannungsteiler_2', 'brueckenschaltung', 'spannungsquelle',
                   'innenwiderstand'],
    },
    {
        'titre': 'Courant alternatif et ondes',
        'icone': 'graphic_eq',
        'lecons': ['sinusschwingung', 'frequenz', 'amplitude_periode',
                   'spitze_effektiv_wert', 'signaux_entrainement',
                   'wechselstrom_leistung',
                   'nicht_sinus_signale', 'funkwellen', 'wellenlaenge',
                   'wellenlaenge_2', 'frequenzspektrum',
                   'gammes_entrainement'],
    },
    {
        'titre': 'Condensateurs, bobines et transformateurs',
        'icone': 'memory',
        'lecons': ['e_feld', 'h_feld', 'em_feld', 'kondensator_1',
                   'reihe_parallel_kondensator', 'spule_1',
                   'reihenschaltung_spule', 'phase', 'kondensator_2',
                   'spule_2', 'reihe_parallel_gemischt', 'uebertrager_1',
                   'uebertrager_2'],
    },
    {
        'titre': 'Diodes et transistors',
        'icone': 'change_history',
        'lecons': ['halbleiter_2', 'diode_1', 'diode_2', 'transistor_1',
                   'transistor_2', 'transistor_fet',
                   'integrierte_schaltkreise'],
    },
    {
        'titre': 'Alimentations',
        'icone': 'battery_charging_full',
        'lecons': ['batterien_und_akkus', 'akku', 'photovoltaik',
                   'netzgeraet_1', 'sicherungen', 'gleichrichter_1',
                   'gleichrichter_2', 'vollweggleichrichter',
                   'brueckengleichrichter', 'restwelligkeit',
                   'spannungsstabilisierung', 'spannungswandler',
                   'schaltnetzteil_1', 'schaltnetzteil_2'],
    },
    {
        'titre': 'Filtres et circuits oscillants',
        'icone': 'equalizer',
        'lecons': ['schwingkreis_1', 'schwingkreis_1b', 'schwingkreis_1c',
                   'schwingkreis_2', 'schwingkreis_2b', 'schwingkreis_2c',
                   'schwingkreis_2d'],
    },
    {
        'titre': 'Oscillateurs',
        'icone': 'loop',
        'lecons': ['oszillatoren', 'oszillator_schaltungen', 'oszillator_vco',
                   'oszillator_spannungsstabilitaet', 'oszillator_tcxo_ocxo',
                   'oszillator_gpsdo', 'frequenzvervielfacher_1',
                   'frequenzvervielfacher_2', 'oszillator_pll',
                   'oszillator_dds'],
    },
    {
        'titre': 'Décibels et amplificateurs',
        'icone': 'volume_up',
        'lecons': ['dezibel_1', 'dezibel_2', 'dezibel_2b', 'dezibel_2c',
                   'verstaerker', 'kollektorschaltung', 'emitterschaltung',
                   'basisschaltung', 'verstaerker_wirkungsgrad',
                   'verstaerker_klasse', 'verstaerker_klasse_2',
                   'leistungsvertaerker', 'leistungsvertaerker_2',
                   'leistungsvertaerker_3', 'verstaerker_eigenschwingung',
                   'daempfungsglieder', 'operationsverstaerker',
                   'db_entrainement'],
    },
    {
        'titre': 'Modulations',
        'icone': 'show_chart',
        'lecons': ['rauch_und_morsezeichen', 'modulationsarten',
                   'emissionsklassen', 'sprachsignale', 'am', 'am_2', 'ssb',
                   'ssb_2', 'dynamik_compressor_2', 'senderausgangsleistung',
                   'ssb_3', 'fm', 'fm_2', 'fm_3', 'pm', 'bandbreite',
                   'ask_fsk_afsk', 'mischer', 'modulatoren',
                   'modulatoren_ssb', 'modulatoren_fm'],
    },
    {
        'titre': 'Récepteurs',
        'icone': 'radio',
        'lecons': ['aufbau_empfaenger', 'detektorempfänger',
                   'ueberlagerungsempfaenger_einfachsuper_1', 'mischer_2',
                   'spiegelfrequenzen',
                   'doppelueberlagerungsempfaenger_doppelsuper',
                   'trennschaerfe_2', 'demodulator', 'demodulator_fm',
                   'demodulator_ssb', 'agc_1', 'squelch', 's_meter',
                   'vorverstaerker_daempfungsglied', 'snr_rauschzahl',
                   'rauschen',
                   'intermodulation_kreuzmodulation', 'noise_reduction',
                   'rit', 'wasserfall', 'mikrofon'],
    },
    {
        'titre': 'Émetteurs',
        'icone': 'wifi_tethering',
        'lecons': ['aufbau_sender', 'trxmodulation', 'vox', 'alc',
                   'digimod_uebersteuerung', 'transverter_1',
                   'transverter_2', 'dummy_load_1',
                   'unerwuenschte_aussendungen_1',
                   'unerwuenschte_aussendungen_2',
                   'unerwuenschte_aussendungen_2b',
                   'unerwuenschte_aussendungen_3',
                   'unerwuenschte_aussendungen_3b',
                   'parasitaere_schwingungen'],
    },
    {
        'titre': 'Antennes',
        'icone': 'settings_input_antenna',
        'lecons': ['antennen', 'dipol', 'rundstrahler',
                   'endgespeiste_antennen', 'yagi_uda_1',
                   'verkuerzungsfaktor_1', 'verkuerzungsfaktor_2',
                   'strom_spannung_speisung_1', 'strom_spannung_speisung_2',
                   'fusspunktimpedanz_1', 'fusspunktimpedanz_2',
                   'antennenformen_2', 'antennenformen_extremite',
                   'antennenformen_cadres', 'antennenformen_diagrammes',
                   'antenne_laenge_resonanz',
                   'elektrische_verlaengerung_verkuerzung', 'traps',
                   'yagi_uda_2', 'yagi_uda_3', 'parabolspiegel_1',
                   'parbolspiegel_2', 'antennenformen_choix', 'standortwahl',
                   'nvis', 'antennes_entrainement_1',
                   'antennes_entrainement_2'],
    },
    {
        'titre': 'Rayonnement et puissance',
        'icone': 'leak_add',
        'lecons': ['polarisation', 'polarisation_2', 'polarisation_3',
                   'antennengewinn', 'halbwertsbreite',
                   'vor_rueck_verhaeltnis',
                   'effektive_strahlungsleistung_erp_1',
                   'aequivalente_isotrope_strahlungsleistung_eirp_1',
                   'aequivalente_isotrope_strahlungsleistung_eirp_2',
                   'eirp_dipole', 'effektive_strahlungsleistung_erp_2',
                   'nahfeld'],
    },
    {
        'titre': 'Lignes et ROS',
        'icone': 'settings_ethernet',
        'lecons': ['uebertragungsleitungen', 'koaxsteckverbinder',
                   'uebertragungsleitungen_2', 'kabeldaempfung_1',
                   'skineffekt',
                   'uebertragungsleitungen_3', 'wellenwiderstand',
                   'vitesse_dans_le_cable', 'swr', 'swr_2', 'ros_et_tos',
                   'swr_3', 'ros_trompeur', 'swr_meter_1', 'swr_meter_2',
                   'leitung_phasenverschiebung', 'lecherleitung',
                   'impedanztransformation', 'boite_accord',
                   'mantelwellen_1', 'mantelwellen_2', 'balun_de_tension',
                   'umwegleitung'],
    },
    {
        'titre': 'Propagation',
        'icone': 'public',
        'lecons': ['funkhorizont', 'ionosphaere', 'ionosphaere_2',
                   'ionosphaere_3', 'bodenwelle', 'sprungdistanz_1',
                   'sprungdistanz_2', 'tote_zone_1', 'tote_zone_2',
                   'muf_luf_1', 'muf_luf_2', 'moegel_dellinger_effekt',
                   'greyline', 'fading', 'mehrwegeausbreitung',
                   'langer_kurzer_weg_1', 'langer_kurzer_weg_2',
                   'troposphaere', 'troposphaere_2', 'troposphaere_3',
                   'sporadic_e_1', 'sporadic_e_2', 'sporadic_e_3',
                   'aurora_1', 'aurora_2', 'scatter'],
    },
    {
        'titre': 'Perturbations',
        'icone': 'report_problem',
        'lecons': ['elektromagnetische_vertraeglichkeit',
                   'stoerungen_vermeiden', 'stoerungen_1a', 'stoerungen_1b',
                   'stoerungen_1c', 'stoerungen_2a', 'stoerungen_2b'],
    },
    {
        'titre': 'Sécurité',
        'icone': 'security',
        'lecons': ['securite_electrique', 'elektrische_geaete_oeffnen_1',
                   'elektrische_geaete_oeffnen_2', 'schutzerdung_1',
                   'schutzerdung_2', 'antennen_energieleitungen',
                   'blitzerdung', 'statische_aufladung',
                   'antennen_beruehrung_1', 'antennen_beruehrung_2',
                   'einbau_kfz', 'personenschutzabstand',
                   'personenschutzabstand_grenzwerte', 'naeherungsformel_1',
                   'personenschutzabstand_2', 'strahlengang_aufenthalt',
                   'naeherungsformel_2', 'personenschutzabstand_3',
                   'personenschutzabstand_3b',
                   'personenschutzabstand_richtantennen'],
    },
    {
        'titre': 'Mesures',
        'icone': 'straighten',
        'lecons': ['strom_spannung_messung_2', 'zeigerinstrumente_ablesen',
                   'galvanometre', 'strom_spannung_messung_3a',
                   'strom_spannung_messung_3b', 'oszilloskop_1',
                   'oszilloskop_2', 'frequenzmessung_1',
                   'frequenzgenauigkeit', 'frequenzmessung_2',
                   'analyseur_spectre', 'dummy_load_2', 'sender_messungen_a',
                   'sender_messungen_b', 'sender_messungen_c'],
    },
    {
        'titre': 'Numérique',
        'icone': 'computer',
        'lecons': ['digitale_signalverarbeitung_einleitung',
                   'sampling_quantisierung', 'abtasttheorem',
                   'anti_alias_rekonstruktionsfilter', 'dac_adc',
                   'portes_logiques', 'fourier_transformation', 'psk', 'afsk',
                   'symbolumschaltung_bandbreite', 'digital_voice'],
    },
    {
        'titre': 'Réglementation',
        'icone': 'gavel',
        'lecons': ['reg_textes', 'reg_service', 'reg_contenu', 'reg_examen',
                   'reg_droit_emettre', 'reg_exploiter', 'reg_sanctions',
                   'reg_etranger'],
    },
    {
        'titre': 'Indicatifs',
        'icone': 'assignment_ind',
        'lecons': ['ind_lire', 'ind_territoires', 'ind_ajouts',
                   'ind_speciaux', 'ind_europe', 'ind_monde'],
    },
    {
        'titre': 'Bandes et puissances',
        'icone': 'tune',
        'lecons': ['bandes_regions', 'bandes_statuts', 'bandes_hf',
                   'bandes_vhf', 'bandes_puissances', 'bandes_largeur'],
    },
    {
        'titre': 'Trafic',
        'icone': 'record_voice_over',
        'lecons': ['traf_alphabet', 'traf_epeler', 'traf_epeler_indicatif',
                   'traf_q_principe', 'traf_q_frequence', 'traf_q_liaison',
                   'traf_q_notes', 'traf_liaison', 'traf_report',
                   'traf_relais', 'traf_detresse'],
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
    'spannung': {
        'niveau': 'N', 'duree': 7,
        'objectif': 'Savoir ce qu\'est une tension et passer des volts aux '
                    'millivolts ou aux kilovolts.',
        'etapes': ["Qu'est-ce qu'une tension ?", 'Les grandes tensions',
                   'Les petites tensions', 'De l\'antenne à la ligne électrique'],
        'couper': ['| l: Source de tension'],
        'remplacer': [
            ["Nous avons déjà fait connaissance avec la tension électrique. "
             "Résumons encore une fois : si l'on sépare",
             "Si l'on sépare"],
            [r"Comme pour la fréquence, les préfixes d'unités nous aident à "
             r"exprimer les grandes valeurs. $\qty{1}{\kilo\hertz}$ correspond "
             r"à $\qty{1000}{\hertz}$. Il en va de même pour les tensions : "
             r"$\qty{1}{\kilo\volt}$",
             r"Les préfixes d'unités nous aident à exprimer les grandes "
             r"valeurs : $\qty{1}{\kilo\volt}$"],
            # Le tableau des petites tensions rejoint le texte qui l'explique.
            [TABLEAU_PETITES_TENSIONS, ''],
            ["\n| l: Source de tension",
             TABLEAU_PETITES_TENSIONS + "\n\n| l: Source de tension"],
        ],
        'corriges': {
            'NA201': "L'ampère mesure l'intensité, l'ohm la résistance et "
                     "l'ampère-heure la quantité d'électricité d'une batterie.",
            'NA208': r"$\qty{1}{\volt} = \qty{1000}{\milli\volt}$, donc "
                     r"$\qty{4,2}{\volt} = \qty{4200}{\milli\volt}$.",
        },
        'essentiel': [
            r'Une tension $U$ existe entre deux points. Elle se mesure en volts '
            r'($\unit{\volt}$).',
            r'$\qty{1}{\kilo\volt} = \qty{1000}{\volt}$ et '
            r'$\qty{1}{\mega\volt} = \qty{1000000}{\volt}$.',
            r'$\qty{1}{\volt} = \qty{1000}{\milli\volt}$ et '
            r'$\qty{1}{\milli\volt} = \qty{1000}{\micro\volt}$.',
        ],
    },
    'strom': {
        'niveau': 'N', 'duree': 5,
        'objectif': 'Savoir ce qu\'est l\'intensité d\'un courant et convertir '
                    'des milliampères en ampères.',
        'etapes': ["Qu'est-ce qu'un courant ?", 'Petits et grands courants'],
        'remplacer': [
            ["Nous avons aussi déjà appris ceci : dès que", "Dès que"],
        ],
        'corriges': {
            'NA202': "Le volt mesure la tension, l'ohm la résistance et "
                     "l'ampère-heure la quantité d'électricité d'une batterie.",
            'NA209': r"On divise par 1000, donc la virgule recule de trois "
                     r"rangs : $\qty{42}{\milli\ampere} = \qty{0,042}{\ampere}$.",
        },
        'essentiel': [
            r"L'intensité $I$ du courant se mesure en ampères ($\unit{\ampere}$).",
            'Le courant ne circule que dans un circuit fermé.',
            r'$\qty{1}{\ampere} = \qty{1000}{\milli\ampere}$, donc '
            r'$\qty{1}{\milli\ampere} = \qty{0,001}{\ampere}$.',
        ],
    },
    'leiter_nichtleiter': {
        'niveau': 'N', 'duree': 7,
        'objectif': 'Distinguer conducteurs, isolants et semi-conducteurs, et '
                    'retenir les matériaux à connaître.',
        'etapes': ['Trois groupes de matériaux', 'Les bons conducteurs',
                   'Les isolants'],
        'couper': ["Examinons d'abord les conducteurs"],
        'remplacer': [
            ["présente tous les matériaux conducteurs figurant dans les "
             "questions d'examen, classés",
             "présente les matériaux conducteurs les plus courants, classés"],
            ["matériaux qu'il convient de retenir pour l'examen. Si",
             "matériaux à retenir en priorité. Si"],
            ["on peut résoudre toutes les questions d'examen sur les "
             "conducteurs.",
             "on peut répondre aux trois questions suivantes."],
            ["présente tous les isolants figurant dans les questions "
             "d'examen. Nous avons de nouveau mis en évidence les entrées à "
             "retenir pour l'examen.",
             "présente des isolants courants. Nous avons de nouveau mis en "
             "évidence les entrées à retenir en priorité."],
        ],
        'corriges': {
            'NB101': "Dans le tableau, le cuivre est au deuxième rang, juste "
                     "après l'argent, qui n'est pas proposé ici.",
            'NB102': "L'argent est le meilleur conducteur du tableau, devant "
                     "le cuivre et l'or.",
            'NB103': "L'étain est au dernier rang du tableau. On l'utilise "
                     "pour souder parce qu'il fond facilement.",
            'NB104': "Dans les autres réponses se cache un métal : tungstène, "
                     "laiton ou bronze.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
Retenez aussi les deux semi-conducteurs les plus connus : le *silicium* et le *germanium*. La leçon suivante leur est consacrée.

[question:T6-013]
''')],
        'essentiel': [
            'Un conducteur laisse passer le courant, un isolant ne le laisse '
            'pas passer.',
            'Du meilleur au moins bon conducteur : argent, cuivre, étain.',
            'Isolants à connaître : porcelaine, polyéthylène (PE), '
            'polystyrène (PS).',
            'Semi-conducteurs : silicium et germanium.',
        ],
    },
    'halbleiter': {
        'niveau': 'N', 'duree': 7,
        'objectif': 'Reconnaître une diode et une LED, et savoir dans quel '
                    'sens elles laissent passer le courant.',
        'etapes': ['La diode', 'Anode et cathode', 'La LED'],
        'remplacer': [
            [" Le fonctionnement précis est étudié dans le matériel de "
             "formation des classes E et A.", ""],
        ],
        'figures': {
            '204': "Symbole de la diode, repéré D, et photo de plusieurs "
                   "diodes de tailles différentes.",
            '666': "Le triangle de la diode prolongé en un A rouge couché, "
                   "pour l'anode, et la barre prolongée en un K bleu, pour la "
                   "cathode.",
            '205': "Symbole de la LED, avec deux flèches vers l'extérieur, et "
                   "photo de quatre LED : une CMS, une verte, une jaune et une "
                   "rouge.",
        },
        'corriges': {
            'NC401': "Le triangle montre le sens dans lequel le courant peut "
                     "passer, la barre représente la cathode.",
            'NC403': "Le courant entre par l'anode, du côté du triangle, et "
                     "sort par la cathode, du côté de la barre.",
            'NC404': "Suivez le circuit depuis le pôle plus, le trait long de "
                     "la pile : le courant doit arriver sur le triangle de la "
                     "diode et ressortir par la barre.",
            'NB703': "Il faut deux conditions : la LED est dans le bon sens et "
                     "l'interrupteur est fermé.",
            'NC402': "Les deux flèches qui sortent du symbole représentent la "
                     "lumière émise.",
        },
        'essentiel': [
            'Une diode ne laisse passer le courant que dans un sens : de '
            "l'anode (A) vers la cathode (K).",
            'Elle conduit si le pôle plus est du côté de l\'anode.',
            "Une LED est une diode qui s'allume quand le courant la traverse.",
        ],
    },
    'stromkreis': {
        'niveau': 'N', 'duree': 9,
        'objectif': 'Lire un circuit simple et savoir si le courant y circule.',
        'etapes': ["Une image : le circuit d'eau", 'Le circuit électrique',
                   "L'interrupteur", 'La résistance et le sens du courant',
                   'Attention au court-circuit'],
        'remplacer': [
            [" Dans le principe, nous avons déjà fait connaissance avec le "
             "circuit électrique.", ""],
            [PHOTO_RESISTANCES + "\n", ""],
            ["[question:NC101]", PHOTO_RESISTANCES + "\n\n[question:NC101]"],
            ["sont visibles dans la figure [ref:n_stromkreis_schalter].",
             "sont visibles sur la photo."],
            ["est indiqué par des flèches dans la figure "
             "[ref:n_stromkreis_geschlossen].",
             "est indiqué par des flèches sur les schémas."],
        ],
        'figures': {
            '667': "Une pompe fait monter l'eau. L'eau passe par une vanne, "
                   "fait tourner une roue, puis revient à la pompe.",
            '662': "Une pile, un interrupteur fermé et une résistance forment "
                   "une boucle. Des flèches montrent le courant I.",
            '663': "Le même circuit avec l'interrupteur ouvert : la boucle est "
                   "coupée.",
            '202': "Photo d'un interrupteur à bascule et d'un interrupteur à "
                   "glissière, avec les symboles fermé et ouvert.",
            '203': "Symbole de la résistance, un rectangle repéré R, et photo "
                   "de plusieurs résistances.",
        },
        'corriges': {
            'NB701': "Le trait oblique est le contact mobile. Ici il est "
                     "ouvert : le courant ne passe pas.",
            'NC101': "La résistance se dessine comme un simple rectangle.",
            'NB702': "À l'extérieur de la pile, le courant va du pôle plus, "
                     "le trait long, vers le pôle moins, le trait court.",
            'NB207': "Les deux piles ne sont reliées que par un seul côté. Il "
                     "n'y a pas de boucle complète, donc pas de courant.",
        },
        'essentiel': [
            'Le courant ne circule que dans un circuit fermé.',
            'Sens conventionnel : du pôle plus vers le pôle moins, à '
            "l'extérieur de la pile.",
            'Un interrupteur ouvert coupe le courant, un interrupteur fermé '
            'le laisse passer.',
            'Sans résistance ni consommateur dans la boucle, c\'est le '
            'court-circuit.',
        ],
    },
    'gefahren': {
        'niveau': 'N', 'duree': 9,
        'objectif': 'Connaître les tensions dangereuses, les effets du courant '
                    'sur le corps et les bons réflexes.',
        'etapes': ["À partir de quand est-ce dangereux ?",
                   'Les effets sur le corps', "L'arc électrique",
                   'Après un accident'],
        'remplacer': [
            ["Comme nous l'avons déjà appris à propos de la protection contre "
             "la foudre et de la liaison équipotentielle, la fédération "
             "allemande de l'électrotechnique, de l'électronique et des "
             "technologies de l'information (Verband der Elektrotechnik "
             "Elektronik und Informationstechnik e. V.), en abrégé VDE, publie "
             "des normes qui documentent l'état actuel de la technique et sont "
             "considérées comme reconnues. Ces règles",
             "En France, la norme NF C 15-100 fixe celles des installations "
             "électriques des bâtiments. Ces règles"],
            [ENCART_VDE, ""],
            ["[question:VE601]\n\n---\n", ""],
            ["Comme nous l'avons déjà appris à propos de l'installation "
             "d'équipements radioamateur dans des véhicules automobiles, il "
             "peut aussi arriver, en lien avec le courant électrique, qu'un "
             "courant circule à travers l'air, pourtant non conducteur, et "
             "qu'un arc électrique se produise, avec des températures élevées "
             "et une lumière très vive. On parle alors aussi d'arc de défaut.",
             ""],
            ["un arc électrique peut rapidement se produire et provoquer des "
             "incendies.",
             "un arc électrique peut rapidement se produire et provoquer des "
             "incendies. On parle alors aussi d'arc de défaut."],
            ["Les mesures de premiers secours",
             "<france>\nCoupez le courant avant de toucher la victime. "
             "Appelez ensuite le 15 (SAMU) ou le 112.\n</france>\n\n"
             "Les mesures de premiers secours"],
        ],
        'figures': {
            '681': "Une personne touche un conducteur sous tension. Le courant "
                   "traverse son corps jusqu'au sol.",
        },
        'corriges': {
            'NK301': r"En alternatif le danger commence plus tôt : "
                     r"$\qty{50}{\volt}$, contre $\qty{120}{\volt}$ en continu.",
            'NK303': "Le courant chauffe les tissus, contracte les muscles et "
                     "dérègle le cœur.",
            'NK302': "Trois dangers à retenir : le courant dans le corps, "
                     "l'arc électrique et l'accident secondaire, une chute par "
                     "exemple.",
            'NK304': "Même si la victime se sent bien, un trouble du rythme "
                     "cardiaque peut apparaître plusieurs heures après.",
        },
        'essentiel': [
            r'Tension dangereuse : plus de $\qty{50}{\volt}$ en alternatif, '
            r'plus de $\qty{120}{\volt}$ en continu.',
            r'Un courant de plus de $\qty{30}{\milli\ampere}$ dans le corps '
            r'peut tuer.',
            'Un appareil éteint et débranché peut rester dangereux à cause de '
            'ses condensateurs.',
            'Après une électrocution, toujours consulter un médecin.',
        ],
    },
    'spannungsmessung': {
        'niveau': 'N', 'duree': 9,
        'objectif': 'Brancher un voltmètre au bon endroit et prévoir ce qu\'il '
                    'affiche.',
        'etapes': ['Le voltmètre', 'Le brancher en parallèle',
                   'En pratique : le multimètre', 'Mesurer des piles en série'],
        'couper': ['[photo:11:', 'On peut monter plusieurs piles'],
        'remplacer': [
            ["[question:NI101] \n", ""],
            ["\n---\n\nUne tension se mesure",
             "\n[question:NI101]\n\n---\n\nUne tension se mesure"],
            ["[question:NI103]\n", ""],
            ["\n[photo:11:", "\n[question:NI103]\n\n[photo:11:"],
            ["Avant la mesure, il faut aussi penser à ce que nous avons appris "
             "sur les dangers",
             "Avant la mesure, il faut aussi penser aux dangers"],
            ["Comme nous l'avons déjà appris dans le chapitre sur "
             "l'alimentation en courant et en tension, on peut",
             "On peut"],
        ],
        'figures': {
            '625': "Symbole du voltmètre : un cercle contenant la lettre V.",
            '620': "Un voltmètre est relié aux deux bornes de la pile. La pile "
                   "alimente aussi une résistance et une LED.",
            '11': "Photo d'un multimètre numérique avec son sélecteur rotatif "
                  "et ses bornes.",
        },
        'corriges': {
            'NI101': "V comme volt : c'est un voltmètre.",
            'NI103': "Le voltmètre se branche en parallèle, directement sur "
                     "les deux pôles de la pile.",
            'NB205': r"Le plus d'une pile est relié au moins de l'autre : les "
                     r"tensions s'additionnent, "
                     r"$\qty{1,5}{\volt} + \qty{1,5}{\volt} = \qty{3}{\volt}$.",
            'NB206': r"Deux pôles identiques sont reliés : les tensions se "
                     r"soustraient, "
                     r"$\qty{1,5}{\volt} − \qty{1,5}{\volt} = \qty{0}{\volt}$.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
Un bon voltmètre ne doit pas modifier le circuit qu'il mesure. Placé en parallèle, il ne doit donc presque pas laisser passer de courant.

[question:T6-024]
''')],
        'essentiel': [
            'Le voltmètre se branche en parallèle, aux deux bornes du '
            'composant.',
            'Sa résistance interne est très élevée.',
            'Commencer par le plus grand calibre.',
            'Piles en série : les tensions s\'ajoutent, ou se soustraient si '
            'une pile est à l\'envers.',
        ],
    },
    'strommessung': {
        'niveau': 'N', 'duree': 6,
        'objectif': 'Brancher un ampèremètre sans provoquer de court-circuit.',
        'etapes': ["L'ampèremètre", 'Le brancher en série',
                   'En pratique : le multimètre'],
        'couper': ['[picture:616:', 'Le courant se mesure — comme la tension'],
        'remplacer': [
            ["[question:NI102] \n", ""],
            ["\n[picture:616:", "\n[question:NI102]\n\n[picture:616:"],
            ["[question:NI104]\n", ""],
            ["\nLe courant se mesure — comme",
             "\n[question:NI104]\n\nLe courant se mesure — comme"],
        ],
        'figures': {
            '624': "Symbole de l'ampèremètre : un cercle contenant la "
                   "lettre A.",
            '616': "Un ampèremètre est placé dans la boucle, en série avec la "
                   "pile, la résistance et la LED.",
        },
        'corriges': {
            'NI102': "A comme ampère : c'est un ampèremètre.",
            'NI104': "L'ampèremètre doit être dans la boucle, en série : le "
                     "même courant traverse la résistance, la LED et "
                     "l'appareil.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
Retenez l'opposition : *voltmètre en parallèle*, *ampèremètre en série*.

[question:T6-023]
''')],
        'essentiel': [
            "L'ampèremètre se branche en série : on coupe le circuit pour "
            "l'intercaler.",
            'Sa résistance interne est très faible.',
            "Ne jamais brancher un ampèremètre directement sur une pile : "
            "c'est un court-circuit.",
        ],
    },
    'widerstandsfarbcode': {
        'niveau': 'N', 'duree': 12,
        'objectif': "Lire la valeur et la tolérance d'une résistance à partir "
                    'de ses anneaux de couleur.',
        'etapes': ['Lire les trois premiers anneaux',
                   "Le quatrième anneau : la tolérance",
                   "Retenir l'ordre des couleurs"],
        'pastilles': True,
        'remplacer': [
            ["\nPlus de détails à ce sujet suivront dans la classe E.", ""],
            ["*Approfondissement :* dans notre", "Dans notre"],
            ["*Approfondissement :* il existe aussi des résistances avec plus "
             "de quatre anneaux de couleur. Celles-ci ne sont toutefois pas "
             "pertinentes pour l'examen. D'autres",
             "Il existe aussi des résistances à cinq anneaux : les trois "
             "premiers donnent alors trois chiffres, le quatrième le "
             "multiplicateur et le cinquième la tolérance. D'autres"],
            ["Il n'est pas nécessaire d'apprendre par cœur le tableau des "
             "codes couleur. Il est fourni, en tant que partie du formulaire, "
             "comme document d'aide lors de l'examen. Il faut toutefois "
             "retenir la disposition des anneaux et leur signification. Pour "
             "s'exercer, les questions suivantes peuvent être résolues à "
             "l'aide du code couleur, afin d'acquérir de la routine.",
             "Pour l'examen français, apprenez l'ordre des couleurs, de 0 à "
             "9 : noir, marron, rouge, orange, jaune, vert, bleu, violet, "
             "gris, blanc.\n\n<tip>\nUne phrase aide à les retenir : « *N*e "
             "*M*angez *R*ien *O*u *J*e *V*ous *B*attrai *VIO*lemment, *G*rand "
             "*B*OA ».\n</tip>\n\nLe multiplicateur suit le même ordre : c'est "
             "le nombre de zéros à ajouter. Rouge vaut 2, donc deux zéros. "
             "Orange vaut 3, donc trois zéros."],
        ],
        'figures': {
            '665': "Une résistance avec quatre anneaux : jaune, violet, orange "
                   "et argent.",
        },
        'corriges': {
            'NC107': r"Jaune 4, violet 7, orange trois zéros : "
                     r"$\qty{47000}{\ohm} = \qty{47}{\kilo\ohm}$.",
            'NC105': r"Jaune 4, violet 7, rouge deux zéros : "
                     r"$\qty{4700}{\ohm} = \qty{4,7}{\kilo\ohm}$.",
            'NC106': r"Rouge 2, violet 7, orange trois zéros : "
                     r"$\qty{27000}{\ohm} = \qty{27}{\kilo\ohm}$.",
            'NC104': r"Rouge 2, violet 7, rouge deux zéros : "
                     r"$\qty{2700}{\ohm} = \qty{2,7}{\kilo\ohm}$.",
            'NC103': r"$\qty{1,2}{\kilo\ohm} = \qty{1200}{\ohm}$ : 1 marron, "
                     r"2 rouge, puis deux zéros, donc rouge.",
            'NC102': "Vert vaut 5, donc cinq zéros : 100000.",
            'NC108': "Argent 10 %, or 5 %, marron 1 %.",
            'NC109': "Or 5 %, argent 10 %, marron 1 %.",
            'NC110': "Marron vaut 1, et sa tolérance est de 1 %.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
Sur un dessin, placez l'anneau de tolérance (or ou argent) à droite, puis lisez de gauche à droite.

[question:T2-002]
[question:T2-004]
[question:T2-012]
[question:T2-023]
[question:T2-025]
''')],
        'essentiel': [
            '0 noir, 1 marron, 2 rouge, 3 orange, 4 jaune, 5 vert, 6 bleu, '
            '7 violet, 8 gris, 9 blanc.',
            'Anneaux 1 et 2 : les chiffres. Anneau 3 : le nombre de zéros. '
            'Anneau 4 : la tolérance.',
            'Tolérance : or 5 %, argent 10 %, marron 1 %.',
        ],
    },
    'leistung': {
        'niveau': 'N', 'duree': 9,
        'objectif': 'Calculer une puissance, ou le courant consommé par un '
                    'appareil.',
        'etapes': ["Qu'est-ce que la puissance ?", 'Calculer la puissance',
                   'Trouver le courant ou la tension'],
        'couper': ['La puissance électrique dépend à la fois',
                   'Si la puissance et le courant sont connus'],
        'remplacer': [
            ["plus de chaleur est cédée à l'environnement",
             "plus il cède de chaleur à l'environnement"],
            ["Cette formule et les réarrangements ci-dessous ne doivent pas "
             "non plus nécessairement être appris par cœur, car ils font "
             "partie du formulaire disponible comme document d'aide lors de "
             "l'examen. Le calcul est là aussi possible avec la calculatrice.",
             "Retenez cette formule : les autres s'en déduisent. Pour "
             "l'utiliser, mettez la tension en volts et le courant en ampères."],
            ["par le réarrangement suivant, qui n'est toutefois pas nécessaire "
             "pour l'examen de la classe N :",
             "par le réarrangement suivant :"],
        ],
        'corriges': {
            'NA204': "Le joule et le kilowattheure mesurent une énergie, "
                     "l'ampère-heure une quantité d'électricité.",
            'NA211': r"$\qty{1}{\watt} = \qty{1000}{\milli\watt}$, donc "
                     r"$\qty{0,010}{\watt} = \qty{10}{\milli\watt}$.",
            'NA210': "« Milli » signifie un millième : il faut mille "
                     "milliwatts pour faire un watt.",
            'NB601': r"$P = U \cdot I = 13,8 \cdot 1,5 = 20,7$, soit "
                     r"$\qty{20,7}{\watt}$.",
            'NB602': r"$\qty{50}{\milli\ampere} = \qty{0,05}{\ampere}$, puis "
                     r"$P = 50 \cdot 0,05 = 2,5$, soit $\qty{2,5}{\watt}$.",
            'NB603': r"$\qty{20}{\milli\ampere} = \qty{0,02}{\ampere}$, puis "
                     r"$P = 3,2 \cdot 0,02 = 0,064$, soit "
                     r"$\qty{64}{\milli\watt}$.",
            'NB606': r"$I = \dfrac{P}{U} = \dfrac{48}{12} = 4$, soit "
                     r"$\qty{4}{\ampere}$.",
            'NB604': r"$I = \dfrac{P}{U} = \dfrac{100}{12} \approx 8,33$, soit "
                     r"$\qty{8,33}{\ampere}$.",
            'NB605': r"$I = \dfrac{P}{U} = \dfrac{3}{12} = 0,25$, soit "
                     r"$\qty{250}{\milli\ampere}$.",
        },
        'ajouter': [("S'entraîner pour l'examen français",
                     '\n[question:T6-004]\n')],
        'essentiel': [
            r'La puissance $P$ se mesure en watts ($\unit{\watt}$).',
            r'$P = U \cdot I$, donc $I = \dfrac{P}{U}$ et '
            r'$U = \dfrac{P}{I}$.',
            r'$\qty{1}{\watt} = \qty{1000}{\milli\watt}$.',
        ],
    },
    'leistung_2': {
        'niveau': 'E', 'duree': 16,
        'titre': 'Puissance dans une résistance',
        'objectif': 'Relier la puissance à la résistance, avec la tension ou '
                    'avec le courant.',
        'etapes': ['Une résistance qui chauffe', 'Trouver la tension',
                   'Trouver le courant', 'Trouver la résistance',
                   'Et en courant alternatif ?', 'Calculer une puissance',
                   'Ne pas dépasser les limites',
                   'Deux calculs plus complets'],
        'sans_separateurs': True,
        'couper': ['Pour commencer, transformons', 'Pour le courant $I$ aussi',
                   "Si l'on connaît la puissance $P$",
                   'Toutes les relations présentées',
                   'Avec les formules des étapes',
                   '[question:EB510]', '[question:EB513]'],
        'corriges_suivants': ['EB507', 'EB508', 'EB509', 'EB510', 'EB511',
                              'EB512', 'EB513', 'EB514'],
        'remplacer': [
            [r"En classe N, nous avons déjà découvert la notion de puissance "
             r"comme produit du courant et de la tension ($P = U \cdot I$). En "
             r"classe E, nous approfondissons ce sujet, notamment en nous "
             r"intéressant à la transformation de formules.",
             r"Nous avons déjà découvert la puissance comme produit de la "
             r"tension et du courant ($P = U \cdot I$). Approfondissons ce "
             r"sujet, en apprenant à transformer les formules."],
            ["<tip>\nLes formules établies figurent aussi, de façon claire, "
             "dans le [formulaire](https://50ohm.de/hm).\n</tip>", ""],
            ["Dans certaines questions d'examen, il est important de "
             "reconnaître les bonnes relations. À l'aide du formulaire, on "
             "peut toujours retrouver la solution correcte.", ""],
            ["Dans un chapitre précédent, nous avons déjà découvert comment "
             "calculer la valeur efficace à partir de la valeur de crête :",
             "Pour une tension sinusoïdale, la valeur efficace se calcule à "
             "partir de la valeur de crête :"],
            ["(démonstration plus haut)", "(formule établie à l'étape 2)"],
            ["Cela signifie qu'avec toutes les formules établies "
             "précédemment, nous pouvons maintenant aussi calculer les "
             "exercices suivants issus",
             "Avec les formules des étapes précédentes, nous pouvons "
             "maintenant résoudre des exercices issus"],
            [r"$U_\text{SS} = ", r"$U_\text{cc} = "],
        ],
        'figures': {
            '1013': "Une source de tension U alimente une résistance R. La "
                    "puissance P s'en échappe sous forme de chaleur.",
            '1014': "Onze résistances identiques montées en parallèle.",
        },
        'corriges': {
            'EB504': r"En remplaçant $I$ par $\frac{U}{R}$ dans "
                     r"$P = U \cdot I$, on trouve $U^2 = P \cdot R$.",
            'EB505': r"Les deux relations viennent de $P = I^2 \cdot R$ et de "
                     r"$P = \frac{U^2}{R}$.",
            'EB506': r"On part encore de $P = \frac{U^2}{R}$ et de "
                     r"$P = I^2 \cdot R$.",
            'EB503': "Les formules du courant continu restent valables, à "
                     "condition d'utiliser les valeurs efficaces.",
        },
        'ajouter': [("S'entraîner pour l'examen français", r'''
Tout part de deux formules : $P = U \cdot I$ et $U = R \cdot I$.

[question:T6-007]
[question:T6-005]
[question:T6-006]
[question:T6-030]
''')],
        'essentiel': [
            r'$P = \dfrac{U^2}{R}$ et $P = I^2 \cdot R$.',
            r'$U = \sqrt{P \cdot R}$ et $I = \sqrt{\dfrac{P}{R}}$.',
            r'Si la tension double, la puissance est multipliée par quatre.',
            r'En alternatif, on calcule avec les valeurs efficaces : '
            r'$U_\text{eff} = \dfrac{\hat{U}}{\sqrt{2}}$.',
        ],
    },
    'ladung_energie': {
        'niveau': 'A', 'duree': 9,
        'objectif': "Calculer l'énergie consommée par un appareil ou stockée "
                    'dans une batterie.',
        'etapes': ['La charge électrique', "L'énergie",
                   'Joules et wattheures'],
        'couper': ['En pratique, on utilise le plus souvent le joule'],
        'corriges_suivants': ['AB503'],
        'remplacer': [
            ["Tu as sûrement déjà lu", "Vous avez sûrement déjà lu"],
            [r" = \qty{1}{\newton\meter} = "
             r"\qty{1}{\kilogram\cdot\meter\squared\per\second\squared}$", "$"],
            ["Les deux questions d'examen suivantes considèrent exactement ce "
             "scénario.", "Les deux questions suivantes portent sur ce "
                          "calcul."],
            [r"Voici encore une autre formulation de la question : quelle "
             r"quantité d'énergie est convertie en chaleur en une heure dans "
             r"une résistance (résistance $R=\qty{100}{\ohm}$) à laquelle une "
             r"tension de $U=\qty{10}{\volt}$ est appliquée ?",
             r"Avec $U=\qty{10}{\volt}$ et $R=\qty{100}{\ohm}$, la puissance "
             r"est de $\qty{1}{\watt}$. En une heure :"],
            ["\n[question:AB502]",
             "\nUne heure compte 3600 secondes, donc $\\qty{1}{\\watt\\hour} = "
             "\\qty{3600}{\\joule}$.\n\n[question:AB502]"],
        ],
        'corriges': {
            'AA102': r"Un courant de $\qty{1}{\ampere}$ pendant une seconde "
                     r"transporte un ampère-seconde, c'est-à-dire un coulomb.",
            'AA103': "Le watt mesure une puissance. L'énergie est une "
                     "puissance multipliée par un temps.",
            'AB502': r"$P = 230 \cdot 0,63 \approx 145$, soit environ "
                     r"$\qty{145}{\watt}$. En 7 heures : "
                     r"$145 \cdot 7 \approx 1015$, soit environ "
                     r"$\qty{1,01}{\kilo\watt\hour}$.",
        },
        'ajouter': [("S'entraîner pour l'examen français", r'''
Pour trouver des *joules*, comptez le temps en secondes. Pour trouver des *wattheures*, comptez-le en heures.

[question:T6-008]
[question:T6-010]
[question:T6-009]
''')],
        'essentiel': [
            r'Charge : $Q = I \cdot t$, en coulombs ou en ampères-heures.',
            r'Énergie : $W = P \cdot t$ et $W = U \cdot Q$, en joules ou en '
            r'wattheures.',
            r'$\qty{1}{\watt\hour} = \qty{3600}{\joule}$.',
        ],
    },
    'zehnerpotenzen': {
        'niveau': 'E', 'duree': 10,
        'objectif': 'Passer des préfixes (pico, milli, méga…) aux puissances '
                    'de dix, et inversement.',
        'etapes': ['Les préfixes', 'Écrire avec des puissances de dix',
                   'À la calculatrice', 'À vous'],
        'partout': [["ta calculatrice", "votre calculatrice"]],
        'remplacer': [
            ["3.5 → Exp → 6", "*3.5*, puis *Exp*, puis *6*"],
            ["Outre les unités hertz et mètre, que nous connaissons déjà, il "
             "existe encore beaucoup d'autres unités physiques que nous "
             "aborderons dans la suite du cours. En font partie, par exemple, "
             "la tension électrique, mesurée en volts ($\\unit{\\volt}$), le "
             "courant électrique en ampères ($\\unit{\\ampere}$), la puissance "
             "en watts ($\\unit{\\watt}$), la résistance électrique en ohms "
             "($\\unit{\\ohm}$), et d'autres encore.", ""],
            ["Pour comprendre ce qui suit, il n'est pas encore nécessaire de "
             "connaître ces unités en détail. L'important, pour l'instant, est "
             "seulement de comprendre la signification et l'emploi des "
             "préfixes d'unités.",
             "Ces préfixes s'emploient avec toutes les unités : volt, ampère, "
             "ohm, watt, hertz…"],
            ["figurent, là encore, dans le tableau "
             "[ref:e_einheitenvorzeichen].",
             "figurent dans le tableau de l'étape précédente."],
            ["ont été entourés en rouge", "sont en rouge"],
            ["des touches comme *ENG*, *<ENG* ou *ENG>* décalent la virgule ou "
             "ajoutent des zéros à la fin, tout en adaptant",
             "la touche *ENG* décale la virgule en adaptant"],
            ["Tu trouveras ci-dessous plusieurs questions d'examen que tu peux "
             "résoudre à l'aide de votre calculatrice. Saisis pour cela le "
             "nombre indiqué dans l'énoncé — fais attention le cas échéant aux "
             "préfixes d'unités et utilise le mode exponentiel. Avec la touche "
             "ENG, tu peux faire effectuer la conversion automatiquement.\n\n"
             "Avec un peu d'entraînement, ces exercices se résolvent bien sûr "
             "aussi de tête.",
             "Entraînez-vous d'abord de tête, puis vérifiez à la "
             "calculatrice. La touche ENG fait la conversion "
             "automatiquement."],
        ],
        'figures': {
            '172': "Une application de calculatrice affiche 0,007, puis "
                   "7/1000, puis 7 fois 10 puissance moins 3. Les touches ENG, "
                   "S/D et Exp sont en rouge.",
        },
        'corriges': {
            'EA110': r"La virgule recule de six rangs : $4200000 = 4,2 \cdot "
                     r"10^6$.",
            'EA109': r"$\qty{0,042}{\ampere} = \qty{42}{\milli\ampere}$, et "
                     r"« milli » vaut $10^{-3}$.",
            'EA108': r"$\qty{0,00042}{\ampere} = \qty{420}{\micro\ampere}$, et "
                     r"« micro » vaut $10^{-6}$.",
            'EA116': "Il faut 1000 kHz pour faire 1 MHz : on divise par 1000.",
            'EA114': r"$5 \cdot 10^{-1} = 0,5$, et $\qty{0,5}{\watt} = "
                     r"\qty{500}{\milli\watt}$. Un exposant négatif donne un "
                     r"petit nombre, pas un nombre négatif.",
            'EA111': r"$\qty{0,01}{\milli\volt} = \qty{10}{\micro\volt}$, et "
                     r"« micro » vaut $10^{-6}$.",
            'EA112': r"$\qty{0,002}{\mega\ohm} = \qty{2}{\kilo\ohm}$, et "
                     r"« kilo » vaut $10^3$.",
            'EA115': r"$\qty{1}{\micro\farad} = \qty{1000}{\nano\farad}$ : on "
                     r"multiplie par 1000.",
            'EA113': r"$2 \cdot 10^{-7} = 0,2 \cdot 10^{-6}$, et « micro » "
                     r"vaut $10^{-6}$.",
        },
        'essentiel': [
            r'Grands nombres : kilo $10^3$, méga $10^6$, giga $10^9$.',
            r'Petits nombres : milli $10^{-3}$, micro $10^{-6}$, nano '
            r'$10^{-9}$, pico $10^{-12}$.',
            'D\'un préfixe au suivant, on multiplie ou on divise par 1000.',
        ],
    },
    'reihe_parallel_widerstand': {
        'niveau': 'E', 'duree': 16,
        'titre': 'Résistances en série et en parallèle',
        'objectif': 'Calculer la résistance équivalente de plusieurs '
                    'résistances en série ou en parallèle.',
        'etapes': ['En série', 'En parallèle', 'Les formules à retenir',
                   'Premiers calculs', 'Série et parallèle ensemble',
                   'Et la puissance ?'],
        'couper': ['Pour les considérations de puissance'],
        'partout': [[r'R_{\mathrm{ges}}', r'R_{\mathrm{tot}}']],
        'remplacer': [
            ["Le tout fonctionne aussi avec plus de deux résistances, comme "
             "indiqué dans le formulaire :",
             "Le tout fonctionne aussi avec plus de deux résistances :"],
            ["\n$U_1 = R_1 \\cdot I$ et  $U_2 = R_2 \\cdot I$. \nLa tension",
             "\n$U_1 = R_1 \\cdot I$ et  $U_2 = R_2 \\cdot I$.\n\nLa tension"],
            ["$I_2 = \\frac{U}{R_2}$\n\n.\n", "$I_2 = \\frac{U}{R_2}$.\n"],
            [" (cf. formulaire)", ""],
        ],
        'figures': {
            '819': "Deux résistances R1 et R2 en série, parcourues par le "
                   "courant I. La tension totale Ug se partage entre U1 et U2.",
            '945': "Deux résistances R1 et R2 en parallèle, soumises à la même "
                   "tension U et parcourues par les courants I1 et I2.",
            '305': "La résistance R1 en série avec R2 et R3 montées en "
                   "parallèle.",
        },
        'corriges': {
            'ED104': r"$\dfrac{100 \cdot 400}{100 + 400} = "
                     r"\dfrac{40000}{500} = 80$, soit $\qty{80}{\ohm}$.",
            'ED105': r"$\dfrac{50 \cdot 200}{50 + 200} = "
                     r"\dfrac{10000}{250} = 40$, soit $\qty{40}{\ohm}$.",
            'ED106': r"Trois résistances égales en parallèle donnent le tiers "
                     r"de chacune. Chacune vaut donc $3 \cdot "
                     r"\qty{1,7}{\kilo\ohm} = \qty{5,1}{\kilo\ohm}$.",
            'ED111': r"$R_2$ et $R_3$ sont égales : en parallèle, elles "
                     r"donnent $\qty{1}{\kilo\ohm}$. Avec $R_1$ en série : "
                     r"$\qty{2}{\kilo\ohm}$.",
            'ED110': r"$R_2$ et $R_3$ sont égales : en parallèle, elles "
                     r"donnent $\qty{500}{\ohm}$. Avec $R_1$ en série : "
                     r"$\qty{1}{\kilo\ohm}$.",
            'ED112': r"En kilo-ohms, $\dfrac{3 \cdot 1,5}{3 + 1,5} = 1$. Avec "
                     r"$R_1$ en série : $\qty{2}{\kilo\ohm}$.",
            'ED113': r"En kilo-ohms, $\dfrac{1}{10} + \dfrac{1}{2,5} + "
                     r"\dfrac{1}{0,5} = 2,5$. Le groupe vaut donc "
                     r"$\dfrac{1}{2,5} = 0,4$, soit $\qty{400}{\ohm}$. Avec "
                     r"$R_4$ en série : $\qty{1}{\kilo\ohm}$.",
            'ED108': r"$R_1$ et $R_2$ en série donnent $\qty{1}{\kilo\ohm}$, "
                     r"en parallèle avec $\qty{1}{\kilo\ohm}$ : la moitié, "
                     r"$\qty{500}{\ohm}$.",
            'ED109': r"$R_1$ et $R_2$ en série donnent $\qty{2}{\kilo\ohm}$, "
                     r"en parallèle avec $\qty{2}{\kilo\ohm}$ : la moitié, "
                     r"$\qty{1}{\kilo\ohm}$.",
            'ED107': "Les trois résistances sont identiques et se partagent la "
                     "puissance à égalité dans les deux montages : trois fois "
                     "1 W.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
[question:T7-002]
[question:T7-003]
[question:T7-004]
[question:T7-005]
[question:T7-006]
[question:T7-009]
[question:T7-024]
''')],
        'essentiel': [
            "En série : même courant, et les résistances s'ajoutent, "
            '$R = R_1 + R_2$.',
            r'En parallèle : même tension, et '
            r'$R = \dfrac{R_1 \cdot R_2}{R_1 + R_2}$ pour deux résistances.',
            'Des résistances identiques en parallèle : la valeur de l\'une '
            'divisée par leur nombre.',
            'En parallèle, le résultat est toujours plus petit que la plus '
            'petite résistance.',
        ],
    },
    'reihe_parallel_widerstandsnetz_1': {
        'niveau': 'E', 'duree': 10,
        'titre': 'Simplifier un montage',
        'objectif': 'Réduire pas à pas un montage à une seule résistance.',
        'etapes': ['Simplifier pas à pas', 'À vous'],
        'couper': ['[question:ED116]'],
        'corriges_suivants': ['ED115'],
        'remplacer': [
            ["Résolvons à titre d'exemple le premier exercice d'examen de la "
             "figure [ref:e_widerstandsnetzwerk_schritt0].",
             "Reprenons le montage de départ, à l'étape 0."],
            [", comme le montrent les figures "
             "[ref:e_widerstandsnetzwerk_schritt2] et "
             "[ref:e_widerstandsnetzwerk_schritt3].", "."],
        ],
        'figures': {
            '1141': "Le montage de départ, avec ses huit résistances de 100, "
                    "150 et 200 ohms.",
            '816': "Les branches de deux résistances de 100 ohms en série sont "
                   "devenues des résistances de 200 ohms.",
            '817': "Les deux groupes en parallèle sont devenus deux "
                   "résistances de 100 ohms, en série avec 200 et 150 ohms.",
            '818': "Une seule résistance de 550 ohms.",
        },
        'corriges': {
            'ED116': r"Même méthode : chaque groupe en parallèle vaut "
                     r"$\qty{200}{\ohm}$. Total : "
                     r"$400 + 200 + 200 + 150 = 950$, soit $\qty{950}{\ohm}$.",
            'ED114': r"Même méthode : chaque groupe en parallèle vaut "
                     r"$\qty{50}{\ohm}$. Total : "
                     r"$100 + 50 + 50 + 50 = 250$, soit $\qty{250}{\ohm}$.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
[question:T7-010]
[question:T7-011]
[question:T7-012]
[question:T7-013]
[question:T7-029]
''')],
        'essentiel': [
            'Repérer un groupe simple, en série ou en parallèle, et le '
            'remplacer par une seule résistance.',
            'Redessiner le montage après chaque étape.',
            'Recommencer jusqu\'à ce qu\'il reste une seule résistance.',
        ],
    },
    'reihe_parallel_widerstandsnetz_2': {
        'niveau': 'A', 'duree': 14,
        'titre': 'Courants et tensions dans un montage',
        'objectif': 'Trouver une tension, un courant ou une puissance dans un '
                    'montage de plusieurs résistances.',
        'etapes': ['Calculer par étapes', 'Avec une résistance variable',
                   'Quatre résistances'],
        'sans_separateurs': True,
        'couper': ['Dans le circuit de résistances suivant',
                   'Nous examinons maintenant un circuit'],
        'corriges_suivants': ['AD109', 'AD110'],
        'partout': [["<tip>\n", ""], ["</tip>", ""]],
        'remplacer': [
            ["Dans la classe E, nous avons déjà analysé des réseaux de "
             "résistances. La plupart des exercices se laissaient encore "
             "résoudre assez facilement de tête. Dans la classe A, ce sujet est "
             "maintenant approfondi. Les exercices suivants",
             "Nous avons déjà analysé des réseaux de résistances. La plupart "
             "des exercices se résolvaient encore de tête. Les exercices "
             "suivants"],
            ["$R_1 || R_2 = ", "pour $R_1$ et $R_3$, $"],
            ["$R_3 || R_4 = ", "pour $R_2$ et $R_4$, $"],
            ["Nous avons deux montages en parallèle avec des résistances "
             "égales, qui ont été montés en série.",
             "Le fil du milieu relie les deux branches : $R_1$ et $R_3$, "
             "égales, sont en parallèle, de même que $R_2$ et $R_4$. Ces deux "
             "groupes sont en série."],
        ],
        'corriges': {
            'AD106': r"Aux bornes de $R_3$ : $U_3 = \qty{10}{\kilo\ohm} \cdot "
                     r"\qty{1}{\milli\ampere} = \qty{10}{\volt}$. $R_2$, en "
                     r"parallèle et de même valeur, prend aussi "
                     r"$\qty{1}{\milli\ampere}$. $R_1$ est donc traversée par "
                     r"$\qty{2}{\milli\ampere}$ et porte $\qty{20}{\volt}$. "
                     r"Total : $\qty{30}{\volt}$.",
            'AD107': r"$R_2$ et $R_3$ en parallèle valent "
                     r"$\qty{5}{\kilo\ohm}$, le total $\qty{15}{\kilo\ohm}$. "
                     r"Le courant total est de $\qty{1}{\milli\ampere}$ et se "
                     r"partage en deux.",
            'AD108': r"Comme dans la question précédente, $R_2$ est traversée "
                     r"par $\qty{0,5}{\milli\ampere}$. La tension y est de "
                     r"$\qty{5}{\volt}$, donc "
                     r"$P = 5 \cdot 0,0005 = 0,0025$, soit "
                     r"$\qty{2,5}{\milli\watt}$.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
La méthode est toujours la même : résistance totale, puis courant total, puis tension de chaque groupe.

[question:T7-014]
[question:T7-015]
[question:T7-016]
[question:T7-001]
[question:T7-017]
''')],
        'essentiel': [
            'D\'abord la résistance totale, puis le courant total avec la loi '
            'd\'Ohm.',
            'Ensuite la tension de chaque groupe, et enfin le courant de '
            'chaque branche.',
            'Avec une résistance variable, calculer les deux cas extrêmes.',
        ],
    },
    'spannungsteiler_1': {
        'niveau': 'E', 'duree': 11,
        'titre': 'Le diviseur de tension',
        'objectif': 'Calculer comment une tension se partage entre deux '
                    'résistances en série.',
        'etapes': ['Partager une tension', 'Des exemples résolus'],
        'couper': ['Dans les questions suivantes, le terme'],
        'corriges_suivants': ['ED101', 'ED102', 'ED103'],
        'remplacer': [
            ["En classe E, nous considérons d'abord", "Nous considérons d'abord"],
            [" Nous examinerons cela de plus près dans le chapitre sur les "
             "amplificateurs.", ""],
            [", que nous trouvons dans le formulaire :", " :"],
            ["Des questions à ce sujet suivront en classe A.",
             "C'est le sujet de la leçon suivante."],
            ["Pour cette question, la relation est inverse de celle de la "
             "question ED 101.",
             "La relation est l'inverse de celle de la question précédente."],
            ["avec la formule du formulaire :", "avec la formule :"],
        ],
        'figures': {
            '819': "Deux résistances R1 et R2 en série. La tension totale Ug "
                   "se partage entre U1 et U2.",
        },
        'ajouter': [("S'entraîner pour l'examen français", '''
[question:T7-018]
[question:T7-019]
[question:T7-022]
[question:T7-026]
''')],
        'essentiel': [
            'En série, la plus grande résistance reçoit la plus grande '
            'tension.',
            r'$U_2 = U_g \cdot \dfrac{R_2}{R_1 + R_2}$',
            'Cette formule ne vaut que si rien d\'autre n\'est branché sur '
            '$R_2$.',
        ],
    },
    'spannungsteiler_2': {
        'niveau': 'A', 'duree': 11,
        'titre': 'Le diviseur de tension en charge',
        'objectif': 'Prévoir ce qui change quand on branche un appareil sur un '
                    'diviseur de tension.',
        'etapes': ['Brancher une charge', 'Sans la charge', 'Avec la charge',
                   'Ce qu\'il faut en retenir', 'Calculer la tension'],
        'couper': ['Dans le cas non chargé, la résistance vaut',
                   'Dans le cas chargé, la résistance',
                   'En résumé : quand on charge',
                   'Dans la question suivante, nous devons combiner'],
        'partout': [[r'U_\mathrm{tot}', r'U_\mathrm{B}']],
        'remplacer': [
            ["Dans la classe E, nous avons déjà fait connaissance avec le "
             "diviseur de tension *non chargé*. Dans la classe A, nous nous "
             "occupons du diviseur",
             "Nous connaissons déjà le diviseur de tension *non chargé*. "
             "Voyons maintenant le diviseur"],
            ["quand la résistance de charge $R_\\mathrm{L}$ devient de plus "
             "basse impédance",
             "quand la résistance de charge $R_\\mathrm{L}$ diminue"],
            ["Comme les ${32}{\\milli\\watt}$",
             "Comme les $\\qty{32}{\\milli\\watt}$"],
        ],
        'figures': {
            '199': "Deux résistances R1 et R2 en série sous la tension UB. La "
                   "résistance de charge RL est branchée en parallèle avec R2.",
        },
        'corriges': {
            'AD115': r"Avec la charge, la résistance totale diminue. Le "
                     r"courant $I_1$ augmente, et $R_1$, qu'il traverse, "
                     r"chauffe davantage.",
            'AD114': r"$R_2$ et $R_\mathrm{L}$ en parallèle donnent environ "
                     r"$\qty{1,73}{\kilo\ohm}$. Puis "
                     r"$U_2 = 12 \cdot \dfrac{1,73}{10 + 1,73} \approx 1,8$, "
                     r"soit $\qty{1,8}{\volt}$.",
        },
        'ajouter': [("S'entraîner pour l'examen français",
                     '\n[question:T7-020]\n')],
        'essentiel': [
            'La charge se met en parallèle avec $R_2$ : la résistance du bas '
            'diminue.',
            'La tension de sortie $U_2$ baisse et le courant $I_1$ augmente.',
            'Calculer d\'abord $R_2$ et la charge en parallèle, puis appliquer '
            'la formule du diviseur.',
        ],
    },
    'brueckenschaltung': {
        'niveau': 'A', 'duree': 10,
        'titre': 'Le montage en pont',
        'objectif': "Reconnaître un pont équilibré et calculer la tension d'un "
                    'pont qui ne l\'est pas.',
        'etapes': ['Deux diviseurs côte à côte', 'Mesurer une résistance',
                   'À vous'],
        'couper': ['Le pont de Wheatstone convient', '[question:AD111]'],
        'corriges_suivants': ['AD113'],
        'remplacer': [
            ["dans l'approfondissement ci-contre", "ci-dessous"],
            ["Il y a ici un multiplicateur pouvant prendre les valeurs "
             "0,1/1/10/100.", "Il y a ici un multiplicateur, de 0,1 à 1000."],
            ["\nLa figure [ref:a_pontavi_schaltung] montre le schéma simplifié "
             "de cet appareil de mesure. La résistance",
             "\nLa résistance"],
            ["à l'emplacement $X$", "aux bornes de l'appareil"],
            ["\n[picture:1076:a_pontavi_schaltung:Schéma du pont de mesure de "
             "résistance (Pontavi)]\n", "\n"],
        ],
        'figures': {
            '343': "Un générateur alimente deux branches : R1 et R2 à gauche, "
                   "R3 et R4 à droite. Un appareil de mesure relie leurs "
                   "milieux A et B.",
            '286': "Photo d'un ancien pont de mesure Pontavi, avec son cadran "
                   "et son grand bouton gradué.",
        },
        'corriges': {
            'AD111': r"Les deux diviseurs doivent partager la tension de la "
                     r"même façon : le rapport haut sur bas est le même des "
                     r"deux côtés.",
            'AD112': r"Les quatre résistances sont égales : A et B sont tous "
                     r"deux à $\qty{5}{\volt}$. La différence est nulle.",
        },
        'essentiel': [
            'Un pont est fait de deux diviseurs de tension en parallèle.',
            r'Pont équilibré : $\dfrac{R_1}{R_2} = \dfrac{R_3}{R_4}$, et la '
            r'tension entre A et B est nulle.',
            'Pont non équilibré : calculer la tension en A, puis en B, et '
            'faire la différence.',
        ],
    },
    'spannungsquelle': {
        'niveau': 'E', 'duree': 6,
        'titre': 'Les sources de tension',
        'objectif': "Savoir ce qu'est une bonne source de tension et "
                    'reconnaître les fils du secteur.',
        'etapes': ['Une tension qui ne bouge pas', 'Les fils du secteur'],
        'remplacer': [
            ["est représenté sur la figure [ref:e_vsource]",
             "est représenté sur la première figure"],
            ["comme le montre la figure [ref:e_vsource_schematic]",
             "comme le montre la seconde figure"],
            ["Comme nous l'avons déjà vu en classe N avec l'exemple de la fiche "
             "à contact de protection, nous avons en tension alternative le "
             "conducteur", "On y trouve le conducteur"],
            [", par exemple NYM-J $3 \\times "
             "\\qty{1,5}{\\milli\\meter\\squared}$,", ","],
            ["<indepth>\nLe Verband der Elektrotechnik Elektronik und "
             "Informationstechnik e. V. (VDE) est notamment l'éditeur de "
             "normes en électrotechnique. La norme DIN VDE 0293-308 fixe le "
             "repérage des conducteurs. \n</indepth>",
             "<france>\nLe vert/jaune est réservé à la protection et le bleu "
             "au neutre. La phase peut avoir une autre couleur que le marron, "
             "souvent le rouge ou le noir.\n</france>"],
            ["Dans les chapitres suivants, nous découvrirons encore quelques "
             "autres éléments de l'alimentation en tension.", ""],
        ],
        'figures': {
            '824': "Symbole d'une source de tension : un cercle traversé par "
                   "le fil.",
            '1018': "Source de tension réelle : une source idéale Uq en série "
                    "avec la résistance interne Ri, reliée à la charge RL.",
            '791': "Un câble à trois conducteurs : marron pour la phase L, bleu "
                   "pour le neutre N, vert et jaune pour la protection PE.",
        },
        'corriges': {
            'ED301': "La tension doit rester la même, que l'appareil branché "
                     "consomme peu ou beaucoup.",
            'EK205': "Attention à l'ordre demandé : protection (vert/jaune), "
                     "phase (marron), neutre (bleu).",
        },
        'essentiel': [
            'Une bonne source garde une tension constante : sa résistance '
            'interne est très petite.',
            'Protection : vert/jaune. Neutre : bleu. Phase : marron, rouge ou '
            'noir.',
        ],
    },
    'innenwiderstand': {
        'niveau': 'A', 'duree': 17,
        'titre': 'La résistance interne',
        'objectif': 'Calculer la résistance interne d\'une source et choisir '
                    'la bonne adaptation.',
        'etapes': ['La source de courant', 'La source de tension',
                   'Calculer la résistance interne', 'Tension ou courant ?',
                   "L'adaptation en puissance", 'Pourquoi 50 ohms ?'],
        'couper': ["La résistance interne n'est pas mesurable",
                   'Récapitulons :', '<indepth>\nLa valeur de $\\qty{50}'],
        'remplacer': [
            ["En classe E, nous avons déjà fait connaissance avec les sources "
             "de tension. Nous allons d'abord nous occuper de la source de "
             "courant, avant d'examiner",
             "Nous connaissons déjà la source de tension. Voyons d'abord la "
             "source de courant, avant d'examiner"],
            ["\n[photo:298:a_Strombegrenzung:Alimentation de laboratoire avec "
             "limitation de courant réglée sur $\\qty{500}{\\milli\\ampere}$]\n",
             "\n"],
            ["constant -- en cas", "constant : en cas"],
            ["\n[picture:1018:a_vsource_schematic:Schéma équivalent d'une "
             "source de tension]\n", "\n"],
            ["\n[question:AB201]",
             "\n[picture:1018:a_vsource_schematic:Schéma équivalent d'une "
             "source de tension]\n\n[question:AB201]"],
            [" (cf. recueil de formules)", ""],
            ["U_q~-~U_L", "U_q - U_L"],
            ["I_L~-~\\qty", "I_L - \\qty"],
            ["Fort de ces connaissances, nous pouvons répondre aux questions "
             "d'examen suivantes :",
             "Nous pouvons maintenant répondre aux questions suivantes :"],
            ["Cas idéal : $\\qty{\\infty}{\\ohm}$ ;",
             "Cas idéal : une résistance infinie ;"],
            ["\n[picture:937:a_Leistungsanpassung:Puissance de sortie optimale "
             "pour une résistance de charge de $\\qty{50}{\\ohm}$ avec une "
             "résistance interne de $\\qty{50}{\\ohm}$. Le tracé n'est pas "
             "logarithmique.]", ""],
            ["Tu sais maintenant aussi pourquoi notre plateforme s'appelle "
             "50ohm.de : nous voulons t'aider à maîtriser les questions "
             "d'examen et donc à atteindre la puissance optimale à l'examen 🤓",
             ""],
        ],
        'figures': {
            '1058': "Source de courant réelle : une source idéale Iq en "
                    "parallèle avec la résistance interne Ri, reliée à la "
                    "charge RL.",
            '1018': "Source de tension réelle : une source idéale Uq en série "
                    "avec la résistance interne Ri, reliée à la charge RL.",
            '1077': "Courbe en cloche : la puissance dans la charge est "
                    "maximale quand le rapport RL sur Ri vaut 1.",
            '292': "Photo de la face avant d'un générateur de signaux. La "
                   "sortie porte l'indication 50 ohms.",
            '1078': "Deux courbes selon l'impédance du câble : la puissance "
                    "est maximale vers 30 ohms, l'atténuation minimale vers "
                    "77 ohms.",
        },
        'corriges': {
            'AB201': "Courant constant : résistance interne très grande. "
                     "Tension constante : résistance interne très petite.",
            'AB205': r"Courant : $\dfrac{4,8}{1,2} = 4$, soit "
                     r"$\qty{4}{\ampere}$. La tension baisse de "
                     r"$\qty{0,2}{\volt}$ : $R_i = \dfrac{0,2}{4} = 0,05$, "
                     r"soit $\qty{0,05}{\ohm}$.",
            'AB206': r"$R_i = \dfrac{13,5 - 12,4}{0,9} = \dfrac{1,1}{0,9} "
                     r"\approx 1,22$, soit $\qty{1,22}{\ohm}$.",
            'AB207': r"$R_i = \dfrac{13,5 - 13}{2} = 0,25$, soit "
                     r"$\qty{0,25}{\ohm}$.",
            'AB208': r"$R_i = \dfrac{13,8 - 13,6}{20} = 0,01$, soit "
                     r"$\qty{10}{\milli\ohm}$.",
            'AB203': r"Pour garder la tension, la résistance interne doit être "
                     r"négligeable devant la charge.",
            'AB204': r"Pour garder le courant, la charge doit être négligeable "
                     r"devant la résistance interne.",
            'AG401': r"La puissance est maximale quand la charge est égale à "
                     r"l'impédance de la source.",
            'AB202': r"Adaptation en puissance : les deux résistances sont "
                     r"égales.",
        },
        'essentiel': [
            r'$R_i = \dfrac{\Delta U}{\Delta I}$ : la baisse de tension '
            r'divisée par le courant.',
            'Source de tension : résistance interne très petite. Source de '
            'courant : très grande.',
            r'Puissance maximale dans la charge : $R_L = R_i$, avec un '
            r'rendement de 50 %.',
        ],
    },
    'sinusschwingung': {
        'niveau': 'N', 'duree': 6,
        'titre': 'La tension alternative',
        'objectif': 'Distinguer tension continue et tension alternative, et '
                    'reconnaître les formes de signaux.',
        'etapes': ['Une tension qui change de sens', 'Les formes de signaux'],
        'remplacer': [
            ["Nous l'avons appris : les oscillations électriques sont des "
             "tensions alternatives qui prennent tour à tour une polarité "
             "positive et négative.",
             "Une pile garde toujours le même pôle plus et le même pôle moins : "
             "elle fournit une *tension continue*. Il existe aussi des sources "
             "de tension dont les pôles oscillent en permanence entre tension "
             "positive et négative, par exemple les centrales du réseau "
             "électrique public. La prise domestique fournit donc une *tension "
             "alternative*.\n\n"
             "Les oscillations électriques sont des tensions alternatives qui "
             "prennent tour à tour une polarité positive et négative."],
        ],
        'figures': {
            '725': "Tension du secteur au cours du temps : une sinusoïde entre "
                   "plus et moins 325 volts, qui se répète toutes les 0,02 "
                   "seconde. La valeur efficace de 230 volts est en pointillés.",
            '505': "Signal rectangulaire : la tension saute d'une valeur "
                   "positive à une valeur négative.",
            '504': "Signal triangulaire : la tension monte puis descend en "
                   "ligne droite.",
            '506': "Signal en dents de scie : la tension monte en ligne droite "
                   "puis retombe d'un coup.",
        },
        'corriges': {
            'NB401': 'La sinusoïde se reconnaît à son tracé arrondi en forme de '
                     'vague, qui passe en douceur du positif au négatif.',
        },
        'essentiel': [
            'Tension continue : les pôles plus et moins ne changent pas.',
            'Tension alternative : la polarité s\'inverse sans arrêt.',
            'Formes courantes : sinusoïdale, rectangulaire (ou carrée), '
            'triangulaire, en dents de scie.',
        ],
    },
    'frequenz': {
        'niveau': 'N', 'duree': 8,
        'titre': 'La fréquence',
        'objectif': 'Comprendre le hertz et passer du hertz au mégahertz.',
        'etapes': ['Compter les oscillations', 'Les grandes fréquences',
                   "L'oscillateur", 'Mesurer une fréquence'],
        'remplacer': [
            [r'$$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$$',
             r'$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$'],
            [r'« $\unit{\mega\,}$ »', '« M »'],
            [r"Dans la classe d'entrée N du radioamateurisme, on peut par "
             r"exemple utiliser les fréquences de $\num{28}$ à "
             r"$\qty{29,7}{\mega\hertz}$, de $\num{144}$ à "
             r"$\qty{146}{\mega\hertz}$ ainsi que de $\qty{430}{\mega\hertz}$ à "
             r"$\qty{440}{\mega\hertz}$. Les classes E et A ajoutent d'autres "
             r"bandes de fréquences.", ''],
            ['[question:VD723]\n', ''],
        ],
        'figures': {
            '150': "Fréquencemètre de table dont l'afficheur vert indique "
                   "029.6000, soit 29,6 mégahertz.",
        },
        'corriges': {
            'NA206': 'Un hertz correspond à une oscillation par seconde.',
            'NA207': 'Compter des oscillations par seconde revient à diviser '
                     'par un temps.',
            'NA212': '« Méga » vaut un million : 144 000 000 Hz = 144 MHz.',
            'ND201': "Le mot vient du latin « oscillare », se balancer : "
                     "l'oscillateur produit une oscillation électrique.",
            'NI301': 'Il compte les oscillations pendant un temps connu et '
                     'affiche le résultat en hertz.',
        },
        'essentiel': [
            'La fréquence est le nombre d\'oscillations par seconde. Elle se '
            'mesure en hertz (Hz).',
            '1 kHz = 1000 Hz, 1 MHz = 1000 kHz, 1 GHz = 1000 MHz.',
            'L\'oscillateur produit les oscillations, le fréquencemètre mesure '
            'leur fréquence.',
        ],
    },
    'amplitude_periode': {
        'niveau': 'N', 'duree': 9,
        'titre': 'Amplitude et période',
        'objectif': 'Lire l\'amplitude et la période d\'un signal, et passer de '
                    'la période à la fréquence.',
        'etapes': ["L'amplitude", 'La période'],
        'remplacer': [
            ['[include:applet_sinus_amplitude_und_periode]\n', ''],
        ],
        'figures': {
            '726': "Sinusoïde. L'amplitude est la distance entre la ligne du "
                   "zéro et le sommet de la courbe.",
            '727': "Sinusoïde. Les alternances positives, au-dessus de zéro, "
                   "sont en rouge. Les négatives, en dessous, sont en bleu.",
            '728': "Sinusoïde. Une période couvre une alternance positive et "
                   "l'alternance négative qui la suit.",
        },
        'corriges': {
            'NB404': "Le repère va de la ligne du zéro au point le plus haut : "
                     "c'est l'amplitude.",
            'NB405': "Le repère couvre une oscillation complète sur l'axe du "
                     "temps : c'est la période.",
            'NA213': 'Une période par seconde donne 1 Hz : 145 000 000 périodes '
                     'par seconde donnent 145 MHz.',
        },
        'ajouter': [('De la période à la fréquence', r"""
Plus une période est courte, plus il y en a dans une seconde. La fréquence $f$ est donc l'inverse de la période $T$ :

$f = \dfrac{1}{T}$

De la même façon, la période est l'inverse de la fréquence :

$T = \dfrac{1}{f}$

Sur le réseau électrique, la fréquence est de $\qty{50}{\hertz}$. La période vaut donc :

$T = \dfrac{1}{50} = \qty{0,02}{\second} = \qty{20}{\milli\second}$

<tip>
Deux repères évitent bien des erreurs : une période de 1 ms donne 1 kHz, et une période de 1 µs donne 1 MHz.
</tip>
"""), ("S'entraîner pour l'examen français", """
[question:T4-007]
[question:T4-008]
[question:T4-009]
[question:T4-001]
[question:T4-013]
[question:T4-014]
""")],
        'essentiel': [
            'L\'amplitude va de la ligne du zéro au sommet.',
            'La période est la durée d\'une oscillation complète.',
            r'$f = \dfrac{1}{T}$ et $T = \dfrac{1}{f}$',
        ],
    },
    'spitze_effektiv_wert': {
        'niveau': 'E', 'duree': 14,
        'titre': 'Valeur de crête et valeur efficace',
        'objectif': 'Passer de la valeur de crête à la valeur efficace, et '
                    'inversement.',
        'etapes': ['Trois valeurs à connaître', 'La valeur de crête',
                   'La valeur efficace', 'Retour sur la puissance'],
        'remplacer': [
            ["correspond à l'amplitude, que nous avons déjà découverte en "
             "classe N (cf. figure [ref:e_wechselspannung_kenngroessen])",
             "correspond à l'amplitude, que nous avons déjà découverte"],
            [" (voir figure [ref:e_wechselspannung_kenngroessen])", ""],
            [r"$U_{eff} = \frac{\hat{U}}{\sqrt{2}}$ ou $\hat{U} = U_{eff} "
             r"\cdot \sqrt{2}$",
             r"$U_\text{eff} = \frac{\hat{U}}{\sqrt{2}}$" "\n\nou\n\n"
             r"$\hat{U} = U_\text{eff} \cdot \sqrt{2}$"],
            [r"$U_\text{SS} = 2\cdot \hat{U}$.",
             r"$U_\text{SS} = 2\cdot \hat{U}$" "\n\n<france>\nLa valeur crête à "
             "crête se note souvent $U_\\text{CC}$ en français. La notation "
             "$U_\\text{SS}$ des figures vient de l'allemand.\n</france>"],
            [r"$\hat{U} = \qty{230}{\volt} \cdot \sqrt{2} \approx "
             r"\qty{325}{\volt}$.",
             r"$\hat{U} = \qty{230}{\volt} \cdot \sqrt{2} \approx "
             r"\qty{325}{\volt}$"],
            ["""<indepth>
La démonstration exacte de cette formule fait appel au calcul intégral et dépasse les connaissances requises pour l'examen radioamateur. Qui est familier du calcul intégral et que cela intéresse pourra en lire la démonstration ici : [Wikipedia](https://50ohm.de/ew)
</indepth>
""", ""],
        ],
        'figures': {
            '834': "Une période de sinusoïde. La valeur de crête va de zéro au "
                   "sommet, la valeur efficace est un peu plus petite, la "
                   "valeur crête à crête va du creux au sommet.",
            '198': "Deux condensateurs électrolytiques à fils, marqués 16 volts "
                   "et 25 volts.",
        },
        'corriges': {
            'EB406': "On compte les carreaux entre le point le plus bas et le "
                     "point le plus haut, puis on multiplie par la valeur d'un "
                     "carreau.",
            'EB407': "On mesure du point le plus bas au point le plus haut. "
                     "C'est le double de la valeur de crête.",
            'EB401': r"$230 \cdot \sqrt{2} \approx 325$, soit "
                     r"$\qty{325}{\volt}$.",
            'EB402': r"C'est le double de la valeur de crête : environ "
                     r"$\qty{651}{\volt}$.",
            'EB403': r"Valeur de crête : $12 \cdot \sqrt{2} \approx 17$, soit "
                     r"$\qty{17}{\volt}$. Crête à crête : le double, "
                     r"$\qty{34}{\volt}$.",
            'EB404': r"$\dfrac{12}{\sqrt{2}} \approx 8,5$, soit "
                     r"$\qty{8,5}{\volt}$.",
            'EB405': r"La valeur efficace vaut environ 0,7 fois la valeur de "
                     r"crête. Le signe ne change rien à la puissance dissipée.",
        },
        'ajouter': [("S'entraîner pour l'examen français", """
[question:T4-002]
[question:T4-004]
[question:T4-005]
[question:T4-012]
[question:T4-026]
[question:T4-030]
""")],
        'essentiel': [
            'Valeur de crête : de zéro au sommet. Crête à crête : le double.',
            r'$U_\text{eff} = \dfrac{\hat{U}}{\sqrt{2}} \approx 0,7 \cdot '
            r'\hat{U}$, pour une sinusoïde seulement.',
            'La valeur efficace échauffe une résistance comme une tension '
            'continue de même valeur.',
            'Le secteur : 230 V efficaces, 325 V de crête.',
        ],
    },
    'wechselstrom_leistung': {
        'niveau': 'A', 'duree': 9,
        'titre': 'La puissance en alternatif',
        'objectif': 'Calculer une puissance à partir de valeurs efficaces ou de '
                    'valeurs de crête.',
        'etapes': ['Partir des valeurs efficaces', 'Avec les valeurs de crête',
                   'Mesurer une valeur efficace'],
        'couper': ['Pour les signaux sinusoïdaux, on a cependant',
                   'Dans le domaine du radioamateurisme, nous'],
        'remplacer': [
            ["Il en résulte pour le calcul de la puissance\n"
             r"$P_\text{alt} = U_\text{eff} \cdot I_\text{eff} = "
             r"\dfrac{{U_\text{eff}}^2}{R} = I_\text{eff}^2 \cdot R$",
             "Il en résulte pour le calcul de la puissance :\n\n"
             r"$P = U_\text{eff} \cdot I_\text{eff} = "
             r"\dfrac{U_\text{eff}^2}{R} = I_\text{eff}^2 \cdot R$"],
            ["\n" r"$I_\text{eff} = \dfrac {\hat{I}}",
             "\n\n" r"$I_\text{eff} = \dfrac {\hat{I}}"],
            [r"P_\text{alt} &=", "P &="],
            ["C'est pourquoi, dans le domaine du radioamateurisme, on utilise "
             "souvent ce qu'on appelle un *thermoconvertisseur* "
             "(Thermoumformer).",
             "C'est pourquoi on utilise souvent ce qu'on appelle un "
             "*thermoconvertisseur*."],
            ["L'échauffement est donc proportionnel à l'intensité du courant. "
             "Le", "L'échauffement renseigne donc sur l'intensité du courant. "
             "Le"],
        ],
        'figures': {
            '834': "Une période de sinusoïde avec la valeur de crête, la valeur "
                   "efficace et la valeur crête à crête.",
        },
        'corriges': {
            'AB301': r"$P = \dfrac{0,5^2 \cdot 20}{2} = \dfrac{5}{2} = 2,5$, "
                     r"soit $\qty{2,5}{\watt}$.",
            'AI105': "Il mesure l'échauffement, donc la valeur efficace, quelle "
                     "que soit la forme du signal.",
        },
        'ajouter': [("S'entraîner pour l'examen français", """
[question:T4-024]
[question:T4-025]
[question:T8-025]
""")],
        'essentiel': [
            'Les formules de puissance s\'emploient avec les valeurs efficaces.',
            r'Avec les valeurs de crête : $P = \dfrac{\hat{U} \cdot \hat{I}}{2} '
            r'= \dfrac{\hat{U}^2}{2 \cdot R}$',
        ],
    },
    'nicht_sinus_signale': {
        'niveau': 'A', 'duree': 14,
        'titre': 'Les harmoniques',
        'objectif': 'Calculer la fréquence d\'une harmonique et savoir comment '
                    'les mettre en évidence.',
        'etapes': ['Fondamentale et harmoniques', 'Vérifier le vocabulaire',
                   'Calculer une harmonique', 'Voir les harmoniques'],
        'couper': ["[question:AB403]", "Si la fréquence fondamentale d'un",
                   "Même lorsqu'un signal apparaît"],
        'remplacer': [
            ["| l: Multiple de la fréquence fondamentale | l: Harmonique | "
             "l: Harmonique supérieure |",
             "| l: Fréquence | l: Harmonique | l: Harm. sup. |"],
            ["| $f_0$ | 1 | ~ |", "| $f_0$ | 1 | aucune |"],
            ["onde fondamentale, également appelée 1re harmonique",
             "onde fondamentale*, également appelée *1re harmonique"],
            ["""[include:applet_rectangle]

Aux points de discontinuité, l'approximation de Fourier présente ce qu'on appelle le *phénomène de Gibbs* : même avec un très grand nombre d'harmoniques, il subsiste un léger dépassement au-dessus et en dessous du signal.
""", ""],
            # Une dent de scie contient tous les rangs, pas seulement les pairs.
            ["Les signaux en dents de scie contiennent principalement des "
             "harmoniques de rang pair, c'est-à-dire des harmoniques "
             "supérieures de rang impair.",
             "Les signaux en dents de scie contiennent toutes les harmoniques, "
             "de rang pair comme de rang impair."],
            [" (c'est-à-dire d'harmoniques de l'onde fondamentale)", ""],
            [" (frequency domain)", ""],
        ],
        'figures': {
            '869': "Spectre : une raie à la fréquence fondamentale f0, puis des "
                   "raies de plus en plus petites à 2, 3 et 4 fois f0.",
        },
        'corriges': {
            'AB403': "Tout signal périodique qui n'est pas une sinusoïde "
                     "contient une fondamentale et des multiples entiers de sa "
                     "fréquence.",
            'AB401': "La 1re harmonique est la fondamentale elle-même, la 2e "
                     "est au double de sa fréquence, et ainsi de suite.",
            'AB402': "Le rang d'une harmonique supérieure est décalé de un : "
                     "la 3e harmonique supérieure est à 4 fois la fréquence "
                     "fondamentale.",
            'AJ201': r"$2 \cdot 3,730 = 7,460$, soit "
                     r"$\qty{7,460}{\mega\hertz}$.",
            'AJ205': r"La première harmonique impaire est la fondamentale. La "
                     r"deuxième est donc la 3e harmonique : "
                     r"$3 \cdot 144,690 = 434,070$, soit "
                     r"$\qty{434,070}{\mega\hertz}$.",
            'AJ202': r"$3 \cdot 7,050 = 21,150$, soit "
                     r"$\qty{21,150}{\mega\hertz}$.",
            'AJ206': r"Seuls des multiples entiers conviennent : "
                     r"$3 \cdot 144,3 = 432,9$ et $9 \cdot 144,3 = 1298,7$.",
            'AI615': "Il affiche chaque fréquence présente dans le signal, avec "
                     "son niveau.",
            'AI614': "Il affiche une raie par harmonique : sa hauteur donne "
                     "l'amplitude.",
        },
        'ajouter': [("S'entraîner pour l'examen français", """
<france>
Dans les questions françaises, l'harmonique de rang 3 est à trois fois la fréquence fondamentale. On n'y compte pas en « harmoniques supérieures ».
</france>

[question:T4-020]
[question:T4-021]
[question:T4-022]
""")],
        'essentiel': [
            'Un signal périodique non sinusoïdal contient une fondamentale et '
            'des harmoniques.',
            r'Harmonique de rang $N$ : $f_N = N \cdot f_0$',
            'Un signal carré symétrique ne contient que des harmoniques '
            'impaires.',
            'L\'analyseur de spectre montre et mesure les harmoniques.',
        ],
    },
    'funkwellen': {
        'niveau': 'N', 'duree': 6,
        'titre': 'Les ondes radio',
        'objectif': 'Connaître la vitesse des ondes radio et lire une onde sur '
                    'un dessin.',
        'etapes': ["De l'antenne à l'onde", 'Représenter une onde'],
        'remplacer': [
            ["on y trouve $t$ pour le temps (latin tempus), tandis que sur un "
             "instantané, on y trouve « lieu » (Ort).",
             "on y trouve $t$ pour le temps, tandis que sur un instantané, on y "
             "trouve une distance."],
        ],
        'figures': {},
        'corriges': {
            'NB301': "C'est la vitesse de la lumière, car les ondes radio sont "
                     "aussi des ondes électromagnétiques.",
            'NB402': "Le repère va de la ligne du zéro à une crête : c'est "
                     "l'amplitude.",
        },
        'essentiel': [
            'Les ondes radio et la lumière sont des ondes électromagnétiques.',
            'Vitesse dans l\'espace libre : environ 300 000 km/s.',
            'Oscillogramme : la tension selon le temps. Instantané : le champ '
            'selon la distance.',
        ],
    },
    'wellenlaenge': {
        'niveau': 'N', 'duree': 10,
        'titre': "La longueur d'onde",
        'objectif': "Passer de la fréquence à la longueur d'onde, et "
                    "inversement.",
        'etapes': ["D'une crête à la suivante", 'Le lien avec la fréquence',
                   'Un exemple de calcul', 'Les bandes'],
        'couper': ["La relation entre la fréquence et la longueur d'onde",
                   'Si nous voulons par exemple calculer'],
        'remplacer': [
            [r"\quad\quad\quad \lambda[", "$\n\n" r"$\lambda["],
            ["Ces deux formules figurent aussi dans le formulaire mis à "
             "disposition comme aide lors de l'examen.\n", ""],
            [r"\dfrac{300}{\qty{145,3}{\mega\hertz}}", r"\dfrac{300}{145,3}"],
            [r"\dfrac{300}{\qty{2,06}{\meter}} \approx \qty{145,3}",
             r"\dfrac{300}{2,06} \approx \qty{145,6}"],
            ["nous l'insérons dans la deuxième formule et résolvons",
             "nous l'insérons dans la deuxième formule"],
            ["nous retrouvons la fréquence de départ :",
             "nous retrouvons à peu près la fréquence de départ. L'écart vient "
             "de l'arrondi :"],
            ['[include:applet_lambda_und_f]\n', ''],
            ["les trois bandes radioamateur utilisables par les radioamateurs "
             "de toutes les classes",
             "trois bandes très utilisées par les radioamateurs"],
            ["Les trois bandes radioamateur ouvertes à toutes les classes",
             "Trois bandes radioamateur"],
            [r"$\qtyrange{28}{29,7}{\mega\hertz}$", "28 à 29,7 MHz"],
            [r"$\qtyrange{10,7}{10,1}{\meter}$", "10,7 à 10,1 m"],
            [r"$\qtyrange{144}{146}{\mega\hertz}$", "144 à 146 MHz"],
            [r"$\qtyrange{2,08}{2,05}{\meter}$", "2,08 à 2,05 m"],
            [r"$\qtyrange{430}{440}{\mega\hertz}$", "430 à 440 MHz"],
            [r"$\qtyrange{70}{68}{\centi\meter}$", "70 à 68 cm"],
            [r"| bande des $\qty{10}{\meter}$ |", "| 10 m |"],
            [r"| bande des $\qty{2}{\meter}$ |", "| 2 m |"],
            [r"| bande des $\qty{70}{\centi\meter}$ |", "| 70 cm |"],
        ],
        'figures': {},
        'corriges': {
            'NB403': "Le repère va d'une crête à la suivante : c'est la longueur "
                     "d'onde.",
            'NA205': "C'est une distance. Elle s'exprime donc en mètres.",
            'NB302': r"$\dfrac{300}{2,08} \approx 144$, soit "
                     r"$\qty{144}{\mega\hertz}$.",
            'NB303': r"$\dfrac{300}{433,5} \approx 0,69$, soit "
                     r"$\qty{0,69}{\meter}$.",
        },
        'essentiel': [
            'La longueur d\'onde est la distance entre deux crêtes.',
            r'$\lambda = \dfrac{300}{f}$ et $f = \dfrac{300}{\lambda}$, avec '
            r'$f$ en MHz et $\lambda$ en mètres.',
            'Plus la fréquence est grande, plus la longueur d\'onde est petite.',
        ],
    },
    'wellenlaenge_2': {
        'niveau': 'E', 'duree': 9,
        'titre': "Calculs de longueur d'onde",
        'objectif': "Calculer vite une fréquence ou une longueur d'onde.",
        'etapes': ['La formule', 'Trouver la fréquence',
                   "Trouver la longueur d'onde"],
        'couper': ['Pour les questions suivantes, nous réarrangeons'],
        'corriges_suivants': ['EB314', 'EB315', 'EB316', 'EB311', 'EB312',
                              'EB313'],
        'partout': [["d'avoir bien en tête les attributions de fréquences du "
                     "service radioamateur", "de bien connaître les bandes "
                     "radioamateur"]],
        'remplacer': [
            ["Dans la section sur la « transformation des formules », nous "
             "avons déjà vu comment la relation", "La relation"],
            [r"$c_0$" "\n", "$c_0$ s'écrit :\n"],
            ["ou, sous forme d'équation aux grandeurs adaptée,",
             "ou, avec la fréquence en mégahertz et la longueur d'onde en "
             "mètres :"],
            ["peut être réarrangée au choix pour isoler la fréquence ou la "
             "longueur d'onde.",
             "Elle permet de trouver aussi bien la fréquence que la longueur "
             "d'onde."],
            ["Essaie toujours d'abord de trouver la solution par toi-même.",
             "Essayez toujours d'abord de trouver la solution par vous-même."],
            ["Les premières questions consistent à déterminer la fréquence pour "
             "une longueur d'onde donnée. Dans la première question, la "
             "longueur d'onde indiquée est", "La longueur d'onde indiquée est"],
            [r"s'étend de $\qtyrange{3,5}{3,8}{\mega\hertz}$. Les réponses "
             r"proposées se situent toutes dans cette plage, si bien que nous "
             r"devons recourir à la calculatrice :",
             "s'étend de 3,5 à 3,8 MHz. Les réponses proposées se situent toutes "
             "dans cette plage, si bien qu'il faut faire le calcul :"],
            ["Le résultat se calcule avec la calculatrice — ou même de tête.",
             "Le résultat se calcule même de tête."],
            ["Lorsque tu insères", "Lorsque vous insérez"],
            ["veille toujours", "veillez toujours"],
            [r"puisque $\qty{1}{\giga\hertz} = 1000 {\mega\hertz}$",
             r"puisque $\qty{1}{\giga\hertz} = \qty{1000}{\mega\hertz}$"],
            [r"va en effet de $\qtyrange{1,8}{2}{\mega\hertz}$",
             "va en effet de 1,8 à 2 MHz"],
            [r"s'étend de $\qtyrange{21}{21,45}{\mega\hertz}$",
             "s'étend de 21 à 21,45 MHz"],
            [" (avec l'équation aux grandeurs adaptée)", ""],
            [r"s'étend de $\qtyrange{28}{29,5}{\mega\hertz}$",
             "s'étend de 28 à 29,7 MHz"],
        ],
        'figures': {},
        'essentiel': [
            'Mettre d\'abord la fréquence en MHz et la longueur d\'onde en '
            'mètres.',
            'Diviser 300 par la valeur connue.',
            'Le nom de la bande donne un ordre de grandeur pour vérifier.',
        ],
    },
    'frequenzspektrum': {
        'niveau': 'N', 'duree': 8,
        'titre': 'Les domaines de fréquences',
        'objectif': 'Associer HF, VHF et UHF à leurs fréquences et à leurs '
                    'bandes.',
        'etapes': ['Le spectre', 'Les domaines radio', 'Où sont les bandes ?'],
        'couper': ['Pour les questions suivantes, il faut savoir associer'],
        'remplacer': [
            [r"La plage de fréquences des ondes électromagnétiques est très "
             r"vaste (figure [ref:n_frequenzspektrum]). Seule",
             "La plage de fréquences des ondes électromagnétiques est très "
             "vaste. Seule"],
            ["[picture:847:n_frequenzspektrum:Spectre des ondes "
             "électromagnétiques]",
             "Les ondes radio sont de la même famille que la lumière ou les "
             "rayons X. Seule leur fréquence change.\n\n"
             "[picture:847:n_frequenzspektrum:Spectre des ondes "
             "électromagnétiques]"],
            [TABLEAU_SPECTRE, TABLEAU_SPECTRE_FR],
            ["Pour l'examen, il faut savoir associer",
             "Il faut surtout savoir associer"],
            ["les trois bandes sur lesquelles la classe N peut émettre",
             "trois bandes radioamateur"],
        ],
        'figures': {
            '847': "Échelle des ondes, des plus longues aux plus courtes : "
                   "courants alternatifs, ondes radio, micro-ondes, térahertz, "
                   "infrarouge, lumière, ultraviolet, rayons X, rayons gamma, "
                   "rayonnement cosmique.",
        },
        'corriges': {
            'BC104': 'De 3 à 30 MHz, les longueurs d\'onde vont de 100 m à 10 m : '
                     'des ondes décamétriques.',
            'BC105': 'De 30 à 300 MHz, les longueurs d\'onde vont de 10 m à 1 m : '
                     'des ondes métriques.',
            'BC106': 'De 300 à 3000 MHz, les longueurs d\'onde vont de 1 m à '
                     '10 cm : des ondes décimétriques.',
            'BC101': 'La bande des 10 m commence à 28 MHz, donc juste en dessous '
                     'de 30 MHz : HF.',
            'BC102': 'La bande des 2 m va de 144 à 146 MHz : VHF.',
            'BC103': 'La bande des 70 cm va de 430 à 440 MHz : UHF.',
        },
        'essentiel': [
            'HF : de 3 à 30 MHz. VHF : de 30 à 300 MHz. UHF : de 300 à '
            '3000 MHz.',
            'Chaque domaine finit à dix fois la fréquence où il commence.',
            '10 m est en HF, 2 m en VHF et 70 cm en UHF.',
        ],
    },
}

LECONS.update(COMPOSANTS)
LECONS.update(SEMICONDUCTEURS)
LECONS.update(ALIMENTATIONS)
LECONS.update(FILTRES)
LECONS.update(OSCILLATEURS)
LECONS.update(AMPLIS)
LECONS.update(MODULATIONS)
LECONS.update(RECEPTEURS)
LECONS.update(EMETTEURS)
LECONS.update(ANTENNES)
LECONS.update(RAYONNEMENT)
LECONS.update(LIGNES)
LECONS.update(PROPAGATION)
LECONS.update(PERTURBATIONS)
LECONS.update(SECURITE)
LECONS.update(MESURES)
LECONS.update(NUMERIQUE)
LECONS.update(COMPLEMENTS)
LECONS.update(REGLEMENTATION)
LECONS.update(TRAFIC)
LECONS.update(PIEGES)
CHAPITRES.append(CHAPITRE_PIEGES)
for _lecon, _etapes in AJOUTS.items():
    LECONS[_lecon]['ajouter'] = LECONS[_lecon].get('ajouter', []) + _etapes
