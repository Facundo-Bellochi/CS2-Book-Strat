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
