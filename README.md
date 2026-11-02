ManicMinelayers — Projet d'Analyse et de Confrontation d'IA

<u>Contexte et Principe du Jeu :</u> 

Deux joueurs s'affrontent sur un plateau rectangulaire de dimensions $m \times n$ ($5 \times 10$ par défaut). En début de partie, le premier joueur positionne son pion sur la première colonne et le second fait de même sur la dernière colonne.

Les déplacements s'effectuent à la manière du cavalier aux échecs, c'est-à-dire en « L ». À chaque mouvement, la case quittée est définitivement marquée et devient impraticable pour le reste du jeu, sans distinction entre les marques des deux joueurs. L'objectif est d'isoler l'adversaire : un joueur remporte la victoire s'il parvient à bloquer complètement l'autre tout en conservant au moins un déplacement valide pour lui-même. Si les deux joueurs se retrouvent simultanément bloqués ou dans l'impossibilité de bouger, la partie se solde par un match nul.

<u>Architecture et Modèles Décisionnels :</u>

Le système repose sur un moteur central (ManicMinelayers) qui orchestre l'état du plateau, la validité des déplacements et le rendu graphique. Autour de ce moteur s'articulent différents profils de joueurs, allant du contrôle humain (Human) aux algorithmes d'intelligence artificielle.

- __StupidBot__ : Sélectionne ses coups de manière purement aléatoire parmi les déplacements autorisés.
- __GreedyTactics__ : Adopte une approche gloutonne en évaluant uniquement la qualité immédiate de la position courante.
- __MinMax__ : Explore l'arbre des possibles à une profondeur donnée via un élagage Alpha-Bêta, en s'appuyant sur deux heuristiques d'évaluation distinctes.
- __MCTS & Sommet__ : Exploite la recherche arborescente de Monte-Carlo et une modélisation récursive des états pour simuler des trajectoires de jeu.

<u>Analyse et Expérimentations :</u>

Pour observer le comportement des algorithmes en situation réelle, consulter l'ensemble des résultats statistiques du concours d'IA, référez-vous directement au Jupyter Notebook __main.ipynb__