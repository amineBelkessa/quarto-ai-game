# 🎮 Quarto — Jeu d’Intelligence Artificielle en Python

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.5-green.svg)
![AI](https://img.shields.io/badge/IA-Minimax%20|%20AlphaBeta%20|%20Negamax-orange.svg)

## 🧠 Description du projet

**Quarto** est une version numérique du célèbre jeu de stratégie **Quarto**, développée en **Python** avec **Pygame**.  
Le jeu oppose un joueur humain à une intelligence artificielle configurable selon différents algorithmes.

Le but est simple : aligner quatre pièces partageant un attribut commun (hauteur, couleur, forme ou remplissage).

---

## 🚀 Fonctionnalités principales

- 🎨 Interface graphique intuitive avec **Pygame**
- 🤖 Intelligence artificielle avec plusieurs niveaux :
  - Random (aléatoire)
  - Greedy
  - Minimax
  - Negamax
  - Alpha-Beta
  - NegaAlphaBeta
  - SSS*
- 🧩 Système d’évaluation heuristique basé sur les attributs communs
- 💾 Sauvegarde et chargement de parties (`save_load.py`)
- 🧪 Tests unitaires pour chaque IA (`test_all_algorithms.py`)

---

## 📸 Aperçu du jeu

| Menu principal | Plateau de jeu | Choix des IA |
|----------------|----------------|---------------|
| ![Menu](screenshots/menu.png) | ![Plateau](screenshots/board.png) | ![IA](screenshots/ai_choice.png) |

---

## ⚙️ Installation

### 1️⃣ Cloner le dépôt
```bash
git clone https://github.com/amineBelkessa/quarto-ai-game.git
cd quarto-ai-game
```

### 2️⃣ Créer un environnement virtuel
```bash
python -m venv venv
source venv/bin/activate   # sous Linux/Mac
venv\Scripts\activate      # sous Windows
```

### 3️⃣ Installer les dépendances
```bash
pip install pygame
```

---

## 🕹️ Lancer le jeu

```bash
python main.py
```

👉 Une fenêtre s’ouvre avec le plateau Quarto.  
Vous pouvez choisir votre niveau de difficulté et affronter l’IA !

---

## 🧩 Structure du code

```
├── ai.py                → Logique des IA
├── game_logic.py        → Moteur de jeu principal
├── ui.py                → Interface graphique
├── board.py             → Plateau et pièces
├── heuristics.py        → Fonctions d’évaluation
├── test_all_algorithms.py → Comparaison de performance des IA
```

---

## 📊 Améliorations possibles

- Mode multijoueur en ligne 🌍  
- Ajout d’effets visuels et sonores 🎶  
- Entraînement d’un modèle IA via apprentissage supervisé 🤖

---

## 👨‍💻 Auteur

**Amine Belkessa**  
Étudiant en Master 2 Génie Informatique Logiciel — Université de Rouen  
📧 amine.belkessa@univ-rouen.fr  
🌐 [GitHub](https://github.com/amineBelkessa)

---

## 🪪 Licence
Projet open-source sous licence **MIT**.
