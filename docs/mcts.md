# Monte-Carlo Tree Search (MCTS)

Cette page explique le fonctionnement du joueur MCTS du projet et les façons
de le configurer ou de modifier son comportement.

## Fichiers concernés

- [`mcts.py`](../src/manic_minelayers/players/mcts.py) orchestre la recherche.
- [`sommet.py`](../src/manic_minelayers/players/sommet.py) représente les états
  et les statistiques de l’arbre.
- [`board_view.py`](../src/manic_minelayers/gui/board_view.py) affiche le
  texte de progression dans l’interface.
- [`main.py`](../src/main.py) configure le joueur utilisé pour lancer une partie.

## Comment la recherche fonctionne

À chaque tour, MCTS construit un nouvel arbre à partir d’une copie de la
position courante. Il répète ensuite les quatre étapes suivantes :

1. **Sélection** : depuis la racine, il choisit les enfants déjà explorés avec
   la meilleure valeur UCT.
2. **Expansion** : dès qu’un nœud a encore des coups non explorés, il en choisit
   un au hasard et crée l’enfant correspondant.
3. **Simulation** : depuis cet enfant, il joue des coups légaux au hasard
   jusqu’à la fin de la partie.
4. **Rétropropagation** : il remonte de l’enfant à la racine et met à jour le
   nombre de visites et le score des nœuds selon le résultat simulé.

La valeur utilisée pour sélectionner un enfant est :

```text
score moyen + température × √(ln(visites du parent) / visites de l’enfant)
```

Le score moyen favorise les coups qui ont donné de bons résultats. Le terme
avec la température favorise les coups encore peu explorés. Une victoire vaut
1, un match nul 0,5 et une défaite 0 pour le joueur qui a joué le coup menant
au nœud. Après la recherche, MCTS joue le coup de la racine qui a reçu le plus
de visites.

## Régler le joueur

Les options se passent au constructeur de `MCTS` :

```python
bot = MCTS(
    "MCTS",
    temperature=0.5,
    max_iterations=1000,
    time_limit=5.0,
)
```

- `temperature` (défaut : `sqrt(2)`) règle l’équilibre entre exploitation et
  exploration. Une valeur élevée explore davantage de coups ; une valeur
  faible privilégie leur score moyen. À `0`, le terme d’exploration disparaît,
  mais l’expansion et les simulations restent aléatoires.
- `max_iterations` limite le nombre de simulations. Il doit être un entier
  positif ou `None`.
- `time_limit` limite la durée de recherche en secondes. Il doit être positif
  ou `None`.
- Si les deux limites sont fournies, la recherche s’arrête dès que l’une est
  atteinte. Le premier tour lance toujours au moins une simulation.
- Si aucune limite n’est donnée, le joueur utilise 1 000 simulations.

Pour tester rapidement, par exemple :

```python
bot = MCTS(max_iterations=100, temperature=0.5)
```

Pour laisser le temps décider du nombre de simulations :

```python
bot = MCTS(time_limit=2.0)
```

Après un appel à `get_move`, la propriété en lecture seule `bot.iterations`
indique le nombre de simulations effectuées au dernier tour.

## Afficher la progression

Un callback facultatif reçoit le nombre de simulations effectuées. Il est
appelé au démarrage avec `0`, puis toutes les 25 simulations et à la fin de la
recherche si le dernier compte n’est pas un multiple de 25.

Dans l’application graphique, le callback met à jour le texte d’état de la
fenêtre :

```python
bot = MCTS(
    max_iterations=1000,
    time_limit=5.0,
    progress_callback=view.show_thinking,
)
```

Sans interface, on peut fournir son propre callback, par exemple :

```python
bot = MCTS(
    max_iterations=100,
    progress_callback=lambda iterations: print(f"{iterations} simulations"),
)
```

## Modifier l’algorithme

- Pour changer la formule de sélection, modifier `uct_value` dans
  [`sommet.py`](../src/manic_minelayers/players/sommet.py). Cette formule
  affecte le compromis entre score et exploration.
- Pour changer le résultat attribué aux victoires, nuls et défaites, modifier
  `WIN`, `DRAW`, `LOSS` ou `update` dans ce même fichier. Les scores doivent
  rester cohérents avec le joueur auquel chaque nœud attribue ses résultats.
- Pour remplacer les simulations aléatoires par une stratégie plus informée,
  modifier la boucle de simulation dans `get_move` de
  [`mcts.py`](../src/manic_minelayers/players/mcts.py).
- Pour changer la fréquence ou le contenu de la progression, modifier les
  appels à `progress_callback` dans `get_move`, puis adapter
  `show_thinking` dans `board_view.py` si la signature du callback change.

Après une modification de l’algorithme, vérifier au minimum qu’un coup retourné
est légal, que les limites d’itérations et de temps sont respectées, et que la
progression ne change pas le résultat de la recherche.
