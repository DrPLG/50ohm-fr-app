# Prépa Radioamateur (nom provisoire)

Application de préparation à l'examen radioamateur français (ANFR). C'est une
adaptation de [50ohm-pocket](https://github.com/DARC-e-V/50ohm-pocket),
l'application du DARC e. V., sous licence GNU GPL version 3 (`COPYING`).
Les sources et licences des questions sont dans `NOTICE.md`.

**Version d'essai.** L'APK est sur la
[page de téléchargement](https://github.com/DrPLG/50ohm-fr-app/tree/telechargement).
Le nom est provisoire et toutes les questions n'ont pas encore été relues.
Application non officielle : elle n'est éditée ni par l'ANFR ni par le DARC.

## Ce qui change par rapport à 50ohm-pocket

- 2 156 questions : 872 écrites pour l'examen français, dont 272 questions
  pièges, et 1 284 questions allemandes traduites (50ohm-fr), choisies selon
  le programme français.
- Rangement par épreuve (réglementation, technique) et par famille (20).
- Examen blanc au format ANFR : 20 questions par épreuve, 2 par famille,
  15 et 30 minutes, 10/20 à chaque épreuve.
- Explication et source après chaque réponse, recherche dans le texte.
- Cours intégré, à lire étape par étape, avec les questions dans le texte (trois
  cent soixante leçons : électricité de base, groupements de résistances,
  courant alternatif et ondes, condensateurs, bobines et transformateurs,
  diodes et transistors, alimentations, filtres et circuits oscillants,
  oscillateurs, décibels et amplificateurs, modulations,
  récepteurs, émetteurs, antennes, rayonnement et puissance,
  lignes et ROS, propagation,
  perturbations, sécurité, mesures, numérique,
  réglementation, indicatifs, bandes et puissances, trafic,
  pièges de l'examen famille par famille).
- Écrans en français. Vidéos, aides PDF et liens d'adhésion allemands retirés.

## Signaler une erreur

Ouvrez une « issue » en indiquant le numéro de la question, par exemple
`T5-003` ou `EB103`.

## Construire

Flutter 3.47.0 : `flutter pub get`, `flutter test`, `flutter build apk`.

## Mettre à jour les questions

Dans `tool/fr/` :

```bash
node importer_banque.mjs <banque/questions.json> <banque/outils/bank.html> banque_app.json
python3 construire_questions.py banque_app.json <50ohm-fr> <50ohm-pocket d'origine>
```

`carte.py` range chaque question allemande dans une famille française ou
l'écarte ; `figures.py` traduit les légendes des schémas. Ces scripts recréent
`assets/questions` et `assets/svgs`.

## Mettre à jour les corrigés

À lancer après `construire_questions.py`, qui vide `assets/questions` :

```bash
python3 tool/fr/construire_corriges.py <50ohm-fr> <50ohm-contents-dl>
```

Les corrigés traduits sont dans 50ohm-fr (`traductions/<classe>/corriges/`), qui
sert aussi aux manuels : corriger une traduction là-bas, jamais dans
`assets/questions/corriges.json`. Le script ne garde que les corrigés des
questions présentes dans l'application et contient les adaptations propres à
l'examen français.

## Mettre à jour le cours

```bash
python3 tool/fr/construire_cours.py <50ohm-fr> <50ohm-contents-dl>
```

`lecons.py` liste les leçons et contient toutes les adaptations faites au texte
de 50ohm-fr. Le script recrée `assets/cours/cours.json`. `figures_cours/`
contient les dessins traduits de 50ohm-fr, compilés en SVG ;
`photos_cours.py` réduit les photos et traduit leurs légendes.

Licences des bibliothèques : `dart run dart_pubspec_licenses:generate`.
