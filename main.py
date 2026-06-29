import wx
from views.splash_frame import SplashFrame

class MajorTrackerApp(wx.App):
    def OnInit(self): 
        # Solo le decimos que se cree
        self.splash = SplashFrame()
        self.splash.Show()
        self.SetTopWindow(self.splash) # Le decimos que la ventana principal es el splash con TopWindow, aunque despues se cierre y se abra la ventana principal
        return True

if __name__ == "__main__":
    app = MajorTrackerApp(False)  # False = no redirige print/errores a una ventana aparte
    app.MainLoop()
    