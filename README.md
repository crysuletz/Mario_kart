## Partie de Cristiana : la course, les menus et les écrans du jeu

- Menus : le menu principal vient du code de départ. J'y ai ajouté une image de fond et un cadre derrière le titre. J'ai aussi créé l'écran de choix du circuit et l'écran de victoire
- États du jeu : le jeu passe par 4 états (MENU, CIRCUIT_SELECTION, RACING et VICTORY). Le contrôleur gère les touches et la vue affiche le bon écran selon l'état
- Choix du circuit : on choisit avec les flèches haut et bas puis on valide avec Entrée. Le circuit choisi est chargé avec les deux voitures
- RaceManager : classe qui compte les checkpoints dans l'ordre, les tours de chaque joueur et le gagnant. Un tour compte seulement si tous les checkpoints ont été passés. Le premier joueur qui a 3 tours complets gagne
- Détection dans le sens du circuit : chaque checkpoint est une bande de 2 cases. Il compte seulement si la voiture le traverse dans le sens de la course. Comme ça, un joueur ne peut pas tricher par exemple en roulant à l'envers ou en passant plusieurs fois sur la même ligne
- Affichage pendant la course : j’ai mis une bande en haut avec les tours et les checkpoints du joueur 1 à gauche et du joueur 2 à droite pour plus de lisibilité
- Écran de victoire : affiche le joueur gagnant. Entrée ou Échap ramène au menu
- Autres : mise en place du dépôt GitHub, tests à deux joueurs sur les 3 circuits et correction de bugs

Pour ma partie, j'ai utilisé Claude. Au début je m'en suis surtout servie pour comprendre l'organisation en MVC et comment utiliser Git. Ensuite, il m'a proposé du code pour RaceManager, la détection des checkpoints et les menus. Je l'ai relu pour le comprendre, je l'ai testé dans le jeu et je l'ai modifié quand ça ne correspondait pas à ce que je voulais. Je l'ai aussi utilisé quand le jeu ne se lançait plus pour comprendre les erreurs et les corriger.

## Crédits
Image de fond du menu : Magnific https://www.magnific.com/fr/vecteurs-libre/concept-dessin-anime-karting-illustration-vectorielle-championnat-course-automobile_39094736.htm#fromView=search&page=1&position=2&uuid=a2e5f4ba-e40c-4903-b1cd-6fb12dd9009a&track=ais_hybrid&query=fond+d+%C3%A9cran+jeu+karting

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
