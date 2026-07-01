import wx
import json
import os
from utils.tema import *

class PanelEquipos(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        self.SetClientSize(wx.Size(800,400))
        self.SetBackgroundColour(COLOR_FONDO)
        self.datos = {}
        self.crear_componentes()
        self.cargar_datos()

    def crear_componentes(self):
        titulo = wx.StaticText(self, label="EQUIPOS PARTICIPANTES")
        fuente_titulo = wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        titulo.SetFont(fuente_titulo)
        titulo.SetForegroundColour(COLOR_NARANJA)
        
        self.selector_tipo = wx.Choice(self, choices=["Equipos Actuales","Historial de Campeones"])
        self.selector_tipo.SetSelection(0)
        self.selector_tipo.SetBackgroundColour(COLOR_BOTON)
        self.selector_tipo.SetForegroundColour(COLOR_TEXTO)

        self.selector_equipo = wx.Choice(self, choices=["Seleccionar Equipo"])
        self.selector_equipo.SetBackgroundColour(COLOR_BOTON)
        self.selector_equipo.SetForegroundColour(COLOR_TEXTO)

        # Foto jugador
        self.imagen = wx.StaticBitmap(self)

        # Información jugador
        self.tabla_jugadores = wx.ListCtrl(self, style=wx.LC_REPORT | wx.BORDER_SUNKEN)
        self.tabla_jugadores.InsertColumn(0, "Nickname", width=120)
        self.tabla_jugadores.InsertColumn(1, "Nombre Real", width=180)
        self.tabla_jugadores.InsertColumn(2, "País", width=120)
        self.tabla_jugadores.InsertColumn(3, "Rol", width=100)
        self.tabla_jugadores.SetBackgroundColour(COLOR_TARJETA)
        self.tabla_jugadores.SetForegroundColour(COLOR_TEXTO)

        # eventos
        self.selector_tipo.Bind (wx.EVT_CHOICE, self.cambiar_tipo)
        self.selector_equipo.Bind (wx.EVT_CHOICE, self.mostrar_equipo)
        
        # layout
        sizer = wx.BoxSizer (wx.VERTICAL)
        sizer.Add(titulo, 0, wx.ALL, 15)
        sizer.Add(self.selector_tipo, 0, wx.ALL | wx.EXPAND, 15)
        sizer.Add(self.selector_equipo, 0, wx.ALL | wx.EXPAND, 15)
        #sizer.Add(self.imagen, 0, wx.ALL | wx.ALIGN_CENTER, 10)
        sizer.Add(self.tabla_jugadores, 1, wx.EXPAND)
        
        self.SetSizer(sizer)

    def cargar_datos(self):
        try:
            with open("data/equipos.json", "r", encoding="utf-8") as archivo: self.datos = json.load(archivo)
            self.cargar_equipos()
        except Exception as e: wx.MessageBox(f"Error cargando equipos: {e}", "Error", wx.OK | wx.ICON_ERROR)

    def cargar_equipos(self):
        self.selector_equipo.Clear()
        for equipo in self.datos["equipos"]:
            self.selector_equipo.Append( equipo["nombre"])
        if self.selector_equipo.GetCount() > 0:
            self.selector_equipo.SetSelection(0)
            self.mostrar_equipo(None)

    def mostrar_equipo(self, event):
        posicion = self.selector_equipo.GetSelection()
        if posicion == wx.NOT_FOUND:
            return
        equipo = self.datos["equipos"][posicion]
        self.tabla_jugadores.DeleteAllItems()
        for jugador in equipo["jugadores"]:
            fila = self.tabla_jugadores.InsertItem(self.tabla_jugadores.GetItemCount(), jugador["nickname"])
            self.tabla_jugadores.SetItem(fila, 1, jugador["nombre_real"])
            self.tabla_jugadores.SetItem(fila, 2, jugador["pais"])
            self.tabla_jugadores.SetItem(fila, 3, jugador["rol"])

    def cargar_imagen(self, ruta):
        if not os.path.exists(ruta):
            return
        imagen = wx.Image(ruta, wx.BITMAP_TYPE_ANY)
        imagen = imagen.Scale(150, 150)
        self.imagen.SetBitmap(wx.Bitmap(imagen))
        self.Layout()

    def cambiar_tipo(self, event):
        opcion = self.selector_tipo.GetStringSelection()
        if opcion == "Historial de Campeones":
            self.tabla_jugadores.ClearAll()
            self.selector_equipo.Hide()
            self.tabla_jugadores.InsertColumn(0, "Año", width=80)
            self.tabla_jugadores.InsertColumn(1, "Torneo", width=300)
            self.tabla_jugadores.InsertColumn(2, "Equipo", width=150)
            for equipos in self.datos["historial_campeones"]:
                fila = self.tabla_jugadores.InsertItem(self.tabla_jugadores.GetItemCount(), str(equipos["año"]))
                self.tabla_jugadores.SetItem(fila, 1, equipos["torneo"])
                self.tabla_jugadores.SetItem(fila, 2, equipos["equipo"])
        else:
            self.selector_equipo.Show()
            self.tabla_jugadores.ClearAll()
            self.tabla_jugadores.InsertColumn(0, "Nickname", width=120)
            self.tabla_jugadores.InsertColumn(1, "Nombre Real", width=180)
            self.tabla_jugadores.InsertColumn(2, "País", width=120)
            self.tabla_jugadores.InsertColumn(3, "Rol", width=100)
            self.selector_equipo.Show()
            self.cargar_equipos()
                

if __name__ == "__main__":
    app = wx.App()
    app.MainLoop()
