# -*- coding: utf-8 -*-
import math
import time
import threading
import logging
import tkinter as tk

# Configuration du fichier de log pour suivre l'activité du moteur
logging.basicConfig(
    filename='moteur.log',
    filemode='w',
    format='%(asctime)s [%(levelname)s] (AI-Core) %(message)s',
    level=logging.INFO,
    encoding='utf-8'
)

class OliveMoteurAbsolu:
    def __init__(self, coeurs=6, threads=12, ram_go=32.0, freq_ram=1300.0, vram_go=8.0):
        # Configuration du matériel simulé
        self.cpu_cores = max(1.0, float(coeurs))
        self.cpu_threads = max(1.0, float(threads))
        self.ram_gb = max(1.0, float(ram_go))
        self.ram_frequency_mhz = max(1.0, float(freq_ram))
        self.vram_gb = max(1.0, float(vram_go))
        
        # Variables système et de contrôle
        self.temperature = 37.0
        self.loading_progress = 0
        self.u_loading_done = False
        self.is_running = True
        self._lock = threading.Lock()
        
        # Dimensions de la grille d'affichage
        self.resolution = 40  
        self.pixel_size = 10  
        self.canvas_dim = self.resolution * self.pixel_size
        
        # Paramètres d'intelligence artificielle et de fluidité
        self.ai_load_factor = 1.0  
        self.active_tasks = 1      
        self.target_fps = 60.0
        
        # Synchronisation musicale et filtres harmoniques
        self.bpm = 128.0
        self.num_luminosite = 1.0
        self.mode_369_harmonique = True  
        
        # Création de l'interface graphique avec Tkinter
        self.root = tk.Tk()
        self.root.title("OliveMoteur Absolu - AI, Raytracing & 3-6-9")
        self.root.geometry("450x650")
        self.root.configure(bg="#050505")
        
        self.label_status = tk.Label(self.root, text="INITIALISATION DE L'INTELLIGENCE MATÉRIELLE", font=("Courier", 11, "bold"), fg="#ffaa00", bg="#050505")
        self.label_status.pack(pady=5)
        
        self.canvas = tk.Canvas(self.root, width=self.canvas_dim, height=self.canvas_dim, bg="#000000", highlightthickness=0)
        self.canvas.pack(pady=5)
        
        # Initialisation de la grille de pixels (rectangles)
        self.rectangles = []
        for y in range(self.resolution):
            row = []
            for x in range(self.resolution):
                rect = self.canvas.create_rectangle(
                    x * self.pixel_size, y * self.pixel_size,
                    (x + 1) * self.pixel_size, (y + 1) * self.pixel_size,
                    fill="#000000", outline=""
                )
                row.append(rect)
            self.rectangles.append(row)
            
        # Création des éléments textuels de l'affichage (HUD)
        self.hud_title = self.canvas.create_text(15, 20, anchor="w", text="[ OLIVE_CORE AI v2.5 ]", font=("Courier", 10, "bold"), fill="#00ff00")
        self.hud_track = self.canvas.create_text(15, 40, anchor="w", text="🎵 TRACK: SPOTIFY_INTEGRATION.LOG", font=("Courier", 9), fill="#ffffff")
        self.hud_ai = self.canvas.create_text(15, 60, anchor="w", text="🧠 AI BALANCE: AUTO (100%)", font=("Courier", 9), fill="#00aaff")
        self.hud_timer = self.canvas.create_text(self.canvas_dim - 15, 20, anchor="e", text="TIME: T+00:00:00", font=("Courier", 10, "bold"), fill="#00ff00")
        self.hud_rt = self.canvas.create_text(self.canvas_dim - 15, 40, anchor="e", text="RTX-CORE: ENGINED", font=("Courier", 9), fill="#ffaa00")
        self.hud_alert = self.canvas.create_text(self.canvas_dim / 2, self.canvas_dim - 20, anchor="center", text="SYSTEM STATUS: ALL SYSTEMS NOMINAL", font=("Courier", 9, "bold"), fill="#888888")
        
        self.label_info = tk.Label(self.root, text="", font=("Courier", 9), fg="#a0a0a0", bg="#050505", justify="left")
        self.label_info.pack(pady=5)
        
        # Boutons de contrôle de la température
        btn_frame = tk.Frame(self.root, bg="#050505")
        btn_frame.pack(pady=5)
        self.btn_hot = tk.Button(btn_frame, text="🔥 Monter Température", command=self.forcer_surchauffe, font=("Courier", 9), bg="#221111", fg="white")
        self.btn_hot.pack(side=tk.LEFT, padx=5)
        self.btn_cold = tk.Button(btn_frame, text="❄️ Cryo-Refroidir", command=self.forcer_refroidissement, font=("Courier", 9), bg="#111122", fg="white")
        self.btn_cold.pack(side=tk.LEFT, padx=5)
        
        # Raccourcis clavier (Flèches Haut/Bas et Espace)
        self.root.bind("<Up>", lambda e: self.forcer_surchauffe())
        self.root.bind("<Down>", lambda e: self.forcer_refroidissement())
        self.root.bind("<space>", lambda e: self.basculer_filtre())
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def forcer_surchauffe(self):
        with self._lock: self.temperature = 85.0

    def forcer_refroidissement(self):
        with self._lock: self.temperature = 37.0

    def basculer_filtre(self):
        self.mode_369_harmonique = not self.mode_369_harmonique

    def on_closing(self):
        self.is_running = False
        self.root.destroy()

    def async_ram_loader(self):
        while self.loading_progress < 100 and self.is_running:
            time.sleep(0.04)
            self.loading_progress += 20
        with self._lock: self.u_loading_done = True

    def equilibrage_composants_ia(self):
        with self._lock: temp = self.temperature
        if temp >= 80.0:
            self.ai_load_factor = 0.01  
            self.active_tasks = 1       
            self.target_fps = 15.0      
        else:
            self.ai_load_factor = min(2.5, (self.ram_gb / 32.0) * (self.cpu_threads / 12.0))
            self.active_tasks = max(1, int(self.cpu_cores // 2)) 
            self.target_fps = 60.0

    def fragment_shader_raytracing(self, x, y, c_vert, c_rouge, t):
        lambda_Olive = 1.732
        lumiere_autres = [0.57, 0.52, 0.80]
        fond_sombre = [0.01, 0.01, 0.02] 
        
        with self._lock:
            # Sécurité 1 : Empêche une température à 0 ou négative pour éviter la division par zéro
            temp_actuelle = max(self.temperature, 0.001)
            eco_mode = 1.0 if temp_actuelle >= 80.0 else 0.0
            
        cx = self.resolution / 2 + math.cos(t * 2.0) * 5.0
        cy = self.resolution / 2 + math.sin(t * 2.0) * 5.0
        distance_rayon = math.sqrt((x - cx)**2 + (y - cy)**2)
        
        # Sécurité 2 : Empêche la distance d'être égale à 0 (évite 1.0 / 0.0 qui donnerait l'infini)
        attenuation_rtx = 1.0 / max(0.001, (distance_rayon * 0.15))
        
        # Sécurité 3 : Empêche une division par zéro si cpu_threads vaut accidentellement 0
        diviseur_threads = max(1.0, self.cpu_threads)
        facteur_vram = (self.vram_gb * self.ram_gb) / max(1.0, self.cpu_cores)
        
        flux = 80.0 + (
            (lambda_Olive * c_vert[1] * 60.0 * t) * 
            (self.ram_frequency_mhz * (1.0 - eco_mode)) / temp_actuelle
        ) - (distance_rayon * 0.7)
        
        facteur_mix = math.sin(flux) * 0.5 + 0.5
        couleur_combinee = [(c_rouge[i] * (1.0 - facteur_mix) + c_vert[i] * facteur_mix) for i in range(3)]
        
        coeff_total = facteur_mix * (facteur_vram / diviseur_threads) * self.num_luminosite * self.ai_load_factor
        rendu_brut = [couleur_combinee[i] * lumiere_autres[i] * coeff_total * attenuation_rtx for i in range(3)]
        
        if self.mode_369_harmonique:
            rendu_scene = [
                max(0.0, min(1.0, rendu_brut[0] / 3.0)),  
                max(0.0, min(1.0, rendu_brut[1] / 6.0)),  
                max(0.0, min(1.0, rendu_brut[2] / 9.0))   
            ]
        else:
            rendu_scene = [max(0.0, min(1.0, rendu_brut[i])) for i in range(3)]
            
        with self._lock: coeff_mix = 1.0 if self.u_loading_done else 0.0
        return [(fond_sombre[i] * (1.0 - coeff_mix) + rendu_scene[i] * coeff_mix) for i in range(3)]

    def boucle_rendu_principale(self):
        C_Olive_Vert = [0.43, 0.48, 0.20] 
        C_Pur_Rouge  = [1.00, 0.00, 0.00] 
        start_time = time.time()
        frame = 0
        
        while self.is_running:
            frame += 1
            current_time = time.time() - start_time
            self.equilibrage_composants_ia()
            
            pulsation_beat = math.sin(current_time * (self.bpm / 60.0) * math.pi) * 0.5 + 0.5
            self.num_luminosite = 0.5 + (pulsation_beat ** 3) * 2.0  
            
            with self._lock:
                en_chargement = not self.u_loading_done
                temp_actuelle = self.temperature
                
            for y in range(self.resolution):
                for x in range(self.resolution):
                    c = self.fragment_shader_raytracing(x, y, C_Olive_Vert, C_Pur_Rouge, current_time)
                    r, g, b = int(c[0]*255), int(c[1]*255), int(c[2]*255)
                    hex_color = f"#{r:02x}{g:02x}{b:02x}"
                    try: self.canvas.itemconfig(self.rectangles[y][x], fill=hex_color)
                    except tk.TclError: return
                        
            minutes_simulees = int((current_time * 6) % 101)
            secondes_simulees = int((current_time * 72) % 60)
            
            try:
                self.canvas.itemconfig(self.hud_timer, text=f"TIME: T+{minutes_simulees:02d}:{secondes_simulees:02d}:00")
                self.canvas.itemconfig(self.hud_ai, text=f"🧠 AI LOAD: {int(self.ai_load_factor * 100)}% ({self.active_tasks} Tasks)")
                
                if temp_actuelle >= 80.0:
                    self.canvas.itemconfig(self.hud_alert, text="⚠️ SÉCURITÉ THERMIQUE ACTIVE", fill="#ff3333")
                    self.canvas.itemconfig(self.hud_title, text="[ SYSTEM ECO ]", fill="#ff3333")
                else:
                    self.canvas.itemconfig(self.hud_alert, text="SYSTEM STATUS: NOMINAL", fill="#00ff00" if not en_chargement else "#888888")
                    self.canvas.itemconfig(self.hud_title, text="[ OLIVE_CORE AI v2.5 ]", fill="#00ff00")
                    
                self.canvas.tag_raise(self.hud_title); self.canvas.tag_raise(self.hud_track); self.canvas.tag_raise(self.hud_ai)
                self.canvas.tag_raise(self.hud_timer); self.canvas.tag_raise(self.hud_rt); self.canvas.tag_raise(self.hud_alert)
                
                statut_moteur = "CHARGEMENT..." if en_chargement else ("BRIDAGE" if temp_actuelle >= 80.0 else "RENDU ACTIF (RTX + AI)")
                self.label_status.configure(text=statut_moteur, fg="#ff3333" if temp_actuelle >= 80.0 else ("#ffaa00" if en_chargement else "#00ff00"))
                
                info_txt = f"Frame : {frame} | Temp : {temp_actuelle}°C
Composants : {int(self.cpu_cores)} Coeurs / {int(self.cpu_threads)} Threads
Spotify Sync : 128 BPM | Lum : x{self.num_luminosite:.2f}"
                self.label_info.configure(text=info_txt)
            except tk.TclError: break
            
            # Sécurité 4 : S'assure que target_fps ne vaut pas 0 avant de diviser
            fps_securise = max(1.0, self.target_fps)
            time.sleep(1.0 / fps_securise)

    def execute(self):
        threading.Thread(target=self.async_ram_loader, daemon=True).start()
        threading.Thread(target=self.boucle_rendu_principale, daemon=True).start()
        self.root.mainloop()

if __name__ == "__main__":
    engine = OliveMoteurAbsolu()
    engine.execute()
