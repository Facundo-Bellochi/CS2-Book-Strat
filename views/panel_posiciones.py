import wx
import json
from utils.tema import *
from services.gestor_json import GestorJSON

class PanelPosiciones(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        # CAMBIO: eliminé SetClientSize para que el panel se adapte al tamaño del frame automáticamente
        self.SetBackgroundColour(COLOR_FONDO)
        self.crear_componentes()
        self.cargar_posiciones()

    def crear_componentes(self):
    # MEJORA: agregar fuente grande y bold, color naranja (235, 110, 30)
    # MEJORA: agregar un subtitulo con texto "Datos estáticos del torneo final" en color grisáceo
        fuente_grande = wx.Font(22, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
    # MEJORA: cambiar color de fondo de la tabla a (20, 30, 45) con SetBackgroundColour
    # MEJORA: cambiar color de texto de la tabla a blanco con SetForegroundColour
    # MEJORA: ampliar el ancho de la columna "Equipo" a 300 y "Puntos" a 150

    # MEJORA: en el sizer del titulo agregar wx.LEFT en vez de ALIGN_CENTER y un margen de 15
        titulo = wx.StaticText(self,label="Ranking Valve CS2")
        titulo.SetForegroundColour(COLOR_NARANJA)
        titulo.SetFont(fuente_grande)
        subtitulo = wx.StaticText(self,label="Datos estáticos del torneo final")
        subtitulo.SetForegroundColour(wx.Colour(150, 160, 175))
        
        #Tabla
        self.tabla = wx.ListCtrl(self,style=wx.LC_REPORT | wx.BORDER_SUNKEN)
        self.tabla.SetBackgroundColour(wx.Colour(20,30,45))
        self.tabla.SetForegroundColour(wx.Colour(255, 255, 255))
        
        # CAMBIO: se agranda la fuente de las letras dentro de la tabla (Tamaño 13)
        fuente_tabla = wx.Font(13, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL)
        self.tabla.SetFont(fuente_tabla)

        # CAMBIO: imagen vacia para dar espacio vertical (padding) adaptado al nuevo tamaño de letra
        self.imagenes_vacias = wx.ImageList(1, 42) 
        self.tabla.AssignImageList(self.imagenes_vacias, wx.IMAGE_LIST_SMALL)
        
        # Columnas: se ajustan los anchos para dar simetría y ocupar el espacio disponible
        self.tabla.InsertColumn(0, "Posición", width=120)
        self.tabla.InsertColumn(1, "Equipo", format=wx.LIST_FORMAT_CENTER, width=380) # CAMBIO: Centrado y más ancho
        self.tabla.InsertColumn(2, "Puntos", format=wx.LIST_FORMAT_CENTER, width=200)   # CAMBIO: Alineado a la derecha

        # Layout
        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(titulo, 0, wx.ALL | wx.ALIGN_CENTER, 10)
        sizer.Add(subtitulo, 0, wx.ALIGN_CENTER | wx.ALL, 5)
        
        # CAMBIO: se cambia el margen a 0 a los lados para que ocupe todo el ancho horizontal,
        # y se agrega un margen superior de 15 para separar la tabla del subtitulo
        sizer.Add(self.tabla, 1, wx.EXPAND | wx.TOP, 15)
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
            self.tabla.SetItemImage(fila, -1)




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

