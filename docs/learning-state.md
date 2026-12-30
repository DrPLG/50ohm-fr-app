# Suivi de la progression

Chaque réponse crée dans la boîte Hive `learning_events_v1` un événement
immuable : identifiant, numéro de question, dates UTC, juste ou faux, réponse
choisie, version du catalogue, identifiant local de l'appareil et origine.

La progression affichée est calculée à partir de ce journal : une bonne réponse
vaut un point, une question est acquise à trois points. Une erreur est notée
mais ne retire rien. Tant qu'il reste des questions à moins de trois points,
elles sont tirées en priorité dans « Réviser ».

Les numéros de question doivent donc rester stables d'une version à l'autre.
