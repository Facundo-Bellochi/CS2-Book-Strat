import wx
from views.acceso_frame import AccesoFrame
from utils.tema import *

class SplashFrame(wx.Frame):
    def __init__(self):
            super().__init__(None, title="Cs2 Tracking")
            self.SetClientSize(wx.Size(800,400))
            panel = wx.Panel(self)
            panel.SetBackgroundColour(COLOR_FONDO)
            
            titulo = wx.StaticText(panel, label="CS2 MAJOR TRACKER")
            subtitulo = wx.StaticText(panel, label="Seguimiento de torneos oficiales -IEM Colonia 2026")
          
            fuente_grande = wx.Font(26, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
            
            sizer = wx.BoxSizer(wx.VERTICAL)
            sizer.AddStretchSpacer()
            sizer.Add(titulo, 0, wx.ALIGN_CENTER | wx.ALL, 20)
            sizer.Add(subtitulo, 0, wx.ALIGN_CENTER | wx.ALL, 5)
            sizer.AddStretchSpacer()
            
            panel.SetSizer(sizer)
            panel.SetBackgroundColour(COLOR_FONDO)
            
            titulo.SetForegroundColour(COLOR_NARANJA)
            subtitulo.SetForegroundColour(COLOR_SUBTEXTO)
            titulo.SetFont(fuente_grande)
            
            self.Center()
            self.timer = wx.Timer(self)
            self.Bind(wx.EVT_TIMER, self.on_timeout, self.timer)
            self.timer.Start(3000)
    def on_timeout(self, event):
        self.timer.Stop()
        ventana_acceso = AccesoFrame()
        ventana_acceso.Show()
        self.Destroy()
        

        
if __name__ == '__main__':
    app = wx.App()
    ventana = SplashFrame()
    ventana.Show()
    app.MainLoop()