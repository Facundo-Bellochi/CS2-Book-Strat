import wx
<<<<<<< HEAD
from services.validar_login import Autentificador
from utils.tema import *
=======
>>>>>>> origin/juli-branch

class RegistroDialog(wx.Dialog):
    def __init__(self, parent):
        super().__init__(parent, title="CS2 Tracker - Crear Cuenta")
        self.SetClientSize(wx.Size(800,400))
<<<<<<< HEAD
        self.SetBackgroundColour(COLOR_FONDO)
        panel = wx.Panel(self)
        panel.SetBackgroundColour(COLOR_FONDO)
=======
        panel = wx.Panel(self)
        panel.SetBackgroundColour(wx.Colour(30, 30, 30))
>>>>>>> origin/juli-branch
        
        fuente_labels = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        fuente_botones = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        
        lbl_usuario = wx.StaticText(panel, label="USUARIO:")
<<<<<<< HEAD
        lbl_usuario.SetForegroundColour(COLOR_TEXTO)
=======
        lbl_usuario.SetForegroundColour(wx.Colour(200, 200, 200))
>>>>>>> origin/juli-branch
        lbl_usuario.SetFont(fuente_labels)
        self.txt_usuario = wx.TextCtrl(panel, size=(180, -1))
        
        lbl_correo = wx.StaticText(panel, label="CORREO:")
<<<<<<< HEAD
        lbl_correo.SetForegroundColour(COLOR_TEXTO)
=======
        lbl_correo.SetForegroundColour(wx.Colour(200, 200, 200))
>>>>>>> origin/juli-branch
        lbl_correo.SetFont(fuente_labels)
        self.txt_correo = wx.TextCtrl(panel, size=(180, -1))
        
        lbl_contrasenia = wx.StaticText(panel, label="CONTRASEÑA:")
<<<<<<< HEAD
        lbl_contrasenia.SetForegroundColour(COLOR_TEXTO)
=======
        lbl_contrasenia.SetForegroundColour(wx.Colour(200, 200, 200))
>>>>>>> origin/juli-branch
        lbl_contrasenia.SetFont(fuente_labels)
        self.txt_contrasenia = wx.TextCtrl(panel, style=wx.TE_PASSWORD, size=(180, -1))
        
        grilla = wx.FlexGridSizer(rows=3, cols=2, vgap=15, hgap=10)
        grilla.Add(lbl_usuario, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
        grilla.Add(self.txt_usuario, 0, wx.EXPAND)
        grilla.Add(lbl_correo, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
        grilla.Add(self.txt_correo, 0, wx.EXPAND)
        grilla.Add(lbl_contrasenia, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
        grilla.Add(self.txt_contrasenia, 0, wx.EXPAND)
        
        btn_registrar = wx.Button(panel, label="Registrarse", size=(150, 45))
<<<<<<< HEAD
        btn_registrar.SetBackgroundColour(COLOR_NARANJA)
=======
        btn_registrar.SetBackgroundColour(wx.Colour(235, 110, 30))
>>>>>>> origin/juli-branch
        btn_registrar.SetForegroundColour(wx.WHITE)
        btn_registrar.SetFont(fuente_botones)
        
        btn_volver = wx.Button(panel, label="Volver", size=(150, 45))
<<<<<<< HEAD
        btn_volver.SetBackgroundColour(COLOR_BOTON)
=======
        btn_volver.SetBackgroundColour(wx.Colour(60, 60, 60))
>>>>>>> origin/juli-branch
        btn_volver.SetForegroundColour(wx.WHITE)
        btn_volver.SetFont(fuente_botones)
        
        sizer_botones = wx.BoxSizer(wx.HORIZONTAL)
        sizer_botones.Add(btn_registrar, 0, wx.LEFT | wx.RIGHT, 10)
        sizer_botones.Add(btn_volver, 0, wx.LEFT | wx.RIGHT, 10)
        
        sizer_principal = wx.BoxSizer(wx.VERTICAL)
        sizer_principal.AddStretchSpacer()
        sizer_principal.Add(grilla, 0, wx.ALIGN_CENTER | wx.ALL, 10)
        sizer_principal.AddStretchSpacer()
        sizer_principal.Add(sizer_botones, 0, wx.ALIGN_CENTER | wx.BOTTOM, 20)
        
        panel.SetSizer(sizer_principal)
        self.Center()
        
        btn_volver.Bind(wx.EVT_BUTTON, lambda e: self.EndModal(wx.ID_CANCEL))
<<<<<<< HEAD
        btn_registrar.Bind(wx.EVT_BUTTON, self.on_registrar)
        
    def on_registrar(self, event):
        usuario = self.txt_usuario.GetValue()
        contraseña = self.txt_contrasenia.GetValue()
        correo = self.txt_correo.GetValue()
        auth = Autentificador()
        resultado = auth.registrar_usuario(usuario, contraseña, correo)
        if resultado is None:
            self.EndModal(wx.ID_OK)
        else:
            wx.MessageBox(resultado, "Error", wx.OK | wx.ICON_ERROR)
=======
        btn_registrar.Bind(wx.EVT_BUTTON, lambda e: self.EndModal(wx.ID_OK))
>>>>>>> origin/juli-branch
