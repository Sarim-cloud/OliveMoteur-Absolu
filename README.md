# OliveMoteur Absolu - Simulateur IA, Raytracing & Shader Harmonique 3-6-9

Un moteur de rendu graphique léger avec simulation matérielle, écrit en **Python** avec la bibliothèque `tkinter`.

## 🚀 À propos du projet
J'ai 14 ans et j'ai développé ce shader de fragments personnalisé à l'instinct, sans utiliser de calculatrice ni d'outils d'IA. Ce projet simule un environnement matériel géré par IA (cœurs CPU, fréquence RAM et VRAM) qui équilibre la température et la charge de calcul tout en affichant une scène graphique dynamique en temps réel.

## 🧠 Fonctionnalités
- **Simulation de Raytracing en temps réel :** Calcule l'atténuation radiale de la lumière des pixels et gère des sources lumineuses en mouvement dynamique.
- **Filtre Harmonique 3-6-9 :** Un mode de compression de matrice de couleurs artistique, basé sur des calculs inspirés des fréquences harmoniques.
- **Simulation de Bridage Thermique (Thermal Throttling) :** Simule une surchauffe (jusqu'à 85°C) qui déclenche automatiquement un "Mode ÉCO" de sécurité, réduisant la charge de l'IA et le nombre d'images par seconde (FPS) pour protéger le processeur virtuel.
- **Immunité aux Divisions par Zéro :** Formules mathématiques renforcées utilisant les tolérances des nombres à virgule flottante pour empêcher la corruption par des valeurs `NaN` (Not a Number) et éviter les plantages du programme.

## 🛠️ Commandes (Raccourcis)
- **Flèche Haut (▲) :** Force la surchauffe thermique (simule une lourde charge matérielle).
- **Flèche Bas (▼) :** Refroidit instantanément le système par cryogénie à sa température nominale (37°C).
- **Barre d'espace :** Active ou désactive le filtre visuel harmonique 3-6-9.

## 📦 Comment lancer le projet
Téléchargez simplement le code et exécutez le script avec Python 3 :
```bash
python olive_moteur_absolu.py
```

*Projet créé pour le plaisir d'explorer et de tester les limites numériques de l'informatique.*
