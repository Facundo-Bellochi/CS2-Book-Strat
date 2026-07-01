import wx
import os
from services.gestor_json import GestorJSON
from views.panel_inicio import PanelInicio
from views.panel_fixture import PanelFixture 
from views.panel_equipos import PanelEquipos
from views.panel_posiciones import PanelPosiciones

from utils.tema import *

class DialogoConfiguracion(wx.Dialog):
    def __init__(self, parent):
        super().__init__(parent, title="Configuracion de Usuario")
        self.SetClientSize(wx.Size(800,400))
        self.SetBackgroundColour(COLOR_FONDO)
        gestor = GestorJSON()
        equipos = gestor.obtener_equipos()
        nombres = ["-- Elegi tu equipo --"] + [equipo["nombre"] for equipo in equipos]
  
            
        sizer = wx.BoxSizer(wx.VERTICAL)
        
        sizer.Add(wx.StaticText(self, label="Cambiar Equipo Favorito:"), 0, wx.ALL, 10)
        self.selector_equipo = wx.Choice(self, choices=nombres)
        self.selector_equipo.SetSelection(0)
        sizer.Add(self.selector_equipo, 0, wx.EXPAND | wx.LEFT | wx.RIGHT, 10)
        
        sizer.Add(wx.StaticText(self, label="Foto de Perfil:"), 0, wx.ALL, 10)
        btn_foto = wx.Button(self, label="Examinar Archivo...")
        btn_foto.Bind(wx.EVT_BUTTON, self.buscar_foto)
        sizer.Add(btn_foto, 0, wx.LEFT | wx.RIGHT, 10)
        
        botones = self.CreateButtonSizer(wx.OK | wx.CANCEL)
        sizer.Add(botones, 0, wx.ALIGN_CENTER | wx.ALL, 20)
        
        self.SetSizer(sizer)
        
    def buscar_foto(self, event):
        with wx.FileDialog(self, "Seleccioná tu foto de perfil", wildcard="Imágenes (*.jpg;*.png)|*.jpg;*.png",
                           style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST) as fileDialog:
            if fileDialog.ShowModal() == wx.ID_OK:
                print(f"Nueva foto seleccionada: {fileDialog.GetPath()}")

class VentanaPrincipal(wx.Frame):
    def __init__(self, parent, usuario, title="CS2 Major Tracker"):
        super().__init__(parent, title=title, size=(1024, 768))
        self.usuario = usuario
        self.main_sizer = wx.BoxSizer(wx.VERTICAL)
        
        self.crear_barra_navegacion()
        
        self.contenedor = wx.Panel(self)
        self.contenedor_sizer = wx.BoxSizer(wx.VERTICAL)
        self.contenedor.SetSizer(self.contenedor_sizer)
        
        self.panel_actual = PanelInicio(self.contenedor, self.usuario)
        self.contenedor_sizer.Add(self.panel_actual, 1, wx.EXPAND)
        
        self.main_sizer.Add(self.contenedor, 1, wx.EXPAND)
        self.SetSizer(self.main_sizer) 

    def crear_barra_navegacion(self):
        barra = wx.Panel(self, style=wx.BORDER_SUNKEN)
        barra_sizer = wx.BoxSizer(wx.HORIZONTAL)

        ruta_logo = "assets/logo.png"
        if os.path.exists(ruta_logo):
            img = wx.Image(ruta_logo, wx.BITMAP_TYPE_PNG).Scale(30, 30, wx.IMAGE_QUALITY_HIGH)
            bmp = wx.StaticBitmap(barra, bitmap=wx.Bitmap(img))
            barra_sizer.Add(bmp, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 5)
        
        btn_inicio = wx.Button(barra, label="Inicio")
        btn_fixture = wx.Button(barra, label="Fixture")
        btn_posiciones = wx.Button(barra, label="Posiciones")
        btn_equipos = wx.Button(barra, label="Equipos")
        btn_config = wx.Button(barra, label="⚙ Configuraciones")
        
        # --- NUEVOS BINDS ---
        btn_inicio.Bind(wx.EVT_BUTTON, self.mostrar_inicio)
        btn_fixture.Bind(wx.EVT_BUTTON, self.mostrar_fixture)
        btn_config.Bind(wx.EVT_BUTTON, self.abrir_configuracion)
        btn_equipos.Bind(wx.EVT_BUTTON, self.mostrar_equipos)
        btn_posiciones.Bind(wx.EVT_BUTTON, self.mostrar_posiciones)
        
        barra_sizer.Add(btn_inicio, 0, wx.ALL, 5)
        barra_sizer.Add(btn_fixture, 0, wx.ALL, 5)
        barra_sizer.Add(btn_posiciones, 0, wx.ALL, 5)
        barra_sizer.Add(btn_equipos, 0, wx.ALL, 5)
        barra_sizer.AddStretchSpacer() 
        barra_sizer.Add(btn_config, 0, wx.ALL, 5)
        
        barra.SetSizer(barra_sizer)
        self.main_sizer.Add(barra, 0, wx.EXPAND)

    def cambiar_panel(self, nuevo_panel_clase):
        # Destruimos el panel viejo para liberar recursos y limpiar el contenedor
        if self.panel_actual:
            self.panel_actual.Destroy()
        
        # Instanciamos el nuevo panel pasándole el contenedor como padre
        self.panel_actual = nuevo_panel_clase(self.contenedor)
        self.contenedor_sizer.Add(self.panel_actual, 1, wx.EXPAND)
        
        # Refrescamos la ventana para que se dibuje el cambio
        self.contenedor.Layout()

    def mostrar_inicio(self, event):
        if self.panel_actual:
            self.panel_actual.Destroy()
        self.panel_actual = PanelInicio(self.contenedor, self.usuario)
        self.contenedor_sizer.Add(self.panel_actual, 1, wx.EXPAND)
        self.contenedor.Layout()

    def mostrar_fixture(self, event):
        self.cambiar_panel(PanelFixture)
    def mostrar_equipos(self, event):
        self.cambiar_panel(PanelEquipos)
    def mostrar_posiciones(self, event):
        self.cambiar_panel(PanelPosiciones)
        
    def abrir_configuracion(self, event):
        diag = DialogoConfiguracion(self)
        if diag.ShowModal() == wx.ID_OK:
            equipo_elegido = diag.selector_equipo.GetStringSelection()
            if equipo_elegido != "Selecciona tu equipo":
                gestor = GestorJSON()
                gestor.actualizar_usuario(self.usuario.nombre, {"equipo_favorito": equipo_elegido})
                self.usuario.equipo_favorito = equipo_elegido
                self.mostrar_inicio(None)
            gestor = GestorJSON()
            gestor.actualizar_usuario(self.usuario.nombre, {"equipo_favorito": equipo_elegido})
            self.usuario.equipo_favorito = equipo_elegido
            self.mostrar_inicio(None)
        diag.Destroy()