# OliveMoteur Absolu (v7.5 PRO) - Simulateur IA, Raytracing & Monde Procédural

Un moteur de rendu graphique léger avec simulation matérielle et exploration de monde infini, écrit en **Python** avec `tkinter`, `NumPy` et `Pillow`.

## 🚀 À propos du projet

J'ai 14 ans et j'ai conçu ce shader de fragments et ce moteur procédural à l'instinct. Tous les concepts, la logique mathématique et les idées d'architecture viennent de moi, tandis que l'implémentation du code a été générée avec l'aide de l'IA.

Ce projet simule un environnement matériel piloté par IA (cœurs CPU, fréquence RAM et VRAM) qui équilibre dynamiquement la température et la charge de calcul tout en générant un espace procédural continu en temps réel.

## 🧠 Fonctionnalités

- **Monde Procédural Continu & Cache LRU :** Génère une carte infinie découpée en secteurs (*chunks*) assemblés dynamiquement autour de la caméra, avec un système de mémoire cache optimisé (jusqu'à 500 chunks).
- **Rendu Vectorisé Haute Performance :** Utilise `NumPy` et `Pillow` pour calculer le raytracing et l'atténuation lumineuse radiale en temps réel sans ralentissement.
- **Filtre Harmonique 3-6-9 & Pulsation BPM :** Mode artistique de compression et d'amplification des couleurs couplé à un rythme lumineux synchronisé sur le BPM.
- **Tableau de Bord en Direct & Méga Stress-Test :** Une fenêtre secondaire permet de modifier les paramètres en temps réel (BPM, vitesse, filtre noir anti-gris IPS) et de pousser le moteur dans ses retranchements.
- **Simulation de Bridage Thermique (Thermal Throttling) :** Simule une surchauffe (85°C) déclenchant un mode de sécurité qui bride les FPS (15 FPS), réduit la charge IA et assombrit les bords de l'écran pour protéger le processeur virtuel.

## 🛠️ Commandes & Contrôles

### Clavier (Exploration)
- **Z / Q / S / D** ou **Flèches directionnelles (▲ ▼ ◄ ►) :** Déplacer la caméra de façon fluide dans l'espace procédural.

### Tableau de Bord (Fenêtre latérale)
- **Case à cocher :** Activer / désactiver la **Cascade Harmonique 3-6-9**.
- **Curseurs :** Régler le **BPM**, le **filtre noir profond (IPS)** et la **vitesse de la caméra**.
- **Boutons Système :** Recentrer la caméra en `(0, 0)`, vider le cache mémoire des chunks, lancer le **Méga Stress-Test**, ou tester la **surchauffe (85°C) / le refroidissement (37°C)**.

## 📦 Comment lancer le projet

1. Installez les dépendances nécessaires (`numpy` et `pillow`) :
```bash
pip install numpy pillow
```

2. Exécutez le script avec Python 3 :
```bash
python olive_moteur_absolu.py
```

*Projet créé pour le plaisir d'explorer les mathématiques appliquées, le rendu graphique et les limites numériques de l'informatique.*

---

# OliveMoteur Absolu (v7.5 PRO) - AI Simulator, Raytracing & Procedural World

A lightweight hardware-simulated graphic rendering engine with infinite world exploration, written in **Python** using `tkinter`, `NumPy`, and `Pillow`.

## 🚀 About the Project

I am 14 years old, and I designed this custom fragment shader and procedural engine by instinct. All concepts, mathematical formulas, and architectural ideas were created by me, while the code implementation was generated with the help of AI.

The project simulates an AI-driven hardware environment (CPU cores, RAM frequency, and VRAM) that dynamically balances thermal and processing loads while rendering a continuous procedural space in real time.

## 🧠 Features

- **Continuous Procedural World & LRU Cache:** Generates a seamless infinite map divided into dynamically stitched *chunks* around the camera, backed by an optimized LRU memory cache (up to 500 chunks).
- **High-Performance Vectorized Rendering:** Uses `NumPy` and `Pillow` to compute radial raytracing light attenuation and dynamic light sources in real time.
- **3-6-9 Harmonic Filter & BPM Pulse:** An artistic color matrix amplification mode paired with a lighting pulse synchronized to a customizable BPM.
- **Live Control Dashboard & Mega Stress-Test:** A secondary control panel lets you tweak parameters on the fly (BPM, camera speed, deep-black IPS filter) and push the engine to its limits.
- **Thermal Throttle Simulation:** Simulates overheating (85°C), automatically triggering a safety mode that caps FPS (15 FPS), lowers AI load factors, and darkens screen edges to protect the virtual core.

## 🛠️ Controls

### Keyboard (Navigation)
- **Z / Q / S / D** or **Arrow Keys (▲ ▼ ◄ ►):** Smoothly move the camera across the procedural world.

### Control Dashboard (Side Window)
- **Checkbox:** Toggle the **3-6-9 Harmonic Cascade** on/off.
- **Sliders:** Adjust **BPM**, **Deep Black Filter (Anti-IPS Glow)**, and **Camera Speed**.
- **System Buttons:** Reset camera position to `(0, 0)`, clear the chunk memory cache, toggle the **Mega Stress-Test**, or force **Overheating (85°C) / Cooling (37°C)**.

## 📦 How to Run

1. Install the required dependencies (`numpy` and `pillow`):
```bash
pip install numpy pillow
```

2. Run the script using Python 3:
```bash
python olive_moteur_absolu.py
```

*Created for fun and exploration of applied math, graphics rendering, and numerical limits in computing.*
