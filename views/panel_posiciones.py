import wx
from utils.tema import *
from services.gestor_json import GestorJSON
 
class PanelPosiciones(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        self.SetBackgroundColour(COLOR_FONDO)
        self.crear_componentes()
        self.cargar_posiciones()
        self.Bind(wx.EVT_SIZE, self.on_resize)
 
    def crear_componentes(self):
        fuente_grande = wx.Font(22, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
 
        titulo = wx.StaticText(self, label="Ranking Valve CS2")
        titulo.SetForegroundColour(COLOR_NARANJA)
        titulo.SetFont(fuente_grande)
 
        subtitulo = wx.StaticText(self, label="Datos estáticos del torneo final")
        subtitulo.SetForegroundColour(wx.Colour(150, 160, 175))
 
        self.tabla = wx.ListCtrl(self, style=wx.LC_REPORT | wx.BORDER_SUNKEN)
        self.tabla.SetBackgroundColour(wx.Colour(20, 30, 45))
        self.tabla.SetForegroundColour(wx.Colour(255, 255, 255))
 
        fuente_tabla = wx.Font(13, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL)
        self.tabla.SetFont(fuente_tabla)
 
        self.imagenes_vacias = wx.ImageList(1, 42)
        self.tabla.AssignImageList(self.imagenes_vacias, wx.IMAGE_LIST_SMALL)
 
        self.tabla.InsertColumn(0, "Posición", width=120)
        self.tabla.InsertColumn(1, "Equipo", format=wx.LIST_FORMAT_CENTER, width=380)
        self.tabla.InsertColumn(2, "Puntos", format=wx.LIST_FORMAT_CENTER, width=200)
 
        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(titulo, 0, wx.ALL | wx.ALIGN_CENTER, 10)
        sizer.Add(subtitulo, 0, wx.ALIGN_CENTER | wx.ALL, 5)
        sizer.Add(self.tabla, 1, wx.EXPAND | wx.TOP, 15)
        self.SetSizer(sizer)
 
    def on_resize(self, event):
        ancho = self.GetSize().width
        self.tabla.SetColumnWidth(0, int(ancho * 0.15))
        self.tabla.SetColumnWidth(1, int(ancho * 0.55))
        self.tabla.SetColumnWidth(2, int(ancho * 0.25))
        event.Skip()
 
    def cargar_posiciones(self):
        gestor = GestorJSON()
        resultado = gestor.obtener_ranking_valve()
        for item in resultado:
            posicion = item["posicion"]
            equipo = item["equipo"]
            puntos = item["puntos"]
            fila = self.tabla.InsertItem(self.tabla.GetItemCount(), str(posicion))
            self.tabla.SetItem(fila, 1, equipo)
            self.tabla.SetItem(fila, 2, str(puntos))
            self.tabla.SetItemImage(fila, -1)
 
if __name__ == "__main__":
    app = wx.App()
    app.MainLoop()
 
