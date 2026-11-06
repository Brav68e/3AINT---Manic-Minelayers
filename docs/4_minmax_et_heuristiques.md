# Doc 4 — Algorithme MinMax et Heuristiques d'Évaluation

Ce document présente en détail l'algorithme **MinMax avec élagage Alpha-Bêta**, son optimisation par ordonnancement des coups, ainsi que les **trois heuristiques d'évaluation** conçues pour le projet.

---

## 1. Principe de l'Algorithme MinMax (Sous-partie 2.2)

Fichier source : [`src/manic_minelayers/players/minmax.py`](../src/manic_minelayers/players/minmax.py)

Dans un jeu à deux joueurs à somme nulle et information parfaite, chaque joueur cherche à maximiser son propre gain tout en sachant que l'adversaire s'efforce de le minimiser :
- À la racine, l'agent IA cherche le coup menant à la valeur d'évaluation maximale.
- Aux nœuds de profondeur impaire (tours de l'adversaire), on retient la valeur minimale.
- Aux nœuds de profondeur paire (tours de l'IA), on retient la valeur maximale.

---

## 2. Élagage Alpha-Bêta ($\alpha$-$\beta$ Pruning)

L'exploration brute de l'arbre est soumise à une explosion combinatoire en $O(b^d)$, où $b \le 8$ est le facteur de branchement et $d$ la profondeur. L'élagage Alpha-Bêta permet de couper les branches superflues sans modifier la valeur finale calculée :
- $\alpha$ : Valeur minimale garantie pour le joueur maximisant.
- $\beta$ : Valeur maximale tolérée par le joueur minimisant.

### 2.1 Conditions de Coupure
1. **Coupure Bêta (au niveau Max)** : Si la valeur évaluée d'un sous-arbre dépasse $\beta$, le joueur Min en amont évitera obligatoirement cette branche. La boucle s'interrompt immédiatement (`break`).
2. **Coupure Alpha (au niveau Min)** : Si la valeur évaluée descend en dessous de $\alpha$, le joueur Max en amont dispose déjà d'un coup plus avantageux ailleurs. La boucle s'interrompt immédiatement (`break`).

```python
if maximizing:
    value = -float("inf")
    for move in self.__ordered_moves():
        game.play(move)
        value = max(value, self.__alphabeta(depth - 1, alpha, beta, False))
        game.undo()
        alpha = max(alpha, value)
        if alpha >= beta:
            break  # Coupure Bêta
else:
    value = float("inf")
    for move in self.__ordered_moves():
        game.play(move)
        value = min(value, self.__alphabeta(depth - 1, alpha, beta, True))
        game.undo()
        beta = min(beta, value)
        if alpha >= beta:
            break  # Coupure Alpha
```

---

## 3. Optimisations Cruciales de l'Implémentation

### 3.1 Backtracking avec `play()` et `undo()`
Au lieu de cloner l'objet `ManicMinelayers` à chaque récursion, `MinMax` utilise une seule instance privée `self.__game` :
- Il joue un coup avec `game.play(move)`.
- Il appelle récursivement l'évaluation du sous-nœud.
- Il annule instantanément le coup avec `game.undo()`.
Cette approche supprime toute allocation dynamique lourde et accélère considérablement l'exploration.

### 3.2 Biais de Profondeur sur les Nœuds Terminaux
Pour distinguer une victoire immédiate d'une victoire lointaine :
- Si la position est gagnée : $\text{Score} = \text{WIN\_SCORE} + \text{depth}$ (avec $\text{WIN\_SCORE} = 1\,000\,000$). Une victoire à faible profondeur (depth élevé) obtient un score supérieur.
- Si la position est perdue : $\text{Score} = -\text{WIN\_SCORE} - \text{depth}$. L'IA choisit les branches retardant au maximum sa défaite.
- Si match nul : $\text{Score} = 0$.

### 3.3 Ordonnancement Heuristique des Coups
Pour maximiser les coupures $\alpha$-$\beta$, les coups candidats sont pré-triés dans `__ordered_moves()` :
1. Ils sont mélangés aléatoirement (`random.shuffle`) pour introduire une variabilité bienvenue entre deux parties identiques.
2. Ils sont triés par ordre décroissant du nombre de sorties potentielles de la case d'arrivée :
   ```python
   def __exits(self, cell):
       row, col = cell
       return sum(1 for d_row, d_col in self.__game.KNIGHT_MOVES
                  if self.__game.is_empty(row + d_row, col + d_col))
   ```
Les coups les plus prometteurs étant examinés en premier, l'intervalle $[\alpha, \beta]$ se resserre beaucoup plus vite, augmentant le taux de coupure.

---

## 4. Les Heuristiques d'Évaluation (Sous-parties 2.2 et 2.9)

Fichier source : [`src/manic_minelayers/players/heuristics.py`](../src/manic_minelayers/players/heuristics.py)

Lorsque la profondeur limite `depth == 0` est atteinte sans état terminal, la fonction heuristique évalue la qualité de la position courante pour le joueur.

```mermaid
classDiagram
    class Heuristic {
        -str __name
        +get_name() str
        +evaluate(game, player)* float
    }
    <<abstract>> Heuristic
    class MobilityHeuristic {
        +evaluate(game, player) float
    }
    class TerritoryHeuristic {
        +evaluate(game, player) float
        -__distances(game, start) dict
    }
    class AggressiveHeuristic {
        -int __weight
        +evaluate(game, player) float
    }
    Heuristic <|-- MobilityHeuristic
    Heuristic <|-- TerritoryHeuristic
    Heuristic <|-- AggressiveHeuristic
```

### 4.1 Heuristique 1 : Mobilité Locale (`MobilityHeuristic`)

- **Principe** : Différence instantanée de mobilité entre les deux joueurs.
- **Formule mathématique** :
  $$\text{Score}_{\text{Mobility}}(S, P) = |M(P)| - |M(\text{Opp})|$$
  où $M(P) = \text{available\_moves}(P)$ désigne les coups disponibles pour $P$, et $\text{Opp} = \text{opponent}(P)$.
- **Intérêt** :
  - Calcul instantané ($O(1)$).
  - Pousse le joueur à conserver des échappatoires tout en étouffant le pion adverse.

### 4.2 Heuristique 2 : Territoire / Partition de Voronoï (`TerritoryHeuristic`)

- **Principe** : Évaluation globale de l'espace contrôlé sur l'ensemble de la grille.
- **Algorithme** :
  1. Deux parcours en largeur (BFS) mesurent la distance minimale en sauts de cavalier pour atteindre chaque case vide du plateau depuis la position de $P$ et depuis celle de $\text{Opp}$ :
     ```python
     def __distances(game, start):
         distances = {}
         if start is None:
             return distances
         queue = deque([(start, 0)])
         while queue:
             (row, col), distance = queue.popleft()
             for d_row, d_col in game.KNIGHT_MOVES:
                 cell = (row + d_row, col + d_col)
                 if cell not in distances and game.is_empty(*cell):
                     distances[cell] = distance + 1
                     queue.append((cell, distance + 1))
         return distances
     ```
  2. Chaque case vide $c$ est attribuée au joueur qui peut l'atteindre strictement le premier :
     $$\text{Propriétaire}(c) = \begin{cases}
     P & \text{si } d(P, c) < d(\text{Opp}, c) \\
     \text{Opp} & \text{si } d(\text{Opp}, c) < d(P, c)
     \end{cases}$$
  3. Le score final est le différentiel de cases contrôlées :
     $$\text{Score}_{\text{Territory}}(S, P) = |\{c \mid \text{Propriétaire}(c) = P\}| - |\{c \mid \text{Propriétaire}(c) = \text{Opp}\}|$$
- **Intérêt** :
  - Détecte l'enfermement avant même qu'il ne se produise.
  - Incite le cavalier à scinder la grille en deux pour s'adjuger la plus grande zone libre.

### 4.3 Heuristique 3 (Bonus) : Mobilité Agressive (`AggressiveHeuristic`)

- **Principe** : Variateur de mobilité accordant une priorité prépondérante à l'étouffement adverse.
- **Formule mathématique** :
  $$\text{Score}_{\text{Aggressive}}(S, P) = |M(P)| - w \cdot |M(\text{Opp})| \quad (\text{avec } w = 3)$$
- **Intérêt** :
  - Joueur prédateur cherchant à bloquer l'adversaire à tout prix.
  - Redoutable contre les joueurs passifs, mais risqué face à un algorithme MCTS capable de contourner ses attaques téméraires.
