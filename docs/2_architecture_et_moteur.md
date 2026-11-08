# Doc 2 — Architecture Orientée Objet & Moteur de Jeu

Ce document présente l'architecture logicielle globale du projet, les choix de conception orientée objet (POO), le respect du principe d'encapsulation, ainsi que l'implémentation détaillée du moteur central `ManicMinelayers` et de l'interface graphique Tkinter `BoardView`.

---

## 1. Encapsulation Stricte & convention de développment

### 1.1 Protection des Données Membres
Tous les attributs de toutes les classes sont définis comme **strictement privés** au sens de Python, en utilisant le préfixe à double underscore (`__`). Cela empêche l'accès accidentel ou direct depuis l'extérieur de l'objet.

### 1.2 Décorateur et méthode d'accès aux attributs
Lorsque l'on souhaite récupérer un attribut il est recommendé d'utiliser un accès direct à l'attribut comme le veut la convention en python. Pour définir au mieux le comportement lors d'interaction, des getters / setters sont disponibles et déclenchés lors de l'accès direct aux attributs. Pour cela, regarder dans le code les décorateurs `@getter` et `@setter`.

### 1.3 Intégration Systématique d'une Instance de `ManicMinelayers`
Chaque joueur (qu'il soit humain, aléatoire, glouton, MinMax ou MCTS) ainsi que les sommets de l'arborescence contiennent au minimum une instance privée de la classe `ManicMinelayers` :
- `Human.__game`
- `StupideBot.__game`
- `Greedy.__game`
- `MinMax.__game`
- `Sommet.__game`
- `MCTS.__game`

---

## 2. La Classe `ManicMinelayers` (Moteur de Règles)

Située dans le fichier [`src/manic_minelayers/game/manic_minelayers.py`](../src/manic_minelayers/game/manic_minelayers.py), cette classe constitue le noyau logique arbitrant les parties.

### 2.1 Structures de Données Internes

1. **`__board` (`list[list[int]]`)** :
   Matrice rectangulaire de dimensions $m \times n$. Les cellules contiennent :
   - `EMPTY = 0`
   - `MARK = -1`
   - `PLAYER_1 = 1`
   - `PLAYER_2 = 2`
   Permet un test d'accessibilité en temps constant $O(1)$.

2. **`__positions` (`dict[int, Optional[tuple[int, int]]]`)** :
   Table d'association associant chaque joueur à son emplacement courant `(row, col)`. Évite de parcourir les $m \times n$ cases pour localiser les cavaliers.

3. **`__history` (`list[tuple]`)** :
   Pile chronologique des coups sous forme `(player, previous_position, new_position)`. C'est le fondement de la méthode `undo()`, indispensable à l'exploration par backtracking de MinMax.

### 2.2 Table Complète des Attributs

| Attribut | Portée | Type | Description |
| :--- | :--- | :--- | :--- |
| `EMPTY` | Constante classe | `int` = 0 | Valeur d'une case vide. |
| `MARK` | Constante classe | `int` = -1 | Valeur d'une case minée. |
| `PLAYER_1` | Constante classe | `int` = 1 | Identifiant du Joueur 1. |
| `PLAYER_2` | Constante classe | `int` = 2 | Identifiant du Joueur 2. |
| `KNIGHT_MOVES`| Constante classe | `tuple` | Les 8 décalages relatifs du cavalier. |
| `__rows` | Privé | `int` | Nombre de lignes ($m$). |
| `__cols` | Privé | `int` | Nombre de colonnes ($n$). |
| `__board` | Privé | `list[list[int]]` | Matrice représentant l'état des cases. |
| `__positions` | Privé | `dict[int, tuple]` | Positions instantanées des deux joueurs. |
| `__current_player` | Privé | `int` | Joueur ayant le trait ($1$ ou $2$). |
| `__over` | Privé | `bool` | Indicateur d'état terminal. |
| `__winner` | Privé | `Optional[int]` | Joueur gagnant ou `None`. |
| `__history` | Privé | `list[tuple]` | Historique LIFO pour l'annulation de coups. |

### 2.3 Table Complète des Méthodes

| Méthode | Paramètres | Return | Description |
| :--- | :--- | :--- | :--- |
| `__init__` | `rows=5, cols=10` | `None` | Initialise le plateau vide et les structures. |
| `get_rows` | aucun | `int` | Retourne la hauteur $m$. |
| `get_cols` | aucun | `int` | Retourne la largeur $n$. |
| `get_current_player` | aucun | `int` | Retourne l'identifiant du joueur actif. |
| `get_winner` | aucun | `Optional[int]` | Retourne le gagnant ($1$, $2$ ou `None`). |
| `get_move_count` | aucun | `int` | Nombre de demi-coups joués. |
| `get_last_move` | aucun | `Optional[tuple]` | Dernier coup joué `(joueur, départ, arrivée)`. |
| `opponent` | `player: int` (static) | `int` | Retourne l'adversaire ($1 \leftrightarrow 2$). |
| `is_over` | aucun | `bool` | Indique si la partie est terminée. |
| `is_draw` | aucun | `bool` | Indique si le résultat est un match nul. |
| `is_inside` | `row: int, col: int` | `bool` | Vérifie si la case est dans les limites. |
| `cell` | `row: int, col: int` | `int` | Retourne la valeur de la case. |
| `is_empty` | `row: int, col: int` | `bool` | Indique si la case est valide et vide. |
| `board` | aucun | `tuple` | Copie immuable de la grille. |
| `position` | `player: int` | `Optional[tuple]` | Coordonnées actuelles du pion. |
| `start_column` | `player: int` | `int` | Colonne de départ ($0$ ou $n-1$). |
| `is_placement_phase` | aucun | `bool` | Vrai si le pion du joueur actif n'est pas posé. |
| `state_key` | aucun | `tuple` | Clé immuable hachable de l'état. |
| `available_moves` | `player: int` | `list[tuple]` | Liste des coups licites d'un joueur. |
| `legal_moves` | aucun | `list[tuple]` | Coups légaux du joueur ayant le trait. |
| `is_legal` | `move: tuple` | `bool` | Vérifie si un coup est autorisé. |
| `play` | `move: tuple` | `None` | Applique un coup et met à jour l'arbitrage. |
| `undo` | aucun | `None` | Annule le dernier coup joué. |
| `copy` | aucun | `ManicMinelayers` | Duplication indépendante ultra-rapide. |
| `play_game` | `p1, p2, view=None` | `Optional[int]` | Déroule une partie complète. |

---

## 3. L'Interface Graphique `BoardView` (Tkinter)

Située dans [`src/manic_minelayers/gui/board_view.py`](../src/manic_minelayers/gui/board_view.py), `BoardView` affiche graphiquement l'état du jeu et permet aux humains de cliquer pour jouer.

### 3.1 Conception & Découplage
- La vue n'altère en aucun cas les données du moteur.
- Elle utilise `tk.Canvas` pour dessiner les différentes formes (cases, mines en forme de croix rouge, disques pour les pions avec leur numéro).
- Elle intègre un bandeau supérieur affichant le statut de la partie : tour du joueur, attente du placement, victoire ou match nul.
- Elle reçoit également les notifications de calcul de l'algorithme MCTS via `show_thinking(iterations)` pour informer l'utilisateur du nombre de simulations en temps réel.

### 3.2 Synchronisation Événementielle sans Gel
Pour attendre un clic de souris sans bloquer la boucle d'événements de Tkinter (ce qui figerait l'affichage sous Windows/Linux/macOS), la méthode `ask_move(game)` utilise :
```python
self.__wait_var = tk.IntVar(self.__root, value=0)
...
while self.__clicked is None and not self.__closed:
    self.__root.wait_variable(self.__wait_var)
```
Lorsqu'un clic gauche survient sur une case autorisée, le callback événementiel `__on_click(event)` enregistre la cellule et incrémente `self.__wait_var`, débloquant instantanément `ask_move`.
