# views/panel_fixture.py
import wx

# ==============================================================================
# COLORES
# ==============================================================================
COLOR_FONDO        = "#0f1923"
COLOR_HEADER       = "#101e2c"
COLOR_NARANJA      = "#e4641e"
COLOR_TEXTO        = "#dce8f0"
COLOR_SUBTEXTO     = "#7a9ab5"

COLOR_COL_BG       = "#141f2d"
COLOR_TARJETA      = "#1a2535"
COLOR_TARJETA_ALT  = "#162030"

COLOR_AVANZA       = "#1a3d1a"   # verde oscuro — clasificó
COLOR_ELIMINA      = "#3d1a1a"   # rojo oscuro  — eliminado
COLOR_NEUTRO       = "#1a2535"   # azul oscuro  — en curso / intermedio

COLOR_TEXTO_AVANZA = "#7cfc7c"
COLOR_TEXTO_ELIMINA= "#fc7c7c"
COLOR_TEXTO_NEUTRO = "#dce8f0"

COLOR_BORDE_AVANZA = "#2d6b2d"
COLOR_BORDE_ELIMINA= "#6b2d2d"
COLOR_BORDE_NEUTRO = "#2a3a50"

# ==============================================================================
# DATOS — reemplazar por gestor.leer_torneo() cuando llegue la API/JSON
# ==============================================================================
def _get_datos_torneo():
    """
    Para los stages: dict con columnas swiss (récord) → lista de equipos.
    Estado: "avanza", "elimina", "neutro"
    Para playoffs: estructura de bracket.
    """
    return {
        # ── STAGE 1 ── 16 equipos, top 8 avanzan, bottom 8 eliminados
        "Stage 1 (Contenders)": {
            "tipo": "swiss",
            "columnas": [
                {
                    "record": "3-0",
                    "equipos": [
                        {"nombre": "B8",      "estado": "avanza"},
                        {"nombre": "BetBoom", "estado": "avanza"},
                    ]
                },
                {
                    "record": "3-1",
                    "equipos": [
                        {"nombre": "GamerLegion", "estado": "avanza"},
                        {"nombre": "BIG",         "estado": "avanza"},
                        {"nombre": "Heroic",      "estado": "avanza"},
                    ]
                },
                {
                    "record": "3-2",
                    "equipos": [
                        {"nombre": "Liquid",  "estado": "avanza"},
                        {"nombre": "MIBR",    "estado": "avanza"},
                        {"nombre": "FlyQuest","estado": "avanza"},
                    ]
                },
                {
                    "record": "2-3",
                    "equipos": [
                        {"nombre": "M80",    "estado": "elimina"},
                        {"nombre": "NRG",    "estado": "elimina"},
                        {"nombre": "SINNERS","estado": "elimina"},
                    ]
                },
                {
                    "record": "1-3",
                    "equipos": [
                        {"nombre": "Sharks",      "estado": "elimina"},
                        {"nombre": "Lynn Vision", "estado": "elimina"},
                        {"nombre": "THUNDER dU",  "estado": "elimina"},
                    ]
                },
                {
                    "record": "0-3",
                    "equipos": [
                        {"nombre": "Gaimin Gladiators", "estado": "elimina"},
                        {"nombre": "TYLOO",             "estado": "elimina"},
                    ]
                },
            ],
            "partidos": [
                # Ronda 1
                {"r": 1, "e1": "GamerLegion","e2": "NRG",              "res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "B8",         "e2": "TYLOO",            "res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "Heroic",     "e2": "Sharks",           "res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "BetBoom",    "e2": "Gaimin Gladiators","res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "BIG",        "e2": "Liquid",           "res": "0-2","fmt": "Bo1"},
                {"r": 1, "e1": "M80",        "e2": "Lynn Vision",      "res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "MIBR",       "e2": "THUNDER dU",       "res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "SINNERS",    "e2": "FlyQuest",         "res": "0-2","fmt": "Bo1"},
                # Ronda 2
                {"r": 2, "e1": "GamerLegion","e2": "B8",               "res": "2-0","fmt": "Bo1"},
                {"r": 2, "e1": "Heroic",     "e2": "BetBoom",          "res": "0-2","fmt": "Bo1"},
                {"r": 2, "e1": "Liquid",     "e2": "M80",              "res": "2-0","fmt": "Bo1"},
                {"r": 2, "e1": "MIBR",       "e2": "FlyQuest",         "res": "2-0","fmt": "Bo1"},
                {"r": 2, "e1": "NRG",        "e2": "TYLOO",            "res": "2-0","fmt": "Bo1"},
                {"r": 2, "e1": "Sharks",     "e2": "Gaimin Gladiators","res": "0-2","fmt": "Bo1"},
                {"r": 2, "e1": "BIG",        "e2": "Lynn Vision",      "res": "2-0","fmt": "Bo1"},
                {"r": 2, "e1": "SINNERS",    "e2": "THUNDER dU",       "res": "2-0","fmt": "Bo1"},
                # Ronda 3
                {"r": 3, "e1": "GamerLegion","e2": "BetBoom",          "res": "0-2","fmt": "Bo3"},
                {"r": 3, "e1": "Liquid",     "e2": "MIBR",             "res": "2-0","fmt": "Bo1"},
                {"r": 3, "e1": "NRG",        "e2": "BIG",              "res": "0-2","fmt": "Bo1"},
                {"r": 3, "e1": "B8",         "e2": "FlyQuest",         "res": "2-0","fmt": "Bo1"},
                {"r": 3, "e1": "Heroic",     "e2": "SINNERS",          "res": "2-0","fmt": "Bo1"},
                {"r": 3, "e1": "M80",        "e2": "Gaimin Gladiators","res": "2-0","fmt": "Bo1"},
                # Ronda 4
                {"r": 4, "e1": "GamerLegion","e2": "Liquid",           "res": "2-0","fmt": "Bo3"},
                {"r": 4, "e1": "BIG",        "e2": "B8",               "res": "2-0","fmt": "Bo3"},
                {"r": 4, "e1": "Heroic",     "e2": "M80",              "res": "2-0","fmt": "Bo3"},
                {"r": 4, "e1": "BetBoom",    "e2": "NRG",              "res": "2-0","fmt": "Bo3"},
                # Ronda 5
                {"r": 5, "e1": "SINNERS",    "e2": "FlyQuest",         "res": "2-0","fmt": "Bo3"},
                {"r": 5, "e1": "MIBR",       "e2": "TYLOO",            "res": "2-0","fmt": "Bo3"},
            ]
        },

        # ── STAGE 2 ── 16 equipos (8 invitados + 8 de Stage 1), top 8 avanzan
        "Stage 2 (Challengers)": {
            "tipo": "swiss",
            "columnas": [
                {
                    "record": "3-0",
                    "equipos": [
                        {"nombre": "Spirit",  "estado": "avanza"},
                        {"nombre": "BetBoom", "estado": "avanza"},
                    ]
                },
                {
                    "record": "3-1",
                    "equipos": [
                        {"nombre": "9z",      "estado": "avanza"},
                        {"nombre": "G2",      "estado": "avanza"},
                        {"nombre": "paiN",    "estado": "avanza"},
                    ]
                },
                {
                    "record": "3-2",
                    "equipos": [
                        {"nombre": "Astralis",    "estado": "avanza"},
                        {"nombre": "Monte",       "estado": "avanza"},
                        {"nombre": "Legacy",      "estado": "avanza"},
                    ]
                },
                {
                    "record": "2-3",
                    "equipos": [
                        {"nombre": "FUT",    "estado": "elimina"},
                        {"nombre": "Heroic", "estado": "elimina"},
                        {"nombre": "B8",     "estado": "elimina"},
                    ]
                },
                {
                    "record": "1-3",
                    "equipos": [
                        {"nombre": "GamerLegion", "estado": "elimina"},
                        {"nombre": "M80",         "estado": "elimina"},
                        {"nombre": "MIBR",        "estado": "elimina"},
                    ]
                },
                {
                    "record": "0-3",
                    "equipos": [
                        {"nombre": "BIG",    "estado": "elimina"},
                        {"nombre": "Liquid", "estado": "elimina"},
                    ]
                },
            ],
            "partidos": [
                {"r": 1, "e1": "Spirit",   "e2": "GamerLegion","res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "Astralis", "e2": "BIG",        "res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "G2",       "e2": "Heroic",     "res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "FUT",      "e2": "BetBoom",    "res": "0-2","fmt": "Bo1"},
                {"r": 1, "e1": "Monte",    "e2": "B8",         "res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "9z",       "e2": "Liquid",     "res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "paiN",     "e2": "M80",        "res": "2-0","fmt": "Bo1"},
                {"r": 1, "e1": "Legacy",   "e2": "SINNERS",    "res": "2-0","fmt": "Bo1"},
                {"r": 2, "e1": "Spirit",   "e2": "Astralis",   "res": "2-0","fmt": "Bo1"},
                {"r": 2, "e1": "G2",       "e2": "BetBoom",    "res": "0-2","fmt": "Bo1"},
                {"r": 2, "e1": "Monte",    "e2": "9z",         "res": "0-2","fmt": "Bo1"},
                {"r": 2, "e1": "paiN",     "e2": "Legacy",     "res": "0-2","fmt": "Bo1"},
                {"r": 2, "e1": "GamerLegion","e2": "BIG",      "res": "0-2","fmt": "Bo1"},
                {"r": 2, "e1": "Heroic",   "e2": "FUT",        "res": "2-0","fmt": "Bo1"},
                {"r": 2, "e1": "B8",       "e2": "Liquid",     "res": "2-0","fmt": "Bo1"},
                {"r": 2, "e1": "M80",      "e2": "SINNERS",    "res": "2-0","fmt": "Bo1"},
                {"r": 3, "e1": "Spirit",   "e2": "9z",         "res": "2-0","fmt": "Bo1"},
                {"r": 3, "e1": "BetBoom",  "e2": "Legacy",     "res": "2-0","fmt": "Bo1"},
                {"r": 3, "e1": "Astralis", "e2": "BIG",        "res": "2-0","fmt": "Bo1"},
                {"r": 3, "e1": "Heroic",   "e2": "M80",        "res": "0-2","fmt": "Bo1"},
                {"r": 3, "e1": "G2",       "e2": "Monte",      "res": "2-0","fmt": "Bo1"},
                {"r": 3, "e1": "paiN",     "e2": "B8",         "res": "2-0","fmt": "Bo1"},
                {"r": 4, "e1": "Spirit",   "e2": "BetBoom",    "res": "2-0","fmt": "Bo3"},
                {"r": 4, "e1": "Astralis", "e2": "G2",         "res": "0-2","fmt": "Bo3"},
                {"r": 4, "e1": "9z",       "e2": "Legacy",     "res": "2-0","fmt": "Bo3"},
                {"r": 4, "e1": "M80",      "e2": "paiN",       "res": "0-2","fmt": "Bo3"},
                {"r": 5, "e1": "Astralis", "e2": "BIG",        "res": "2-0","fmt": "Bo3"},
                {"r": 5, "e1": "Monte",    "e2": "Heroic",     "res": "2-0","fmt": "Bo3"},
            ]
        },

        # ── STAGE 3 ── 16 equipos (8 invitados + 8 de Stage 2), top 8 a Playoffs
        "Stage 3 (Legends)": {
            "tipo": "swiss",
            "columnas": [
                {
                    "record": "3-0",
                    "equipos": [
                        {"nombre": "Falcons", "estado": "avanza"},
                        {"nombre": "FURIA",   "estado": "avanza"},
                    ]
                },
                {
                    "record": "3-1",
                    "equipos": [
                        {"nombre": "Spirit",  "estado": "avanza"},
                        {"nombre": "Aurora",  "estado": "avanza"},
                        {"nombre": "BetBoom", "estado": "avanza"},
                    ]
                },
                {
                    "record": "3-2",
                    "equipos": [
                        {"nombre": "9z",      "estado": "avanza"},
                        {"nombre": "G2",      "estado": "avanza"},
                        {"nombre": "Vitality","estado": "avanza"},
                    ]
                },
                {
                    "record": "2-3",
                    "equipos": [
                        {"nombre": "NAVI",       "estado": "elimina"},
                        {"nombre": "MongolZ",    "estado": "elimina"},
                        {"nombre": "MOUZ",       "estado": "elimina"},
                    ]
                },
                {
                    "record": "1-3",
                    "equipos": [
                        {"nombre": "PARIVISION", "estado": "elimina"},
                        {"nombre": "Astralis",   "estado": "elimina"},
                        {"nombre": "paiN",       "estado": "elimina"},
                    ]
                },
                {
                    "record": "0-3",
                    "equipos": [
                        {"nombre": "B8",     "estado": "elimina"},
                        {"nombre": "Legacy", "estado": "elimina"},
                    ]
                },
            ],
            "partidos": [
                {"r": 1, "e1": "Vitality",   "e2": "9z",          "res": "0-2","fmt": "Bo3"},
                {"r": 1, "e1": "NAVI",       "e2": "Astralis",    "res": "2-0","fmt": "Bo3"},
                {"r": 1, "e1": "PARIVISION", "e2": "Monte",       "res": "2-0","fmt": "Bo3"},
                {"r": 1, "e1": "Aurora",     "e2": "paiN",        "res": "2-0","fmt": "Bo3"},
                {"r": 1, "e1": "Falcons",    "e2": "BetBoom",     "res": "0-2","fmt": "Bo3"},
                {"r": 1, "e1": "MOUZ",       "e2": "Legacy",      "res": "2-0","fmt": "Bo3"},
                {"r": 1, "e1": "FURIA",      "e2": "B8",          "res": "2-0","fmt": "Bo3"},
                {"r": 1, "e1": "MongolZ",    "e2": "G2",          "res": "0-2","fmt": "Bo3"},
                {"r": 2, "e1": "9z",         "e2": "PARIVISION",  "res": "2-0","fmt": "Bo3"},
                {"r": 2, "e1": "BetBoom",    "e2": "MongolZ",     "res": "2-0","fmt": "Bo3"},
                {"r": 2, "e1": "NAVI",       "e2": "Aurora",      "res": "0-2","fmt": "Bo3"},
                {"r": 2, "e1": "FURIA",      "e2": "MOUZ",        "res": "2-0","fmt": "Bo3"},
                {"r": 2, "e1": "Vitality",   "e2": "Astralis",    "res": "2-0","fmt": "Bo3"},
                {"r": 2, "e1": "PARIVISION", "e2": "paiN",        "res": "2-0","fmt": "Bo3"},
                {"r": 2, "e1": "Falcons",    "e2": "G2",          "res": "2-0","fmt": "Bo3"},
                {"r": 2, "e1": "MOUZ",       "e2": "Monte",       "res": "2-0","fmt": "Bo3"},
                {"r": 3, "e1": "9z",         "e2": "BetBoom",     "res": "0-2","fmt": "Bo3"},
                {"r": 3, "e1": "Aurora",     "e2": "FURIA",       "res": "0-2","fmt": "Bo3"},
                {"r": 3, "e1": "Vitality",   "e2": "Falcons",     "res": "0-2","fmt": "Bo3"},
                {"r": 3, "e1": "NAVI",       "e2": "G2",          "res": "0-2","fmt": "Bo3"},
                {"r": 3, "e1": "PARIVISION", "e2": "MOUZ",        "res": "0-2","fmt": "Bo3"},
                {"r": 3, "e1": "MongolZ",    "e2": "Astralis",    "res": "2-0","fmt": "Bo3"},
                {"r": 4, "e1": "Falcons",    "e2": "FURIA",       "res": "2-0","fmt": "Bo3"},
                {"r": 4, "e1": "G2",         "e2": "NAVI",        "res": "2-0","fmt": "Bo3"},
                {"r": 4, "e1": "9z",         "e2": "MongolZ",     "res": "2-0","fmt": "Bo3"},
                {"r": 4, "e1": "Aurora",     "e2": "9z",          "res": "2-0","fmt": "Bo3"},
                {"r": 5, "e1": "PARIVISION", "e2": "Vitality",    "res": "0-2","fmt": "Bo3"},
                {"r": 5, "e1": "MOUZ",       "e2": "BetBoom",     "res": "0-2","fmt": "Bo3"},
                {"r": 5, "e1": "MongolZ",    "e2": "NAVI",        "res": "0-2","fmt": "Bo3"},
                {"r": 5, "e1": "Astralis",   "e2": "paiN",        "res": "0-2","fmt": "Bo3"},
            ]
        },

        # ── PLAYOFFS ── bracket eliminación directa
        "Playoffs": {
            "tipo": "bracket",
            "cuartos": [
                {"e1": "Aurora",  "e2": "BetBoom", "res": "2-0", "fecha": "18 Jun · 15:45", "fmt": "Bo3"},
                {"e1": "FURIA",   "e2": "9z",      "res": "2-1", "fecha": "18 Jun · 21:00", "fmt": "Bo3"},
                {"e1": "Spirit",  "e2": "G2",      "res": "2-1", "fecha": "19 Jun · 15:45", "fmt": "Bo3"},
                {"e1": "Falcons", "e2": "Vitality","res": "2-1", "fecha": "19 Jun · 21:25", "fmt": "Bo3"},
            ],
            "semis": [
                {"e1": "FURIA",   "e2": "Aurora",  "res": "2-0", "fecha": "20 Jun · 15:00", "fmt": "Bo3"},
                {"e1": "Falcons", "e2": "Spirit",  "res": "2-1", "fecha": "20 Jun · 19:00", "fmt": "Bo3"},
            ],
            "final": [
                {"e1": "Falcons", "e2": "FURIA",   "res": "3-0", "fecha": "21 Jun · 18:00", "fmt": "Bo5"},
            ],
        }
    }


# ==============================================================================
# PANEL PRINCIPAL
# ==============================================================================
class PanelFixture(wx.Panel):
    def __init__(self, parent, datos=None):
        super().__init__(parent)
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

        self.combo = wx.Choice(barra, choices=list(self.datos.keys()))
        self.combo.SetSelection(0)
        self.combo.SetMinSize((220, 28))

        sizer_barra.Add(titulo, 1, wx.ALIGN_CENTER_VERTICAL | wx.LEFT, 10)
        sizer_barra.Add(self.combo, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALL, 8)
        barra.SetSizer(sizer_barra)

        # Área scrolleable
        self.scroll = wx.ScrolledWindow(self, style=wx.VSCROLL | wx.HSCROLL)
        self.scroll.SetScrollRate(12, 12)
        self.scroll.SetBackgroundColour(COLOR_FONDO)
        self.sizer_scroll = wx.BoxSizer(wx.VERTICAL)
        self.scroll.SetSizer(self.sizer_scroll)

        sizer.Add(barra, 0, wx.EXPAND)
        sizer.Add(self.scroll, 1, wx.EXPAND | wx.ALL, 6)
        self.SetSizer(sizer)

        self._mostrar(self.combo.GetString(0))
        self.combo.Bind(wx.EVT_CHOICE, lambda e: self._mostrar(self.combo.GetString(self.combo.GetSelection())))

    # ──────────────────────────────────────────────
    def _mostrar(self, stage):
        self.sizer_scroll.Clear(True)
        datos = self.datos[stage]

        if datos["tipo"] == "swiss":
            self._renderizar_swiss(datos)
        else:
            self._renderizar_bracket(datos)

        self.scroll.FitInside()
        self.scroll.Scroll(0, 0)
        self.scroll.Refresh()
        self.scroll.Layout()

    # ══════════════════════════════════════════════
    # VISTA SWISS
    # ══════════════════════════════════════════════
    def _renderizar_swiss(self, datos):
        columnas  = datos["columnas"]
        partidos  = datos["partidos"]

        # ── Sección superior: columnas de récords ──
        lbl_rec = wx.StaticText(self.scroll, label="TABLA SWISS — RÉCORDS FINALES")
        lbl_rec.SetForegroundColour(COLOR_NARANJA)
        lbl_rec.SetFont(wx.Font(9, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        self.sizer_scroll.Add(lbl_rec, 0, wx.LEFT | wx.TOP | wx.BOTTOM, 10)

        sizer_cols = wx.BoxSizer(wx.HORIZONTAL)

        for col in columnas:
            sizer_cols.Add(self._columna_swiss(col), 1, wx.EXPAND | wx.LEFT | wx.RIGHT, 4)

        self.sizer_scroll.Add(sizer_cols, 0, wx.EXPAND | wx.LEFT | wx.RIGHT, 6)

        # ── Separador ──
        sep = wx.StaticLine(self.scroll)
        self.sizer_scroll.Add(sep, 0, wx.EXPAND | wx.ALL, 10)

        # ── Sección inferior: resultados por ronda ──
        lbl_par = wx.StaticText(self.scroll, label="RESULTADOS POR RONDA")
        lbl_par.SetForegroundColour(COLOR_NARANJA)
        lbl_par.SetFont(wx.Font(9, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        self.sizer_scroll.Add(lbl_par, 0, wx.LEFT | wx.BOTTOM, 10)

        rondas = {}
        for p in partidos:
            rondas.setdefault(p["r"], []).append(p)

        for num_r, lista in sorted(rondas.items()):
            self._agregar_ronda(num_r, lista)

    def _columna_swiss(self, col):
        """Una columna del swiss: encabezado de récord + tarjetas de equipos."""
        record  = col["record"]
        equipos = col["equipos"]

        # Determinar color de columna según si avanzan o se eliminan
        avanza_todos  = all(e["estado"] == "avanza"  for e in equipos)
        elimina_todos = all(e["estado"] == "elimina" for e in equipos)

        if avanza_todos:
            color_header = "#1a4020"
            color_texto_h = COLOR_TEXTO_AVANZA
        elif elimina_todos:
            color_header = "#401a1a"
            color_texto_h = COLOR_TEXTO_ELIMINA
        else:
            color_header = COLOR_HEADER
            color_texto_h = COLOR_TEXTO

        contenedor = wx.Panel(self.scroll)
        contenedor.SetBackgroundColour(COLOR_COL_BG)
        sizer = wx.BoxSizer(wx.VERTICAL)

        # Header de la columna
        hdr = wx.Panel(contenedor)
        hdr.SetBackgroundColour(color_header)
        sizer_hdr = wx.BoxSizer(wx.HORIZONTAL)
        lbl = wx.StaticText(hdr, label=record)
        lbl.SetForegroundColour(color_texto_h)
        lbl.SetFont(wx.Font(11, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        sizer_hdr.Add(lbl, 1, wx.ALIGN_CENTER | wx.ALL, 8)
        hdr.SetSizer(sizer_hdr)
        sizer.Add(hdr, 0, wx.EXPAND)

        # Tarjetas de equipos
        for eq in equipos:
            tarjeta = self._tarjeta_equipo(contenedor, eq)
            sizer.Add(tarjeta, 0, wx.EXPAND | wx.ALL, 3)

        sizer.AddStretchSpacer(1)
        contenedor.SetSizer(sizer)
        return contenedor

    def _tarjeta_equipo(self, parent, equipo):
        """Rectángulo con el nombre del equipo coloreado según su estado."""
        estado = equipo["estado"]

        if estado == "avanza":
            bg     = COLOR_AVANZA
            fg     = COLOR_TEXTO_AVANZA
            borde  = COLOR_BORDE_AVANZA
        elif estado == "elimina":
            bg     = COLOR_ELIMINA
            fg     = COLOR_TEXTO_ELIMINA
            borde  = COLOR_BORDE_ELIMINA
        else:
            bg     = COLOR_NEUTRO
            fg     = COLOR_TEXTO_NEUTRO
            borde  = COLOR_BORDE_NEUTRO

        panel = wx.Panel(parent, style=wx.BORDER_SIMPLE)
        panel.SetBackgroundColour(bg)
        sizer = wx.BoxSizer(wx.HORIZONTAL)

        # Indicador de estado (barra lateral)
        barra_lat = wx.Panel(panel)
        barra_lat.SetBackgroundColour(borde)
        barra_lat.SetMinSize((4, -1))

        lbl = wx.StaticText(panel, label=f" {equipo['nombre']}")
        lbl.SetForegroundColour(fg)
        lbl.SetFont(wx.Font(9, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))

        # Ícono de estado
        icono = "▲" if estado == "avanza" else ("▼" if estado == "elimina" else "●")
        lbl_icono = wx.StaticText(panel, label=f"{icono} ")
        lbl_icono.SetForegroundColour(fg)
        lbl_icono.SetFont(wx.Font(8, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))

        sizer.Add(barra_lat, 0, wx.EXPAND)
        sizer.Add(lbl, 1, wx.ALIGN_CENTER_VERTICAL | wx.TOP | wx.BOTTOM, 7)
        sizer.Add(lbl_icono, 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 4)
        panel.SetSizer(sizer)
        return panel

    def _agregar_ronda(self, num_ronda, partidos):
        """Encabezado de ronda + filas de partidos."""
        lbl_r = wx.StaticText(self.scroll, label=f"  Ronda {num_ronda}")
        lbl_r.SetForegroundColour(COLOR_SUBTEXTO)
        lbl_r.SetFont(wx.Font(8, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        self.sizer_scroll.Add(lbl_r, 0, wx.TOP | wx.BOTTOM, 4)

        for i, p in enumerate(partidos):
            fila = self._fila_partido(p, i)
            self.sizer_scroll.Add(fila, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, 2)

    def _fila_partido(self, p, indice):
        """Fila individual de un partido en la sección de resultados."""
        fila = wx.Panel(self.scroll)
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

    # ══════════════════════════════════════════════
    # VISTA BRACKET (Playoffs)
    # ══════════════════════════════════════════════
    def _renderizar_bracket(self, datos):
        sizer_bracket = wx.BoxSizer(wx.HORIZONTAL)

        col_qf = self._columna_bracket("CUARTOS DE FINAL", datos["cuartos"])
        col_sf = self._columna_bracket("SEMIFINALES",      datos["semis"])
        col_gf = self._columna_bracket("GRAN FINAL  🏆",  datos["final"])

        sizer_bracket.Add(col_qf, 2, wx.EXPAND | wx.ALL, 6)
        sizer_bracket.Add(col_sf, 2, wx.EXPAND | wx.ALL, 6)
        sizer_bracket.Add(col_gf, 2, wx.EXPAND | wx.ALL, 6)

        self.sizer_scroll.Add(sizer_bracket, 1, wx.EXPAND)

    def _columna_bracket(self, titulo, partidos):
        contenedor = wx.Panel(self.scroll)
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
    



    