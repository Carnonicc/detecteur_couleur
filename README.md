# Détecteur de couleur en temps réel

Programme Python qui utilise la webcam pour détecter un objet d'une couleur choisie (bleu par défaut), l'encadrer, afficher la position de son centre et indiquer s'il se trouve à **GAUCHE**, à **DROITE** ou au **CENTRE** de l'image.

## Démo

![Démo du détecteur](demo.gif)

## Installation

Il faut Python 3 et une webcam.

```bash
git clone https://github.com/Carnonicc/detecteur_couleur.git
cd detecteur_couleur
pip install -r requirements.txt
```

## Utilisation

```bash
python detecteur.py
```

Trois fenêtres s'ouvrent :

- **Contours** : l'image de la webcam, avec le rectangle autour de l'objet, son centre, une flèche depuis le centre de l'image et la direction (GAUCHE / DROITE / CENTRÉ).
- **masque_propre** : le masque en noir et blanc (l'objet détecté apparaît en blanc).
- **reglage** : six curseurs pour ajuster les bornes min et max de H, S et V. Ils permettent de calibrer la détection pour un autre objet ou un autre éclairage.

Pour quitter, appuyez sur la touche **q**.

## Fonctionnement

1. On ouvre la caméra avec `cv2.VideoCapture`.
2. On crée des curseurs pour ajuster en temps réel les bornes min et max de H, S et V.
3. On lance une boucle qui s'arrête si la capture échoue ou si on appuie sur **q**.
4. On lit les valeurs des curseurs et on les met dans des tableaux numpy.
5. On convertit l'image de BGR en HSV, où la couleur (H) dépend moins de l'éclairage.
6. On isole l'objet de la couleur choisie dans un masque (`cv2.inRange`).
7. On nettoie le masque (ouverture puis fermeture) pour enlever le bruit et boucher les trous.
8. On cherche les contours et on garde le plus gros.
9. Si un contour est trouvé, on dessine un rectangle autour de l'objet et un point en son centre.
10. On trace une flèche du centre de l'image vers le centre de l'objet.
11. On affiche GAUCHE, DROITE ou CENTRÉ selon la position de l'objet, avec une zone morte autour du centre.
12. À la fin, on libère la caméra et on ferme les fenêtres.

## Améliorations possibles

- Détecter plusieurs couleurs en même temps
- Gérer le rouge, qui se trouve aux deux extrémités de la teinte (H)
- Publier la position de l'objet dans un nœud ROS 2

## Auteur

Carnon, étudiant en génie informatique à Polytechnique Montréal, sous-équipe vision de la société technique Zénith.
