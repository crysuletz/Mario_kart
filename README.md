## Présentation

Mario Kart 2D est un jeu de course à deux joueurs sur le même clavier, développé en Python avec Pygame et inspiré de Mario Kart et Trackmania. Ce projet a été réalisé à partir d’un code de départ fourni par notre professeur, que nous avons ensuite complété et personnalisé. Le but est de terminer trois tours avant son adversaire, en franchissant les checkpoints dans l’ordre.
Le jeu propose trois circuits de difficultés différentes, comprenant chacun quatre checkpoints, deux boosts et une ligne d’arrivée :

- Campagne (facile)
- Canyon (moyen)
- Glace (difficile)

Chaque type de terrain influence différemment la conduite, notamment l’adhérence et le dérapage.

## Prérequis

- Python 3
- pip
- pygam—ce

## Installation et Utilisation 

1. Cloner le dépôt GitHub ou télécharger son archive ZIP.
2. Ouvrir un terminal dans le dossier contenant main.py.
3. Créer un environnement virtuel et installer les dépendances avec : 
## Sur Windows 
	python -m venv .venv
	.\.venv\Scripts\python.exe -m pip install -r requirements.txt
	.\.venv\Scripts\python.exe main.py
## Sur Mac/ Linux 
    python3 -m venv .venv
    source .venv/bin/activate 
    pip install -r requirements.txt
    python main.py 

Dans les menus, les flèches haut/bas permettent de choisir un circuit, Entrée pour valider et Échap pour revenir au menu ou quitter selon l’écran.
Le jeu se joue à deux sur un même clavier.

- Joueur 1 : Selon le type de clavier, pour accélérer, il faut appuyer sur la touche Z ou W. La touche S permet de reculer ou freiner. Pour tourner à gauche, il faut utiliser Q ou A, et pour tourner à droite, la touche D.
- Joueur 2 : Les déplacements se font avec les flèches du clavier. La flèche du haut permet d’accélérer, celle du bas de reculer ou freiner et, les flèches gauche et droite permettent de tourner dans la direction souhaitée.

## Organisation du code

Le projet suit une architecture MVC (Modèle, Vue, Contrôleur) :

- model: circuits et terrains, voitures, règles de course et coordination du jeu.
— view: affichage des menus, voitures, circuits, décors et informations de course.
- controller: gestion des touches et des événements du jeu.
— constants : dimensions, couleurs et paramètres du jeu.
- main : point d’entrée de l’application.
— requirements : liste des bibliothèques nécessaires au fonctionnement du jeu (ici seulement pygame-ce).
- README : présentation du projet, instructions d’installation et d’utilisation, et répartition du travail.

## Contributrices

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


## Partie de Sarah : les circuits et décors

- Création des circuits : réalisation de trois circuits différents, Campagne, Canyon et Glace, avec des tracés et des environnements personnalisés
— Construction des cartes : utilisation de grilles de 16 colonnes et 12 lignes, composées de cases représentant les différents terrains (route, herbe, terre, glace et vide)
- Gestion des terrains : définition des types de terrain et personnalisation de leurs couleurs et motifs selon le circuit sélectionné
— Checkpoints et boosts : placement de quatre checkpoints et de deux boosts sur chaque circuit 
- Départ et arrivée : définition des emplacements de la ligne d’arrivée
— Décorations des circuits : ajout d’éléments graphiques avec Pygame : grange, arbres, fleurs, étang, cactus, rochers, tour de guet, chalet enneigé, sapins et lac gelé
- Amélioration des circuits : répartition des zones glacées et des passages en terre sur le circuit Glace, et présence de zones sableuses et de terre dans Canyon pour varier la conduite. 
— Sorties de circuit : ajout d’une vérification des limites de la grille dans game_model.py, en complément du système de réapparition des voitures au dernier checkpoint.
- Readme : rédaction et mise en forme du fichier avec la présentation du projet, les instructions d’installation et d’utilisation ainsi que l’organisation du code, à l’exception des parties rédigées par Cristiana et Sachelia.

Pour ma partie du projet, j'ai utilisé ChatGPT comme outil d'aide pendant le développement. Il m'a aidée à comprendre certaines consignes et à réfléchir à l'organisation des circuits et au placement des décors, à partir des croquis que j'avais réalisés. Pour l'écriture du code, il m'a proposé des portions de code en python avec pygame, pour la construction des décors et certaines modifications, que j'ai ensuite relues, testées et adaptées au projet. Je l'ai également utilisé pour comprendre des messages d'erreur, résoudre certains problèmes d'affichage et de placement, et reformuler des commentaires et des docstrings pour qu'ils soient plus clairs.

## Crédits

Image de fond du menu : Magnific https://www.magnific.com/fr/vecteurs-libre/concept-dessin-anime-karting-illustration-vectorielle-championnat-course-automobile_39094736.htm#fromView=search&page=1&position=2&uuid=a2e5f4ba-e40c-4903-b1cd-6fb12dd9009a&track=ais_hybrid&query=fond+d+%C3%A9cran+jeu+karting
