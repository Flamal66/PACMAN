# 📅 Projected Schedule and Timeline for the Pac-Man Project

This document details the time management, task distribution, and key deadlines of our Pac-Man project, carried out from August 3 to 21, 2026 by fdedieu and gematura.

## 📊 Progress Charts

### Gantt Chart
```mermaid
gantt
    title Pac-Man Project Timeline (August 2026)
    dateFormat  YYYY-MM-DD
    axisFormat  %d %b

    section Fdedieu
    Display & CFG Modules     :active, a1, 2026-08-03, 2026-08-14

    section Gematura
    System Modules & Makefile :active, a2, 2026-08-03, 2026-08-14

    section Joint Phase
    Polishing, Bugs & Standards  :crit, active, a3, 2026-08-14, 2026-08-21
    
    section Milestones
    Meeting & Merge 1         :milestone, m1, 2026-08-07, 0d
    Meeting & Merge 2         :milestone, m2, 2026-08-14, 0d
    Final Delivery               :milestone, m3, 2026-08-21, 0d
```

### Work Distribution
```mermaid
pie title Overall distribution of work time
    "Display & Config (fdedieu)" : 40
    "System & Makefile (gematura)" : 40
    "Joint improvement & QA" : 20
```

---

## 🗓️ Projected Schedule and Deadlines

In order to ensure the project delivery on time, we split the development into three distinct phases, marked by strict deadlines.

| Date | Phase / Event | Description and Goals | Assignment |
| :--- | :--- | :--- | :--- |
| **August 03, 2026** | 🚀 **Kick-off** | Project start. Initialization of the Git repository, setup of the `Makefile` (`uv` management) and `pyproject.toml`. Definition of software architecture. | Full team |
| **August 03 - 07** | 💻 **Development Sprint 1** | **fdedieu**: Creation of the `cfg` module and Pydantic validation. Base architecture of the `Window` class.<br>**gematura**: Core logic of the `system` module, integration of `mazegenerator`. | Separate |
| **August 07, 2026** | 🛑 **Deadline 1** | **Synchronization point.** Code pooling, resolution of the first Git conflicts, validation of communication between configuration and system. | Full team |
| **August 10 - 14** | 💻 **Development Sprint 2** | **fdedieu**: Menu Windows, secure Highscore system, in-game UI HUD.<br>**gematura**: Implementation of ghost AI (BFS Pathfinding), precise collision detection. | Separate |
| **August 14, 2026** | 🛑 **Deadline 2 (Feature Freeze)**| **Synchronization point.** Merge of the main branches. All core gameplay and interface features must be implemented. End of asynchronous separate work. | Full team |
| **August 14 - 20** | 🛠️ **Polishing & Testing (QA)** | Joint phase. Performance optimizations (replacing `set_at` loops with native Pygame draws), extensive testing, bug fixing, finalization of the Cheat Mode for peer-review. | Full team |
| **August 20, 2026** | 🧹 **Standardization** | Final code cleanup, strict validation with `Flake8` and `MyPy` (`--strict`), writing of the final documentation (`README.md`). | Full team |
| **August 21, 2026** | 🎯 **Final Deadline** | **Official project delivery.** Preparation of the archive and rehearsal for the defense. | Full team |
