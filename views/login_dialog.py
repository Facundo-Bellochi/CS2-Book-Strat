import wx
from services.validar_login import Autentificador
from utils.tema import *

class LoginDialog(wx.Dialog):
    def __init__(self, parent):
        super().__init__(parent, title="CS2 Tracker - Iniciar Sesión")
        self.SetClientSize(wx.Size(800,400))
        panel = wx.Panel(self)
        self.SetBackgroundColour(COLOR_FONDO)
        #panel.SetBackgroundColour(COLOR_FONDO)
        
        fuente_labels = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        fuente_botones = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        
        lbl_usuario = wx.StaticText(panel, label="USUARIO:")
        lbl_usuario.SetForegroundColour(COLOR_SUBTEXTO)
        lbl_usuario.SetFont(fuente_labels)
        self.txt_usuario = wx.TextCtrl(panel, size=(180, -1))
        self.txt_usuario.SetBackgroundColour(COLOR_BOTON)
        self.txt_usuario.SetForegroundColour(COLOR_TEXTO)
        
        lbl_contraseña = wx.StaticText(panel, label="CONTRASEÑA:")
        lbl_contraseña.SetForegroundColour(COLOR_SUBTEXTO)
        lbl_contraseña.SetFont(fuente_labels)
        self.txt_contraseña = wx.TextCtrl(panel, style=wx.TE_PASSWORD, size=(180, -1))
        self.txt_contraseña.SetBackgroundColour(COLOR_BOTON)
        self.txt_contraseña.SetForegroundColour(COLOR_TEXTO)

        self.lbl_error = wx.StaticText(panel, label="")
        self.lbl_error.SetForegroundColour(COLOR_ERROR)
        
        grilla = wx.FlexGridSizer(rows=2, cols=2, vgap=15, hgap=10)
        grilla.Add(lbl_usuario, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
        grilla.Add(self.txt_usuario, 0, wx.EXPAND)
        grilla.Add(lbl_contraseña, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
        grilla.Add(self.txt_contraseña, 0, wx.EXPAND)
        
        btn_confirmar = wx.Button(panel, label="Ingresar", size=(150, 45))
        btn_confirmar.SetBackgroundColour(COLOR_NARANJA)
        btn_confirmar.SetForegroundColour(wx.WHITE)
        btn_confirmar.SetFont(fuente_botones)
        
        btn_volver = wx.Button(panel, label="Volver", size=(150, 45))
        btn_volver.SetBackgroundColour(COLOR_BOTON)
        btn_volver.SetForegroundColour(wx.WHITE)
        btn_volver.SetFont(fuente_botones)
        
        sizer_botones = wx.BoxSizer(wx.HORIZONTAL)
        sizer_botones.Add(btn_confirmar, 0, wx.LEFT | wx.RIGHT, 10)
        sizer_botones.Add(btn_volver, 0, wx.LEFT | wx.RIGHT, 10)
        
        sizer_principal = wx.BoxSizer(wx.VERTICAL)
        sizer_principal.AddStretchSpacer()
        sizer_principal.Add(grilla, 0, wx.ALIGN_CENTER | wx.ALL, 10)
        sizer_principal.Add(self.lbl_error, 0, wx.ALIGN_CENTER | wx.BOTTOM, 5)
        sizer_principal.AddStretchSpacer()
        sizer_principal.Add(sizer_botones, 0, wx.ALIGN_CENTER | wx.BOTTOM, 20)
        
        panel.SetSizer(sizer_principal)
        self.Center()
        
        # Enlaces para cerrar el diálogo al clickear
        btn_volver.Bind(wx.EVT_BUTTON, lambda e: self.EndModal(wx.ID_CANCEL))
        btn_confirmar.Bind(wx.EVT_BUTTON, self.on_confirmar)

    def on_confirmar(self, event):
        usuario = self.txt_usuario.GetValue().strip()
        contraseña = self.txt_contraseña.GetValue().strip()

        campos_ok = True
        for campo, valor in [(self.txt_usuario, usuario), (self.txt_contraseña, contraseña)]:
            if valor == "":
                campo.SetBackgroundColour(COLOR_ERROR_BG)
                campo.SetForegroundColour(COLOR_ERROR)
                campos_ok = False
            else:
                campo.SetBackgroundColour(COLOR_BOTON)
                campo.SetForegroundColour(COLOR_TEXTO)
            campo.Refresh()

        if not campos_ok:
            self.lbl_error.SetLabel("Completá usuario y contraseña.")
            return

        self.lbl_error.SetLabel("")
        # Acá iría la validación real contra el usuario guardado
        auth = Autentificador()
        resultado = auth.validar_login(usuario, contraseña)
        if resultado is not None:
            self.usuario_logueado = resultado
            self.EndModal(wx.ID_OK)
        else:
            wx.MessageBox("Usuario o contraseña incorrecto", "Error", wx.OK | wx.ICON_ERROR)
