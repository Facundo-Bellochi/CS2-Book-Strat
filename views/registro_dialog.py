import wx
from services.validar_login import Autentificador
from utils.tema import *

class RegistroDialog(wx.Dialog):
    def __init__(self, parent):
        super().__init__(parent, title="CS2 Tracker - Crear Cuenta")
        self.SetClientSize(wx.Size(800,400))
        self.SetBackgroundColour(COLOR_FONDO)
        panel = wx.Panel(self)
        panel.SetBackgroundColour(COLOR_FONDO)
       # panel = wx.Panel(self)
        #panel.SetBackgroundColour(wx.Colour(30, 30, 30))
        
        fuente_labels = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        fuente_botones = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        
        lbl_usuario = wx.StaticText(panel, label="USUARIO:")
        lbl_usuario.SetForegroundColour(COLOR_SUBTEXTO)
        lbl_usuario.SetFont(fuente_labels)
        self.txt_usuario = wx.TextCtrl(panel, size=(180, -1))
        self.txt_usuario.SetBackgroundColour(COLOR_BOTON)
        self.txt_usuario.SetForegroundColour(COLOR_TEXTO)
        
        lbl_correo = wx.StaticText(panel, label="CORREO:")
        lbl_correo.SetForegroundColour(COLOR_SUBTEXTO)
        lbl_correo.SetFont(fuente_labels)
        self.txt_correo = wx.TextCtrl(panel, size=(180, -1))
        self.txt_correo.SetBackgroundColour(COLOR_BOTON)
        self.txt_correo.SetForegroundColour(COLOR_TEXTO)
        
        lbl_contraseña = wx.StaticText(panel, label="CONTRASEÑA:")
        lbl_contraseña.SetForegroundColour(COLOR_SUBTEXTO)
        lbl_contraseña.SetFont(fuente_labels)
        self.txt_contraseña = wx.TextCtrl(panel, style=wx.TE_PASSWORD, size=(180, -1))
        self.txt_contraseña.SetBackgroundColour(COLOR_BOTON)
        self.txt_contraseña.SetForegroundColour(COLOR_TEXTO)
        
        self.lbl_error = wx.StaticText(panel, label="")
        self.lbl_error.SetForegroundColour(COLOR_ERROR)
        
        grilla = wx.FlexGridSizer(rows=3, cols=2, vgap=15, hgap=10)
        grilla.Add(lbl_usuario, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
        grilla.Add(self.txt_usuario, 0, wx.EXPAND)
        grilla.Add(lbl_correo, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
        grilla.Add(self.txt_correo, 0, wx.EXPAND)
        grilla.Add(lbl_contraseña, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
        grilla.Add(self.txt_contraseña, 0, wx.EXPAND)
        
        btn_registrar = wx.Button(panel, label="Registrarse", size=(150, 45))
        btn_registrar.SetBackgroundColour(COLOR_NARANJA)
        btn_registrar.SetForegroundColour(COLOR_TEXTO)
        btn_registrar.SetFont(fuente_botones)
        
        btn_volver = wx.Button(panel, label="Volver", size=(150, 45))
        btn_volver.SetBackgroundColour(COLOR_BOTON)
        btn_volver.SetForegroundColour(COLOR_TEXTO)
        btn_volver.SetFont(fuente_botones)
        
        sizer_botones = wx.BoxSizer(wx.HORIZONTAL)
        sizer_botones.Add(btn_registrar, 0, wx.LEFT | wx.RIGHT, 10)
        sizer_botones.Add(btn_volver, 0, wx.LEFT | wx.RIGHT, 10)
        
        sizer_principal = wx.BoxSizer(wx.VERTICAL)
        sizer_principal.AddStretchSpacer()
        sizer_principal.Add(grilla, 0, wx.ALIGN_CENTER | wx.ALL, 10)
        sizer_principal.Add(self.lbl_error, 0, wx.ALIGN_CENTER | wx.BOTTOM, 5)
        sizer_principal.AddStretchSpacer()
        sizer_principal.Add(sizer_botones, 0, wx.ALIGN_CENTER | wx.BOTTOM, 20)
        
        panel.SetSizer(sizer_principal)
        self.Center()
        
        btn_volver.Bind(wx.EVT_BUTTON, lambda e: self.EndModal(wx.ID_CANCEL))
        btn_registrar.Bind(wx.EVT_BUTTON, self.on_registrar)
        
    def on_registrar(self, event):
        usuario = self.txt_usuario.GetValue()
        contraseña = self.txt_contraseña.GetValue()
        correo = self.txt_correo.GetValue()
        auth = Autentificador()
        resultado = auth.registrar_usuario(usuario, contraseña, correo)
        if resultado is None:
            self.EndModal(wx.ID_OK)
        else:
            self.lbl_error.SetLabel(resultado)
