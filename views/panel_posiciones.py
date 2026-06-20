import wx
import json

class PanelPosiciones(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        self.crear_componentes()
        self.cargar_posiciones()

    def crear_componentes(self):

        titulo = wx.StaticText(
            self,
            label="Ranking Valve CS2")

        # Tabla
        self.tabla = wx.ListCtrl(
            self,
            style=wx.LC_REPORT | wx.BORDER_SUNKEN)

        # Columnas
        self.tabla.InsertColumn(
            0,
            "Posición",
            width=100)
        self.tabla.InsertColumn(
            1,
            "Equipo",
            width=200)
        self.tabla.InsertColumn(
            2,
            "Puntos",
            width=100)

        # Layout
        sizer = wx.BoxSizer(
            wx.VERTICAL)
        sizer.Add(
            titulo,
            0,
            wx.ALL | wx.ALIGN_CENTER,
            10)
        sizer.Add(
            self.tabla,
            1,
            wx.EXPAND | wx.ALL,
            10)
        self.SetSizer(sizer)

    def cargar_posiciones(self):
        # datos de prueba
        # acá va lo de json 
        datos = [

            (1, "9z", 9120),
            (2, "Vitality", 4800),
            (3, "Team Spirit", 4600)

        ]


        for posicion, equipo, puntos in datos:
            fila = self.tabla.InsertItem(
                self.tabla.GetItemCount(),
                str(posicion))
            self.tabla.SetItem(
                fila,
                1,
                equipo)
            self.tabla.SetItem(
                fila,
                2,
                str(puntos))


# Ventana solo para probar

class VentanaPrueba(wx.Frame):
    def __init__(self):
        super().__init__(

            parent=None,

            title="CS2 Major Tracker - Posiciones",

            size=(600,400))
        PanelPosiciones(self)
        self.Centre()
        self.Show()

if __name__ == "__main__":
    app = wx.App()
    ventana = VentanaPrueba()
    app.MainLoop()
