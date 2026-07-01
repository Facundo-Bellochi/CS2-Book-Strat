import wx
from services.gestor_json import GestorJSON
from utils.tema import *

class PanelInicio(wx.Panel):
    def __init__(self, parent, usuario):
        super().__init__(parent)
        self.SetClientSize(wx.Size(800,400))
        self.SetBackgroundColour(COLOR_FONDO)
        sizer = wx.BoxSizer(wx.VERTICAL)
        
        self.usuario = usuario
        
        secciones_sizer = wx.BoxSizer(wx.HORIZONTAL)
        
        bloque_partido = wx.StaticBox(self, label="Partido Destacado")
        bloque_partido.SetForegroundColour(COLOR_NARANJA)
        self.box_sizer1 = wx.StaticBoxSizer(bloque_partido, wx.VERTICAL)
        self.cargar_posiciones()
        self.bloque_equipos = wx.StaticBox(self, label="Mis Equipos")
        self.bloque_equipos.SetForegroundColour(COLOR_NARANJA)
        self.box_sizer2 = wx.StaticBoxSizer(self.bloque_equipos, wx.VERTICAL)
        self.cargar_equipo_favorito()
        
        bloque_pickem = wx.StaticBox(self, label="Pick'em")
        bloque_pickem.SetForegroundColour(COLOR_NARANJA)
        box_sizer3 = wx.StaticBoxSizer(bloque_pickem, wx.VERTICAL)
        
        secciones_sizer.Add(self.box_sizer1, 1, wx.EXPAND | wx.ALL, 10)
        secciones_sizer.Add(self.box_sizer2, 1, wx.EXPAND | wx.ALL, 10)
        secciones_sizer.Add(box_sizer3, 1, wx.EXPAND | wx.ALL, 10)
        
        sizer.Add(secciones_sizer, 1, wx.EXPAND | wx.TOP, 15)
        self.SetSizer(sizer)
    def cargar_posiciones(self):
        gestor = GestorJSON()
        partidos = gestor.obtener_partidos()
        partido_destacado = partidos[-1]
        partido_destacado["equipo1"]
        partido_destacado["resultado"]
        partido_destacado["fase"]
        
        fuente_partido = wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        fuente_fase = wx.Font(12, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_MEDIUM)
        
        lbl_fase = wx.StaticText(self, label=f"Fase: {partido_destacado['fase']}")
        lbl_fase.SetForegroundColour(COLOR_SUBTEXTO)
        lbl_fase.SetFont(fuente_fase)
        lbl_partido = wx.StaticText(self, label=f'{partido_destacado["equipo1"]}  {partido_destacado["resultado"]}  {partido_destacado["equipo2"]}')
        lbl_partido.SetForegroundColour(COLOR_TEXTO)
        lbl_partido.SetFont(fuente_partido)
        
        equipo1 = gestor.buscar_equipo(partido_destacado["equipo1"])
        equipo2 = gestor.buscar_equipo(partido_destacado["equipo2"])
        imagen1 = wx.Image(equipo1["logo"], wx.BITMAP_TYPE_ANY).Scale(60, 60)
        bitmap1 = wx.StaticBitmap(self, bitmap=wx.Bitmap(imagen1))

        imagen2 = wx.Image(equipo2["logo"], wx.BITMAP_TYPE_ANY).Scale(60, 60)
        bitmap2 = wx.StaticBitmap(self, bitmap=wx.Bitmap(imagen2))

        
        lbl_fecha = wx.StaticText(self, label=f'Fecha: {partido_destacado["fecha"]}')
        lbl_descripcion = wx.StaticText(self,label="Gran Final- IEM Cologne 2026")
        lbl_descripcion.SetForegroundColour(COLOR_SUBTEXTO)
        
        sizer_logos = wx.BoxSizer(wx.HORIZONTAL)
        sizer_logos.Add(bitmap1, 0, wx.ALL, 5)
        sizer_logos.AddStretchSpacer()
        sizer_logos.Add(bitmap2, 0, wx.ALL, 5)

        
        self.box_sizer1.Add(lbl_fase, 0, wx.ALL | wx.ALIGN_CENTER, 35,60)
        self.box_sizer1.Add(sizer_logos, 0, wx.EXPAND | wx.ALL, 5)
        self.box_sizer1.Add(lbl_partido, 0, wx.ALL | wx.ALIGN_CENTER, 15)
        self.box_sizer1.Add(lbl_fecha, 0, wx.ALL | wx.ALIGN_CENTER, 15)
        self.box_sizer1.Add(lbl_descripcion, 0, wx.ALL | wx.ALIGN_CENTER, 15)
        self.box_sizer1.AddStretchSpacer()
        self.Layout()
        
    def cargar_equipo_favorito(self):
        gestor = GestorJSON()
        equipo_favorito = self.usuario.equipo_favorito
        if not equipo_favorito or equipo_favorito == "-- Elegi tu equipo --":
            lbl_sin_equipo = wx.StaticText(self.bloque_equipos, label="No tenés equipo favorito seleccionado")
            lbl_sin_equipo.SetForegroundColour(COLOR_SUBTEXTO)
            self.box_sizer2.Add(lbl_sin_equipo, 0, wx.ALL | wx.ALIGN_CENTER, 10)
            return
    
        buscar_equipo = gestor.buscar_equipo(equipo_favorito)
    
        sizer_header = wx.BoxSizer(wx.HORIZONTAL)
    
        # Logo
        if buscar_equipo.get("logo"):
            imagen = wx.Image(buscar_equipo["logo"], wx.BITMAP_TYPE_ANY).Scale(60, 60)
            bitmap = wx.StaticBitmap(self.bloque_equipos, bitmap=wx.Bitmap(imagen))
            sizer_header.Add(bitmap, 0, wx.ALL, 8)
    
        # Nombre del equipo
        lbl_nombre = wx.StaticText(self.bloque_equipos, label=buscar_equipo["nombre"])
        fuente_nombre = wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        lbl_nombre.SetFont(fuente_nombre)
        lbl_nombre.SetForegroundColour(COLOR_NARANJA)
        sizer_header.Add(lbl_nombre, 0, wx.ALIGN_CENTER_VERTICAL | wx.LEFT, 10)
    
        self.box_sizer2.Add(sizer_header, 0, wx.EXPAND | wx.ALL, 5)
    
        # Ranking y país
        
        fuente_ranking = wx.Font(12, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_MEDIUM)
        
        lbl_ranking = wx.StaticText(self.bloque_equipos, label=f'Ranking: #{buscar_equipo["ranking"]}')
        lbl_ranking.SetForegroundColour(COLOR_SUBTEXTO)
        lbl_ranking.SetFont(fuente_ranking)
        self.box_sizer2.Add(lbl_ranking, 0, wx.LEFT | wx.BOTTOM, 15)
    
        lbl_pais = wx.StaticText(self.bloque_equipos, label=f'Region: {buscar_equipo["pais"]}')
        lbl_pais.SetForegroundColour(COLOR_SUBTEXTO)
        lbl_pais.SetFont(fuente_ranking)
        self.box_sizer2.Add(lbl_pais, 0, wx.LEFT | wx.BOTTOM, 15)
    
        # Título jugadores + separador
        lbl_jugadores_titulo = wx.StaticText(self.bloque_equipos, label="Jugadores")
        fuente_sub = wx.Font(11, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        lbl_jugadores_titulo.SetFont(fuente_sub)
        lbl_jugadores_titulo.SetForegroundColour(COLOR_TEXTO)
        self.box_sizer2.Add(lbl_jugadores_titulo, 0, wx.LEFT | wx.TOP, 15)
    
        linea = wx.StaticLine(self.bloque_equipos)
        self.box_sizer2.Add(linea, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, 15)
    
        # Lista de jugadores
        for jugador in buscar_equipo["jugadores"]:
            lbl_jugador = wx.StaticText(self.bloque_equipos, label=f'  {jugador["nickname"]}')
            lbl_jugador.SetForegroundColour(COLOR_TEXTO)
            self.box_sizer2.Add(lbl_jugador, 0, wx.LEFT | wx.BOTTOM, 10)
