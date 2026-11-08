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
- Il va de soit que la case de destination doit être compris dans le plateau et ne comporte aucun pion ou mine. 

D'un point de vue code, on représente l'ensemble des déplacements comme suit :
$$\mathcal{M}_{\text{cavalier}} = \{ (-2, -1), (-2, +1), (+2, -1), (+2, +1), (-1, -2), (-1, +2), (+1, -2), (+1, +2) \}$$

> **Note importante** : Le cavalier n'est pas bloqué par les obstacles intermédiaires. Il « saute » directement de sa case de départ à sa case d'arrivée comme dans un jeu d'échec.

---

## 5. Marquage Irréversible des Cases (Mines)

Lorsqu'un pion quitte sa case courante $(r, c)$ pour rejoindre $(r', c')$, la case d'origine $(r, c)$ devient immédiatement une **case marquée** (`MARK = -1`).
Les marques déposées par le Joueur 1 et le Joueur 2 sont **strictement identiques**.
Une fois marquée, une case ne redevient jamais vide : aucun pion ne pourra plus jamais s'y poser jusqu'à la fin de la partie.

---

## 6. Synthèse Visuelle des États

Voici un exemple de partie en représentation console (similaire au debug présent dans le code) pour mieux comprendre une partie.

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
