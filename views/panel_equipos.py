import wx
import json
import os


class PanelEquipos(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        self.datos = {}
        self.crear_componentes()
        self.cargar_datos()

    def crear_componentes(self):

        # Selector principal

        self.selector_tipo = wx.Choice(
            self,
            choices=[

                "Equipos Actuales",

                "Historial de Campeones"

            ]

        )

        self.selector_tipo.SetSelection(0)

        # Selector equipo
        self.selector_equipo = wx.Choice(
            self)

        # Foto jugador
        self.imagen = wx.StaticBitmap(
            self)

        # Información jugador
        self.lbl_nickname = wx.StaticText(
            self,
            label="Nickname:")
        self.lbl_nombre = wx.StaticText(
            self,
            label="Nombre real:")
        self.lbl_pais = wx.StaticText(
            self,
            label="País:")
        self.lbl_rol = wx.StaticText(
            self, 
            label="Rol:")

        # eventovichs
        self.selector_tipo.Bind (wx.EVT_CHOICE, self.cambiar_tipo)
        self.selector_equipo.Bind (wx.EVT_CHOICE, self.mostrar_equipo)
        
        # layout
        sizer = wx.BoxSizer (wx.VERTICAL)
        sizer.Add(self.selector_tipo, 0, wx.ALL | wx.EXPAND, 10)
        sizer.Add(self.selector_equipo, 0, wx.ALL | wx.EXPAND, 10)
        sizer.Add(self.imagen, 0, wx.ALL | wx.ALIGN_CENTER, 10)
        sizer.Add(self.lbl_nickname, 0, wx.ALL, 5)
        sizer.Add(self.lbl_nombre, 0, wx.ALL, 5)
        sizer.Add(self.lbl_pais, 0, wx.ALL, 5)
        sizer.Add(self.lbl_rol, 0, wx.ALL, 5)
        self.SetSizer(sizer)

    def cargar_datos(self):
        try:
            with open(
                "data/equipos.json",
                "r",
                encoding="utf-8"
            ) as archivo:
                self.datos = json.load(archivo)

            self.cargar_equipos()

        except Exception as e:
            wx.MessageBox(

                f"Error cargando equipos: {e}",

                "Error",

                wx.OK | wx.ICON_ERROR

            )

    def cargar_equipos(self):
        self.selector_equipo.Clear()
        for equipo in self.datos["equipos"]:
            self.selector_equipo.Append(
                equipo["nombre"]
            )
        if self.selector_equipo.GetCount() > 0:
            self.selector_equipo.SetSelection(0)
            self.mostrar_equipo(None)

    def mostrar_equipo(self, event):
        posicion = self.selector_equipo.GetSelection()
        if posicion == wx.NOT_FOUND:
            return
        equipo = self.datos["equipos"][posicion]
        jugador = equipo["jugadores"][0]

        self.lbl_nickname.SetLabel(f"Nickname: {jugador['nickname']}")
        self.lbl_nombre.SetLabel(f"Nombre real: {jugador['nombre_real']}")
        self.lbl_pais.SetLabel(f"País: {jugador['pais']}")
        self.lbl_rol.SetLabel(f"Rol: {jugador['rol']}")
        self.cargar_imagen(jugador["foto"])

    def cargar_imagen(self, ruta):
        if not os.path.exists(ruta):
            return
        imagen = wx.Image(ruta, wx.BITMAP_TYPE_ANY)
        imagen = imagen.Scale(150, 150)
        self.imagen.SetBitmap(wx.Bitmap(imagen))
        self.Layout()

    def cambiar_tipo(self, event):
        opcion = self.selector_tipo.GetStringSelection()
        if opcion == "historial de Campeones":
            wx.MessageBox(
                "acá se muestra el historial de campeones",
                "historial")


# Ventana solo para probar

class VentanaPrueba(wx.Frame):
    def __init__(self):
        super().__init__(

            parent=None,

            title="CS2 Major Tracker - Equipos",

            size=(600,400))
        PanelEquipos(self)
        self.Centre()
        self.Show()

if __name__ == "__main__":
    app = wx.App()
    ventana = VentanaPrueba()
    app.MainLoop()
