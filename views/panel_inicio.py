<<<<<<< HEAD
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
        self.box_sizer1 = wx.StaticBoxSizer(bloque_partido, wx.VERTICAL)
        self.cargar_posiciones()
        self.bloque_equipos = wx.StaticBox(self, label="Mis Equipos")
        self.box_sizer2 = wx.StaticBoxSizer(self.bloque_equipos, wx.VERTICAL)
        self.cargar_equipo_favorito()
        
        bloque_pickem = wx.StaticBox(self, label="Pick'em")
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
        lbl_fase = wx.StaticText(self, label=partido_destacado["fase"])
        lbl_partido = wx.StaticText(self, label=f'{partido_destacado["equipo1"]}  {partido_destacado["resultado"]}  {partido_destacado["equipo2"]}')
        self.box_sizer1.Add(lbl_fase, 0, wx.ALL | wx.ALIGN_CENTER, 5)
        self.box_sizer1.Add(lbl_partido, 0, wx.ALL | wx.ALIGN_CENTER, 5)        
        self.Layout()
    def cargar_equipo_favorito(self):
        gestor = GestorJSON()
        equipo_favorito = self.usuario.equipo_favorito
        if not equipo_favorito:
        # mostrar "No tenés equipo favorito" 
            lbl_nombre = wx.StaticText(self.bloque_equipos, label="No tenes equipo favorito seleccionado")
            
            return lbl_nombre
        else:
            buscar_equipo = gestor.buscar_equipo(equipo_favorito)
            lbl_nombre = wx.StaticText(self.bloque_equipos, label=buscar_equipo["nombre"])
            self.box_sizer2.Add(lbl_nombre, 0, wx.ALL, 5)
            lbl_pais = wx.StaticText(self.bloque_equipos, label=buscar_equipo["pais"])
            self.box_sizer2.Add(lbl_pais, 0, wx.ALL, 5)
            lbl_ranking = wx.StaticText(self.bloque_equipos, label=str(buscar_equipo["ranking"]))
            self.box_sizer2.Add(lbl_ranking, 0, wx.ALL, 5)
            nicknames = " · ".join(j["nickname"] for j in buscar_equipo["jugadores"])
            lbl_jugadores = wx.StaticText(self.bloque_equipos, label=nicknames)
            self.box_sizer2.Add(lbl_jugadores, 0, wx.ALL, 5)
            for jugador in buscar_equipo["jugadores"]:
                jugador["nickname"]
                jugador["rol"]
            nicknames = " · ".join(j["nickname"] for j in buscar_equipo["jugadores"])
'''        lbl_jugadores = wx.StaticText(self.bloque_equipos, label=nicknames)
        self.box_sizer2.Add(lbl_jugadores)'''
=======
import wx
from utils.tema import *

class PanelInicio(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        self.SetBackgroundColour(COLOR_FONDO)
        
        sizer = wx.BoxSizer(wx.VERTICAL)
        
        secciones_sizer = wx.BoxSizer(wx.HORIZONTAL)
        
        bloque_partido = wx.StaticBox(self, label="Partido Destacado")
        bloque_partido.SetForegroundColour(COLOR_NARANJA)
        bloque_partido.SetBackgroundColour(COLOR_TARJETA)
        box_sizer1 = wx.StaticBoxSizer(bloque_partido, wx.VERTICAL)
        
        
        bloque_equipos = wx.StaticBox(self, label="Mis Equipos")
        bloque_equipos.SetForegroundColour(COLOR_NARANJA)
        bloque_equipos.SetBackgroundColour(COLOR_TARJETA)
        box_sizer2 = wx.StaticBoxSizer(bloque_equipos, wx.VERTICAL)
        
        bloque_pickem = wx.StaticBox(self, label="Pick'em")
        bloque_pickem.SetForegroundColour(COLOR_NARANJA)
        bloque_pickem.SetBackgroundColour(COLOR_TARJETA)
        box_sizer3 = wx.StaticBoxSizer(bloque_pickem, wx.VERTICAL)
        
        secciones_sizer.Add(box_sizer1, 1, wx.EXPAND | wx.ALL, 10)
        secciones_sizer.Add(box_sizer2, 1, wx.EXPAND | wx.ALL, 10)
        secciones_sizer.Add(box_sizer3, 1, wx.EXPAND | wx.ALL, 10)
        
        sizer.Add(secciones_sizer, 1, wx.EXPAND | wx.ALL, 15)
        self.SetSizer(sizer)
>>>>>>> origin/juli-branch
