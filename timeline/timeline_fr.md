# 📅 Calendrier Prévisionnel et Timeline du Projet Pac-Man

Ce document détaille l'organisation temporelle, la répartition des tâches et les échéances clés (deadlines) de notre projet Pac-Man, réalisé du 3 au 21 août 2026 par fdedieu et gematura.

## 📊 Graphiques d'Avancement

### Diagramme de Gantt
```mermaid
gantt
    title Chronologie du Projet Pac-Man (Août 2026)
    dateFormat  YYYY-MM-DD
    axisFormat  %d %b

    section Fdedieu
    Modules Display & CFG     :active, a1, 2026-08-03, 2026-08-14

    section Gematura
    Modules System & Makefile :active, a2, 2026-08-03, 2026-08-14

    section Phase Commune
    Polissage, Bugs & Normes  :crit, active, a3, 2026-08-14, 2026-08-21
    
    section Jalons
    Réunion & Merge 1         :milestone, m1, 2026-08-07, 0d
    Réunion & Merge 2         :milestone, m2, 2026-08-14, 0d
    Rendu Final               :milestone, m3, 2026-08-21, 0d
```

### Répartition du Travail
```mermaid
pie title Répartition globale du temps de travail
    "Affichage & Config (fdedieu)" : 40
    "Système & Makefile (gematura)" : 40
    "Amélioration commune & QA" : 20
```

---

## 🗓️ Calendrier Prévisionnel et Deadlines

Afin d'assurer la livraison du projet dans les temps impartis, nous avons scindé le développement en trois phases distinctes, jalonnées par des deadlines strictes.

| Date | Phase / Évènement | Description et Objectifs | Assignation |
| :--- | :--- | :--- | :--- |
| **03 Août 2026** | 🚀 **Kick-off** | Début du projet. Initialisation du dépôt Git, mise en place du `Makefile` (gestion `uv`) et du `pyproject.toml`. Définition de l'architecture logicielle. | Équipe complète |
| **03 - 07 Août** | 💻 **Développement Sprint 1** | **fdedieu** : Création du module `cfg` et de la validation Pydantic. Architecture de base de la classe `Window`.<br>**gematura** : Logique de base du module `system`, intégration de `mazegenerator`. | Séparée |
| **07 Août 2026** | 🛑 **Deadline 1** | **Point de synchronisation.** Mise en commun du code, résolution des premiers conflits Git, validation de la communication entre la configuration et le système. | Équipe complète |
| **10 - 14 Août** | 💻 **Développement Sprint 2** | **fdedieu** : Fenêtres Menus, système sécurisé de Highscores, UI HUD en jeu.<br>**gematura** : Implémentation de l'IA des fantômes (Pathfinding BFS), détection fine des collisions. | Séparée |
| **14 Août 2026** | 🛑 **Deadline 2 (Feature Freeze)**| **Point de synchronisation.** Fusion (merge) des branches principales. Toutes les fonctionnalités de base du gameplay et de l'interface doivent être implémentées. Fin du travail asynchrone séparé. | Équipe complète |
| **14 - 20 Août** | 🛠️ **Polissage & Tests (QA)** | Phase commune. Optimisations de performances (remplacement des boucles `set_at` par des `draw` Pygame natifs), tests approfondis, correction des bugs, finalisation du Cheat Mode pour la peer-review. | Équipe complète |
| **20 Août 2026** | 🧹 **Mise aux Normes** | Nettoyage final du code, validation stricte avec `Flake8` et `MyPy` (`--strict`), rédaction de la documentation finale (`README.md`). | Équipe complète |
| **21 Août 2026** | 🎯 **Deadline Finale** | **Rendu officiel du projet.** Préparation de l'archive et répétition pour la soutenance. | Équipe complète |

