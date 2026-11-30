## Partie de Cristiana : la course et les menus

- Menus : menu principal, choix du circuit (Campagne, Canyon, Glace), écran de victoire
- RaceManager : compte les checkpoints dans l'ordre, les tours et le gagnant
- Détection dans GameModel : un checkpoint ou la ligne d'arrivée ne compte que si la voiture la traverse dans le sens du circuit
- Affichage pendant la course : tours et checkpoints de chaque joueur en haut de l'écran
- 
## Partie de Sachelia : les voitures et la physique du jeu

- Design des voitures : création graphique des deux voitures avec Pygame, personnalisation des couleurs, de la carrosserie et des roues.
- Déplacement des voitures : gestion de l'accélération, du freinage, de la marche arrière et des changements d'orientation + gestion du dérapage
- Physique des voitures : calcul des composantes du vecteur vitesse, de sa norme et actualisation de la position des voitures.
- Adaptation aux terrains : définition de différents coefficients de traction et de frottement selon le terrain (béton, herbe, neige, désert et glace).
- Boosts : détection du passage sur une case boost et augmentation temporaire de la vitesse de la voiture dans la direction de son orientation.
- Gestion des obstacles : détection des zones dangereuses (lacs) et repositionnement de la voiture au dernier checkpoint.
- Gestion des deux joueurs : association des touches Pygame (K_UP, K_DOWN, K_LEFT, K_RIGHT, etc.) aux différentes actions des voitures, permettant aux deux joueurs de contrôler indépendamment leur véhicule + application indépendante des comportements physiques et des boosts à chacune des voitures.

Le recours à une IA a été utilisé pour comprendre la physique derrière une voiture qui dérape et pour écrire la fonction `frottement transversale`, la nouvelle fonction `update_position` avec l'introduction de `frottement transversale`  ainsi que la fonction qui permet de renvoyer au dernier checkpoint lorsqu'on se trouve en dehors du cadre du circuit ou dans le lac `check_obstacle`. 
J'ai notamment eu recours à l'IA pour comprendre l'utilisation de certaines fonctions au commencement du projet et débloquer les moments où je n'arrivais plus à avancer (au moment de la création du dérapage des voitures). 
