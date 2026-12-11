*This project has been created as part of the 42 curriculum by `fdedieu` and `gematura`.*

**🌐 [English Version](README.md)**

# 🕹️ Pac-Man - Projet 42

## Description
Ce projet consiste à recréer le célèbre jeu d'arcade Pac-Man en Python (>= 3.10), en respectant une architecture modulaire et orientée objet. Le projet propose une interface graphique fluide, l'intégration d'un générateur de niveaux externe, un système robuste de configuration, une sauvegarde des meilleurs scores, ainsi qu'une intelligence artificielle avancée pour reproduire les comportements des fantômes originaux.

## Instructions
Le projet est fourni avec un `Makefile` pour automatiser les tâches principales, notamment l'utilisation du gestionnaire de paquets virtuel (`uv`).

**1. Installation des dépendances :**
```bash
make install
```
*(Cette commande crée l'environnement virtuel et installe les bibliothèques requises telles que `pygame`, `pydantic` et le module externe `mazegenerator`).*

**2. Exécution du jeu :**
```bash
make run
```
Vous pouvez également lancer le jeu manuellement en passant le fichier de configuration en argument :
```bash
python3 pac-man.py config.json
```

**3. Débogage et Linting :**
- Lancer le mode debug (pdb) : `make debug`
- Lancer l'analyse statique du code (Flake8 & MyPy) : `make lint` ou `make lint-strict`
- Nettoyer le cache : `make clean`

## Configuration
Le jeu est paramétrable via un fichier `config.json`. Ce fichier supporte l'ajout de commentaires (lignes débutant par `#` ou `//`), qui sont filtrés lors du chargement. 
En cas de valeur manquante ou invalide, le jeu bascule automatiquement sur des valeurs par défaut pour éviter tout crash.

**Valeurs par défaut suggérées :**
- `lives`: 3 (Nombre de vies)
- `points_per_pacgum`: 10 (Points par pac-gomme classique)
- `points_per_super_pacgum`: 50 (Points par super pac-gomme)
- `points_per_ghost`: 200 (Points pour un fantôme mangé)
- `level_max_time`: 90 (Temps maximum par niveau en secondes)
- `invincibility`: false (Option de triche)
- `next_level`: false (Option de triche)
- `infinite_time`: false (Option de triche)

## Highscore
Le système de meilleurs scores (Highscores) est conçu de manière persistante et robuste. 
- Les données sont sauvegardées dans le fichier JSON `src/setting/highscores.json`. 
- Nous avons utilisé `Pydantic` pour valider les entrées du joueur (le nom est limité à 10 caractères alphanumériques, et les scores ne peuvent être négatifs).
- Les 10 meilleurs scores sont affichés dans le menu principal, et le joueur peut entrer son nom à la fin d'une partie (victoire ou défaite).

## Maze Generation
Le labyrinthe est généré dynamiquement en utilisant le package externe **A-Maze-ing**, assigné par un autre groupe.
- Le paramètre `PERFECT` de ce générateur est défini sur `False` afin de créer des couloirs bouclés compatibles avec les mécaniques de Pac-Man.
- Le premier niveau utilise une `seed` fixe (ex. 42) pour garantir un tracé identique lors de la première phase de jeu, puis les niveaux suivants (jusqu'à 10) utilisent des seeds aléatoires générant de nouveaux tracés de difficulté croissante.

## Implementation
- **Langage & Normes :** Code écrit en Python 3.10+ avec un typage strict validé par `mypy` et formaté selon `flake8`.
- **Tolérance aux pannes :** Toutes les exceptions potentielles (fichiers manquants, erreurs de parsing JSON) sont encapsulées dans des blocs `try-except`. Le programme ne génère aucun traceback en cours d'utilisation.
- **Cheat Mode :** Un menu de triche est accessible depuis le menu Pause, permettant d'activer l'invincibilité, de geler le chronomètre ou de passer directement au niveau suivant, facilitant ainsi l'évaluation (peer-review).

## General Software Architecture
L'architecture logicielle repose sur une séparation claire des responsabilités :
- **Entrée (`pac-man.py`) :** Charge la configuration, le gestionnaire de scores et lance le menu.
- **Module Configuration (`src.cfg`) :** Lit, nettoie (parseur de commentaires) et valide les données JSON via des modèles Pydantic (`JsonValidator`).
- **Module Affichage (`src.display`) :** Contient les classes de fenêtres (Menu, Instructions, Jeu, Fin) héritant toutes de la classe de base `Window`. Il gère le rendu Pygame.
- **Module Système (`src.system`) :** Cœur du jeu.
  - `GamePlay` gère la boucle de jeu, les timers, et la physique des collisions.
  - `Characters` (`PacMan`, `Ghost`) implémente la logique de déplacement. L'IA des fantômes utilise l'algorithme **BFS** (Breadth-First Search) pour trouver le chemin optimal à travers les couloirs du labyrinthe selon 4 comportements distincts.
  - `Maze` gère la traduction de la sortie du générateur externe en une matrice jouable et affichable.

## Project Management

Le développement du projet s'est déroulé sur une période de près de trois semaines, du **3 au 21 août 2026**, en adoptant une approche incrémentale et asynchrone.

La répartition des tâches a été définie de la manière suivante pour maximiser l'efficacité :
- **fdedieu** a pris en charge toute la conception de l'interface utilisateur (module `display`) ainsi que le système de configuration et son parseur (module `cfg`).
- **gematura** s'est concentré sur la logique métier, l'IA et la physique du jeu (module `system`), ainsi que sur l'infrastructure du projet (`Makefile`).

Pour garantir une intégration continue fluide et résoudre les conflits éventuels, l'équipe a mis en place **un point de synchronisation et de mise en commun du code tous les vendredis**.

À partir du vendredi 14 août, nous avons basculé sur une phase de travail exclusivement en équipe. Cette dernière semaine a été entièrement dédiée à l'amélioration générale de l'expérience de jeu, à la correction des bugs (QA), ainsi qu'à la stricte mise aux normes du code (typage MyPy, linting Flake8) afin de répondre aux exigences de qualité du rendu final.

### Graphiques d'avancement

- 📅 [Timeline](timeline/timeline_fr.md)

## Ressources & Utilisation de l'IA
**Ressources :**
- Documentation Pygame : https://www.pygame.org/docs/
- Documentation Pydantic : https://docs.pydantic.dev/
- Algorithme BFS (Pathfinding) : Articles et tutoriels sur la recherche en largeur.

**Déclaration d'utilisation de l'IA :**

Des outils d'IA (Grands Modèles de Langage) ont été utilisés au cours de ce projet en respectant strictement les directives de l'école :
* **Automatisation des tâches** : Rédaction des fichiers README et traduction de documents.
* **Réflexion (Brainstorming)** : Discussion sur les différences théoriques entre BM25 et la recherche sémantique pour écrire une fonction de recherche hybride efficace (RRF).
* **Revue de code** : Utilisation de l'IA comme outil de linting secondaire pour suggérer des améliorations pour la conformité `flake8` et `mypy` avant l'évaluation par les pairs.
Aucune logique principale n'a été copiée-collée aveuglément ; toutes les fonctionnalités assistées par l'IA ont été testées en profondeur, refactorisées et sont parfaitement comprises par l'auteur.