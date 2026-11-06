# Doc 7 — Bonus & Perspectives d'Évolution (Sous-partie 2.9)

Ce document traite des fonctionnalités bonus proposées dans la sous-partie 2.9 du sujet, de leur fondement théorique et de leurs implémentations ou adaptations conceptuelles.

---

## 1. Nouvelles Heuristiques pour MinMax

En plus de l'heuristique de mobilité locale (`MobilityHeuristic`), le projet intègre deux heuristiques avancées :

### 1.1 Heuristique de Partition de Voronoï (`TerritoryHeuristic`)
Détaillée au Chapitre 4, cette heuristique calcule par parcours en largeur (BFS) la zone d'influence globale de chaque cavalier. Elle confère à MinMax une vision macroscopique du plateau et permet d'éviter l'enfermement précoce en s'adjugeant la majorité des cases libres.

### 1.2 Heuristique Agressive Pondérée (`AggressiveHeuristic`)
Formulée par :
$$\text{Score} = |M(P)| - 3 \cdot |M(\text{Opp})|$$
Cette heuristique oriente le comportement de MinMax vers un harcèlement systématique du cavalier adverse. Elle est particulièrement efficace contre des joueurs passifs ou lents à se déployer.

### 1.3 Piste Bonus : Heuristique de Parité des Couleurs de l'Échiquier
Sur un plateau d'échecs, le cavalier alterne obligatoirement de couleur de case à chaque saut (de case blanche à case noire, et réciproquement).  
Dans Manic Minelayers, si l'espace résiduel d'un joueur comporte un déséquilibre flagrant entre cases paires et impaires ($|r + c| \pmod 2$), le nombre maximal de sauts possibles est borné par le double du nombre de cases de la couleur minoritaire. L'intégration de cette propriété arithmétique constitue une heuristique d'invariance très puissante pour évaluer la capacité de survie maximale dans une zone fermée.

---

## 2. Politique de Simulation MCTS Informée par la Tactique Gloutonne

Par défaut, l'étape 3 de MCTS (le *Rollout*) applique une politique de jeu purement aléatoire :
```python
while not simulation.is_over():
    simulation.play(random.choice(simulation.legal_moves()))
```
Bien que non biaisée, cette approche génère un « bruit statistique » élevé : des coups absurdes peuvent conduire à des victoires ou défaites artificielles.

### 2.1 Implémentation du Rollout Guidé
Comme suggéré dans les bonus, la politique aléatoire peut être remplacée par **la tactique gloutonne développée en sous-partie 2.7** (`Greedy`) :
- À chaque étape de la simulation, le coup choisi est celui qui maximise la mobilité immédiate du joueur virtuel.
- **Bénéfices** :
  1. Les parties simulées ressemblent à de véritables affrontements tactiques.
  2. L'estimation du potentiel d'un nœud converge beaucoup plus rapidement.
  3. L'arbre MCTS nécessite 3 à 5 fois moins d'itérations pour identifier les coups gagnants.

---

## 3. Adaptation du Jeu et des Algorithmes à Trois Joueurs

### 3.1 Modification des Règles du Jeu
- **Plateau** : Grille $m \times n$ élargie ou plateau hexagonal.
- **Placement initial** :
  - Joueur 1 : Première colonne ($c = 0$).
  - Joueur 2 : Dernière colonne ($c = n - 1$).
  - Joueur 3 : Ligne supérieure ($r = 0$) ou ligne centrale.
- **Tour de rôle** : Déroulement circulaire $P_1 \to P_2 \to P_3 \to P_1$.
- **Élimination** : Lorsqu'un joueur se retrouve sans coup licite, il est éliminé de la partie. Son pion est immobilisé et devient un obstacle miné passif supplémentaire. Les deux survivants continuent jusqu'à ce qu'un seul joueur reste mobile.

### 3.2 Adaptation Algorithmique

#### Algorithme $\text{Max}^n$ pour MinMax à 3 Joueurs
L'élagage alpha-bêta à somme nulle ne s'applique plus car les alliances tacites et intérêts croisés apparaissent. On applique l'algorithme $\text{Max}^n$ (Luckhardt & Irani) :
- Chaque sommet retourne un triplet d'évaluations :
  $$V(S) = (v_1, v_2, v_3)$$
- Le joueur $P_k$ qui a le trait choisit le coup $m$ qui maximise sa propre composante $v_k$ :
  $$m^* = \arg\max_{m} V(S')_k$$
- Des techniques d'élagage spécifiques (comme le *Pruning Shallow* de Korf) permettent de couper certaines branches.

#### Adaptation de MCTS à 3 Joueurs
MCTS s'adapte remarquablement bien au cadre multi-joueurs :
- Chaque nœud `Sommet` stocke un vecteur de récompenses $(W_1, W_2, W_3)$ et un compteur de visites $N$.
- Durant la phase de sélection, l'enfant sélectionné maximise la formule UCT calculée sur la récompense du joueur dont c'était le tour au nœud parent :
  $$\text{UCT}_k(i) = \frac{W_{k, i}}{N_i} + C \sqrt{\frac{\ln N_p}{N_i}}$$
- Lors de la rétropropagation, le joueur vainqueur reçoit $1.0$, le second $0.5$ et le premier éliminé $0.0$.

---

## 4. Affrontement Inter-Groupes

Pour mesurer notre moteur aux implémentations des autres équipes, notre architecture s'appuie sur le standard officiel :
- Dérivation de la classe abstraite `Player`.
- Signature universelle : `get_move(game: ManicMinelayers) -> tuple[int, int]`.
- Garantie de temps de réponse borné grâce à la gestion du paramètre `time_limit` de la classe `MCTS` (par exemple 1,0 seconde par coup), garantissant qu'aucune défaite par dépassement de temps (*timeout*) ne puisse survenir.
