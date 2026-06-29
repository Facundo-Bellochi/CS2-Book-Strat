import wx
from services.validar_login import Autentificador
from utils.tema import *

class LoginDialog(wx.Dialog):
    def __init__(self, parent):
        super().__init__(parent, title="CS2 Tracker - Iniciar Sesión")
        self.SetClientSize(wx.Size(800,400))
        panel = wx.Panel(self)
        panel.SetBackgroundColour(COLOR_FONDO)
        
        fuente_labels = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        fuente_botones = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        
        lbl_usuario = wx.StaticText(panel, label="USUARIO:")
        lbl_usuario.SetForegroundColour(COLOR_TEXTO)
        lbl_usuario.SetFont(fuente_labels)
        self.txt_usuario = wx.TextCtrl(panel, size=(180, -1))
        
        lbl_contraseña = wx.StaticText(panel, label="CONTRASEÑA:")
        lbl_contraseña.SetForegroundColour(COLOR_TEXTO)
        lbl_contraseña.SetFont(fuente_labels)
        self.txt_contraseña = wx.TextCtrl(panel, style=wx.TE_PASSWORD, size=(180, -1))
        
        grilla = wx.FlexGridSizer(rows=2, cols=2, vgap=15, hgap=10)
        grilla.Add(lbl_usuario, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
        grilla.Add(self.txt_usuario, 0, wx.EXPAND)
        grilla.Add(lbl_contraseña, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
        grilla.Add(self.txt_contraseña, 0, wx.EXPAND)
        
        btn_confirmar = wx.Button(panel, label="Ingresar", size=(150, 45))
        btn_confirmar.SetBackgroundColour(COLOR_NARANJA)
        btn_confirmar.SetForegroundColour(COLOR_TEXTO)
        btn_confirmar.SetFont(fuente_botones)
        
        btn_volver = wx.Button(panel, label="Volver", size=(150, 45))
        btn_volver.SetBackgroundColour(COLOR_BOTON)
        btn_volver.SetForegroundColour(COLOR_TEXTO)
        btn_volver.SetFont(fuente_botones)
        
        sizer_botones = wx.BoxSizer(wx.HORIZONTAL)
        sizer_botones.Add(btn_confirmar, 0, wx.LEFT | wx.RIGHT, 10)
        sizer_botones.Add(btn_volver, 0, wx.LEFT | wx.RIGHT, 10)
        
        sizer_principal = wx.BoxSizer(wx.VERTICAL)
        sizer_principal.AddStretchSpacer()
        sizer_principal.Add(grilla, 0, wx.ALIGN_CENTER | wx.ALL, 10)
        sizer_principal.AddStretchSpacer()
        sizer_principal.Add(sizer_botones, 0, wx.ALIGN_CENTER | wx.BOTTOM, 20)
        
        panel.SetSizer(sizer_principal)
        self.Center()
        
        # Enlaces temporales para cerrar el diálogo al clickear
        btn_volver.Bind(wx.EVT_BUTTON, lambda e: self.EndModal(wx.ID_CANCEL))
        btn_confirmar.Bind(wx.EVT_BUTTON, self.on_ingresar)
        
    def on_ingresar(self, event):
        usuario = self.txt_usuario.GetValue()
        contraseña = self.txt_contraseña.GetValue()
        auth = Autentificador()
        resultado = auth.validar_login(usuario, contraseña)
        if resultado is not None:
            self.usuario_logueado = resultado
            self.EndModal(wx.ID_OK)
        else:
            wx.MessageBox("Usuario o contraseña incorrecto", "Error", wx.OK | wx.ICON_ERROR)