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
- **Générateur aléatoire isolé** : Plutôt que d'utiliser les fonctions globales du module `random`, la classe instancie son propre générateur : `self.__random = random.Random(seed)`. Cela permet de garantir une stricte reproductibilité des résultats lors des tests unitaires ou des tournois statistiques en fixant la graine (`seed`).
- **Encapsulation de l'état** : Il stocke la copie du jeu dans `self.__game = game.copy()`.
- **Sélection** :
  ```python
  def get_move(self, game):
      self.__game = game.copy()
      return self.__random.choice(self.__game.legal_moves())
  ```
- **Complexité** : Temps d'exécution en $O(1)$, sélection instantanée.

---

## 4. Une Autre Forme de Tactique : Classe `Greedy` (Sous-partie 2.7)

Fichier source : [`src/manic_minelayers/players/greedy.py`](../src/manic_minelayers/players/greedy.py)

La sous-partie 2.7 demande de :
> *« Concevoir une classe qui comporte une méthode qui retourne le coup à effectuer selon une tactique différente des précédentes. On déterminera ce coup par exemple de façon gloutonne mais sans anticiper plusieurs coups à l'avance comme l'algorithme MinMax. Il s'agira donc d'une étude de la position présente du jeu. »*

### 4.1 Principe Théorique de la Tactique Gloutonne

La tactique mise au point dans `Greedy` repose sur un **principe glouton d'expansion maximale à horizon 1** :
- L'algorithme n'explore aucune arborescence de jeu et ne cherche pas à deviner la riposte de l'adversaire.
- Il s'intéresse uniquement à la position immédiatement issue de chaque coup candidat.
- L'objectif prioritaire dans Manic Minelayers étant de ne jamais être bloqué, une position est considérée comme d'autant plus sûre qu'elle offre un grand nombre d'issues pour le tour suivant.

### 4.2 Algorithme Décisionnel

Soit $S$ l'état courant et $P$ le joueur actif. Soit $\mathcal{L}(S)$ l'ensemble des coups légaux.  
Pour chaque coup $m = (r, c) \in \mathcal{L}(S)$ :
1. Une simulation locale applique le coup sur une copie de jeu :
   $$S_m = \text{simulate}(S, m)$$
2. On compte le nombre de cases vides directement accessibles par le cavalier de $P$ depuis cette nouvelle case :
   $$\text{Score}(m) = |\text{available\_moves}(P, S_m)|$$
3. Le coup retenu est celui qui maximise cette mobilité :
   $$m^* = \arg\max_{m \in \mathcal{L}(S)} \text{Score}(m)$$

### 4.3 Implémentation

```python
class Greedy(Player):
    """Player choosing the move that directly leads to the biggest amount of possibilities."""

    def __init__(self, name="Greedy", seed=None):
        super().__init__(name)
        self.__random = random.Random(seed)
        self.__game = None

    def get_move(self, game):
        """Return the legal move (row, col) that maximizes the number of possible moves for the current player."""
        self.__game = game.copy()
        player = self.__game.get_current_player()
        legal_moves = self.__game.legal_moves()

        move_scores = {}
        for move in legal_moves:
            simulated_game = self.__game.copy()
            simulated_game.play(move)
            move_scores[move] = len(simulated_game.available_moves(player))

        return max(move_scores, key=move_scores.get)
```

### 4.4 Analyse des Performances Expérimentales

- **Contre StupideBot (100 parties)** :
  - **Greedy** : 70 victoires (**70%**)
  - **StupideBot** : 17 victoires (17%)
  - **Matchs nuls** : 13 (13%)
  - *Constat* : La stratégie gloutonne est immensément supérieure au hasard pur. En cherchant systématiquement des cases riches en sorties, elle évite les culs-de-sac où le joueur aléatoire s'enferme tout seul.

- **Contre MinMax-Territoire (100 parties)** :
  - **MinMax** : 86 victoires (**86%**)
  - **Greedy** : 0 victoire (**0%**)
  - **Matchs nuls** : 14 (14%)
  - *Constat* : Face à un joueur capable d'anticiper plusieurs coups à l'avance, la tactique gloutonne montre ses limites structurelles :
    - Elle ne pénalise pas l'adversaire (elle ne cherche pas à restreindre ses sorties).
    - Elle est myope : elle peut sauter sur une case à 8 sorties sans s'apercevoir que l'adversaire va lui barrer le passage au coup suivant.
