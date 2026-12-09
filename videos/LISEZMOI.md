# Vidéos de l'appli Sapiomo

Les vidéos de ce dossier apparaissent dans l'onglet « Vidéos » de l'appli (version française),
chacune à partir de sa date.

## Ajouter des vidéos

1. Nomme chaque fichier `JJ-mois_sujet.mp4`, par exemple `09-dec_premiere-souris.mp4`
   (mois : jan, fev, mar, avr, mai, juin, juil, aou, sep, oct, nov, dec).
2. Sur GitHub, ouvre ce dossier `videos`, puis **Add file > Upload files** et glisse les vidéos.
   (25 Mo maximum par fichier depuis le site ; les vidéos actuelles font ~2 Mo.)
3. Clique sur **Commit changes**. La liste `videos.json` se met à jour toute seule en 1 minute,
   et les vidéos apparaissent dans l'appli le jour venu.

Une vidéo préparée à l'avance reste cachée jusqu'à sa date. Pour retirer une vidéo, supprime
simplement le fichier.

L'appli retrouve la fiche correspondante grâce au sujet du nom de fichier (mots en commun avec
les fiches du jour). Si une vidéo parle d'un sujet qui n'a pas de fiche, elle s'affiche quand même,
sans le bouton « Lire la fiche ».
