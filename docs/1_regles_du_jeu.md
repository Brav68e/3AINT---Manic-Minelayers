# Doc 1 — Les Règles du Jeu Manic Minelayers

Ce document détaille l'ensemble des règles régissant le jeu **Manic Minelayers**, leur formalisation mathématique et leur transcription algorithmique.

---

## 1. Description Générale du Jeu

**Manic Minelayers** est un jeu de stratégie combinatoire abstrait pour deux joueurs, à information complète et sans composante aléatoire intrinsèque. Il se joue au tour par tour sur une grille rectangulaire ou carrée.

L'objectif d'un joueur est de **manœuvrer son cavalier pour coincer irrémédiablement le cavalier adverse** tout en préservant au moins une case de fuite pour son propre pion.

---

## 2. Le Plateau de Jeu

- Le plateau est une grille discrète de dimensions $m \times n$, où :
  - $m$ est le nombre de lignes ($m \ge 1$),
  - $n$ est le nombre de colonnes ($n \ge 2$).
- Par défaut, la configuration officielle est $m = 5$ et $n = 10$.
- Les plateaux carrés où $m = n$ (par exemple $8 \times 8$ ou $6 \times 6$) sont totalement supportés par le moteur.
- Chaque cellule $(r, c)$ avec $0 \le r < m$ et $0 \le c < n$ peut prendre l'un des quatre états suivants :
  - `EMPTY` ($0$) : case vide, accessible par un pion.
  - `MARK` ($-1$) : case minée (laissée par le passage d'un pion), définitivement inaccessible.
  - `PLAYER_1` ($1$) : case actuellement occupée par le pion du Joueur 1 (bleu).
  - `PLAYER_2` ($2$) : case actuellement occupée par le pion du Joueur 2 (vert).

---

## 3. Phase Initiale de Placement

Contrairement aux échecs où la disposition initiale est fixe, Manic Minelayers débute par un choix de positionnement :
1. **Joueur 1 (Pion 1 - Bleu)** : Au tout premier coup de la partie, il choisit librement n'importe quelle case vide située sur la **première colonne** ($c = 0$).
2. **Joueur 2 (Pion 2 - Vert)** : Au second coup de la partie, il choisit librement n'importe quelle case vide située sur la **dernière colonne** ($c = n - 1$).

Pendant cette phase d'introduction :
- Aucune mine n'est déposée sur la grille.
- Le plateau conserve toutes ses cases libres excepté les deux cases de départ des pions.

---

## 4. Mécanique de Déplacement : Le Saut du Cavalier

Dès que les deux pions sont placés, les joueurs déplacent alternativement leur pion unique selon la marche du **cavalier d'échecs** (saut en « L ») :
- Deux cases dans une direction cardinale (horizontale ou verticale), puis une case dans la direction orthogonale.
- Un déplacement depuis $(r, c)$ vers $(r', c')$ est licite si et seulement si :
  1. La destination est dans les limites du plateau : $0 \le r' < m$ et $0 \le c' < n$.
  2. La destination est vide : $\text{board}[r'][c'] = \text{EMPTY}$.
  3. L'écart respecte la métrique du cavalier :
     $$(|r' - r| = 2 \text{ et } |c' - c| = 1) \quad \text{ou} \quad (|r' - r| = 1 \text{ et } |c' - c| = 2)$$

Le vecteur de déplacement $(\Delta r, \Delta c)$ appartient à l'ensemble fini des 8 mouvements relatifs :
$$\mathcal{M}_{\text{cavalier}} = \{ (-2, -1), (-2, +1), (+2, -1), (+2, +1), (-1, -2), (-1, +2), (+1, -2), (+1, +2) \}$$

> **Note importante** : Le cavalier n'est pas bloqué par les obstacles intermédiaires. Il « saute » directement de sa case de départ à sa case d'arrivée.

---

## 5. Marquage Irréversible des Cases (Mines)

La règle clé qui confère au jeu sa dimension d'épuisement spatial est le **dépôt de mines** :
- Lorsqu'un pion quitte sa case courante $(r, c)$ pour rejoindre $(r', c')$, la case d'origine $(r, c)$ devient immédiatement une **case marquée** (`MARK = -1`).
- Les marques déposées par le Joueur 1 et le Joueur 2 sont **strictement identiques**.
- Une fois marquée, une case ne redevient jamais vide : aucun pion ne pourra plus jamais s'y poser jusqu'à la fin de la partie.
- À chaque tour de jeu complet (un coup de chaque joueur), deux cases supplémentaires du plateau sont définitivement neutralisées.

---

## 6. Conditions de Victoire, Défaite et Match Nul

La détection de fin de partie est immédiate après chaque déplacement :
- Soit $P_{\text{actif}}$ le joueur qui vient d'effectuer son coup.
- Soit $P_{\text{suivant}} = \text{opponent}(P_{\text{actif}})$ le joueur adverse dont c'est le tour.

### 6.1 Victoire
Si $P_{\text{suivant}}$ n'a **aucun coup légal disponible** ($\text{legal\_moves} = \emptyset$) ET que $P_{\text{actif}}$ dispose encore d'au moins un coup licite s'il devait rejouer, alors :
$$\text{Vainqueur} = P_{\text{actif}}$$
Le joueur ayant bloqué son adversaire tout en conservant du mouvement l'emporte.

### 6.2 Match Nul
Si $P_{\text{suivant}}$ est bloqué ET que $P_{\text{actif}}$ est également bloqué (aucun déplacement disponible depuis sa position d'arrivée), alors :
$$\text{Résultat} = \text{Match Nul (Draw)}$$
Aucun des deux joueurs ne marque de victoire.

---

## 7. Synthèse Visuelle des États

```text
Grille 5x10 en cours de partie :

. . x . . . . . . 2    (Ligne 0)
. . . x . x . . . .    (Ligne 1)
1 . . . x . . x . .    (Ligne 2)
. . . . . . . . . .    (Ligne 3)
. . . . . . . . . .    (Ligne 4)

Légende :
- '.' : Case vide (accessible)
- 'x' : Case minée (inaccessible)
- '1' : Pion Joueur 1 (Bleu)
- '2' : Pion Joueur 2 (Vert)
```
