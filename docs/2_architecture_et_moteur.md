# Doc 2 — Architecture Orientée Objet & Moteur de Jeu

Ce document présente l'architecture logicielle globale du projet, les choix de conception orientée objet (POO), le respect du principe d'encapsulation, ainsi que l'implémentation détaillée du moteur central `ManicMinelayers` et de l'interface graphique Tkinter `BoardView`.

---

## 1. Principes de Conception & Encapsulation Stricte

Conformément au cahier des charges :
> *« Une approche orientée objet est obligatoire et le principe d'encapsulation devra être scrupuleusement respecté. Dans le cas contraire le projet sera directement ajourné. »*

### 1.1 Protection des Données Membres
Tous les attributs de toutes les classes sont définis comme **strictement privés** au sens de Python, en utilisant le préfixe à double soulignement (`__`). Cela active le mécanisme de renommage d'attributs (*name mangling*) qui empêche l'accès accidentel ou direct depuis l'extérieur.

### 1.2 Interfaces Publiques Immuables et Défensives
- Aucune donnée mutable n'est exposée telle quelle. Par exemple, la méthode `board()` de `ManicMinelayers` convertit la matrice interne en un `tuple` de `tuples` :
  ```python
  def board(self):
      return tuple(tuple(row) for row in self.__board)
  ```
  Un appelant extérieur (comme une IA ou une heuristique) ne peut en aucun cas altérer les cellules de la grille en écrivant `game.board()[r][c] = ...`.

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

| Méthode | Paramètres | Retour | Complexité | Description |
| :--- | :--- | :--- | :--- | :--- |
| `__init__` | `rows=5, cols=10` | `None` | $O(m \times n)$ | Initialise le plateau vide et les structures. |
| `get_rows` | aucun | `int` | $O(1)$ | Retourne la hauteur $m$. |
| `get_cols` | aucun | `int` | $O(1)$ | Retourne la largeur $n$. |
| `get_current_player` | aucun | `int` | $O(1)$ | Retourne l'identifiant du joueur actif. |
| `get_winner` | aucun | `Optional[int]`| $O(1)$ | Retourne le gagnant ($1$, $2$ ou `None`). |
| `get_move_count` | aucun | `int` | $O(1)$ | Nombre de demi-coups joués. |
| `get_last_move` | aucun | `Optional[tuple]` | $O(1)$ | Dernier coup joué `(joueur, départ, arrivée)`. |
| `opponent` | `player: int` (static) | `int` | $O(1)$ | Retourne l'adversaire ($1 \leftrightarrow 2$). |
| `is_over` | aucun | `bool` | $O(1)$ | Indique si la partie est terminée. |
| `is_draw` | aucun | `bool` | $O(1)$ | Indique si le résultat est un match nul. |
| `is_inside` | `row: int, col: int` | `bool` | $O(1)$ | Vérifie si la case est dans les limites. |
| `cell` | `row: int, col: int` | `int` | $O(1)$ | Retourne la valeur de la case. |
| `is_empty` | `row: int, col: int` | `bool` | $O(1)$ | Indique si la case est valide et vide. |
| `board` | aucun | `tuple` | $O(m \times n)$ | Copie immuable de la grille. |
| `position` | `player: int` | `Optional[tuple]`| $O(1)$ | Coordonnées actuelles du pion. |
| `start_column` | `player: int` | `int` | $O(1)$ | Colonne de départ ($0$ ou $n-1$). |
| `is_placement_phase` | aucun | `bool` | $O(1)$ | Vrai si le pion du joueur actif n'est pas posé. |
| `state_key` | aucun | `tuple` | $O(m \times n)$ | Clé immuable hachable de l'état. |
| `available_moves` | `player: int` | `list[tuple]` | $O(1)$ | Liste des coups licites d'un joueur. |
| `legal_moves` | aucun | `list[tuple]` | $O(1)$ | Coups légaux du joueur ayant le trait. |
| `is_legal` | `move: tuple` | `bool` | $O(1)$ | Vérifie si un coup est autorisé. |
| `play` | `move: tuple` | `None` | $O(1)$ | Applique un coup et met à jour l'arbitrage. |
| `undo` | aucun | `None` | $O(1)$ | Annule le dernier coup joué. |
| `copy` | aucun | `ManicMinelayers` | $O(m \times n)$ | Duplication indépendante ultra-rapide. |
| `play_game` | `p1, p2, view=None` | `Optional[int]` | Variable | Déroule une partie complète. |

---

## 3. L'Interface Graphique `BoardView` (Tkinter)

Située dans [`src/manic_minelayers/gui/board_view.py`](../src/manic_minelayers/gui/board_view.py), `BoardView` affiche graphiquement l'état du jeu et permet aux humains de cliquer pour jouer.

### 3.1 Conception & Découplage
- La vue n'altère en aucun cas les données du moteur.
- Elle utilise `tk.Canvas` pour dessiner les formes vectorielles (cases, mines en forme de croix rouge, disques pour les pions avec leur numéro).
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
