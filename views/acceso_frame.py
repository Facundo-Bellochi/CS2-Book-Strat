import wx
from views.login_dialog import LoginDialog
from views.registro_dialog import RegistroDialog
from views.ventana_principal import VentanaPrincipal

class AccesoFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="CS2 Tracker - Acceso")
        self.SetClientSize(wx.Size(800,400))
        panel = wx.Panel(self)
        panel.SetBackgroundColour(wx.Colour(30, 30, 30))
        
        titulo = wx.StaticText(panel, label="CS2 MAJOR TRACKER")
        
        fuente_grande = wx.Font(20, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        fuente_botones = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        
        titulo.SetForegroundColour(wx.WHITE)    
        titulo.SetFont(fuente_grande)
        
        btn_ingresar = wx.Button(panel, label="Ingresar", size=(150,45))
        btn_ingresar.SetBackgroundColour(wx.Colour(235, 110, 30)) 
        btn_registrar = wx.Button(panel, label="Registrarse", size=(150,45))
        btn_salir = wx.Button(panel, label="Salir", size=(150,45))        
        
        btn_ingresar.SetBackgroundColour(wx.Colour(235, 110, 30)) # Naranja CS2
        btn_ingresar.SetForegroundColour(wx.WHITE)
        btn_ingresar.SetFont(fuente_botones)
        btn_registrar.SetForegroundColour(wx.WHITE)
        btn_registrar.SetFont(fuente_botones)
        btn_salir.SetForegroundColour(wx.WHITE)
        btn_salir.SetFont(fuente_botones)


        sizer_principal = wx.BoxSizer(wx.VERTICAL)
        sizer_botones_par = wx.BoxSizer(wx.HORIZONTAL)
        sizer_principal.AddStretchSpacer()
        sizer_principal.Add(titulo, 0, wx.ALIGN_CENTER | wx.ALL, 20)
        sizer_botones_par.Add(btn_ingresar, 0, wx.LEFT | wx.RIGHT, 15)
        sizer_botones_par.Add(btn_registrar, 0, wx.LEFT | wx.RIGHT, 15)
        sizer_principal.AddStretchSpacer()
        sizer_principal.Add(sizer_botones_par,0,wx.ALIGN_CENTER | wx.UP | wx.DOWN, 20)
        sizer_principal.Add(btn_salir, 0, wx.ALIGN_CENTER | wx.UP | wx.DOWN, 10)
        sizer_principal.AddStretchSpacer()
        
        panel.SetSizer(sizer_principal)
        self.Center()
        
        
        btn_salir.Bind(wx.EVT_BUTTON, self.on_salir)
        btn_ingresar.Bind(wx.EVT_BUTTON, self.on_abrir_login)
        btn_registrar.Bind(wx.EVT_BUTTON, self.on_abrir_registro)
        
    def on_salir(self, event):
        self.Close()
        
    def on_abrir_login(self, event):
        dialogo = LoginDialog(self)
        resultado = dialogo.ShowModal() # Guardamos el resultado del diálogo
        dialogo.Destroy()
        
        # 2. Verificar si el usuario presionó el botón de "Ingresar" dentro del Login
        if resultado == wx.ID_OK:
            # Aquí podrías capturar los datos de dialogo.txt_usuario.GetValue() si hiciera falta
            
            # Instanciar y mostrar la ventana principal
            ventana_main = VentanaPrincipal(None, title="CS2 Major Tracker")
            ventana_main.Show()
            
            # Cerrar por completo el frame de acceso para que no quede de fondo
            self.Close()
        
    def on_abrir_registro(self, event):
        dialogo = RegistroDialog(self)
        dialogo.ShowModal()
        dialogo.Destroy()