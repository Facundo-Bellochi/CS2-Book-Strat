import wx
<<<<<<< HEAD
import os
import json
from services.gestor_json import GestorJSON
from services.exportador_pdf import ExportadorPDF
from services.procesador_fixture import procesar_swiss
from utils.tema import *

# ==============================================================================
# DATOS — reemplazar por gestor.leer_torneo() cuando llegue la API/JSON
# ==============================================================================
=======
import json
import os
from utils.tema import *

>>>>>>> origin/juli-branch
def _get_datos_torneo():
    ruta_json = os.path.join("data", "torneo.json")
    if not os.path.exists(ruta_json):
        return {"Sin Datos": {"tipo": "swiss", "columnas": [], "partidos": []}}
    
    with open(ruta_json, "r", encoding="utf-8") as f:
        partidos_raw = json.load(f)

    datos_procesados = {}
    
    # Agrupo partidos por fase usando el tag "fase" del JSON
    fases = {}
    for p in partidos_raw:
        fase = p["fase"]
        if fase not in fases:
            fases[fase] = []
        fases[fase].append(p)
        
    # 2. Procesar cada fase segun si es suizo o playoofs
    for nombre_fase, partidos_fase in fases.items():
        if "Stage" in nombre_fase:  
<<<<<<< HEAD
            datos_procesados[nombre_fase] = procesar_swiss(partidos_fase)
=======
            datos_procesados[nombre_fase] = _procesar_swiss(partidos_fase)
>>>>>>> origin/juli-branch
        else: 
            datos_procesados[nombre_fase] = _procesar_bracket(partidos_fase)
            
    return datos_procesados

<<<<<<< HEAD

=======
def _procesar_swiss(partidos_fase):
    equipos_stats = {}
    partidos_ui = []
    partidos_jugados_por_equipo = {}

    for p in partidos_fase:
        e1, e2 = p["equipo1"], p["equipo2"]
        res = p["resultado"]

        jugados_e1 = partidos_jugados_por_equipo.get(e1, 0)
        jugados_e2 = partidos_jugados_por_equipo.get(e2, 0)
        ronda = max(jugados_e1, jugados_e2) + 1

        partidos_jugados_por_equipo[e1] = jugados_e1 + 1
        partidos_jugados_por_equipo[e2] = jugados_e2 + 1

        if e1 not in equipos_stats: equipos_stats[e1] = {"w": 0, "l": 0}
        if e2 not in equipos_stats: equipos_stats[e2] = {"w": 0, "l": 0}
        
        # Parsear el resultado (ej. "2-1")
        s1, s2 = map(int, res.split("-"))
        if s1 > s2:
            equipos_stats[e1]["w"] += 1
            equipos_stats[e2]["l"] += 1
        else:
            equipos_stats[e2]["w"] += 1
            equipos_stats[e1]["l"] += 1
            
        fmt = "BO3" if (s1 == 2 or s2 == 2) else "BO1"
        
        partidos_ui.append({
            "r": ronda, "e1": e1, "e2": e2, "res": res, "fmt": fmt
        })
        
    # Agrupar equipos por su récord final para generar las columnas
    records_agrupados = {}
    for eq, stats in equipos_stats.items():
        record_str = f"{stats['w']}-{stats['l']}"
        estado = "neutro"
        
        # En los Majors, 3 victorias clasifican y 3 derrotas eliminan
        if stats['w'] >= 3: estado = "avanza"
        elif stats['l'] >= 3: estado = "elimina"
        
        if record_str not in records_agrupados:
            records_agrupados[record_str] = []
        records_agrupados[record_str].append({"nombre": eq, "estado": estado})
        
    # Ordenar las columnas (ej: 3-0 primero, luego 3-1, 2-0, etc.)
    columnas_ui = []
    for rec in sorted(records_agrupados.keys(), key=lambda x: (int(x.split('-')[0]), -int(x.split('-')[1])), reverse=True):
        columnas_ui.append({
            "record": rec,
            "equipos": records_agrupados[rec]
        })
        
    return {
        "tipo": "swiss",
        "columnas": columnas_ui,
        "partidos": partidos_ui
    }
>>>>>>> origin/juli-branch

