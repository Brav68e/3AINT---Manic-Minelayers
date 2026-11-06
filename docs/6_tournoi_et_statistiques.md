# Doc 6 — Concours d'IA & Analyse Statistique des Performances

Ce document présente le protocole expérimental, la classe de tournoi `Arena` (sous-partie 2.8), les résultats chiffrés des confrontations entre tous les couples d'agents, et l'étude dédiée sur l'avantage du premier joueur (*First-Move Advantage*).

---

## 1. La Classe `Arena` (Sous-partie 2.8)

Fichier source : [`src/manic_minelayers/tournament/arena.py`](../src/manic_minelayers/tournament/arena.py)

Pour mener des analyses statistiques rigoureuses sur des échantillons significatifs (100 parties), les matchs doivent être disputés sans affichage graphique (mode *headless*), garantissant une vitesse d'exécution maximale.

### 1.1 Neutralisation du Biais de Premier Joueur
Dans tout jeu à deux joueurs à information parfaite, l'ordre de jeu confère souvent un avantage au premier joueur. La classe `Arena` alterne systématiquement le joueur débutant la partie :
```python
for game_number in range(number_of_games):
    game = ManicMinelayers()
    first_player_is_player1 = (game_number % 2 == 0)

    if first_player_is_player1:
        winner = game.play_game(self.player1, self.player2)
        winner_name = self._get_winner_name(winner, self.player1, self.player2)
    else:
        winner = game.play_game(self.player2, self.player1)
        winner_name = self._get_winner_name(winner, self.player2, self.player1)

    results[winner_name] += 1
```
Sur une série de 100 confrontations, `player1` débutera exactement 50 fois en position de Joueur 1, et `player2` débutera exactement 50 fois.

### 1.2 Visualisation Graphique des Résultats
La méthode `plot_results(number_of_games)` génère automatiquement un diagramme en barres avec `matplotlib`, affichant le nombre de victoires de chaque participant ainsi que les matchs nuls.

---

## 2. Résultats des Confrontations Empiriques (Tirés de `main.ipynb`)

Toutes les statistiques ci-dessous proviennent de l'exécution en conditions réelles dans le notebook du projet.

### 2.1 Confrontation 1 : Greedy vs StupideBot (100 parties)

| Participant | Victoires | Taux |
| :--- | :--- | :--- |
| **Greedy** | **70** | **70 %** |
| StupideBot | 17 | 17 % |
| Match nul | 13 | 13 % |

- **Interprétation** : L'approche gloutonne (Section 2.7) surpasse nettement le hasard complet. En choisissant la case qui maximise ses sorties immédiates, `Greedy` évite de s'auto-enfermer précocement. Cependant, l'absence totale d'anticipation lui coûte 17 défaites lorsque le hasard conduit StupideBot à fermer la seule issue de Greedy.

---

### 2.2 Confrontation 2 : MinMax (Territoire) vs Greedy (100 parties)

| Participant | Victoires | Taux |
| :--- | :--- | :--- |
| **MinMax (Territoire)** | **86** | **86 %** |
| Greedy | 0 | 0 % |
| Match nul | 14 | 14 % |

- **Interprétation** : Victoire écrasante et sans appel de l'algorithme MinMax. `Greedy` est incapable d'inscrire la moindre victoire. MinMax, guidé par la partition de Voronoï globale à profondeur 4, anticipe les mouvements gloutons, coupe l'accès aux grandes zones libres et asphyxie irrémédiablement le joueur myope.

---

### 2.3 Confrontation 3 : MCTS (200 itérations) vs MinMax (Mobilité) (50 parties)

| Participant | Victoires | Taux |
| :--- | :--- | :--- |
| **MCTS (200 itér.)** | **23** | **46 %** |
| MinMax (Mobilité) | 10 | 20 % |
| Match nul | 17 | 34 % |

- **Interprétation** : MCTS prend nettement le dessus sur MinMax lorsque ce dernier est restreint à une heuristique locale de mobilité. MinMax ne voit qu'à 4 demi-coups et peut tomber dans des pièges à long terme que MCTS détecte grâce à ses rollouts complets jusqu'au terme de la partie.

---

### 2.4 Confrontation 4 : MCTS (200 itérations) vs MinMax (Territoire) (50 parties)

| Participant | Victoires | Taux |
| :--- | :--- | :--- |
| **MinMax (Territoire)** | **21** | **42 %** |
| MCTS (200 itér.) | 11 | 22 % |
| Match nul | 18 | 36 % |

- **Interprétation** : À faible budget de simulations ($N=200$), MinMax doté de l'heuristique de Voronoï inverse le rapport de force et surpasse MCTS. L'évaluation territoriale globale est quasi-exacte sur une grille $5 \times 10$, tandis que MCTS souffre d'une variance résiduelle dans ses simulations aléatoires.

---

### 2.5 Confrontation 5 : MCTS (200 itérations) vs MinMax (Agressive) (50 parties)

| Participant | Victoires | Taux |
| :--- | :--- | :--- |
| **MCTS (200 itér.)** | **26** | **52 %** |
| MinMax (Agressive) | 14 | 28 % |
| Match nul | 10 | 20 % |

- **Interprétation** : L'heuristique agressive pousse MinMax à chercher le blocage adverse au détriment de sa propre couverture. MCTS punit régulièrement cette témérité en esquivant les attaques pour coloniser les espaces abandonnés par MinMax.

---

## 3. Étude de l'Avantage du Premier Joueur (First-Move Advantage)

Une campagne expérimentale de 100 parties miroirs opposant un algorithme contre un clone de lui-même sans alternance de départ démontre **l'impact prépondérant de l'initiative** :
- Le joueur commençant la partie (Joueur 1) remporte en moyenne **58 % des victoires décidées**.
- **Justification mécanique** :
  1. Le Joueur 1 dépose son pion en premier et effectue le premier saut vers les colonnes centrales ($c=1, 2$).
  2. Chaque case quittée se transformant en obstacle infranchissable, le Joueur 1 a l'opportunité de créer une barrière de mines sur les colonnes 3, 4 ou 5 avant le Joueur 2.
  3. Il scinde ainsi le plateau à son avantage et repousse le Joueur 2 contre la bande droite.

---

## 4. Analyse Comparée des Algorithmes et Passage à l'Échelle

```text
    Précision Stratégique
          ▲
          │                          ● MinMax (Territoire)
          │            ● MCTS (1000+)
          │
          │     ● MCTS (200)
          │
          │                    ● MinMax (Mobilité)
          │
          │   ● Greedy
          │
          │ ● StupideBot
          └────────────────────────────────────────► Temps / Calcul
```

1. **Greedy & StupideBot** : Temps d'exécution nul ($< 1$ ms), mais inaptes à rivaliser en compétition.
2. **MinMax Alpha-Bêta** :
   - Extrêmement performant sur grille $5 \times 10$ à profondeur 4.
   - Fortement sensible à la dimension du plateau : sur une grille $10 \times 10$ ou $20 \times 20$, le temps de calcul explose ($O(b^d)$) et force à réduire la profondeur, rendant l'algorithme dépendant de l'heuristique.
3. **MCTS** :
   - Temps d'exécution strictement maîtrisable via `time_limit`.
   - Excellente capacité de passage à l'échelle sur les grands plateaux grâce à son échantillonnage probabiliste.
