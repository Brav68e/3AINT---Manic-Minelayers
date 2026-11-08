# Doc 3 — Joueurs Simples et Tactique Gloutonne

Ce document détaille la conception de la classe de base abstraite `Player`, du joueur interactif `Human`, du joueur aléatoire `StupideBot`, ainsi que de l'implémentation de **la tactique gloutonne `Greedy`** requise dans la sous-partie 2.7.

---

## 1. Classe de Base Abstraite : `Player`

Fichier source : [`src/manic_minelayers/players/player.py`](../src/manic_minelayers/players/player.py)

Tous les participants au jeu (agents artificiels ou humains) héritent de la classe de base `Player`.

### 1.1 Contrat d'Interface
- **`__init__(name: str)`** : Initialise le nom du joueur dans l'attribut privé `self.__name`.
- **`get_name() -> str`** : Accesseur retournant le nom du joueur.
- **`get_move(game: ManicMinelayers) -> tuple[int, int]`** : Méthode polymorphe abstraite (lève `NotImplementedError`). Elle reçoit en argument une copie de l'état du jeu et doit retourner un tuple `(row, col)` représentant le coup choisi.
- **`__str__() -> str`** : Représentation textuelle correspondant au nom du joueur.

---

## 2. Joueur Humain : Classe `Human` (Sous-partie 2.3)

Fichier source : [`src/manic_minelayers/players/human.py`](../src/manic_minelayers/players/human.py)

La classe `Human` permet à un utilisateur de contrôler un pion via l'interface graphique Tkinter.

### 2.1 Fonctionnement Détaillé
1. Lors de l'appel à `get_move(game)`, le joueur effectue une copie locale de l'état : `self.__game = game.copy()`.
2. Il transmet cette instance à l'interface graphique : `return self.__view.ask_move(self.__game)`.
3. L'interface graphique surligne en jaune l'ensemble des coups légaux :
   - En phase de placement : les cases libres de la colonne de départ.
   - En cours de partie : les cases accessibles par un saut de cavalier.
4. L'utilisateur clique sur une case surlignée. Si le clic est valide, les coordonnées `(row, col)` sont renvoyées.
5. Si la fenêtre est fermée avant qu'un coup ne soit validé, la méthode renvoie `None`, ce qui interrompt la partie proprement sans lever d'erreur.

---

## 3. Joueur Aléatoire : Classe `StupideBot` (Sous-partie 2.4)

Fichier source : [`src/manic_minelayers/players/stupidbot.py`](../src/manic_minelayers/players/stupidbot.py)

`StupideBot` implémente un joueur naïf sélectionnant ses coups selon une distribution uniforme parmi les coups légaux.

### 3.1 Conception & Reproductibilité
- **Aléatoire via seed** : Plutôt que d'utiliser les fonctions globales du module `random`, la classe instancie son propre générateur : `self.__random = random.Random(seed)`. Cela permet de garantir une stricte reproductibilité des résultats lors des tests unitaires ou des tournois statistiques en fixant la graine (`seed`).
- **Encapsulation de l'état** : Il stocke la copie du jeu dans `self.__game = game.copy()`.

---

## 4. Une Autre Forme de Tactique : Classe `Greedy` (Sous-partie 2.7)

Fichier source : [`src/manic_minelayers/players/greedy.py`](../src/manic_minelayers/players/greedy.py)


### 4.1 Principe Théorique de la Tactique Gloutonne

La tactique mise au point dans `Greedy` repose sur un **principe glouton à un état de jeu T** :
- L'algorithme n'explore aucune arborescence de jeu et ne cherche pas à deviner la riposte de l'adversaire (contrairement à MinMax).
- Il s'intéresse uniquement à la position immédiatement issue de chaque coup candidat.
- L'objectif prioritaire dans Manic Minelayers étant de ne jamais être bloqué, une position est considérée comme d'autant plus sûre qu'elle offre un grand nombre d'issues pour le tour suivant.

### 4.2 Algorithme Décisionnel

On simule toutes les possibilités de déplacements à partir de la case courante. On s'oriente alors sur la simulation comportant le plus d'échappatoire (coup disponible). 
