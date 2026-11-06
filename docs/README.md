# Documentation du Projet Manic Minelayers

Bienvenue dans le dossier de documentation technique du projet **Manic Minelayers**.

Cette documentation a été rédigée conformément au cahier des charges officiel (sections 1, 2.1 à 2.9, et section 3 - Le rendu).

---

## 📑 Document Principal Complet

Pour consulter la documentation technique intégrale en un seul document d'un seul tenant :
👉 **[Documentation Technique Complète (DOCUMENTATION_TECHNIQUE.md)](DOCUMENTATION_TECHNIQUE.md)**

Ce document maître détaille :
- L'ensemble des structures de données choisies et leur complexité.
- La liste exhaustive des attributs et méthodes de chaque classe.
- Le fonctionnement précis des algorithmes (MinMax, Alpha-Bêta, UCT, MCTS).
- Les trois heuristiques (Mobilité, Territoire/Voronoï, Agressivité).
- La tactique gloutonne (sous-partie 2.7).
- Les résultats statistiques complets du tournoi d'IA (100 et 50 parties).
- L'étude de l'avantage du premier joueur (*First-Move Advantage*).
- Les perspectives bonus (rollout guidé, adaptation 3 joueurs).

---

## 📚 Documentation Thématiques Détaillés

Pour une navigation modulaire par sujet, la documentation est également découpée en chapitres spécialisés :

1. **[Doc 1 — Règles du Jeu](1_regles_du_jeu.md)**  
   *Dimensions du plateau, saut de cavalier, pose initiale, pose de mines irréversible, conditions de victoire et match nul.*
   
2. **[Doc 2 — Architecture Orientée Objet & Moteur de Jeu](2_architecture_et_moteur.md)**  
   *Respect strict de l'encapsulation (attributs `__`), diagramme de classes Mermaid, moteur `ManicMinelayers`, backtracking `play()`/`undo()`, interface Tkinter `BoardView`.*

3. **[Doc 3 — Joueurs Simples & Tactique Gloutonne](3_joueurs_simples_et_glouton.md)**  
   *Classe abstraite `Player`, joueur humain `Human`, joueur aléatoire `StupideBot`, et étude approfondie de la tactique gloutonne `Greedy` (Sous-partie 2.7).*

4. **[Doc 4 — Algorithme MinMax & Heuristiques](4_minmax_et_heuristiques.md)**  
   *Élagage Alpha-Bêta, ordonnancement dynamique des coups, biais de profondeur, et détail mathématique des trois heuristiques (`MobilityHeuristic`, `TerritoryHeuristic`, `AggressiveHeuristic`).*

5. **[Doc 5 — Modélisation de l'Arborescence & MCTS](5_sommet_et_mcts.md)**  
   *Classe récursive `Sommet`, formule de sélection UCB1/UCT, gestion de la température, phases MCTS (sélection, expansion, simulation, rétropropagation).*

6. **[Doc 6 — Concours d'IA & Analyse Statistique](6_tournoi_et_statistiques.md)**  
   *Classe `Arena`, neutralisation du biais d'initiative, résultats des confrontations sur 100 parties, étude du First-Move Advantage et passage à l'échelle.*

7. **[Doc 7 — Bonus & Perspectives d'Évolution](7_bonus_et_extensions.md)**  
   *Rollout MCTS informé par l'approche gloutonne, adaptation des règles et de MinMax ($\text{Max}^n$) / MCTS à trois joueurs, standard de compétition.*

---
