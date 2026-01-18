import tkinter as tk
from tkinter import messagebox
import random
import time # Para el contador de tiempo

# --- MODULOS DE IDENTIDAD Y LEYENDAS FUTURISTAS ---
DESIGNACION_AUTOR = "A.B.N.E.R." # ¡Ahora tú eres parte de la IA!
DESIGNACION_PREDATOR = "W.E.N.D.Y." # Sistema de Predicción de Errores Neutrónicos Dinámicos
DESIGNACION_IA_OPONENTE = "A.R.T.E.M.I.S." # Advanced Reactive Tactical Emulation Module for Intelligent Strategy
ORIGEN_PRODUCTO = "CIUDADELA GUATEMALA PRIME - SECTOR GAMMA-7 🇬🇹"
PROTOCOLO_ALERTA_WENDY = "ERROR DE PROTOCOLO DETECTADO por W.E.N.D.Y. - Movimiento No Autorizado en Sector "
PROTOCOLO_VICTORIA_IA = "MODULO DE JUEGO A.R.T.E.M.I.S. HA LOGRADO OBJETIVO FINAL. VICTORIA REGISTRADA."
PROTOCOLO_VICTORIA_JUGADOR = "VICTORIA DEL OPERADOR CONFIRMADA. MISIÓN CUMPLIDA. Datos del operador: A.B.N.E.R."
PROTOCOLO_DERROTA_MINAS = "EXPLOSIÓN CATASTRÓFICA. W.E.N.D.Y. REGISTRA FALLO EN DETECCIÓN DE AMENAZAS."
PROTOCOLO_VICTORIA_MINAS = "ZONA DESPEJADA. PROTOCOLO DE MINAS FINALIZADO CON ÉXITO."

