from services.gestor_json import GestorJSON
from models.usuario import Usuario

class Autentificador:
    def __init__(self):
        self.gestor = GestorJSON()
    
    def validar_login(self, nombre, contraseña):
        datos = self.gestor.buscar_usuario(nombre)
        if datos is None:
            return None
        usuario = Usuario(datos["nombre"], datos["contraseña"], datos["correo"],datos["equipo_favorito"])
        if usuario.verificar_contraseña(contraseña):
            return usuario
        else:
            return None
