<<<<<<< HEAD
import wx
import json
from utils.tema import *
from services.gestor_json import GestorJSON

class PanelPosiciones(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        self.SetClientSize(wx.Size(800,400))
        self.SetBackgroundColour(COLOR_FONDO)
        self.crear_componentes()
        self.cargar_posiciones()

    def crear_componentes(self):
    # MEJORA: agregar fuente grande y bold, color naranja (235, 110, 30)
    # MEJORA: agregar un subtitulo con texto "Datos estáticos del torneo final" en color grisáceo
        fuente_grande = wx.Font(20, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
    # MEJORA: cambiar color de fondo de la tabla a (20, 30, 45) con SetBackgroundColour
    # MEJORA: cambiar color de texto de la tabla a blanco con SetForegroundColour
    # MEJORA: ampliar el ancho de la columna "Equipo" a 300 y "Puntos" a 150

    # MEJORA: en el sizer del titulo agregar wx.LEFT en vez de ALIGN_CENTER y un margen de 15
        titulo = wx.StaticText(self,label="Ranking Valve CS2")
        titulo.SetForegroundColour(COLOR_NARANJA)
        titulo.SetFont(fuente_grande)
        subtitulo = wx.StaticText(self,label="Datos estáticos del torneo final")
        
        #Tabla
        
        self.tabla = wx.ListCtrl(self,style=wx.LC_REPORT | wx.BORDER_SUNKEN,)
        self.tabla.SetBackgroundColour(wx.Colour(20,30,45))
        # Columnas
        self.tabla.InsertColumn(0, "Posición", width=100)
        self.tabla.InsertColumn(1, "Equipo", width=200)
        self.tabla.InsertColumn(2,"Puntos", width=100)
        # Layout
        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(titulo,0,wx.ALL | wx.ALIGN_CENTER,10)
        sizer.Add(subtitulo, 0, wx.ALIGN_CENTER | wx.ALL, 5)
        sizer.Add(self.tabla,1,wx.EXPAND | wx.ALL,10)
        self.SetSizer(sizer)

    def cargar_posiciones(self):
        gestor = GestorJSON()
        resultado = gestor.obtener_ranking_valve()
        # datos de prueba
        for item in resultado:
            posicion = item["posicion"]
            equipo = item["equipo"]
            puntos = item["puntos"]
            fila = self.tabla.InsertItem(self.tabla.GetItemCount(), str(posicion))
            self.tabla.SetItem(fila, 1, equipo)
            self.tabla.SetItem(fila, 2, str(puntos))


# Ventana solo para probar
'''
class VentanaPrueba(wx.Frame):
    def __init__(self):
        super().__init__(

            parent=None,

            title="CS2 Major Tracker - Posiciones",

            size=(600,400))
        PanelPosiciones(self)
        self.Centre()
        self.Show()
'''
if __name__ == "__main__":
    app = wx.App()
    #ventana = VentanaPrueba()
    app.MainLoop()
=======
import wx
import json
from utils.tema import *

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
>>>>>>> origin/juli-branch