class SistemaCentralFuturista:
    def __init__(self, root):
        self.root = root
        self.root.title(f"CENTRO DE COMANDO: {DESIGNACION_AUTOR} v3.0")
        self.root.geometry("800x950") # Mayor tamaño para sensación futurista
        self.root.configure(bg="#0a0a0a") # Fondo ultra oscuro
        self.root.resizable(False, False)
        self.mostrar_interfaz_principal()

    def limpiar_interfaz(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def mostrar_interfaz_principal(self):
        self.limpiar_interfaz()
        
        # Título Holográfico
        tk.Label(self.root, text="SISTEMA DE ENTRETENIMIENTO TÁCTICO", font=("Orbitron", 28, "bold"), # Fuente futurista
                 fg="#00ffff", bg="#0a0a0a").pack(pady=(80, 10))
        
        tk.Label(self.root, text=f"UNIDAD OPERATIVA: {DESIGNACION_AUTOR} | CONTROL DE INTEGRIDAD: {DESIGNACION_PREDATOR}", 
                 font=("Share Tech Mono", 10), fg="#00ccff", bg="#0a0a0a").pack()

        # Marco de Botones con efecto neón
        frame_comandos = tk.Frame(self.root, bg="#0a0a0a", bd=2, relief="flat", highlightbackground="#00ffff", highlightcolor="#00ffff", highlightthickness=1)
        frame_comandos.pack(pady=60)

        # Estilo de Botón Futurista
        estilo_boton = {
            "font": ("Cyberpunk", 14, "bold"), # Fuente más agresiva
            "width": 30, "height": 2, "bd": 0, "cursor": "hand2",
            "fg":"#00ffff", "activeforeground":"#00ffff",
            "activebackground":"#1a1a1a", "compound":"center" # Para simular neón
        }

        # Botones de Iniciación de Módulos
        tk.Button(frame_comandos, text=f"INICIAR TOTITO ULTIMATE vs {DESIGNACION_IA_OPONENTE}", bg="#003366", 
                  command=lambda: self.iniciar_modulo_totito(True), **estilo_boton).pack(pady=12)
        
        tk.Button(frame_comandos, text="INICIAR TOTITO ULTIMATE (MANUAL)", bg="#002244", 
                  command=lambda: self.iniciar_modulo_totito(False), **estilo_boton).pack(pady=12)
        
        tk.Button(frame_comandos, text="INICIAR MODULO BUSCAMINAS PRO", bg="#440066", 
                  command=self.iniciar_modulo_buscaminas, **estilo_boton).pack(pady=12)

        # Información del sistema al pie
        tk.Label(self.root, text=ORIGEN_PRODUCTO, font=("Share Tech Mono", 9, "italic"), 
                 fg="#006699", bg="#0a0a0a").pack(side="bottom", pady=30)
        
        # Cargar fuentes externas (si se tienen)
        try:
            # Puedes necesitar instalar fuentes en tu sistema o especificar la ruta
            # self.root.tk.call('font', 'create', 'Orbitron', -16, '-family', 'Orbitron-Regular')
            # self.root.tk.call('font', 'create', 'Cyberpunk', -14, '-family', 'Cyberpunk-Regular')
            pass
        except tk.TclError:
            # Fallback a fuentes por defecto si las personalizadas no están disponibles
            pass

    # --- MODULO DE JUEGO: TOTITO ULTIMATE (REFERENCIA VISUAL DE IMAGEN 2) ---
    def iniciar_modulo_totito(self, vs_ia):
        self.limpiar_interfaz()
        self.vs_ia_activada = vs_ia
        self.jugador_actual = "X"
        self.sector_forzado = None # Control para la regla de la imagen 2
        self.datos_grid_tactico = [[None for _ in range(9)] for _ in range(9)] # 9x9 micro-grids
        self.macro_sector_ganador = [None for _ in range(9)] # Ganadores de los 9 macro-sectores

        self.tiempo_inicio_juego = time.time() # Iniciar contador de tiempo

        # Interfaz de Estado Holográfico
        self.label_estado = tk.Label(self.root, text=f"ESTADO: OPERADOR {self.jugador_actual} ACTIVO", 
                                     font=("Share Tech Mono", 20, "bold"), fg="#00ff00", bg="#0a0a0a")
        self.label_estado.pack(pady=15)
        
        self.label_tiempo = tk.Label(self.root, text="TIEMPO: 00:00", font=("Share Tech Mono", 14), 
                                     fg="#00ccff", bg="#0a0a0a")
        self.label_tiempo.pack()

        # Contenedor del Grid Táctico
        self.contenedor_grid = tk.Frame(self.root, bg="#1a1a1a", bd=3, relief="flat", highlightbackground="#00ffff", highlightcolor="#00ffff", highlightthickness=1)
        self.contenedor_grid.pack(padx=20, pady=10)
        
        self.botones_interactivos = {}
        for sector_idx in range(9):
            frame_micro_grid = tk.Frame(self.contenedor_grid, bg="#0a0a0a", bd=1, relief="flat", highlightbackground="#004466", highlightcolor="#004466", highlightthickness=1)
            frame_micro_grid.grid(row=sector_idx//3, column=sector_idx%3, padx=5, pady=5)
            for celda_idx in range(9):
                boton_celda = tk.Button(frame_micro_grid, text="", width=4, height=2, font=("Share Tech Mono", 11, "bold"),
                                        bg="#2a2a2a", fg="#00ffff", relief="flat", activebackground="#4a4a4a", activeforeground="#00ffff",
                                        command=lambda s=sector_idx, c=celda_idx: self.procesar_accion_totito(s, c))
                boton_celda.grid(row=celda_idx//3, column=celda_idx%3, padx=1, pady=1)
                self.botones_interactivos[(sector_idx, celda_idx)] = boton_celda
        
        tk.Button(self.root, text="DESCONECTAR MODULO", command=self.mostrar_interfaz_principal, 
                  bg="#990000", fg="#ffcc00", font=("Cyberpunk", 12, "bold"), bd=0, activebackground="#ff0000", activeforeground="#ffcc00").pack(pady=20)
        
        self.actualizar_tiempo() # Iniciar el temporizador

    def actualizar_tiempo(self):
        tiempo_transcurrido = int(time.time() - self.tiempo_inicio_juego)
        minutos = tiempo_transcurrido // 60
        segundos = tiempo_transcurrido % 60
        self.label_tiempo.config(text=f"TIEMPO: {minutos:02}:{segundos:02}")
        self.root.after(1000, self.actualizar_tiempo) # Actualizar cada segundo

    def procesar_accion_totito(self, sector_idx, celda_idx):
        # PROTOCOLO W.E.N.D.Y. de Verificación de Movimiento
        if self.sector_forzado is not None and self.sector_forzado != sector_idx:
            messagebox.showwarning(DESIGNACION_PREDATOR, f"{PROTOCOLO_ALERTA_WENDY}{self.sector_forzado + 1}")
            return
        
        if self.datos_grid_tactico[sector_idx][celda_idx] is not None or self.macro_sector_ganador[sector_idx] is not None:
            return # Celda ocupada o sector ya ganado

        self.ejecutar_movimiento_totito(sector_idx, celda_idx)

        # Lógica de A.R.T.E.M.I.S. (IA)
        if self.vs_ia_activada and self.jugador_actual == "O":
            self.root.after(700, self.ejecutar_ia_artemis)

    def ejecutar_movimiento_totito(self, sector_idx, celda_idx):
        self.datos_grid_tactico[sector_idx][celda_idx] = self.jugador_actual
        color_simbolo = "#00ffff" if self.jugador_actual == "X" else "#ff00ff" # Colores neón
        self.botones_interactivos[(sector_idx, celda_idx)].config(text=self.jugador_actual, fg=color_simbolo, 
                                                                 state="disabled", disabledforeground=color_simbolo,
                                                                 bg="#1a1a1a") # Fondo más oscuro al marcar

        # Detección de Victoria en Micro-Grid
        if self.analizar_victoria_grid(self.datos_grid_tactico[sector_idx]):
            self.macro_sector_ganador[sector_idx] = self.jugador_actual
            self.resaltar_macro_sector_ganador(sector_idx, "#006633" if self.jugador_actual == "X" else "#663300") # Tonos verdes/rojos oscuros

        # PROTOCOLO DE FORZADO DE SECTOR (según imagen 2)
        self.sector_forzado = celda_idx if not self.macro_sector_ganador[celda_idx] else None
        
        # Detección de Victoria Global
        if self.analizar_victoria_grid(self.macro_sector_ganador):
            if self.jugador_actual == "X":
                messagebox.showinfo(DESIGNACION_AUTOR, PROTOCOLO_VICTORIA_JUGADOR)
            else:
                messagebox.showinfo(DESIGNACION_IA_OPONENTE, PROTOCOLO_VICTORIA_IA)
            self.mostrar_interfaz_principal()
            return

        # Cambio de Turno
        self.jugador_actual = "O" if self.jugador_actual == "X" else "X"
        self.label_estado.config(text=f"ESTADO: OPERADOR {self.jugador_actual} ACTIVO", 
                                fg="#00ff00" if self.jugador_actual == "X" else "#ff00ff")
        self.actualizar_resaltado_sectores()

    def ejecutar_ia_artemis(self):
        # A.R.T.E.M.I.S. - Búsqueda de Movimiento Óptimo
        
        # 1. Intentar ganar el micro-grid actual
        if self.sector_forzado is not None:
            movimiento_ia = self._buscar_movimiento_ganador(self.datos_grid_tactico[self.sector_forzado], "O")
            if movimiento_ia is not None:
                self.procesar_accion_totito(self.sector_forzado, movimiento_ia)
                return

        # 2. Intentar bloquear al jugador si está a punto de ganar el micro-grid actual
        if self.sector_forzado is not None:
            movimiento_ia = self._buscar_movimiento_ganador(self.datos_grid_tactico[self.sector_forzado], "X")
            if movimiento_ia is not None:
                self.procesar_accion_totito(self.sector_forzado, movimiento_ia)
                return
        
        # 3. Elegir un macro-sector. Si es forzado, lo usa. Si no, busca uno no ganado.
        sector_objetivo = self.sector_forzado
        if sector_objetivo is None:
            sectores_disponibles = [i for i, val in enumerate(self.macro_sector_ganador) if val is None]
            if not sectores_disponibles: return # No hay donde jugar
            sector_objetivo = random.choice(sectores_disponibles)
        
        # 4. Elegir una celda dentro del micro-grid objetivo
        celdas_disponibles = [i for i, val in enumerate(self.datos_grid_tactico[sector_objetivo]) if val is None]
        if celdas_disponibles:
            self.procesar_accion_totito(sector_objetivo, random.choice(celdas_disponibles))


    def _buscar_movimiento_ganador(self, grid, jugador):
        lineas_victoria = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
        for linea in lineas_victoria:
            # Contar símbolos del jugador y celdas vacías en la línea
            conteo_jugador = [grid[i] for i in linea].count(jugador)
            conteo_vacio = [grid[i] for i in linea].count(None)
            
            if conteo_jugador == 2 and conteo_vacio == 1:
                # Encontrar la celda vacía para ganar/bloquear
                for idx_en_linea in linea:
                    if grid[idx_en_linea] is None:
                        return idx_en_linea
        return None

    def analizar_victoria_grid(self, lista_evaluacion):
        patrones_victoria = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
        return any(lista_evaluacion[a] == lista_evaluacion[b] == lista_evaluacion[c] and lista_evaluacion[a] is not None for a, b, c in patrones_victoria)

    def actualizar_resaltado_sectores(self):
        for sector_idx in range(9):
            bg_color_sector = "#2a2a2a" # Fondo base de las celdas
            if not self.macro_sector_ganador[sector_idx]: # Si el macro-sector no ha sido ganado
                if self.sector_forzado is None or self.sector_forzado == sector_idx:
                    bg_color_sector = "#3a3a00" # Amarillo oscuro para el sector activo/disponible
            
            for celda_idx in range(9):
                if self.datos_grid_tactico[sector_idx][celda_idx] is None: # Solo celdas no marcadas
                    self.botones_interactivos[(sector_idx, celda_idx)].config(bg=bg_color_sector)

    def resaltar_macro_sector_ganador(self, sector_idx, color):
        for celda_idx in range(9):
            self.botones_interactivos[(sector_idx, celda_idx)].config(bg=color)

    # --- MODULO DE JUEGO: BUSCAMINAS PRO ---
    def iniciar_modulo_buscaminas(self):
        self.limpiar_interfaz()
        self.minas_totales = 15 # Más minas para mayor desafío
        self.celdas_liberadas = 0
        self.dimension_grid = 10 # 10x10
        self.estado_tablero_minas = [[0 for _ in range(self.dimension_grid)] for _ in range(self.dimension_grid)]
        self.botones_minas = {}
        self.casillas_visibles = set() # Para BFS al revelar vacías
        self.banderas_colocadas = 0

        self.tiempo_inicio_minas = time.time() # Iniciar contador de tiempo

        tk.Label(self.root, text="MODULO DETECTOR DE AMENAZAS", font=("Orbitron", 24, "bold"), 
                 fg="#ff00ff", bg="#0a0a0a").pack(pady=15)
        
        self.label_tiempo_minas = tk.Label(self.root, text="TIEMPO: 00:00", font=("Share Tech Mono", 14), 
                                           fg="#00ccff", bg="#0a0a0a")
        self.label_tiempo_minas.pack()

        frame_minas = tk.Frame(self.root, bg="#1a1a1a", bd=3, relief="flat", highlightbackground="#ff00ff", highlightcolor="#ff00ff", highlightthickness=1)
        frame_minas.pack(pady=10)

        # Generación de Minas
        posiciones_minas = random.sample(range(self.dimension_grid * self.dimension_grid), self.minas_totales)
        for p in posiciones_minas:
            self.estado_tablero_minas[p // self.dimension_grid][p % self.dimension_grid] = -1 # -1 para mina

        # Cálculo de Números Vecinos
        for r in range(self.dimension_grid):
            for c in range(self.dimension_grid):
                if self.estado_tablero_minas[r][c] == -1: continue
                conteo_minas_vecinas = 0
                for dr in range(-1, 2):
                    for dc in range(-1, 2):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < self.dimension_grid and 0 <= nc < self.dimension_grid and self.estado_tablero_minas[nr][nc] == -1:
                            conteo_minas_vecinas += 1
                self.estado_tablero_minas[r][c] = conteo_minas_vecinas

        # Creación de Botones de Interfaz
        for r in range(self.dimension_grid):
            for c in range(self.dimension_grid):
                boton = tk.Button(frame_minas, text="", width=3, height=1, font=("Share Tech Mono", 10, "bold"),
                                  bg="#4a4a4a", fg="#00ffff", relief="raised", activebackground="#6a6a6a", activeforeground="#00ffff",
                                  command=lambda row=r, col=c: self.click_celda_mina(row, col))
                boton.grid(row=r, column=c, padx=1, pady=1)
                self.botones_minas[(r, c)] = boton
                boton.bind("<Button-3>", lambda event, row=r, col=c: self.colocar_bandera(row, col)) # Click derecho para bandera

        tk.Button(self.root, text="DESACTIVAR MODULO", command=self.mostrar_interfaz_principal, 
                  bg="#990000", fg="#ffcc00", font=("Cyberpunk", 12, "bold"), bd=0, activebackground="#ff0000", activeforeground="#ffcc00").pack(pady=20)
        
        self.actualizar_tiempo_minas()

    def actualizar_tiempo_minas(self):
        tiempo_transcurrido = int(time.time() - self.tiempo_inicio_minas)
        minutos = tiempo_transcurrido // 60
        segundos = tiempo_transcurrido % 60
        self.label_tiempo_minas.config(text=f"TIEMPO: {minutos:02}:{segundos:02}")
        self.root.after(1000, self.actualizar_tiempo_minas)

    def click_celda_mina(self, r, c):
        boton = self.botones_minas[(r, c)]
        if boton["state"] == "disabled" or boton["text"] == "🚩": return # Ya revelada o tiene bandera

        valor_celda = self.estado_tablero_minas[r][c]

        if valor_celda == -1:
            boton.config(text="💥", bg="#ff0000", fg="white")
            messagebox.showerror(DESIGNACION_PREDATOR, PROTOCOLO_DERROTA_MINAS)
            self.mostrar_interfaz_principal()
        else:
            self.revelar_celda_buscaminas(r, c)
            if self.celdas_liberadas == (self.dimension_grid * self.dimension_grid - self.minas_totales):
                messagebox.showinfo(DESIGNACION_AUTOR, PROTOCOLO_VICTORIA_MINAS)
                self.mostrar_interfaz_principal()
    
    def revelar_celda_buscaminas(self, r, c):
        if (r, c) in self.casillas_visibles or not (0 <= r < self.dimension_grid and 0 <= c < self.dimension_grid):
            return

        boton = self.botones_minas[(r, c)]
        if boton["text"] == "🚩": return # No revelar si hay bandera

        self.casillas_visibles.add((r, c))
        self.celdas_liberadas += 1
        boton.config(relief="sunken", state="disabled", bg="#1a1a1a")

        valor = self.estado_tablero_minas[r][c]
        if valor > 0:
            colores_numeros = ["#2a2a2a", "#00ffff", "#00ff00", "#ffaa00", "#ff0000", "#cc00cc", "#0099ff", "#ffcc00", "#ffffff"]
            boton.config(text=str(valor), fg=colores_numeros[valor])
        elif valor == 0:
            for dr in range(-1, 2):
                for dc in range(-1, 2):
                    self.revelar_celda_buscaminas(r + dr, c + dc)

    def colocar_bandera(self, r, c):
        boton = self.botones_minas[(r, c)]
        if boton["state"] == "disabled" and boton["text"] != "🚩": return # No colocar bandera en celda revelada
        
        if boton["text"] == "":
            if self.banderas_colocadas < self.minas_totales:
                boton.config(text="🚩", fg="#ffcc00") # Bandera naranja brillante
                self.banderas_colocadas += 1
        elif boton["text"] == "🚩":
            boton.config(text="", fg="#00ffff")
            self.banderas_colocadas -= 1

if __name__ == "__main__":
    root_window = tk.Tk()
    # Cargar fuentes externas si es posible para un look más futurista
    try:
        root_window.tk.call('font', 'create', 'Orbitron', -28, '-family', 'Orbitron-Regular')
        root_window.tk.call('font', 'create', 'Share Tech Mono', -10, '-family', 'Share Tech Mono-Regular')
        root_window.tk.call('font', 'create', 'Cyberpunk', -14, '-family', 'Cyberpunk-Regular')
    except tk.TclError:
        # Fallback a fuentes por defecto si las personalizadas no están disponibles
        pass

    sistema_operativo = SistemaCentralFuturista(root_window)
    root_window.mainloop()