def _procesar_bracket(partidos_fase):
    # Ordenamos los partidos de la fase de eliminación cronológicamente
    partidos_fase.sort(key=lambda x: x["fecha"])
    
    cuartos, semis, final = [], [], []
    
    for i, p in enumerate(partidos_fase):
        res = p["resultado"]
        s1, s2 = map(int, res.split("-"))
        
        # Determinamos si es BO3 o BO5 (Grand Final suele ser 3-0 o similar)
        fmt = "BO3" if (s1 == 2 or s2 == 2) else "BO1"
        if s1 == 3 or s2 == 3: 
            fmt = "BO5"
            
        partido_ui = {
            "e1": p["equipo1"],
            "e2": p["equipo2"],
            "res": p["resultado"],
            "fecha": p["fecha"],
            "fmt": fmt
        }
        
        # Asignación automática por orden (para un bracket de 8 equipos estándar)
        if len(partidos_fase) >= 7:
            if i < 4: cuartos.append(partido_ui)
            elif i < 6: semis.append(partido_ui)
            else: final.append(partido_ui)
        else:
            # Fallback por si la fase no está completa
            if i < len(partidos_fase) - 3: cuartos.append(partido_ui)
            elif i < len(partidos_fase) - 1: semis.append(partido_ui)
            else: final.append(partido_ui)
            
    return {
        "tipo": "bracket",
        "cuartos": cuartos,
        "semis": semis,
        "final": final
    }


class PanelFixture(wx.Panel):
    def __init__(self, parent, datos=None):
        super().__init__(parent)
<<<<<<< HEAD
        self.SetClientSize(wx.Size(800,400))
=======
>>>>>>> origin/juli-branch
        self.SetBackgroundColour(COLOR_FONDO)
        self.datos = datos if datos is not None else _get_datos_torneo()
        self._construir_ui()

    def _construir_ui(self):
        sizer = wx.BoxSizer(wx.VERTICAL)

        # Barra superior
        barra = wx.Panel(self)
        barra.SetBackgroundColour(COLOR_HEADER)
        sizer_barra = wx.BoxSizer(wx.HORIZONTAL)

        titulo = wx.StaticText(barra, label="  FIXTURE  —  IEM Cologne Major 2026")
        titulo.SetForegroundColour(COLOR_NARANJA)
        titulo.SetFont(wx.Font(11, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))

        opciones_combo = list(self.datos.keys())
        self.combo = wx.Choice(barra, choices=opciones_combo)
        if opciones_combo:
            self.combo.SetSelection(0)
        self.combo.SetMinSize((220, 28))
<<<<<<< HEAD
        
        #Boton PDF
        btn_pdf = wx.Button(barra, label="Descargar PDF", size=(100, 45))
        btn_pdf.Bind(wx.EVT_BUTTON, self.on_exportar)
        
        
        sizer_barra.Add(titulo, 1, wx.ALIGN_CENTER_VERTICAL | wx.LEFT, 10)
        sizer_barra.Add(btn_pdf, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALL, 8)
=======

        sizer_barra.Add(titulo, 1, wx.ALIGN_CENTER_VERTICAL | wx.LEFT, 10)
>>>>>>> origin/juli-branch
        sizer_barra.Add(self.combo, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALL, 8)
        barra.SetSizer(sizer_barra)

        # Contenedor principal: se adapta al tamaño de la ventana con sizers
        self.contenedor = wx.Panel(self)
        self.contenedor.SetBackgroundColour(COLOR_FONDO)
        self.sizer_contenedor = wx.BoxSizer(wx.VERTICAL)
        self.contenedor.SetSizer(self.sizer_contenedor)

        sizer.Add(barra, 0, wx.EXPAND)
        sizer.Add(self.contenedor, 1, wx.EXPAND | wx.ALL, 6)
        self.SetSizer(sizer)

        if opciones_combo:
            self._mostrar(self.combo.GetString(0))
        
        self.combo.Bind(wx.EVT_CHOICE, lambda e: self._mostrar(self.combo.GetString(self.combo.GetSelection())))
