# ManicMinelayers — Projet d'Analyse et de Confrontation d'IA

## 📖 Documentation Technique Complète
La documentation technique détaillée (structures de données, méthodes et attributs de chaque classe, fonctionnement des algorithmes et heuristiques, protocole de tournoi et bonus) est disponible dans le dossier [`docs/`](docs/) :
- 📄 **[Documentation Technique Intégrale (DOCUMENTATION_TECHNIQUE.md)](docs/DOCUMENTATION_TECHNIQUE.md)** : document de référence complet pour le rendu.
- 📑 **[Index thématique de la documentation (README.md)](docs/README.md)** : accès modulaire par chapitre.

---

## 🎯 Contexte et Principe du Jeu

Deux joueurs s'affrontent sur un plateau rectangulaire de dimensions $m \times n$ ($5 \times 10$ par défaut). En début de partie, le premier joueur positionne son pion sur la première colonne et le second fait de même sur la dernière colonne.

Les déplacements s'effectuent à la manière du cavalier aux échecs, c'est-à-dire en « L ». À chaque mouvement, la case quittée est définitivement marquée et devient impraticable pour le reste du jeu, sans distinction entre les marques des deux joueurs. L'objectif est d'isoler l'adversaire : un joueur remporte la victoire s'il parvient à bloquer complètement l'autre tout en conservant au moins un déplacement valide pour lui-même. Si les deux joueurs se retrouvent simultanément bloqués ou dans l'impossibilité de bouger, la partie se solde par un match nul.

---

## 🏛️ Architecture et Modèles Décisionnels

Le système repose sur un moteur central (`ManicMinelayers`) qui orchestre l'état du plateau, la validité des déplacements et le rendu graphique. Autour de ce moteur s'articulent différents profils de joueurs, allant du contrôle humain (`Human`) aux algorithmes d'intelligence artificielle :

- **StupideBot** : Sélectionne ses coups de manière purement aléatoire parmi les déplacements autorisés.
- **Greedy** : Adopte une approche gloutonne en évaluant uniquement la qualité immédiate de la position courante (maximisation des degrés de liberté au tour suivant).
- **MinMax** : Explore l'arbre des possibles à une profondeur donnée via un élagage Alpha-Bêta, en s'appuyant sur trois heuristiques distinctes (Mobilité, Territoire/Voronoï, Agressivité).
- **MCTS & Sommet** : Exploite la recherche arborescente de Monte-Carlo et une modélisation récursive des états pour simuler des trajectoires de jeu.

---

## 📊 Analyse et Expérimentations

Pour observer le comportement des algorithmes en situation réelle et consulter l'ensemble des résultats statistiques du concours d'IA, référez-vous directement au Jupyter Notebook [`src/main.ipynb`](src/main.ipynb) ainsi qu'au [Chapitre 6 du dossier Docs](docs/6_tournoi_et_statistiques.md).
