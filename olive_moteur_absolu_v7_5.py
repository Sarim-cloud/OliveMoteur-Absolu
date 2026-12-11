# -*- coding: utf-8 -*-
import math
import time
import threading
import logging
import tkinter as tk
from tkinter import ttk
import numpy as np
from PIL import Image, ImageTk

# Configuration des logs du moteur
logging.basicConfig(
    filename='moteur.log',
    filemode='w',
    format='%(asctime)s [%(levelname)s] (AI-Core) %(message)s',
    level=logging.INFO,
    encoding='utf-8'
)


class OliveMoteurAbsolu:
    def __init__(self, coeurs=6, threads=12, ram_go=32.0, freq_ram=1300.0, vram_go=8.0):
        # Configuration matérielle simulée
        self.cpu_cores = max(1.0, float(coeurs))
        self.cpu_threads = max(1.0, float(threads))
        self.ram_gb = max(1.0, float(ram_go))
        self.ram_frequency_mhz = max(1.0, float(freq_ram))
        self.vram_gb = max(1.0, float(vram_go))

        # Variables de contrôle partagées
        self.temperature = 37.0
        self.loading_progress = 0
        self.u_loading_done = False
        self.is_running = True
        self._lock = threading.Lock()

        # Variables de la logique utilisateur
        self.cam_x = 0.0
        self.cam_y = 0.0
        self.vitesse_cam = 30.0  # Unités par seconde (indépendant des FPS)
        self.bpm = 128.0
        self.seuil_noir_ips = 0.05
        self.mode_369_harmonique = True
        self.num_luminosite = 1.0
        self.mode_stress_test = False

        # Gestion fluide du clavier (touches enfoncées)
        self.touches_pressees = {}

        # Dimensions graphiques améliorées (v7.5 PRO)
        self.resolution = 140
        self.pixel_size = 4
        self.canvas_dim = self.resolution * self.pixel_size
        self.taille_chunk = 10.0  # Taille d'un secteur en unités monde

        self.ai_load_factor = 1.0
        self.active_tasks = 1
        self.target_fps = 60.0

        # Banque de morceaux (Chunks) - Cache LRU optimisé
        self.chunks_sauvegardes = {}
        self.chunks_utilisations = {}
        self.limite_cache = 500

        # Variables de transfert d'interface
        self.current_fps = 0
        self.current_image = None

        # Pré-calcul des coordonnées et constantes NumPy (évite la réallocation à chaque frame)
        y_indices, x_indices = np.indices((self.resolution, self.resolution))
        self.x_coords = x_indices.astype(np.float32)
        self.y_coords = y_indices.astype(np.float32)

        self.c_olive_vert = np.array([0.10, 0.60, 0.30], dtype=np.float32)
        self.c_pur_rouge = np.array([0.90, 0.10, 0.10], dtype=np.float32)
        self.lumiere_autres = np.array([0.57, 0.52, 0.80], dtype=np.float32)

        # INITIALISATION DE L'ÉCRAN DE RENDU
        self.root = tk.Tk()
        self.root.title("OliveMoteur Absolu - v7.5 PRO Continuous World")
        self.root.geometry(f"{self.canvas_dim + 40}x{self.canvas_dim + 110}")
        self.root.configure(bg="#050505")

        self.label_status = tk.Label(
            self.root, text="CHARGEMENT INITIAL...",
            font=("Courier", 11, "bold"), fg="#ffaa00", bg="#050505"
        )
        self.label_status.pack(pady=5)

        self.canvas = tk.Canvas(
            self.root, width=self.canvas_dim, height=self.canvas_dim,
            bg="#000000", highlightthickness=0
        )
        self.canvas.pack(pady=5)

        self.photo_tk = None
        self.image_on_canvas = self.canvas.create_image(0, 0, anchor="nw")

        self.hud_title = self.canvas.create_text(
            15, 20, anchor="w", text="[ OLIVE_CORE v7.5-PRO LRU ]",
            font=("Courier", 10, "bold"), fill="#00ff00"
        )
        self.hud_ai = self.canvas.create_text(
            15, 40, anchor="w", text="🧠 CHUNKS CACHED: 0",
            font=("Courier", 9), fill="#00aaff"
        )
        self.hud_pos = self.canvas.create_text(
            15, 60, anchor="w", text="📍 CAM: X:0.0 Y:0.0",
            font=("Courier", 9), fill="#ffffff"
        )
        self.hud_timer = self.canvas.create_text(
            self.canvas_dim - 15, 20, anchor="e", text="FPS: --",
            font=("Courier", 10, "bold"), fill="#00ff00"
        )
        self.hud_alert = self.canvas.create_text(
            self.canvas_dim / 2, self.canvas_dim - 20, anchor="center",
            text="MAINTENEZ ZQSD / FLÈCHES POUR EXPLORER L'ESPACE PROCÉDURAL",
            font=("Courier", 9, "bold"), fill="#666666"
        )

        self.label_info = tk.Label(
            self.root, text="", font=("Courier", 9),
            fg="#a0a0a0", bg="#050505", justify="left"
        )
        self.label_info.pack(pady=5)

        self.root.bind("<KeyPress>", self.on_key_press)
        self.root.bind("<KeyRelease>", self.on_key_release)
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        # CRÉATION DE LA FENÊTRE DE CONTRÔLE
        self.creer_panneau_controle()

    def creer_panneau_controle(self):
        self.ctrl_win = tk.Toplevel(self.root)
        self.ctrl_win.title("Tableau de Bord - v7.5 PRO")
        self.ctrl_win.geometry("400x640")
        self.ctrl_win.configure(bg="#111111")
        self.ctrl_win.protocol("WM_DELETE_WINDOW", self.on_closing)

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TLabel", background="#111111", foreground="#ffffff", font=("Courier", 9))
        style.configure("TLabelframe", background="#111111", foreground="#ffffff", bordercolor="#333333")
        style.configure("TLabelframe.Label", background="#111111", foreground="#00ff00", font=("Courier", 9, "bold"))

        self.ctrl_win.bind("<Button-1>", lambda e: self.root.focus_set())

        lbl_main = tk.Label(
            self.ctrl_win, text="PILOTAGE SYSTÈME EN DIRECT",
            font=("Courier", 12, "bold"), fg="#00ff00", bg="#111111"
        )
        lbl_main.pack(pady=10)

        frame_logique = ttk.LabelFrame(self.ctrl_win, text=" Logique & Traitement Harmonique ", padding=10)
        frame_logique.pack(fill="x", padx=15, pady=5)

        self.check_369_var = tk.BooleanVar(value=self.mode_369_harmonique)
        chk_369 = tk.Checkbutton(
            frame_logique, text="Activer la Cascade 3-6-9", variable=self.check_369_var,
            command=self.sync_widgets_to_vars, font=("Courier", 9),
            bg="#111111", fg="#00aaff", selectcolor="#222222",
            activebackground="#111111", activeforeground="#00aaff"
        )
        chk_369.pack(anchor="w")

        frame_sliders = ttk.LabelFrame(self.ctrl_win, text=" Paramètres d'Affichage & Caméra ", padding=10)
        frame_sliders.pack(fill="x", padx=15, pady=5)

        ttk.Label(frame_sliders, text="Vitesse du Rythme (BPM) :").pack(anchor="w")
        self.slider_bpm = tk.Scale(
            frame_sliders, from_=60, to=200, orient="horizontal",
            command=self.update_bpm, bg="#111111", fg="white",
            highlightthickness=0, troughcolor="#222222"
        )
        self.slider_bpm.set(self.bpm)
        self.slider_bpm.pack(fill="x", pady=2)

        ttk.Label(frame_sliders, text="Filtre Noir Profond (Anti-Gris IPS) :").pack(anchor="w")
        self.slider_ips = tk.Scale(
            frame_sliders, from_=0.0, to=0.2, resolution=0.01, orient="horizontal",
            command=self.update_ips, bg="#111111", fg="white",
            highlightthickness=0, troughcolor="#222222"
        )
        self.slider_ips.set(self.seuil_noir_ips)
        self.slider_ips.pack(fill="x", pady=2)

        ttk.Label(frame_sliders, text="Vitesse Caméra (Unités / sec) :").pack(anchor="w")
        self.slider_speed = tk.Scale(
            frame_sliders, from_=5, to=100, orient="horizontal",
            command=self.update_speed, bg="#111111", fg="white",
            highlightthickness=0, troughcolor="#222222"
        )
        self.slider_speed.set(self.vitesse_cam)
        self.slider_speed.pack(fill="x", pady=2)

        frame_map = ttk.LabelFrame(self.ctrl_win, text=" Gestionnaire de Map & Mémoire ", padding=10)
        frame_map.pack(fill="x", padx=15, pady=5)

        btn_reset_pos = tk.Button(
            frame_map, text="🧭 Recentrer Caméra (0, 0)", command=self.recentrer_camera,
            font=("Courier", 9, "bold"), bg="#112222", fg="#00ffaa",
            activebackground="#223333", activeforeground="#00ffaa", relief="flat"
        )
        btn_reset_pos.pack(fill="x", pady=3)

        btn_clear_cache = tk.Button(
            frame_map, text="🗑️ Vider le cache des Chunks", command=self.vider_cache,
            font=("Courier", 9, "bold"), bg="#222233", fg="#00ffff",
            activebackground="#333344", activeforeground="#00ffff", relief="flat"
        )
        btn_clear_cache.pack(fill="x", pady=3)

        frame_bench = ttk.LabelFrame(self.ctrl_win, text=" Banc d'Essai & Benchmarks ", padding=10)
        frame_bench.pack(fill="x", padx=15, pady=5)

        self.btn_stress = tk.Button(
            frame_bench, text="🚀 ACTIVER LE MÉGA STRESS-TEST", command=self.basculer_stress_test,
            font=("Courier", 9, "bold"), bg="#ffaa00", fg="#111111",
            activebackground="#ffbb22", activeforeground="#111111", relief="flat"
        )
        self.btn_stress.pack(fill="x")

        frame_crash = ttk.LabelFrame(self.ctrl_win, text=" Crash-Test & Sécurité Matérielle ", padding=10)
        frame_crash.pack(fill="x", padx=15, pady=5)

        btn_hot = tk.Button(
            frame_crash, text="🔥 Forcer Surchauffe (85°C)", command=self.forcer_surchauffe,
            font=("Courier", 9), bg="#331111", fg="#ffaa00",
            activebackground="#442222", activeforeground="#ffaa00", relief="flat"
        )
        btn_hot.pack(side="left", expand=True, fill="x", padx=5)

        btn_cold = tk.Button(
            frame_crash, text="❄️ Refroidissement (37°C)", command=self.forcer_refroidissement,
            font=("Courier", 9), bg="#111133", fg="#00aaff",
            activebackground="#222244", activeforeground="#00aaff", relief="flat"
        )
        btn_cold.pack(side="right", expand=True, fill="x", padx=5)

    def sync_widgets_to_vars(self):
        with self._lock:
            self.mode_369_harmonique = self.check_369_var.get()
        self.root.focus_set()

    def update_bpm(self, val):
        with self._lock:
            self.bpm = float(val)

    def update_ips(self, val):
        with self._lock:
            self.seuil_noir_ips = float(val)

    def update_speed(self, val):
        with self._lock:
            self.vitesse_cam = float(val)

    def recentrer_camera(self):
        with self._lock:
            self.cam_x = 0.0
            self.cam_y = 0.0
        self.root.focus_set()

    def vider_cache(self):
        with self._lock:
            self.chunks_sauvegardes.clear()
            self.chunks_utilisations.clear()
        logging.info("Le cache des Chunks a été entièrement vidé manuellement.")
        self.root.focus_set()

    def basculer_stress_test(self):
        with self._lock:
            self.mode_stress_test = not self.mode_stress_test
            is_active = self.mode_stress_test

        if is_active:
            self.btn_stress.configure(text="🛑 DÉSACTIVER LE STRESS-TEST", bg="#ff3333", fg="white")
            logging.info("Méga Stress-Test activé : Simulation de charge accrue.")
        else:
            self.btn_stress.configure(text="🚀 ACTIVER LE MÉGA STRESS-TEST", bg="#ffaa00", fg="#111111")
            logging.info("Méga Stress-Test désactivé.")
        self.root.focus_set()

    def forcer_surchauffe(self):
        with self._lock:
            self.temperature = 85.0
        self.root.focus_set()

    def forcer_refroidissement(self):
        with self._lock:
            self.temperature = 37.0
        self.root.focus_set()

    def on_key_press(self, event):
        touche = event.keysym.lower()
        if touche in ['z', 'q', 's', 'd', 'up', 'down', 'left', 'right']:
            self.touches_pressees[touche] = True

    def on_key_release(self, event):
        touche = event.keysym.lower()
        if touche in ['z', 'q', 's', 'd', 'up', 'down', 'left', 'right']:
            self.touches_pressees[touche] = False

    def traiter_entrees_clavier(self, dt):
        """Déplace la caméra en fonction du temps écoulé (dt) pour une vitesse constante."""
        dx, dy = 0.0, 0.0
        if self.touches_pressees.get('z') or self.touches_pressees.get('up'):
            dy -= 1.0
        if self.touches_pressees.get('s') or self.touches_pressees.get('down'):
            dy += 1.0
        if self.touches_pressees.get('q') or self.touches_pressees.get('left'):
            dx -= 1.0
        if self.touches_pressees.get('d') or self.touches_pressees.get('right'):
            dx += 1.0

        # Normalisation diagonale (évite d'aller 1.414x plus vite en diagonale)
        if dx != 0.0 and dy != 0.0:
            inv_sqrt2 = 0.70710678
            dx *= inv_sqrt2
            dy *= inv_sqrt2

        if dx != 0.0 or dy != 0.0:
            with self._lock:
                pas = self.vitesse_cam * dt
                self.cam_x += dx * pas
                self.cam_y += dy * pas

    def on_closing(self):
        self.is_running = False
        time.sleep(0.05)
        try:
            self.root.quit()
            self.root.destroy()
        except tk.TclError:
            pass

    def async_ram_loader(self):
        while self.loading_progress < 100 and self.is_running:
            time.sleep(0.04)
            self.loading_progress += 10
        with self._lock:
            self.u_loading_done = True

    def equilibrage_composants_ia(self):
        with self._lock:
            temp = self.temperature
            stress = self.mode_stress_test

        if temp >= 80.0:
            self.ai_load_factor = 0.01
            self.active_tasks = 1
            self.target_fps = 15.0
        else:
            base_factor = min(2.5, (self.ram_gb / 32.0) * (self.cpu_threads / 12.0))
            self.ai_load_factor = base_factor * 2.0 if stress else base_factor
            self.active_tasks = max(1, int(self.cpu_cores // 1.5)) if stress else max(1, int(self.cpu_cores // 2))
            self.target_fps = 120.0 if stress else 60.0

    def _generer_matrice_chunk(self, cx, cy):
        """Génère ou récupère dans le cache LRU un chunk de taille (resolution x resolution)."""
        cle_chunk = (cx, cy)
        temps_actuel = time.time()

        with self._lock:
            if cle_chunk in self.chunks_sauvegardes:
                self.chunks_utilisations[cle_chunk] = temps_actuel
                return self.chunks_sauvegardes[cle_chunk]

        # Coordonnées continues sans doublon aux frontières (endpoint=False)
        x_m = np.linspace(cx, cx + 1.0, self.resolution, endpoint=False, dtype=np.float32)
        y_m = np.linspace(cy, cy + 1.0, self.resolution, endpoint=False, dtype=np.float32)
        Ym, Xm = np.meshgrid(y_m, x_m, indexing='ij')

        bruit_texture = (
            np.sin(Xm * 4.0) * np.cos(Ym * 4.0) +
            np.sin(Xm * 8.0 + Ym * 3.0) * 0.4 +
            np.cos(Xm * 16.0 - Ym * 12.0) * 0.15 +
            np.sin(Xm * 32.0) * np.cos(Ym * 32.0) * 0.05 +
            np.cos(Xm * 64.0) * np.sin(Ym * 64.0) * 0.02
        )

        with self._lock:
            if len(self.chunks_sauvegardes) >= self.limite_cache:
                cle_a_supprimer = min(self.chunks_utilisations, key=self.chunks_utilisations.get)
                del self.chunks_sauvegardes[cle_a_supprimer]
                del self.chunks_utilisations[cle_a_supprimer]

            self.chunks_sauvegardes[cle_chunk] = bruit_texture
            self.chunks_utilisations[cle_chunk] = temps_actuel
            return bruit_texture

    def obtenir_vue_continue_chunks(self, cam_x, cam_y):
        """
        Assemble dynamiquement une fenêtre continue de taille (resolution x resolution)
        à partir des 4 chunks voisins autour de la caméra (défilement fluide sans saut).
        """
        # Conversion des coordonnées caméra en unités de chunk
        wx = cam_x / self.taille_chunk
        wy = cam_y / self.taille_chunk

        cx0 = math.floor(wx)
        cy0 = math.floor(wy)

        # Décalage en pixels à l'intérieur du chunk courant [0 .. resolution-1]
        ox = int(round((wx - cx0) * self.resolution)) % self.resolution
        oy = int(round((wy - cy0) * self.resolution)) % self.resolution

        # Récupération des 4 chunks adjacents (2x2)
        c00 = self._generer_matrice_chunk(cx0, cy0)
        c10 = self._generer_matrice_chunk(cx0 + 1, cy0)
        c01 = self._generer_matrice_chunk(cx0, cy0 + 1)
        c11 = self._generer_matrice_chunk(cx0 + 1, cy0 + 1)

        # Assemblage de la super-grille (2*resolution x 2*resolution) et découpe de la vue
        haut = np.concatenate((c00, c10), axis=1)
        bas = np.concatenate((c01, c11), axis=1)
        super_grille = np.concatenate((haut, bas), axis=0)

        return super_grille[oy:oy + self.resolution, ox:ox + self.resolution]

    def fragment_shader_raytracing_vectorized(self, t, state):
        lambda_olive = 1.732

        cx_cam = state['cam_x']
        cy_cam = state['cam_y']
        mode_active = state['mode_369_harmonique']
        seuil_ips = state['seuil_noir_ips']
        temp_actuelle = state['temperature']
        stress = state['stress_test']
        eco_mode = 1.0 if temp_actuelle >= 80.0 else 0.0

        if stress:
            X = self.x_coords.copy()
            Y = self.y_coords.copy()
            X_fake = np.sin(X * 0.1 + t * 2.0) * np.cos(Y * 0.1 - t * 2.0)
            Y += np.cos(X_fake + t) * 0.05
            X += np.sin(X_fake - t) * 0.05
        else:
            X = self.x_coords
            Y = self.y_coords

        # Lecture fluide et continue de la carte procédurale mise en cache
        structure_map = self.obtenir_vue_continue_chunks(cx_cam, cy_cam)

        dx_centre = X - (self.resolution / 2.0)
        dy_centre = Y - (self.resolution / 2.0)
        di_v_sombre = (dx_centre**2 + dy_centre**2 > (self.resolution * 4.5)) & (eco_mode == 1.0)

        # Source lumineuse qui suit l'espace monde
        cx = (self.resolution / 2.0) + math.cos(t * 1.5) * 6.0 - (cx_cam * (self.resolution / self.taille_chunk))
        cy = (self.resolution / 2.0) + math.sin(t * 1.5) * 6.0 - (cy_cam * (self.resolution / self.taille_chunk))
        distance_rayon = np.sqrt((X - cx)**2 + (Y - cy)**2)

        # Atténuation lumineuse avec plancher ambiant pour garder la carte visible au loin
        attenuation_rtx = np.where(
            distance_rayon < 0.001,
            1000.0,
            0.35 + (1.0 / (1.0 + distance_rayon * 0.12))
        )

        diviseur_temp = max(0.001, temp_actuelle)
        flux = (
            80.0
            + ((lambda_olive * float(self.c_olive_vert[1]) * 40.0 * t) * (self.ram_frequency_mhz * (1.0 - eco_mode)) / diviseur_temp)
            - (distance_rayon * 0.35)
            + (structure_map * 2.5)
        )

        facteur_mix = np.sin(flux) * 0.5 + 0.5
        facteur_mix_3d = facteur_mix[:, :, np.newaxis]

        couleur_combinee = (
            self.c_pur_rouge * (1.0 - facteur_mix_3d)
            + self.c_olive_vert * facteur_mix_3d
        )

        # Facteur matériel équilibré (indépendant du rapport cœurs/threads qui écrasait la lumière)
        ratio_materiel = min(2.0, max(0.6, (self.vram_gb / 8.0) * (self.ram_gb / 32.0)))
        coeff_total = facteur_mix_3d * ratio_materiel * self.num_luminosite * self.ai_load_factor

        rendu_brut = couleur_combinee * self.lumiere_autres * coeff_total * attenuation_rtx[:, :, np.newaxis]

        if mode_active:
            puissance_base = np.clip(rendu_brut, 0.0, 3.0)
            puissance_vert = puissance_base + (puissance_base * 0.5)
            puissance_rouge = puissance_vert + (puissance_vert * 0.5)
            rendu_scene = np.clip(puissance_rouge / 3.0, 0.0, 1.0)
        else:
            rendu_scene = np.clip(rendu_brut, 0.0, 1.0)

        rendu_scene[rendu_scene < seuil_ips] = 0.0

        coeff_mix = 1.0 if state['u_loading_done'] else 0.0
        rendu_scene *= coeff_mix
        rendu_scene[di_v_sombre] = 0.0

        return (rendu_scene * 255).astype(np.uint8)

    def boucle_rendu_principale(self):
        start_time = time.time()
        dernier_temps = start_time

        while self.is_running:
            t_debut_frame = time.time()
            dt = min(0.1, max(0.0001, t_debut_frame - dernier_temps))
            dernier_temps = t_debut_frame
            current_time = (t_debut_frame - start_time) % 5000.0

            self.traiter_entrees_clavier(dt)
            self.equilibrage_composants_ia()

            with self._lock:
                cadence_bpm = self.bpm
                state_snapshot = {
                    'cam_x': self.cam_x,
                    'cam_y': self.cam_y,
                    'mode_369_harmonique': self.mode_369_harmonique,
                    'seuil_noir_ips': self.seuil_noir_ips,
                    'temperature': self.temperature,
                    'stress_test': self.mode_stress_test,
                    'u_loading_done': self.u_loading_done
                }

            pulsation_beat = math.sin(current_time * (cadence_bpm / 60.0) * math.pi) * 0.5 + 0.5
            self.num_luminosite = 0.5 + (pulsation_beat ** 3) * 1.5

            rgb_matrix = self.fragment_shader_raytracing_vectorized(current_time, state_snapshot)

            if not self.is_running:
                break

            raw_img = Image.fromarray(rgb_matrix, 'RGB')
            resized_img = raw_img.resize((self.canvas_dim, self.canvas_dim), Image.Resampling.NEAREST)

            t_fin_frame = time.time()

            with self._lock:
                self.current_image = resized_img
                instant_fps = int(1.0 / max(0.001, (t_fin_frame - t_debut_frame)))
                self.current_fps = int(self.current_fps * 0.8 + instant_fps * 0.2) if self.current_fps > 0 else instant_fps

            fps_securise = max(1.0, self.target_fps)
            sleep_time = 0.0001 if state_snapshot['stress_test'] else ((1.0 / fps_securise) - (time.time() - t_debut_frame))
            time.sleep(max(0.001, sleep_time))

    def rafraichir_interface(self):
        if not self.is_running:
            return

        with self._lock:
            img_a_dessiner = self.current_image
            fps = self.current_fps
            cx_cam, cy_cam = self.cam_x, self.cam_y
            nbr_chunks = len(self.chunks_sauvegardes)
            en_chargement = not self.u_loading_done
            temp_actuelle = self.temperature
            stress = self.mode_stress_test
            load_factor = self.ai_load_factor
            tasks = self.active_tasks

        try:
            if img_a_dessiner is not None:
                self.photo_tk = ImageTk.PhotoImage(image=img_a_dessiner)
                self.canvas.itemconfig(self.image_on_canvas, image=self.photo_tk)

            self.canvas.itemconfig(self.hud_timer, text=f"FPS: {fps}")
            self.canvas.itemconfig(self.hud_pos, text=f"📍 CAM: X:{cx_cam:.1f} Y:{cy_cam:.1f}")

            txt_ai = f"🧠 CHUNKS CACHED: {nbr_chunks} | STRESS: {'MAX' if stress else 'OFF'}"
            self.canvas.itemconfig(self.hud_ai, text=txt_ai)

            self.canvas.tag_raise(self.hud_title)
            self.canvas.tag_raise(self.hud_ai)
            self.canvas.tag_raise(self.hud_pos)
            self.canvas.tag_raise(self.hud_timer)
            self.canvas.tag_raise(self.hud_alert)

            if temp_actuelle >= 80.0:
                self.label_status.configure(text="⚠️ SÉCURITÉ THERMIQUE ACTIVE (BRIDAGE)", fg="#ff3333")
            else:
                statut = "CHARGEMENT DE LA MAP..." if en_chargement else "RENDU ULTRA-OPTIMISÉ (NUMPY + PILLOW)"
                self.label_status.configure(text=statut, fg="#ffaa00" if en_chargement else "#00ff00")

            info_txt = (
                f"Pixels simulés : {self.resolution**2} | Temp : {temp_actuelle}°C | Multi-Tâches : {tasks} CPU Core(s)\n"
                f"Charge IA Simulée : {load_factor:.2f}x | Contrôle : Curseurs sur la fenêtre latérale."
            )
            self.label_info.configure(text=info_txt)
        except tk.TclError:
            return

        self.root.after(16, self.rafraichir_interface)

    def execute(self):
        threading.Thread(target=self.async_ram_loader, daemon=True).start()
        threading.Thread(target=self.boucle_rendu_principale, daemon=True).start()

        self.root.after(100, self.rafraichir_interface)
        self.root.mainloop()


if __name__ == "__main__":
    engine = OliveMoteurAbsolu()
    engine.execute()