<<<<<<< HEAD
        
    def on_exportar(self, event):
        seleccion = self.combo.GetStringSelection()
        gestor = GestorJSON()
        partidos_filtrados = gestor.obtener_partidos_por_fase(seleccion)
    
        with wx.FileDialog(self, "Guardar PDF", wildcard="PDF (*.pdf)|*.pdf",
                       style=wx.FD_SAVE | wx.FD_OVERWRITE_PROMPT) as dlg:
            if dlg.ShowModal() == wx.ID_OK:
                ruta = dlg.GetPath()
                exportador = ExportadorPDF(ruta, partidos_filtrados)
                exportador.exportar()
                wx.MessageBox("PDF exportado correctamente", "Éxito", wx.OK | wx.ICON_INFORMATION)
=======
>>>>>>> origin/juli-branch

    def _mostrar(self, stage):
        self.sizer_contenedor.Clear(True)
        datos = self.datos.get(stage, {})

        if not datos:
            return

        if datos.get("tipo") == "swiss":
            self._renderizar_swiss(datos)
        else:
            self._renderizar_bracket(datos)

        self.contenedor.Layout()

    # Formato Suizo vista
    def _renderizar_swiss(self, datos):
        columnas  = datos["columnas"]
        partidos  = datos["partidos"]
        lbl_rec = wx.StaticText(self.contenedor, label="TABLA SWISS — RÉCORDS FINALES")
        lbl_rec.SetForegroundColour(COLOR_NARANJA)
        lbl_rec.SetFont(wx.Font(9, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        self.sizer_contenedor.Add(lbl_rec, 0, wx.LEFT | wx.TOP | wx.BOTTOM, 10)

        sizer_cols = wx.BoxSizer(wx.HORIZONTAL)

        for col in columnas:
            sizer_cols.Add(self._columna_swiss(self.contenedor, col), 1, wx.EXPAND | wx.LEFT | wx.RIGHT, 4)

        self.sizer_contenedor.Add(sizer_cols, 0, wx.EXPAND | wx.LEFT | wx.RIGHT, 6)

        sep = wx.StaticLine(self.contenedor)
        self.sizer_contenedor.Add(sep, 0, wx.EXPAND | wx.ALL, 10)

        lbl_par = wx.StaticText(self.contenedor, label="RESULTADOS POR RONDA")
        lbl_par.SetForegroundColour(COLOR_NARANJA)
        lbl_par.SetFont(wx.Font(9, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        self.sizer_contenedor.Add(lbl_par, 0, wx.LEFT | wx.BOTTOM, 10)

        scroll_rondas = wx.ScrolledWindow(self.contenedor, style=wx.VSCROLL)
        scroll_rondas.SetScrollRate(0, 12)
        scroll_rondas.SetBackgroundColour(COLOR_FONDO)
        sizer_rondas = wx.BoxSizer(wx.VERTICAL)
        scroll_rondas.SetSizer(sizer_rondas)

        rondas = {}
        for p in partidos:
            rondas.setdefault(p["r"], []).append(p)

        for num_r, lista in sorted(rondas.items()):
            self._agregar_ronda(scroll_rondas, sizer_rondas, num_r, lista)

        scroll_rondas.FitInside()

        self.sizer_contenedor.Add(scroll_rondas, 1, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, 6)

    def _columna_swiss(self, parent, col):
        record  = col["record"]
        equipos = col["equipos"]

        avanza_todos  = all(e["estado"] == "avanza"  for e in equipos) if equipos else False
        elimina_todos = all(e["estado"] == "elimina" for e in equipos) if equipos else False

        if avanza_todos:
            color_header = "#1a4020"
            color_texto_h = COLOR_TEXTO_AVANZA
        elif elimina_todos:
            color_header = "#401a1a"
            color_texto_h = COLOR_TEXTO_ELIMINA
        else:
            color_header = COLOR_HEADER
            color_texto_h = COLOR_TEXTO

        contenedor = wx.Panel(parent)
        contenedor.SetBackgroundColour(COLOR_COL_BG)
        sizer = wx.BoxSizer(wx.VERTICAL)

        hdr = wx.Panel(contenedor)
        hdr.SetBackgroundColour(color_header)
        sizer_hdr = wx.BoxSizer(wx.HORIZONTAL)
        lbl = wx.StaticText(hdr, label=record)
        lbl.SetForegroundColour(color_texto_h)
        lbl.SetFont(wx.Font(11, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        sizer_hdr.Add(lbl, 1, wx.ALIGN_CENTER | wx.ALL, 8)
        hdr.SetSizer(sizer_hdr)
        sizer.Add(hdr, 0, wx.EXPAND)

        for eq in equipos:
            tarjeta = self._tarjeta_equipo(contenedor, eq)
            sizer.Add(tarjeta, 0, wx.EXPAND | wx.ALL, 3)

        sizer.AddStretchSpacer(1)
        contenedor.SetSizer(sizer)
        return contenedor

    def _tarjeta_equipo(self, parent, equipo):
        estado = equipo["estado"]

        if estado == "avanza":
            bg, fg, borde = COLOR_AVANZA, COLOR_TEXTO_AVANZA, COLOR_BORDE_AVANZA
        elif estado == "elimina":
            bg, fg, borde = COLOR_ELIMINA, COLOR_TEXTO_ELIMINA, COLOR_BORDE_ELIMINA
        else:
            bg, fg, borde = COLOR_NEUTRO, COLOR_TEXTO_NEUTRO, COLOR_BORDE_NEUTRO

        panel = wx.Panel(parent, style=wx.BORDER_SIMPLE)
        panel.SetBackgroundColour(bg)
        sizer = wx.BoxSizer(wx.HORIZONTAL)

        barra_lat = wx.Panel(panel)
        barra_lat.SetBackgroundColour(borde)
        barra_lat.SetMinSize((4, -1))

        lbl = wx.StaticText(panel, label=f" {equipo['nombre']}")
        lbl.SetForegroundColour(fg)
        lbl.SetFont(wx.Font(9, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))

        icono = "▲" if estado == "avanza" else ("▼" if estado == "elimina" else "●")
        lbl_icono = wx.StaticText(panel, label=f"{icono} ")
        lbl_icono.SetForegroundColour(fg)
        lbl_icono.SetFont(wx.Font(8, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))

        sizer.Add(barra_lat, 0, wx.EXPAND)
        sizer.Add(lbl, 1, wx.ALIGN_CENTER_VERTICAL | wx.TOP | wx.BOTTOM, 7)
        sizer.Add(lbl_icono, 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 4)
        panel.SetSizer(sizer)
        return panel

    def _agregar_ronda(self, parent, sizer_destino, num_ronda, partidos):
        lbl_r = wx.StaticText(parent, label=f"  Ronda {num_ronda}")
        lbl_r.SetForegroundColour(COLOR_SUBTEXTO)
        lbl_r.SetFont(wx.Font(8, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        sizer_destino.Add(lbl_r, 0, wx.TOP | wx.BOTTOM, 4)

        for i, p in enumerate(partidos):
            fila = self._fila_partido(parent, p, i)
            sizer_destino.Add(fila, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, 2)

    def _fila_partido(self, parent, p, indice):
        fila = wx.Panel(parent)
        fila.SetBackgroundColour(COLOR_TARJETA if indice % 2 == 0 else COLOR_TARJETA_ALT)
        sizer = wx.BoxSizer(wx.HORIZONTAL)

        res = p["res"]
        v1, v2 = res.split("-")
        gan = 1 if int(v1) > int(v2) else 2

        def add_lbl(texto, color, bold=False, prop=1):
            l = wx.StaticText(fila, label=texto)
            l.SetForegroundColour(color)
            if bold:
                l.SetFont(wx.Font(9, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
            sizer.Add(l, prop, wx.ALIGN_CENTER_VERTICAL | wx.LEFT | wx.TOP | wx.BOTTOM, 7)

        c1 = COLOR_TEXTO_AVANZA if gan == 1 else COLOR_TEXTO_ELIMINA
        c2 = COLOR_TEXTO_AVANZA if gan == 2 else COLOR_TEXTO_ELIMINA

        add_lbl(p["e1"],    c1, bold=(gan == 1), prop=4)
        add_lbl(res,        COLOR_TEXTO, bold=True, prop=2)
        add_lbl(p["e2"],    c2, bold=(gan == 2), prop=4)
        add_lbl(p["fmt"],   COLOR_SUBTEXTO, prop=1)

        fila.SetSizer(sizer)
        return fila

    # Bracket playoff views
    def _renderizar_bracket(self, datos):
        sizer_bracket = wx.BoxSizer(wx.HORIZONTAL)

        col_qf = self._columna_bracket(self.contenedor, "CUARTOS DE FINAL", datos.get("cuartos", []))
        col_sf = self._columna_bracket(self.contenedor, "SEMIFINALES",      datos.get("semis", []))
        col_gf = self._columna_bracket(self.contenedor, "GRAN FINAL  🏆",  datos.get("final", []))

        sizer_bracket.Add(col_qf, 2, wx.EXPAND | wx.ALL, 6)
        sizer_bracket.Add(col_sf, 2, wx.EXPAND | wx.ALL, 6)
        sizer_bracket.Add(col_gf, 2, wx.EXPAND | wx.ALL, 6)

        self.sizer_contenedor.Add(sizer_bracket, 1, wx.EXPAND)

    def _columna_bracket(self, parent, titulo, partidos):
        contenedor = wx.Panel(parent)
        contenedor.SetBackgroundColour(COLOR_FONDO)
        sizer = wx.BoxSizer(wx.VERTICAL)

        lbl = wx.StaticText(contenedor, label=titulo)
        lbl.SetForegroundColour(COLOR_NARANJA)
        lbl.SetFont(wx.Font(9, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        sizer.Add(lbl, 0, wx.ALIGN_CENTER | wx.TOP | wx.BOTTOM, 10)

        sizer.AddStretchSpacer(1)
        for p in partidos:
            tarjeta = self._tarjeta_bracket(contenedor, p)
            sizer.Add(tarjeta, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, 6)
            sizer.AddStretchSpacer(1)

        contenedor.SetSizer(sizer)
        return contenedor

    def _tarjeta_bracket(self, parent, p):
        tarjeta = wx.Panel(parent)
        tarjeta.SetBackgroundColour(COLOR_TARJETA)
        sizer = wx.BoxSizer(wx.VERTICAL)

        res = p["res"]
        v1, v2 = res.split("-")
        gan = 1 if int(v1) > int(v2) else 2

        def fila_eq(nombre, score, es_gan):
            row = wx.Panel(tarjeta)
            row.SetBackgroundColour(COLOR_AVANZA if es_gan else COLOR_ELIMINA)
            s = wx.BoxSizer(wx.HORIZONTAL)
            ln = wx.StaticText(row, label=f"  {nombre}")
            ln.SetForegroundColour(COLOR_TEXTO_AVANZA if es_gan else COLOR_TEXTO_ELIMINA)
            if es_gan:
                ln.SetFont(wx.Font(9, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
            ls = wx.StaticText(row, label=f"{score}  ")
            ls.SetForegroundColour(COLOR_TEXTO_AVANZA if es_gan else COLOR_TEXTO_ELIMINA)
            ls.SetFont(wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
            s.Add(ln, 1, wx.ALIGN_CENTER_VERTICAL | wx.TOP | wx.BOTTOM, 7)
            s.Add(ls, 0, wx.ALIGN_CENTER_VERTICAL | wx.TOP | wx.BOTTOM, 7)
            row.SetSizer(s)
            return row

        sep = wx.StaticLine(tarjeta)
        row1 = fila_eq(p["e1"], v1, gan == 1)
        row2 = fila_eq(p["e2"], v2, gan == 2)

        pie = wx.Panel(tarjeta)
        pie.SetBackgroundColour(COLOR_HEADER)
        sp = wx.BoxSizer(wx.HORIZONTAL)
        lf = wx.StaticText(pie, label=f"  {p['fecha']}")
        lm = wx.StaticText(pie, label=f"{p['fmt']}  ")
        lf.SetForegroundColour(COLOR_SUBTEXTO)
        lm.SetForegroundColour(COLOR_SUBTEXTO)
        lf.SetFont(wx.Font(7, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))
        lm.SetFont(wx.Font(7, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))
        sp.Add(lf, 1, wx.ALIGN_CENTER_VERTICAL | wx.TOP | wx.BOTTOM, 4)
        sp.Add(lm, 0, wx.ALIGN_CENTER_VERTICAL | wx.TOP | wx.BOTTOM, 4)
        pie.SetSizer(sp)

        sizer.Add(row1, 0, wx.EXPAND)
        sizer.Add(sep,  0, wx.EXPAND)
        sizer.Add(row2, 0, wx.EXPAND)
        sizer.Add(pie,  0, wx.EXPAND)
        tarjeta.SetSizer(sizer)
        return tarjeta