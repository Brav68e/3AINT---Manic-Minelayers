# Doc 5 — Modélisation de l'Arborescence & Algorithme MCTS

Ce document détaille l'implémentation de la recherche arborescente de Monte-Carlo (**Monte Carlo Tree Search - MCTS**), la classe récursive `Sommet` (sous-partie 2.5) et la classe décisionnelle `MCTS` (sous-partie 2.6).

---

## 1. Modélisation de l'Arborescence : Classe `Sommet` (Sous-partie 2.5)

Fichier source : [`src/manic_minelayers/players/sommet.py`](../src/manic_minelayers/players/sommet.py)

La classe `Sommet` modélise un nœud de l'arbre de recherche. Sa structure est **intrinsèquement récursive** : chaque sommet possède une référence vers un sommet parent et une liste de sommets enfants.

### 1.1 Attributs Membres

| Attribut | Type | Rôle |
| :--- | :--- | :--- |
| `WIN` | Constante classe = $1.0$ | Récompense attribuée pour une victoire. |
| `DRAW` | Constante classe = $0.5$ | Récompense attribuée pour un match nul. |
| `LOSS` | Constante classe = $0.0$ | Récompense attribuée pour une défaite. |
| `__game` | `ManicMinelayers` | Instance d'état du jeu correspondant à ce sommet. |
| `__parent` | `Optional[Sommet]` | Pointeur vers le nœud parent (`None` à la racine). |
| `__move` | `Optional[tuple]` | Coup ayant mené du parent à ce nœud. |
| `__player` | `int` | Joueur ayant joué ce coup. |
| `__children` | `list[Sommet]` | Liste des nœuds enfants déjà explorés. |
| `__untried_moves` | `list[tuple]` | Coups légaux restants à explorer depuis cet état. |
| `__visits` | `int` | Nombre total de simulations ayant traversé ce sommet ($N_i$). |
| `__score` | `float` | Cumul des récompenses obtenues ($W_i$). |

### 1.2 Formule UCT (Upper Confidence Bound for Trees)

Le choix de l'enfant à explorer durant la phase de sélection repose sur la formule d'arbitrage UCB1 :
$$\text{UCT}(i) = \frac{W_i}{N_i} + C \cdot \sqrt{\frac{\ln(N_p)}{N_i}}$$
- $\frac{W_i}{N_i}$ : **Terme d'exploitation** (score moyen pour le joueur ayant joué le coup).
- $\sqrt{\frac{\ln(N_p)}{N_i}}$ : **Terme d'exploration** (privilégie les nœuds peu visités relativement aux visites du parent $N_p$).
- $C$ : **Température** (constante d'exploration). Par défaut $C = \sqrt{2} \approx 1.414$.
- Si un enfant n'a jamais été visité ($N_i = 0$), sa valeur UCT est fixée à $+\infty$.

```python
def uct_value(self, temperature):
    if self.__visits == 0:
        return float("inf")
    exploration = math.sqrt(math.log(self.__parent.get_visits()) / self.__visits)
    return self.get_mean_score() + temperature * exploration
```

### 1.3 Méthodes Clés de la Classe `Sommet`
- `expand() -> Sommet` : Dépile un coup inexploré de `__untried_moves`, joue le coup sur un clone du jeu, crée l'enfant `Sommet`, l'ajoute à `__children` et le retourne.
- `best_child(temperature: float) -> Sommet` : Retourne l'enfant maximisant la valeur UCT.
- `most_visited_child() -> Sommet` : Retourne l'enfant cumulant le plus de visites ($N_i$), utilisé pour la décision finale.
- `update(winner: Optional[int]) -> None` : Incrémente `__visits` de 1 et ajoute $1.0$ (victoire), $0.5$ (nul) ou $0.0$ (défaite).
- `backpropagate(winner: Optional[int]) -> None` : Appelle `update(winner)` puis propage récursivement le résultat jusqu'à la racine via `__parent`.

---

## 2. L'Algorithme MCTS : Classe `MCTS` (Sous-partie 2.6)

Fichier source : [`src/manic_minelayers/players/mcts.py`](../src/manic_minelayers/players/mcts.py)

À chaque tour de jeu, `MCTS.get_move(game)` instancie une racine `Sommet(game)` et applique en boucle les 4 phases canoniques :

```mermaid
sequenceDiagram
    participant R as Racine (Sommet)
    participant N as Nœud Arbre
    participant S as Simulation (Rollout)
    loop Pour chaque itération
        R->>N: 1. Sélection (descente UCT)
        N->>N: 2. Expansion (nouveau Sommet)
        N->>S: 3. Simulation (coups aléatoires jusqu'à la fin)
        S-->>N: Vainqueur de la simulation
        N-->>R: 4. Rétropropagation (mise à jour visites et scores)
    end
```

### 2.1 Les 4 Étapes Détaillées

1. **Sélection** : En partant de la racine, on descend dans l'arbre tant que les nœuds sont saturés (pleinement développés) et non terminaux en choisissant l'enfant avec le meilleur score UCT :
   ```python
   node = root
   while not node.is_terminal():
       if not node.is_fully_expanded():
           node = node.expand()
           break
       node = node.best_child(self.__temperature)
   ```
2. **Expansion** : Si le nœud sélectionné n'est pas terminal et possède des coups non explorés, un nouvel enfant est créé par `node.expand()`.
3. **Simulation (Rollout)** : Depuis l'état du nouveau nœud, une partie fictive est déroulée jusqu'à la fin en jouant des coups légaux tirés uniformément au hasard :
   ```python
   simulation = node.get_game()
   while not simulation.is_over():
       simulation.play(random.choice(simulation.legal_moves()))
   ```
4. **Rétropropagation** : Le vainqueur `simulation.get_winner()` est remonté le long de la branche :
   ```python
   node.backpropagate(simulation.get_winner())
   ```

---

## 3. Paramètres de Configuration

Le constructeur de `MCTS` permet d'ajuster finement son comportement :

```python
bot = MCTS(
    name="MCTS",
    temperature=math.sqrt(2),
    max_iterations=1000,
    time_limit=2.0,
    progress_callback=view.show_thinking
)
```

- **`temperature`** : Équilibre exploration et exploitation. Une valeur élevée favorise la curiosité ; une valeur proche de 0 favorise les coups déjà éprouvés.
- **`max_iterations`** : Plafond strict du nombre de rollouts (par défaut $1000$ si `time_limit` est omis).
- **`time_limit`** : Limite temporelle en secondes (horloge monotone `time.monotonic()`).
- **Arrêt anticipé** : Si les deux contraintes sont fournies, la recherche s'arrête dès que l'un des deux seuils est atteint.
- **`progress_callback`** : Fonction appelée périodiquement (toutes les 25 simulations) avec le nombre de simulations effectuées pour actualiser l'interface graphique Tkinter en direct.
