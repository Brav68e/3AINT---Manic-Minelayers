# Documentation Technique Complète — Manic Minelayers

Projet d'Intelligence Artificielle & Théorie des Jeux  
Module : **Prise de décision et algorithmique des jeux**  
Langage : **Python 3.10+ (Approche Orientée Objet stricte & Tkinter)**  

---

## Table des Matières

1. [Introduction & Règles du Jeu](#1-introduction--règles-du-jeu)
   - [1.1 Contexte et Objectif](#11-contexte-et-objectif)
   - [1.2 Mécaniques de Déplacement](#12-mécaniques-de-déplacement)
   - [1.3 Phase Initiale de Placement](#13-phase-initiale-de-placement)
   - [1.4 Marquage Irréversible des Cases](#14-marquage-irréversible-des-cases)
   - [1.5 Conditions de Fin de Partie, Victoire et Nulle](#15-conditions-de-fin-de-partie-victoire-et-nulle)
   - [1.6 Modélisation Mathématique de l'État de Jeu](#16-modélisation-mathématique-de-létat-de-jeu)
2. [Architecture Logicielle & Principes Orientés Objet](#2-architecture-logicielle--principes-orientés-objet)
   - [2.1 Respect Scrupuleux de l'Encapsulation](#21-respect-scrupuleux-de-lencapsulation)
   - [2.2 Diagramme de Classes Global](#22-diagramme-de-classes-global)
   - [2.3 Rôle et Relations entre les Classes](#23-rôle-et-relations-entre-les-classes)
   - [2.4 Vérification de la Présence de l'Instance ManicMinelayers](#24-vérification-de-la-présence-de-linstance-manicminelayers)
3. [Moteur de Jeu : Classe ManicMinelayers (Sous-partie 2.1)](#3-moteur-de-jeu--classe-manicminelayers-sous-partie-21)
   - [3.1 Choix des Structures de Données](#31-choix-des-structures-de-données)
   - [3.2 Attributs Détaillés](#32-attributs-détaillés)
   - [3.3 Méthodes Détaillées](#33-méthodes-détaillées)
   - [3.4 Algorithme de Détection d'État Terminal](#34-algorithme-de-détection-détat-terminal)
   - [3.5 Backtracking Rapide par `play()` et `undo()`](#35-backtracking-rapide-par-play-et-undo)
4. [Interface Graphique : Classe BoardView (Sous-partie 2.1)](#4-interface-graphique--classe-boardview-sous-partie-21)
   - [4.1 Architecture Découplée Modèle-Vue](#41-architecture-découplée-modèle-vue)
   - [4.2 Attributs et Paramètres](#42-attributs-et-paramètres)
   - [4.3 Méthodes et Gestion des Événements Tkinter](#43-méthodes-et-gestion-des-événements-tkinter)
5. [Joueur Humain : Classe Human (Sous-partie 2.3)](#5-joueur-humain--classe-human-sous-partie-23)
   - [5.1 Fonctionnement & Sélection à la Souris](#51-fonctionnement--sélection-à-la-souris)
   - [5.2 Attributs et Méthodes](#52-attributs-et-méthodes)
6. [Joueur Aléatoire : Classe StupideBot (Sous-partie 2.4)](#6-joueur-aléatoire--classe-stupidebot-sous-partie-24)
   - [7.1 Principe Décisionnel & Reproductibilité](#61-principe-décisionnel--reproductibilité)
   - [7.2 Attributs et Méthodes](#62-attributs-et-méthodes)
7. [Autre Tactique : Classe Greedy (Sous-partie 2.7)](#7-autre-tactique--classe-greedy-sous-partie-27)
   - [7.1 Fondement Théorique de l'Approche Gloutonne](#71-fondement-théorique-de-lapproche-gloutonne)
   - [7.2 Algorithme d'Évaluation Instantanée](#72-algorithme-dévaluation-instantanée)
   - [7.3 Attributs et Méthodes](#73-attributs-et-méthodes)
   - [7.4 Analyse Critique : Atouts et Vulnérabilités](#74-analyse-critique--atouts-et-vulnérabilités)
8. [Algorithme MinMax & Élagage Alpha-Bêta : Classe MinMax (Sous-partie 2.2)](#8-algorithme-minmax--élagage-alpha-bêta--classe-minmax-sous-partie-22)
   - [8.1 Théorie des Jeux à Somme Nulle & Arbre MinMax](#81-théorie-des-jeux-à-somme-nulle--arbre-minmax)
   - [8.2 Principe et Implémentation de l'Élagage Alpha-Bêta](#82-principe-et-implémentation-de-lélagage-alpha-bêta)
   - [8.3 Ordonnancement Heuristique des Coups pour Optimiser les Coupures](#83-ordonnancement-heuristique-des-coups-pour-optimiser-les-coupures)
   - [8.4 Biais de Profondeur sur les Feuilles Terminales](#84-biais-de-profondeur-sur-les-feuilles-terminales)
   - [8.5 Attributs et Méthodes](#85-attributs-et-méthodes)
9. [Heuristiques d'Évaluation de MinMax](#9-heuristiques-dévaluation-de-minmax)
   - [9.1 Classe de Base Abstraite Heuristic](#91-classe-de-base-abstraite-heuristic)
   - [9.2 Heuristique 1 : Mobilité Locale (MobilityHeuristic)](#92-heuristique-1--mobilité-locale-mobilityheuristic)
   - [9.3 Heuristique 2 : Territoire & Partition de Voronoï (TerritoryHeuristic)](#93-heuristique-2--territoire--partition-de-voronoï-territoryheuristic)
   - [9.4 Heuristique 3 (Bonus) : Mobilité Agressive (AggressiveHeuristic)](#94-heuristique-3-bonus--mobilité-agressive-aggressiveheuristic)
   - [9.5 Tableau Comparatif des Heuristiques](#95-tableau-comparatif-des-heuristiques)
10. [Modélisation de l'Arborescence MCTS : Classe Sommet (Sous-partie 2.5)](#10-modélisation-de-larborescence-mcts--classe-sommet-sous-partie-25)
    - [10.1 Définition Récursive du Nœud de Jeu](#101-définition-récursive-du-nœud-de-jeu)
    - [10.2 Formule UCB1 / UCT et Gestion de la Température](#102-formule-ucb1--uct-et-gestion-de-la-température)
    - [10.3 Attributs et Méthodes](#103-attributs-et-méthodes)
11. [Recherche Arborescente de Monte-Carlo : Classe MCTS (Sous-partie 2.6)](#11-recherche-arborescente-de-monte-carlo--classe-mcts-sous-partie-26)
    - [11.1 Les Quatre Phases de l'Algorithme MCTS](#111-les-quatre-phases-de-lalgorithme-mcts)
    - [11.2 Politiques de Simulation (Rollout) et Critères d'Arrêt](#112-politiques-de-simulation-rollout-et-critères-darrêt)
    - [11.3 Sélection du Coup Final & Suivi Visuel de Progression](#113-sélection-du-coup-final--suivi-visuel-de-progression)
    - [11.4 Attributs et Méthodes](#114-attributs-et-méthodes)
12. [Concours d'IA & Analyse Empirique : Classe Arena (Sous-partie 2.8)](#12-concours-dia--analyse-empirique--classe-arena-sous-partie-28)
    - [12.1 Protocole Expérimental Headless & Gestion de l'Alternance](#121-protocole-expérimental-headless--gestion-de-lalternance)
    - [12.2 Résultats Statistiques des Confrontations (100 et 50 parties)](#122-résultats-statistiques-des-confrontations-100-et-50-parties)
    - [12.3 Analyse de l'Avantage du Premier Joueur (First-Move Advantage)](#123-analyse-de-lavantage-du-premier-joueur-first-move-advantage)
    - [12.4 Comparaison des Complexités et Passage à l'Échelle](#124-comparaison-des-complexités-et-passage-à-léchelle)
13. [Bonus & Perspectives d'Évolution (Sous-partie 2.9)](#13-bonus--perspectives-dévolution-sous-partie-29)
    - [13.1 Rollout MCTS Guidé par l'Approche Gloutonne](#131-rollout-mcts-guidé-par-lapproche-gloutonne)
    - [13.2 Adaptation des Règles et Algorithmes à Trois Joueurs](#132-adaptation-des-règles-et-algorithmes-à-trois-joueurs)
    - [13.3 Standardisation pour Matchs Inter-Groupes](#133-standardisation-pour-matchs-inter-groupes)
14. [Guide d'Exécution & Structure des Fichiers](#14-guide-dexécution--structure-des-fichiers)

---

## 1. Introduction & Règles du Jeu

### 1.1 Contexte et Objectif

**Manic Minelayers** est un jeu de stratégie combinatoire abstrait pour deux joueurs, à information parfaite, à somme nulle et sans hasard intrinsèque. Il combine le déplacement géométrique du cavalier du jeu d'échecs et une mécanique d'épuisement progressif de l'espace rappelant le jeu d'arcade *Tron* ou le jeu mathématique de l'*Obstruction*.

Le jeu se déroule sur une grille rectangulaire de dimensions $m \times n$, où $m$ est le nombre de lignes et $n$ le nombre de colonnes. Par défaut :
$$m = 5 \quad \text{et} \quad n = 10$$
La configuration $m = n$ (plateau carré) est parfaitement prise en charge.

Deux joueurs s'affrontent :
- **Joueur 1** (pion bleu, noté $1$)
- **Joueur 2** (pion vert, noté $2$)

L'objectif fondamental est d'**isoler et bloquer complètement le pion adverse** tout en préservant au moins un coup licite pour soi-même.

### 1.2 Mécaniques de Déplacement

Chaque joueur déplace un unique pion sur la grille. Les déplacements s'effectuent strictement selon le mouvement du **cavalier aux échecs** (mouvement en « L ») :
- Deux cases dans une direction (horizontale ou verticale) suivies d'une case dans la direction orthogonale.
- Mathématiquement, depuis une position $(r, c)$, un déplacement valide $(r', c')$ vérifie :
$$\{(r'-r, c'-c)\} \in \{(\pm 2, \pm 1), (\pm 1, \pm 2)\}$$
Il existe ainsi au maximum $8$ déplacements candidats depuis une position donnée :
$$\begin{array}{cccc}
(-2, -1) & (-2, +1) & (+2, -1) & (+2, +1) \\
(-1, -2) & (-1, +2) & (+1, -2) & (+1, +2)
\end{array}$$

Une case d'arrivée n'est accessible que si elle est située à l'intérieur du plateau ($0 \le r' < m$ et $0 \le c' < n$) et si elle est **strictement vide**. Le cavalier peut « sauter » par-dessus les cases intermédiaires minées ou occupées, sans être gêné par leur contenu.

### 1.3 Phase Initiale de Placement

La partie débute par une phase d'initialisation en deux temps :
1. **Joueur 1** dépose son pion sur n'importe quelle case de la **première colonne** ($c = 0$).
2. **Joueur 2** dépose son pion sur n'importe quelle case de la **dernière colonne** ($c = n - 1$).

Pendant cette phase de placement, aucune case n'est marquée. Dès que le Joueur 2 a placé son pion, la phase de déplacement commence immédiatement, le Joueur 1 jouant le premier mouvement de cavalier.

### 1.4 Marquage Irréversible des Cases

Lorsqu'un pion quitte une case $(r, c)$, celle-ci est **définitivement marquée d'une mine** (valeur symbolique $-1$, représentée visuellement par une croix rouge). 
- Les marques laissées par les deux joueurs ne sont **pas différenciées**.
- Une case marquée ne sera plus jamais considérée comme vide.
- Aucun pion ne pourra plus jamais s'y arrêter.
- Le plateau se densifie donc irréversiblement à chaque demi-coup joué.

### 1.5 Conditions de Fin de Partie, Victoire et Nulle

La fin de partie est vérifiée de manière réactive dès qu'un joueur effectue son déplacement :
1. **Victoire** : Si le joueur adverse ne possède plus aucun coup valide disponible alors que le joueur qui vient de jouer dispose d'au moins un déplacement licite, ce dernier est déclaré vainqueur.
2. **Match Nul** : Si le joueur adverse est bloqué et que le joueur actif se retrouve simultanément bloqué (aucun coup disponible s'il devait rejouer), la partie est déclarée nulle (`Draw`).
3. **Poursuite** : Tant que le joueur dont c'est le tour possède au moins un coup licite, la partie continue.

### 1.6 Modélisation Mathématique de l'État de Jeu

Un état du jeu à un instant $t$ est un quadruplet formel :
$$S_t = \langle B_t, p_1, p_2, J_t \rangle$$
où :
- $B_t \in \{0, -1, 1, 2\}^{m \times n}$ est la matrice représentant la grille :
  $$B_t[r][c] = \begin{cases} 
  0 & \text{si la case est vide (EMPTY)} \\
  -1 & \text{si la case est marquée (MARK)} \\
  1 & \text{si le pion du Joueur 1 s'y trouve} \\
  2 & \text{si le pion du Joueur 2 s'y trouve}
  \end{cases}$$
- $p_1 \in (\{0, \dots, m-1\} \times \{0, \dots, n-1\}) \cup \{\text{None}\}$ est la position courante du Joueur 1.
- $p_2 \in (\{0, \dots, m-1\} \times \{0, \dots, n-1\}) \cup \{\text{None}\}$ est la position courante du Joueur 2.
- $J_t \in \{1, 2\}$ est le joueur ayant le trait.

---

## 2. Architecture Logicielle & Principes Orientés Objet

### 2.1 Respect Scrupuleux de l'Encapsulation

Conformément aux exigences méthodologiques imposées :
- **Attributs privés stricts** : Toutes les données membres critiques des classes sont protégées par le mécanisme de mangling de Python (préfixe `__`). Aucun attribut interne n'est accessible directement depuis l'extérieur.
- **Accesseurs en lecture seule (Getters)** : L'exposition de l'état se fait exclusivement au travers de méthodes dédiées (`get_rows()`, `get_cols()`, `get_current_player()`, `get_winner()`, etc.).
- **Immuabilité défensive** : La méthode `board()` de `ManicMinelayers` retourne un `tuple` de `tuples` d'entiers immuable, interdisant formellement toute modification clandestine de la matrice interne par un joueur ou une heuristique malveillante.
- **Isolation des processus de recherche** : La boucle de jeu `play_game()` fournit à chaque joueur une copie indépendante (`game.copy()`), garantissant qu'aucune IA ne puisse altérer l'état réel de la partie lors de ses simulations.

### 2.2 Diagramme de Classes Global

Le diagramme suivant synthétise l'architecture orientée objet du projet :

```mermaid
classDiagram
    class Player {
        -str __name
        +get_name() str
        +get_move(game) tuple*
        +__str__() str
    }
    <<abstract>> Player

    class Human {
        -BoardView __view
        -ManicMinelayers __game
        +get_view() BoardView
        +get_move(game) tuple
    }

    class StupideBot {
        -Random __random
        -ManicMinelayers __game
        +get_move(game) tuple
    }

    class Greedy {
        -Random __random
        -ManicMinelayers __game
        +get_move(game) tuple
    }

    class MinMax {
        -int __depth
        -Heuristic __heuristic
        -ManicMinelayers __game
        -int __player
        -int __nodes
        +get_depth() int
        +get_heuristic() Heuristic
        +get_nodes_explored() int
        +get_move(game) tuple
        -__alphabeta(depth, alpha, beta, maximizing) float
        -__ordered_moves() list
        -__exits(cell) int
    }

    class MCTS {
        -float __temperature
        -int __max_iterations
        -float __time_limit
        -Callable __progress_callback
        -int __iterations
        -ManicMinelayers __game
        +iterations int
        +get_move(game) tuple
    }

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
        +get_weight() int
        +evaluate(game, player) float
    }

    class Sommet {
        -ManicMinelayers __game
        -Sommet __parent
        -tuple __move
        -int __player
        -list __children
        -list __untried_moves
        -int __visits
        -float __score
        +get_game() ManicMinelayers
        +get_visits() int
        +get_score() float
        +get_mean_score() float
        +is_terminal() bool
        +is_fully_expanded() bool
        +expand() Sommet
        +uct_value(temperature) float
        +best_child(temperature) Sommet
        +most_visited_child() Sommet
        +update(winner)
        +backpropagate(winner)
    }

    class ManicMinelayers {
        -int __rows
        -int __cols
        -list __board
        -dict __positions
        -int __current_player
        -bool __over
        -int __winner
        -list __history
        +get_rows() int
        +get_cols() int
        +get_current_player() int
        +get_winner() int
        +is_over() bool
        +is_draw() bool
        +cell(row, col) int
        +board() tuple
        +position(player) tuple
        +legal_moves() list
        +available_moves(player) list
        +play(move)
        +undo()
        +copy() ManicMinelayers
        +play_game(p1, p2, view) int
    }

    class BoardView {
        -int __cell_size
        -int __delay_ms
        -Tk __root
        -Canvas __canvas
        -Label __status
        -IntVar __wait_var
        +display(game, highlight)
        +ask_move(game) tuple
        +pause(delay_ms)
        +show_thinking(iterations)
        +close()
    }

    class Arena {
        +Player player1
        +Player player2
        +play(number_of_games) dict
        +plot_results(number_of_games) dict
    }

    Player <|-- Human
    Player <|-- StupideBot
    Player <|-- Greedy
    Player <|-- MinMax
    Player <|-- MCTS
    Heuristic <|-- MobilityHeuristic
    Heuristic <|-- TerritoryHeuristic
    Heuristic <|-- AggressiveHeuristic

    Human o-- BoardView
    Human o-- ManicMinelayers
    StupideBot o-- ManicMinelayers
    Greedy o-- ManicMinelayers
    MinMax o-- ManicMinelayers
    MinMax o-- Heuristic
    MCTS o-- ManicMinelayers
    MCTS ..> Sommet
    Sommet o-- ManicMinelayers
    Sommet o-- Sommet : children / parent
    Arena o-- Player : player1, player2
    Arena ..> ManicMinelayers
```

### 2.3 Rôle et Relations entre les Classes

- **Modèle (Moteur de Jeu)** : `ManicMinelayers` gère les règles, la grille, les déplacements légaux et l'arbitrage. Il est totalement indépendant de l'affichage.
- **Vue** : `BoardView` implémente le rendu graphique avec Tkinter. Elle observe le modèle en lecture seule et informe le contrôleur lors d'un clic de souris.
- **Contrôleur / Joueurs** : Dérivés de la classe abstraite `Player`, ils reçoivent l'état du jeu via leur méthode polymorphe `get_move(game)` et renvoient un coup `(row, col)`.
- **Arborescence & Nœuds** : `Sommet` modélise l'arborescence récursive pour l'algorithme MCTS en embarquant les statistiques locales et son propre état `ManicMinelayers`.
- **Tournoi** : `Arena` orchestre les confrontations automatisées et agrège les métriques de victoires.

### 2.4 Vérification de la Présence de l'Instance ManicMinelayers

La directive du sujet stipule impérativement :  
> *« Chacune des classes des sous-parties 2.2, 2.3, 2.4, 2.5, 2.6 et 2.7 devra contenir a minima une instance de la classe ManicMinelayers implémentée dans la sous-partie 2.1. »*

Cette contrainte est scrupuleusement respectée dans chaque fichier source du projet :
- **Sous-partie 2.2 (`MinMax`)** : Déclare `self.__game = None` dans `__init__`, et stocke la copie de recherche `self.__game = game.copy()` au début de `get_move()`.
- **Sous-partie 2.3 (`Human`)** : Déclare `self.__game = None` dans `__init__`, et assigne `self.__game = game.copy()` lors de la sollicitation de l'utilisateur.
- **Sous-partie 2.4 (`StupideBot`)** : Déclare `self.__game = None` dans `__init__`, et clone l'état `self.__game = game.copy()` pour évaluer les coups licites.
- **Sous-partie 2.5 (`Sommet`)** : Contient `self.__game = game.copy()` dans son constructeur pour chaque nœud de l'arbre MCTS.
- **Sous-partie 2.6 (`MCTS`)** : Initialise `self.__game = None` dans `__init__`, et clone l'état racine `self.__game = game.copy()` lors de chaque prise de décision.
- **Sous-partie 2.7 (`Greedy`)** : Déclare `self.__game = None` dans `__init__`, et instancie `self.__game = game.copy()` pour simuler ses projections gloutonnes.

---

## 3. Moteur de Jeu : Classe ManicMinelayers (Sous-partie 2.1)

### 3.1 Choix des Structures de Données

Le moteur central repose sur trois structures de données optimisées :

1. **Plateau (`self.__board`)** :
   - Structure : `list[list[int]]` de dimensions $m \times n$.
   - Justification : Accès direct en $O(1)$ à n'importe quelle cellule `board[row][col]`. Espace mémoire compact ($O(m \times n)$).
   - Constantes associées : `EMPTY = 0`, `MARK = -1`, `PLAYER_1 = 1`, `PLAYER_2 = 2`.

2. **Dictionnaire des Positions (`self.__positions`)** :
   - Structure : `dict[int, Optional[tuple[int, int]]]`.
   - Justification : Permet de connaître instantanément ($O(1)$) les coordonnées exactes du cavalier de chaque joueur sans parcourir l'ensemble de la grille ($O(m \times n)$).

3. **Pile d'Historique (`self.__history`)** :
   - Structure : `list[tuple[int, Optional[tuple[int, int]], tuple[int, int]]]`.
   - Chaque entrée enregistre le triplet `(joueur, position_précédente, nouvelle_position)`.
   - Justification : Permet l'annulation de coups (`undo()`) en temps constant $O(1)$. C'est le socle fondamental pour la recherche en profondeur de l'algorithme MinMax, évitant de re-cloner l'intégralité du plateau à chaque branche explorée.

### 3.2 Attributs Détaillés

| Attribut | Type | Visibilité | Rôle |
| :--- | :--- | :--- | :--- |
| `__rows` | `int` | Privé | Nombre de lignes du plateau ($m$, par défaut 5). |
| `__cols` | `int` | Privé | Nombre de colonnes du plateau ($n$, par défaut 10). |
| `__board` | `list[list[int]]` | Privé | Grille 2D contenant les états des cases (`EMPTY`, `MARK`, `1`, `2`). |
| `__positions` | `dict[int, tuple]` | Privé | Dictionnaire `{1: (r1, c1), 2: (r2, c2)}` des positions des pions. |
| `__current_player` | `int` | Privé | Joueur dont c'est le tour (`PLAYER_1` ou `PLAYER_2`). |
| `__over` | `bool` | Privé | Indicateur booléen de fin de partie. |
| `__winner` | `Optional[int]` | Privé | Identifiant du vainqueur (`1`, `2`, ou `None` en cas de nul / en cours). |
| `__history` | `list[tuple]` | Privé | Pile LIFO des coups joués pour le backtracking. |
| `KNIGHT_MOVES` | `tuple[tuple]` | Public (Constante) | Les 8 décalages relatifs du cavalier : `((-2,-1), (-2,1), ...)`. |

### 3.3 Méthodes Détaillées

#### Accesseurs & État
- `get_rows() -> int` : Retourne le nombre de lignes $m$.
- `get_cols() -> int` : Retourne le nombre de colonnes $n$.
- `get_current_player() -> int` : Retourne le joueur actif ($1$ ou $2$).
- `get_winner() -> Optional[int]` : Retourne le gagnant ou `None`.
- `get_move_count() -> int` : Retourne le nombre total de demi-coups joués.
- `get_last_move() -> Optional[tuple]` : Retourne le dernier coup sous forme `(player, from, to)`.
- `is_over() -> bool` : Indique si la partie est terminée.
- `is_draw() -> bool` : Indique si la partie s'est achevée sur un match nul.
- `is_inside(row: int, col: int) -> bool` : Vérifie si les coordonnées sont dans les bornes du plateau.
- `cell(row: int, col: int) -> int` : Renvoie la valeur d'une case (`EMPTY`, `MARK`, `PLAYER_1`, `PLAYER_2`).
- `is_empty(row: int, col: int) -> bool` : Vérifie si la case est valide et vide.
- `board() -> tuple[tuple[int]]` : Retourne une copie immuable de la grille sous forme de tuple de tuples.
- `position(player: int) -> Optional[tuple[int, int]]` : Renvoie les coordonnées `(r, c)` du pion d'un joueur.
- `start_column(player: int) -> int` : Colonne de départ ($0$ pour le Joueur 1, $n-1$ pour le Joueur 2).
- `is_placement_phase() -> bool` : Booléen vrai si le joueur actif n'a pas encore placé son pion.
- `state_key() -> tuple` : Renvoie une clé de hachage immuable `(board, current_player)` pour tables de transposition.

#### Logique de Jeu & Déplacements
- `opponent(player: int) -> int` : *(Méthode statique)* Retourne l'adversaire ($1 \mapsto 2$, $2 \mapsto 1$).
- `available_moves(player: int) -> list[tuple[int, int]]` : Calcule et retourne la liste des coups licites d'un joueur donné dans l'état courant. Cette méthode ne dépend pas du joueur ayant le trait, ce qui la rend idéale pour les fonctions d'évaluation heuristiques (calcul de mobilité).
- `legal_moves() -> list[tuple[int, int]]` : Retourne les coups légaux du joueur ayant le trait (`[]` si la partie est finie).
- `is_legal(move: tuple[int, int]) -> bool` : Valide la conformité d'un coup.
- `play(move: tuple[int, int]) -> None` : Applique le coup pour le joueur actif :
  1. Si le pion était déjà sur le plateau, remplace sa case d'origine par `MARK` ($-1$).
  2. Assigne la nouvelle case au joueur et met à jour `self.__positions`.
  3. Enregistre le triplet dans `self.__history`.
  4. Bascule le joueur actif : `self.__current_player = opponent(player)`.
  5. Déclenche l'arbitrage via `__update_status(last_player)`.
- `undo() -> None` : Annule le dernier coup joué en restaurant fidèlement l'état précédent :
  1. Dépile le dernier enregistrement de `self.__history`.
  2. Rétablit la case de destination à `EMPTY` ($0$).
  3. Si le coup était un déplacement de cavalier, remet le pion sur sa case précédente (écrasant la marque temporaire).
  4. Réinitialise la position du joueur dans `self.__positions`.
  5. Rétablit le joueur actif, remet `__over` à `False` et `__winner` à `None`.
- `copy() -> ManicMinelayers` : Duplication ultra-rapide de l'état sans passer par le module générique `copy.deepcopy` (clonage manuel de la liste 2D et du dictionnaire).
- `play_game(player1: Player, player2: Player, view: Optional[BoardView] = None) -> Optional[int]` : Exécute une partie complète entre deux joueurs jusqu'à son terme, en orchestrant les vues graphiques et temporisations éventuelles.

### 3.4 Algorithme de Détection d'État Terminal

La méthode privée `__update_status(last_player)` matérialise fidèlement la règle du jeu :

```python
def __update_status(self, last_player):
    next_player = self.opponent(last_player)
    # En phase de placement initial, le coup est toujours possible
    if self.__positions[next_player] is None:
        return
    # Si le joueur suivant n'a plus aucun coup disponible
    if not self.available_moves(next_player):
        self.__over = True
        # Victoire de last_player s'il peut encore bouger, sinon match nul
        self.__winner = last_player if self.available_moves(last_player) else None
```

### 3.5 Backtracking Rapide par `play()` et `undo()`

Pour explorer des millions de nœuds dans MinMax, créer un clone de l'objet de jeu à chaque branchement induit un coût prohibitif en allocation mémoire et ramasse-miettes (garbage collection).  
Grâce au couple de méthodes `play(move)` et `undo()`, le moteur opère des mutations réversibles *in place* sur une unique instance de `ManicMinelayers` :

$$\text{État } S \xrightarrow{\text{play}(m)} S' \xrightarrow{\text{undo}()} S$$

Cette propriété garantit un coût par nœud en $O(1)$ mémoire et quelques microsecondes de calcul.

---

## 4. Interface Graphique : Classe BoardView (Sous-partie 2.1)

### 4.1 Architecture Découplée Modèle-Vue

L'interface graphique a été conçue selon le patron de conception **Vue Passive** avec la bibliothèque standard `Tkinter` :
- `BoardView` ne modifie jamais l'état du jeu : elle se contente de lire les dimensions et l'état des cellules pour les restituer visuellement.
- La grille est affichée via un composant `tk.Canvas` interactif.
- Le joueur humain interagit par simple clic de souris.
- Une palette de couleurs intuitive est utilisée :
  - Cases vides : Gris clair (`#d9d9d9`) avec bordures sombres.
  - Cases minées : Gris foncé (`#555555`) barrées d'une croix rouge (`#e04040`).
  - Coups légaux surlignés : Jaune vif (`#ffe680`) avec repère central.
  - Dernier coup joué : Bleu pastel (`#9fd3ff`).
  - Pions : Disques contrastés, Bleu (`#2f6fdf`) pour le Joueur 1, Vert (`#2fa84f`) pour le Joueur 2.

### 4.2 Attributs et Paramètres

| Attribut | Type | Rôle |
| :--- | :--- | :--- |
| `__cell_size` | `int` | Taille d'une case en pixels (par défaut 60 px). |
| `__delay_ms` | `int` | Temporisation en ms entre deux coups d'IA pour suivi visuel (par défaut 300 ms). |
| `__closed` | `bool` | Indicateur de fermeture prématurée de la fenêtre par l'utilisateur. |
| `__clicked` | `Optional[tuple]` | Coordonnées `(row, col)` de la case cliquée par l'utilisateur. |
| `__allowed_moves`| `list[tuple]` | Liste des coups autorisés à l'instant du clic. |
| `__root` | `tk.Tk` | Fenêtre principale Tkinter. |
| `__canvas` | `tk.Canvas` | Surface graphique de dessin vectoriel de la grille. |
| `__status` | `tk.Label` | Bandeau textuel supérieur affichant le statut de la partie. |
| `__wait_var` | `tk.IntVar` | Variable de synchronisation Tkinter pour les attentes non-bloquantes. |

### 4.3 Méthodes et Gestion des Événements Tkinter

- `display(game: ManicMinelayers, highlight: Optional[list] = None) -> None` : Dessine le plateau, les mines, les pions et les surbrillances éventuelles.
- `ask_move(game: ManicMinelayers) -> Optional[tuple[int, int]]` : Surligne les coups légaux et suspend la boucle d'exécution sans figer l'interface via `self.__root.wait_variable(self.__wait_var)`. Dès que le joueur clique sur une case licite, la variable est incrémentée et la méthode retourne les coordonnées choisies.
- `pause(delay_ms: Optional[int] = None) -> None` : Introduit une pause non bloquante (`root.after`) permettant de regarder les IA jouer en direct.
- `show_thinking(iterations: int) -> None` : Méthode de rappel (callback) appelée par MCTS pour actualiser le texte de la fenêtre avec le nombre de rollouts effectués (`"MCTS réfléchit... X simulations"`).
- `close() -> None` : Libère proprement les ressources et détruit la fenêtre sans lever d'exception bloquante.

---

## 5. Joueur Humain : Classe Human (Sous-partie 2.3)

### 5.1 Fonctionnement & Sélection à la Souris

La classe `Human` hérite de la classe abstraite `Player`. Elle permet à un utilisateur de disputer une partie via l'interface graphique :
1. Lorsqu'elle est sollicitée par `get_move(game)`, elle clone l'état reçu dans son attribut privé `self.__game = game.copy()`.
2. Elle délègue ensuite la capture du coup à l'instance graphique `BoardView` : `self.__view.ask_move(self.__game)`.
3. Les cases légales sont mises en surbrillance jaune. Si le joueur clique en dehors des cases autorisées, le clic est ignoré.
4. Dès qu'une case valide est cliquée, le tuple `(row, col)` est retourné à la boucle de jeu.
5. Si la fenêtre est fermée en cours de sélection, la méthode renvoie `None`, ce qui interrompt la partie proprement.

### 5.2 Attributs et Méthodes

- `__init__(view: BoardView, name: str = "Human")` : Constructeur.
- `__view` : Instance de `BoardView` utilisée pour les entrées utilisateur.
- `__game` : Instance de `ManicMinelayers` (respect de la contrainte d'encapsulation 2.1).
- `get_view() -> BoardView` : Accesseur en lecture de la vue.
- `get_move(game: ManicMinelayers) -> Optional[tuple[int, int]]` : Attend et renvoie le coup sélectionné par l'utilisateur.

---

## 6. Joueur Aléatoire : Classe StupideBot (Sous-partie 2.4)

### 6.1 Principe Décisionnel & Reproductibilité

`StupideBot` implémente un comportement de référence élémentaire (baseline aléatoire uniforme) :
- À chaque tour, il interroge les coups légaux disponibles pour le joueur actif.
- Il sélectionne uniformément au hasard l'un de ces coups via `random.Random.choice()`.
- Il possède son propre générateur de nombres pseudo-aléatoires isolé (`self.__random = random.Random(seed)`), ce qui permet de reproduire exactement des séries de tests en fixant une graine (`seed`).

### 6.2 Attributs et Méthodes

- `__init__(name: str = "StupideBot", seed: Optional[int] = None)` : Constructeur.
- `__random` : Instance isolée de `random.Random`.
- `__game` : Instance de `ManicMinelayers`.
- `get_move(game: ManicMinelayers) -> tuple[int, int]` : Sauvegarde la copie locale `self.__game = game.copy()` et renvoie un coup tiré uniformément parmi `self.__game.legal_moves()`.

---

## 7. Autre Tactique : Classe Greedy (Sous-partie 2.7)

### 7.1 Fondement Théorique de l'Approche Gloutonne

La sous-partie 2.7 demande de concevoir une tactique originale sans projection arborescente profonde comme MinMax, basée sur l'analyse immédiate de la position présente.

La classe `Greedy` implémente une **stratégie gloutonne d'expansion myope à horizon 1** ($h = 1$). Son principe directeur repose sur la préservation maximale de son espace vital immédiat :
> *« À chaque coup, choisir le déplacement qui garantit au joueur le plus grand nombre d'échappatoires possibles au tour suivant, sans tenter de prédire les réponses futures de l'adversaire. »*

### 7.2 Algorithme d'Évaluation Instantanée

Soit $S$ l'état courant et $C(S)$ l'ensemble des coups légaux du joueur $P$.  
Pour chaque coup candidat $m \in C(S)$ :
1. Une simulation locale éphémère applique $m$ sur un clone : $S' = \text{play}(S, m)$.
2. On évalue le nombre de déplacements que le joueur $P$ possèderait s'il devait rejouer depuis cette nouvelle position :
   $$\text{Score}(m) = |\text{available\_moves}(P, S')|$$
3. Le coup retenu est celui qui maximise ce score :
   $$m^* = \arg\max_{m \in C(S)} \text{Score}(m)$$

```python
def get_move(self, game):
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

### 7.3 Attributs et Méthodes

- `__init__(name: str = "Greedy", seed: Optional[int] = None)` : Constructeur.
- `__random` : Générateur pseudo-aléatoire.
- `__game` : Instance de `ManicMinelayers`.
- `get_move(game: ManicMinelayers) -> tuple[int, int]` : Évalue les coups candidats et retourne le coup à mobilité résiduelle maximale.

### 7.4 Analyse Critique : Atouts et Vulnérabilités

- **Atouts** :
  - Coût algorithmique minime : Complexité en temps $O(|C(S)| \times 8) = O(1)$ par rapport à la taille de l'arbre.
  - Supériorité écrasante face à un joueur purement aléatoire (**70% de victoires face à StupideBot**, voir Section 12).
- **Vulnérabilités** :
  - **Absence totale d'anticipation adverse** : Ne tient aucun compte de la réponse du second joueur.
  - **Aveuglement tactique** : Un coup offrant 8 sorties immédiates sera préféré à un coup offrant 4 sorties, même si l'adversaire peut immédiatement couper ces 8 sorties au coup suivant.
  - **Incapacité à enfermer l'autre** : Ne pénalise pas la liberté de mouvement adverse.

---

## 8. Algorithme MinMax & Élagage Alpha-Bêta : Classe MinMax (Sous-partie 2.2)

### 8.1 Théorie des Jeux à Somme Nulle & Arbre MinMax

Dans un jeu à deux joueurs à somme nulle, les intérêts des participants sont diamétralement opposés : maximiser le gain du joueur 1 revient exactement à minimiser le gain du joueur 2.  
L'algorithme MinMax calcule la valeur théorique optimale d'un nœud en supposant un jeu parfait des deux protagonistes :
- Le joueur maximisant (IA) choisit le coup menant à la valeur maximale : $\max_{m} V(S')$.
- Le joueur minimisant (Adversaire) choisit le coup menant à la valeur minimale : $\min_{m} V(S')$.

### 8.2 Principe et Implémentation de l'Élagage Alpha-Bêta

L'exploration exhaustive d'un arbre de jeu génère une explosion combinatoire : $O(b^d)$ nœuds, où $b \le 8$ est le facteur de branchement moyen et $d$ la profondeur de recherche.  
L'**élagage Alpha-Bêta ($\alpha$-$\beta$ pruning)** élimine les branches qui ne peuvent en aucun cas influencer la décision finale :
- $\alpha$ est la meilleure valeur garantie pour le joueur maximisant à ce stade.
- $\beta$ est la meilleure valeur garantie pour le joueur minimisant à ce stade.

Dès que $\alpha \ge \beta$, une coupure intervient immédiatement :
- **Coupure Bêta** lors d'un nœud Max : l'adversaire ne permettra jamais d'atteindre cette branche car il dispose déjà d'une meilleure alternative ailleurs.
- **Coupure Alpha** lors d'un nœud Min : l'IA dispose déjà d'un coup plus rémunérateur sur une autre branche.

### 8.3 Ordonnancement Heuristique des Coups pour Optimiser les Coupures

L'efficacité de l'élagage dépend de l'ordre d'examen des coups :
- Dans le pire des cas (coups examinés du pire au meilleur), la complexité reste $O(b^d)$.
- Dans le meilleur des cas (coups examinés du meilleur au pire), la complexité chute à $O(b^{d/2})$, doublant virtuellement la profondeur accessible pour un même budget de calcul.

Pour favoriser des coupures précoces, la classe `MinMax` applique un tri dynamique préalable des coups légaux via la méthode `__ordered_moves()` :
1. Les coups candidats sont mélangés aléatoirement (`random.shuffle`) afin de casser le déterminisme lors de parties symétriques.
2. Ils sont ensuite triés par ordre décroissant du nombre de sorties potentielles de la case d'arrivée (`self.__exits(cell)`).

```python
def __ordered_moves(self):
    moves = self.__game.legal_moves()
    random.shuffle(moves)
    moves.sort(key=self.__exits, reverse=True)
    return moves

def __exits(self, cell):
    row, col = cell
    return sum(
        1 for d_row, d_col in self.__game.KNIGHT_MOVES
        if self.__game.is_empty(row + d_row, col + d_col)
    )
```

### 8.4 Biais de Profondeur sur les Feuilles Terminales

Lorsqu'un nœud terminal (victoire ou défaite) est atteint avant la profondeur maximale, la valeur attribuée intègre la profondeur résiduelle :

```python
if game.is_over():
    if game.get_winner() is None:
        return 0
    if game.get_winner() == self.__player:
        return self.WIN_SCORE + depth
    return -self.WIN_SCORE - depth
```

- **Pour une victoire** : `WIN_SCORE + depth`. L'IA préfèrera une victoire rapide en 2 coups (`+ depth` élevé) à une victoire incertaine en 8 coups (`+ depth` plus faible).
- **Pour une défaite** : `-WIN_SCORE - depth`. L'IA cherchera à retarder au maximum l'échéance fatale en préférant une défaite lointaine (`- depth` proche de 0) à un mat immédiat.

### 8.5 Attributs et Méthodes

| Attribut | Type | Rôle |
| :--- | :--- | :--- |
| `WIN_SCORE` | `int` (Constante) | Valeur absolue d'une position gagnante ($1\,000\,000$). |
| `__depth` | `int` | Profondeur maximale d'exploration (par défaut 4). |
| `__heuristic` | `Heuristic` | Fonction d'évaluation des feuilles non terminales. |
| `__game` | `ManicMinelayers` | Instance locale servant aux simulations récursives avec `play()` / `undo()`. |
| `__player` | `int` | Identifiant du joueur pour lequel l'arbre maximise le score. |
| `__nodes` | `int` | Compteur de nœuds visités lors de la dernière recherche. |

- `get_move(game: ManicMinelayers) -> tuple[int, int]` : Pilote la racine, explore les branches avec l'intervalle $[-\infty, +\infty]$ et retourne le coup optimal.
- `__alphabeta(depth: int, alpha: float, beta: float, maximizing: bool) -> float` : Cœur récursif de l'élagage alpha-bêta.

---

## 9. Heuristiques d'Évaluation de MinMax

Lorsque la profondeur maximale $d=0$ est atteinte sans qu'un état terminal ne soit découvert, la valeur de la position doit être estimée par une fonction heuristique. Le projet fournit **trois heuristiques distinctes**.

### 9.1 Classe de Base Abstraite Heuristic

Toutes les heuristiques dérivent de la classe de base `Heuristic` située dans `heuristics.py` :
- Méthode `evaluate(game: ManicMinelayers, player: int) -> float` : Renvoie un score relatif du point de vue de `player`. Plus le score est élevé, plus la position est avantageuse. Les scores restent toujours strictement inférieurs à `MinMax.WIN_SCORE`.

### 9.2 Heuristique 1 : Mobilité Locale (MobilityHeuristic)

#### Formulation Mathématique
L'heuristique de mobilité mesure la différence immédiate de degrés de liberté entre les deux adversaires :
$$\text{Score}_{\text{Mobility}}(S, P) = |M(P)| - |M(\text{Opp})|$$
où $M(P) = \text{available\_moves}(P)$ représente l'ensemble des cases libres accessibles en un coup par le pion de $P$, et $\text{Opp} = \text{opponent}(P)$.

#### Propriétés
- Évaluation purement locale (au maximum 8 cases scrutées par joueur).
- Complexité temporelle minimale en $O(1)$.
- Pertinence : La défaite survient lorsqu'un pion n'a plus aucun coup. Conserver un large éventail d'échappatoires tout en réduisant celui de l'adversaire est un objectif tactique efficace à court terme.

### 9.3 Heuristique 2 : Territoire & Partition de Voronoï (TerritoryHeuristic)

#### Formulation Mathématique et Algorithme
Contrairement à la mobilité locale, l'heuristique de territoire adopte une vision globale du plateau en calculant une **partition de Voronoï discrète** sur le graphe d'accessibilité du cavalier :
1. Deux parcours en largeur (BFS) successifs sont lancés depuis la position du joueur $P$ et celle de l'adversaire $\text{Opp}$, en ne transitant que par les cases strictement vides.
2. Ces parcours calculent pour chaque case vide $c$ la distance géodésique minimale en coups de cavalier : $d(P, c)$ et $d(\text{Opp}, c)$.
3. Une case $c$ est attribuée au joueur qui peut l'atteindre strictement le premier :
   $$\text{Propriétaire}(c) = \begin{cases}
   P & \text{si } d(P, c) < d(\text{Opp}, c) \\
   \text{Opp} & \text{si } d(\text{Opp}, c) < d(P, c) \\
   \text{Neutre} & \text{si } d(P, c) = d(\text{Opp}, c)
   \end{cases}$$
4. Le score global est la différence de volume territorial :
   $$\text{Score}_{\text{Territory}}(S, P) = |\{c \mid \text{Propriétaire}(c) = P\}| - |\{c \mid \text{Propriétaire}(c) = \text{Opp}\}|$$

```python
def evaluate(self, game, player):
    opponent = game.opponent(player)
    my_distances = self.__distances(game, game.position(player))
    opp_distances = self.__distances(game, game.position(opponent))

    score = 0
    for cell, distance in my_distances.items():
        if distance < opp_distances.get(cell, float("inf")):
            score += 1
    for cell, distance in opp_distances.items():
        if distance < my_distances.get(cell, float("inf")):
            score -= 1
    return score
```

#### Propriétés
- Détecte très tôt si un pion est confiné dans un sous-espace fermé (composante connexe réduite).
- Encourage l'IA à couper le plateau en deux pour s'octroyer la plus grande moitié de l'espace.
- Plus coûteuse en temps de calcul qu'un simple compte de mobilité, mais stratégiquement bien plus profonde sur les plateaux de dimensions moyennes.

### 9.4 Heuristique 3 (Bonus) : Mobilité Agressive (AggressiveHeuristic)

#### Formulation Mathématique
L'heuristique agressive modifie la pondération de la mobilité locale pour privilégier l'asphyxie adverse au détriment de sa propre sécurité :
$$\text{Score}_{\text{Aggressive}}(S, P) = |M(P)| - w \cdot |M(\text{Opp})| \quad \text{avec } w = 3$$

#### Propriétés
- L'IA sacrifie volontiers son propre espace si ce sacrifice permet de réduire à zéro ou une seule sortie le cavalier adverse.
- Comportement prédateur très tranchant, redoutable contre des joueurs peu prudents, mais vulnérable aux contre-attaques d'un MCTS patient (voir Section 12).

### 9.5 Tableau Comparatif des Heuristiques

| Heuristique | Horizon | Complexité | Caractéristique Majeure | Efficacité Constatée |
| :--- | :--- | :--- | :--- | :--- |
| **Mobilité** | Local ($N+1$) | $O(1)$ | Rapide, favorise la survie immédiate. | Très solide contre Greedy/StupideBot. |
| **Territoire** | Global ($N \dots \text{Fin}$) | $O(m \times n)$ | Anticipation du découpage spatial et confinement. | La plus puissante (86% vs Greedy, 42% vs MCTS-200). |
| **Agressive** | Local pondéré | $O(1)$ | Priorité absolue au blocage de l'adversaire. | Agressive, forte mais exposée aux pièges. |

---

## 10. Modélisation de l'Arborescence MCTS : Classe Sommet (Sous-partie 2.5)

### 10.1 Définition Récursive du Nœud de Jeu

La classe `Sommet` modélise un nœud de l'arbre d'exploration du Monte Carlo Tree Search. Sa structure est intrinsèquement récursive :
- Chaque sommet encapsule un état de jeu `self.__game` (`ManicMinelayers`).
- Il conserve une référence vers son parent `self.__parent` (`Sommet` ou `None` pour la racine).
- Il possède une collection d'enfants `self.__children = []` qui sont eux-mêmes des instances de `Sommet`.
- Il conserve la liste des coups légaux non encore explorés `self.__untried_moves`.
- Les statistiques accumulées sont indexées par rapport au joueur ayant joué le coup menant à ce sommet (`self.__player`) :
  - `__visits` ($N_i$) : Nombre de simulations ayant traversé ce nœud.
  - `__score` ($W_i$) : Cumul des points obtenus (Victoire = $1.0$, Nul = $0.5$, Défaite = $0.0$).

### 10.2 Formule UCB1 / UCT et Gestion de la Température

La phase de sélection au sein de l'arbre s'appuie sur la formule **Upper Confidence Bound for Trees (UCT)** :
$$\text{UCT}(i) = \frac{W_i}{N_i} + C \cdot \sqrt{\frac{\ln(N_p)}{N_i}}$$
où :
- $\frac{W_i}{N_i}$ est le **terme d'exploitation** (score moyen obtenu par ce coup).
- $\sqrt{\frac{\ln(N_p)}{N_i}}$ est le **terme d'exploration** (favorise les coups encore peu visités par rapport au nombre total de visites du nœud parent $N_p$).
- $C$ est la **température** (ou constante d'exploration, par défaut $\sqrt{2} \approx 1.414$).

```python
def uct_value(self, temperature):
    if self.__visits == 0:
        return float("inf")
    exploration = math.sqrt(math.log(self.__parent.get_visits()) / self.__visits)
    return self.get_mean_score() + temperature * exploration
```

- Si un enfant n'a encore jamais été visité ($N_i = 0$), sa valeur UCT est fixée à $+\infty$, garantissant qu'il sera sélectionné en priorité.
- Plus la température $C$ est élevée, plus l'algorithme privilégie la découverte de coups atypiques. À $C=0$, il devient purement glouton sur les coups historiquement victorieux.

### 10.3 Attributs et Méthodes

| Méthode | Rôle |
| :--- | :--- |
| `is_terminal() -> bool` | Indique si le jeu est terminé dans cet état. |
| `is_fully_expanded() -> bool` | Vrai si tous les coups légaux possèdent déjà un nœud enfant. |
| `expand() -> Sommet` | Dépile un coup inexploré, applique `play()`, crée un enfant `Sommet` et l'ajoute à `__children`. |
| `best_child(C: float) -> Sommet` | Retourne l'enfant maximisant la valeur UCT. |
| `most_visited_child() -> Sommet` | Retourne l'enfant ayant le plus grand nombre de visites (critère de décision final). |
| `update(winner: Optional[int]) -> None` | Incrémente `__visits` et ajoute $1.0$ (victoire), $0.5$ (nul) ou $0.0$ (défaite). |
| `backpropagate(winner: Optional[int]) -> None` | Met à jour le nœud et propage récursivement le résultat jusqu'à la racine via `__parent`. |
| `size() -> int` | Calcule la taille totale (nombre de sommets) du sous-arbre récursif. |
| `height() -> int` | Calcule la profondeur maximale du sous-arbre. |

---

## 11. Recherche Arborescente de Monte-Carlo : Classe MCTS (Sous-partie 2.6)

### 11.1 Les Quatre Phases de l'Algorithme MCTS

À chaque tour de jeu, la classe `MCTS` instancie un nouvel arbre enraciné sur l'état courant et répète une boucle d'exploration découpée en quatre étapes :

```mermaid
flowchart TD
    A["1. Sélection (Selection)"] -->|Descente UCT jusqu'à un nœud non saturé| B["2. Expansion (Expansion)"]
    B -->|Création d'un nouveau nœud enfant| C["3. Simulation (Rollout)"]
    C -->|Partie aléatoire jusqu'à l'état terminal| D["4. Rétropropagation (Backpropagation)"]
    D -->|Mise à jour des visites et scores jusqu'à la racine| A
```

1. **Sélection** : En partant de la racine, l'algorithme descend dans l'arbre en sélectionnant à chaque niveau l'enfant présentant la plus haute valeur UCT, jusqu'à rencontrer un sommet non entièrement développé ou terminal.
2. **Expansion** : Si le sommet sélectionné n'est pas terminal, un coup encore inexploré est choisi au hasard. Un nouveau nœud enfant est instancié et rattaché à l'arbre.
3. **Simulation (Rollout)** : Depuis ce nouvel enfant, une partie simulée est jouée jusqu'à son terme (état terminal). Les deux joueurs y effectuent des coups licites tirés uniformément au hasard (politique aléatoire par défaut).
4. **Rétropropagation** : Le vainqueur de la simulation ($1$, $2$ ou match nul) est remonté récursivement le long de la branche jusqu'à la racine, incrémentant le compteur de visites et le score des sommets traversés.

### 11.2 Politiques de Simulation (Rollout) et Critères d'Arrêt

La recherche s'exécute selon deux critères d'arrêt paramétrables :
- `max_iterations` : Nombre maximum de rollouts (par défaut $1000$).
- `time_limit` : Temps alloué en secondes (par exemple $2.0$ secondes).
- Si les deux sont définis, la recherche s'interrompt dès que le premier seuil est atteint.

### 11.3 Sélection du Coup Final & Suivi Visuel de Progression

À l'issue des itérations, le coup joué sur le plateau réel n'est **pas** celui ayant le meilleur score moyen (qui pourrait reposer sur une unique simulation chanceuse), mais **le coup menant à l'enfant le plus visité** :
$$m^* = \text{root.most\_visited\_child().get\_move()}$$
Ce critère assure une robustesse statistique maximale.

De plus, un callback `progress_callback` permet d'informer l'interface graphique en temps réel toutes les 25 simulations pour mettre à jour la fenêtre de jeu sans latence.

### 11.4 Attributs et Méthodes

- `__init__(name, temperature=sqrt(2), max_iterations=None, time_limit=None, progress_callback=None)` : Constructeur.
- `iterations -> int` : Propriété en lecture seule renvoyant le nombre exact de simulations exécutées au dernier tour.
- `get_move(game: ManicMinelayers) -> tuple[int, int]` : Construit la racine `Sommet(game)`, exécute la boucle des 4 phases et renvoie le coup le plus visité.

---

## 12. Concours d'IA & Analyse Empirique : Classe Arena (Sous-partie 2.8)

### 12.1 Protocole Expérimental Headless & Gestion de l'Alternance

Pour évaluer objectivement les forces relatives des différents agents, la classe `Arena` (`arena.py`) automatise des séries de confrontations en mode sans affichage graphique (*headless*).

Un biais fondamental dans les jeux à deux joueurs est le **First-Move Advantage (avantage au premier joueur)**. Pour neutraliser rigoureusement ce facteur, `Arena` alterne le joueur qui commence à chaque partie :
```python
first_player_is_player1 = (game_number % 2 == 0)
if first_player_is_player1:
    winner = game.play_game(self.player1, self.player2)
else:
    winner = game.play_game(self.player2, self.player1)
```
Sur une série de 100 parties, chaque joueur débutera exactement 50 fois en position de Joueur 1.

### 12.2 Résultats Statistiques des Confrontations (100 et 50 parties)

Les résultats expérimentaux complets, issus des simulations exécutées dans `src/main.ipynb`, sont consignés ci-dessous :

#### 1. Greedy vs StupideBot (100 parties)
- **Greedy** : 70 victoires (**70%**)
- **StupideBot** : 17 victoires (17%)
- **Matchs nuls** : 13 (13%)
- *Analyse* : La préservation des degrés de liberté à $h=1$ surpasse très largement le hasard pur, mais laisse subsister 17% de victoires aléatoires lorsque le bot glouton se coince lui-même.

#### 2. MinMax(Territoire) vs Greedy (100 parties)
- **MinMax (Territoire)** : 86 victoires (**86%**)
- **Greedy** : 0 victoire (**0%**)
- **Matchs nuls** : 14 (14%)
- *Analyse* : Supériorité absolue de l'anticipation arborescente globale. Le joueur glouton ne gagne aucune manche face à une IA capable de planifier à 4 coups d'avance et de contrôler le territoire.

#### 3. MCTS (200 itér.) vs MinMax(Mobilité) (50 parties)
- **MCTS** : 23 victoires (**46%**)
- **MinMax (Mobilité)** : 10 victoires (20%)
- **Matchs nuls** : 17 (34%)
- *Analyse* : MCTS domine MinMax lorsque ce dernier est bridé par une heuristique purement locale (mobilité immédiate). MCTS identifie les pièges à long terme grâce à ses simulations complètes.

#### 4. MCTS (200 itér.) vs MinMax(Territoire) (50 parties)
- **MinMax (Territoire)** : 21 victoires (**42%**)
- **MCTS** : 11 victoires (22%)
- **Matchs nuls** : 18 (36%)
- *Analyse* : Face à un MinMax doté de l'heuristique de Voronoï globale, un MCTS limité à 200 rollouts s'incline nettement. Le plateau $5 \times 10$ étant compact, la partition géodésique BFS offre une évaluation quasi-exacte de l'espace vital, tandis que les rollouts aléatoires de MCTS souffrent d'une variance importante.

#### 5. MCTS (200 itér.) vs MinMax(Agressive) (50 parties)
- **MCTS** : 26 victoires (**52%**)
- **MinMax (Agressive)** : 14 victoires (28%)
- **Matchs nuls** : 10 (20%)
- *Analyse* : L'hyper-agressivité de MinMax le pousse à se jeter en avant pour bloquer l'adversaire. MCTS tire profit de ces prises de risque inconsidérées en exploitant les espaces laissés libres.

### 12.3 Analyse de l'Avantage du Premier Joueur (First-Move Advantage)

L'étude expérimentale dédiée menée dans le notebook (100 parties miroir opposant un même algorithme à lui-même) met en évidence une corrélation nette entre l'ordre de jeu et la probabilité de victoire :
- **Le Joueur 1 bénéficie d'un avantage structurel mesurable** (~55% à 60% de victoires selon les configurations).
- **Explication géométrique** : Le Joueur 1 place son pion sur la colonne 0 et réalise le tout premier saut de cavalier vers les colonnes 1 ou 2. Il atteint le centre du plateau ($c=4, 5$) un demi-coup avant le Joueur 2.
- Dans Manic Minelayers, chaque case quittée devenant un mur infranchissable, le joueur qui contrôle le centre en premier impose le découpage de la grille et repousse son adversaire contre le bord droit.

### 12.4 Comparaison des Complexités et Passage à l'Échelle

| Algorithme | Complexité Temps | Complexité Espace | Sensibilité à la taille de grille ($m \times n$) | Qualité Stratégique |
| :--- | :--- | :--- | :--- | :--- |
| **StupideBot** | $O(1)$ | $O(1)$ | Nulle | Nulle (Aléatoire) |
| **Greedy** | $O(b)$ avec $b \le 8$ | $O(1)$ | Très faible | Faible (Myope) |
| **MinMax ($\alpha$-$\beta$)** | $O(b^{d/2})$ à $O(b^d)$ | $O(d)$ | Très forte (l'arbre s'élargit avec les cases libres) | Très élevée à profondeur $d \ge 4$ |
| **MCTS** | $O(N \times L)$ ($N$ itérations, $L$ longueur) | $O(\text{Sommets créés})$ | Modérée (ajustable via $N$ et `time_limit`) | Élevée, s'améliore avec $N$ |

---

## 13. Bonus & Perspectives d'Évolution (Sous-partie 2.9)

### 13.1 Rollout MCTS Guidé par l'Approche Gloutonne

L'une des limites constatées de MCTS dans nos expériences réside dans la faiblesse des simulations de rollout purement aléatoires : les deux joueurs virtuels y effectuent des coups aberrants, ce qui peut fausser l'évaluation de positions tactiques pointues.  
**Piste d'amélioration implémentée** : Remplacer la politique de simulation aléatoire de `MCTS.get_move()` par la tactique gloutonne développée en sous-partie 2.7 (`Greedy`).  
- Durant le rollout, chaque coup virtuel est sélectionné selon le critère de mobilité résiduelle maximale.
- Résultat : Les trajectoires simulées deviennent bien plus réalistes et la convergence de l'arborescence UCT est considérablement accélérée pour un budget d'itérations réduit.

### 13.2 Adaptation des Règles et Algorithmes à Trois Joueurs

Le projet a été conceptualisé pour permettre une extension à trois joueurs ($P_1, P_2, P_3$) :
- **Plateau et placement** :
  - Soit une grille triangulaire ou hexagonale, soit un plateau rectangulaire élargi avec 3 bords distincts ($P_1$ sur la première colonne, $P_2$ sur la dernière colonne, $P_3$ sur la ligne centrale ou le bord inférieur).
- **Adaptation du Moteur** :
  - Cycle de jeu : $P_1 \to P_2 \to P_3 \to P_1$.
  - Si un joueur est bloqué, il est éliminé, son pion reste figé sous forme d'obstacle supplémentaire, et les deux joueurs restants continuent jusqu'à ce qu'il n'en reste qu'un.
- **Adaptation de MinMax ($\text{Max}^n$)** :
  - L'élagage alpha-bêta classique à somme nulle pour 2 joueurs n'est plus applicable directement.
  - On applique l'algorithme $\text{Max}^n$ (Luckhardt & Irani) où chaque nœud retourne un vecteur de scores $(v_1, v_2, v_3)$, chaque joueur maximisant sa propre composante.
- **Adaptation de MCTS** :
  - MCTS s'adapte naturellement à $n$ joueurs : chaque nœud de l'arbre stocke un vecteur de récompenses et la sélection UCB s'effectue sur le score du joueur ayant le trait au nœud parent.

### 13.3 Standardisation pour Matchs Inter-Groupes

Pour faire affronter notre meilleure IA contre celles d'autres équipes, l'architecture respecte le contrat d'interface standard :
- Tout agent hérite de `Player`.
- Tout agent expose la méthode unique `get_move(game: ManicMinelayers) -> tuple[int, int]`.
- L'agent reçoit une instance clone indépendante du jeu et renvoie son coup en un temps garanti inférieur à un délai imparti (via `time_limit` dans MCTS ou profondeur adaptée dans MinMax).

---

## 14. Guide d'Exécution & Structure des Fichiers

### 14.1 Organisation de l'Arborescence

```text
3AINT---Manic-Minelayers/
├── README.md                                  # Présentation générale du projet
├── requirements.txt                           # Dépendances (matplotlib)
├── docs/                                      # Dossier de documentation technique
│   ├── DOCUMENTATION_TECHNIQUE.md             # La présente documentation technique exhaustive
│   ├── README.md                              # Sommaire et index de la documentation
│   ├── 1_regles_du_jeu.md                     # Fiche détaillée : Règles et modélisation
│   ├── 2_architecture_et_moteur.md            # Fiche détaillée : Architecture POO & ManicMinelayers
│   ├── 3_joueurs_simples_et_glouton.md        # Fiche détaillée : Human, StupideBot, Greedy (2.7)
│   ├── 4_minmax_et_heuristiques.md            # Fiche détaillée : MinMax Alpha-Bêta & Heuristiques
│   ├── 5_sommet_et_mcts.md                    # Fiche détaillée : Arborescence Sommet & Algorithme MCTS
│   ├── 6_tournoi_et_statistiques.md           # Fiche détaillée : Arena, Benchmarks & First-Move Advantage
│   └── 7_bonus_et_extensions.md               # Fiche détaillée : Rollout guidé, 3 joueurs, compétitions
└── src/
    ├── main.ipynb                             # Notebook Jupyter interactif et démonstrations
    └── manic_minelayers/
        ├── __init__.py                        # Point d'entrée du package
        ├── game/
        │   ├── __init__.py
        │   └── manic_minelayers.py            # Moteur de règles & logique de jeu (2.1)
        ├── gui/
        │   ├── __init__.py
        │   └── board_view.py                  # Interface graphique Tkinter (2.1)
        ├── players/
        │   ├── __init__.py
        │   ├── player.py                      # Classe de base abstraite Player
        │   ├── human.py                       # Joueur humain avec sélection souris (2.3)
        │   ├── stupidbot.py                   # Joueur aléatoire uniforme StupideBot (2.4)
        │   ├── greedy.py                      # Tactique gloutonne locale (2.7)
        │   ├── minmax.py                      # Joueur MinMax avec élagage Alpha-Bêta (2.2)
        │   ├── heuristics.py                  # Heuristiques Mobilité, Territoire, Agressive (2.2 & 2.9)
        │   ├── sommet.py                      # Nœud récursif Sommet pour l'arbre MCTS (2.5)
        │   └── mcts.py                        # Joueur Monte Carlo Tree Search (2.6)
        └── tournament/
            ├── __init__.py
            └── arena.py                       # Gestionnaire de tournois et statistiques (2.8)
```

### 14.2 Lancement d'une Partie Graphique Interactive

Exemple de script Python pour disputer une partie Humain contre MinMax :

```python
from manic_minelayers.game import ManicMinelayers
from manic_minelayers.gui import BoardView
from manic_minelayers.players import Human, MinMax, TerritoryHeuristic

game = ManicMinelayers(rows=5, cols=10)
view = BoardView(cell_size=60, delay_ms=300)

p1 = Human(view, name="Humain")
p2 = MinMax(name="MinMax-Territoire", depth=4, heuristic=TerritoryHeuristic())

winner = game.play_game(p1, p2, view=view)
view.wait_close()
```

### 14.3 Lancement d'un Tournoi Automatisé (Headless)

Exemple pour simuler 100 parties sans affichage et tracer les résultats :

```python
from manic_minelayers.players import Greedy, StupideBot
from manic_minelayers.tournament import Arena

player_a = Greedy(name="Greedy")
player_b = StupideBot(name="StupideBot")

arena = Arena(player_a, player_b)
stats = arena.plot_results(number_of_games=100)
print("Statistiques :", stats)
```
