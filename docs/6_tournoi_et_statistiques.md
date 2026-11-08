# Doc 6 — Concours d'IA & Analyse Statistique des Performances

Ce document présente le protocole expérimental, la classe de tournoi `Arena` (sous-partie 2.8), les résultats chiffrés des confrontations entre tous les couples d'agents, et l'étude dédiée sur l'avantage du premier joueur (*First-Move Advantage*).

---

## 1. La Classe `Arena` (Sous-partie 2.8)

Fichier source : [`src/manic_minelayers/tournament/arena.py`](../src/manic_minelayers/tournament/arena.py)

Pour mener des analyses statistiques rigoureuses sur des échantillons significatifs (100 parties), les matchs doivent être disputés sans affichage graphique (mode *headless*), garantissant une vitesse d'exécution maximale.

### 1.1 Neutralisation du Biais de Premier Joueur
Dans tout jeu à deux joueurs à information parfaite, l'ordre de jeu confère souvent un avantage au premier joueur. La classe `Arena` alterne systématiquement le joueur débutant la partie.
Sur une série de 100 confrontations, `player1` débutera exactement 50 fois en position de Joueur 1, et `player2` débutera exactement 50 fois.

### 1.2 Visualisation Graphique des Résultats
La méthode `plot_results(number_of_games)` génère automatiquement un diagramme en barres avec `matplotlib`, affichant le nombre de victoires de chaque participant ainsi que les matchs nuls.
