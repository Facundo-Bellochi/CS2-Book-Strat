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
    def registrar_usuario(self, nombre, contraseña, correo):
        if not nombre or not contraseña or not correo:
            return "Todos los campos son obligatorios"
        usuario_existente = self.gestor.buscar_usuario(nombre)
        if usuario_existente is not None:
            return "El nombre ya esta en uso"
        if len(contraseña) < 8:
            return "La contraseña debe ser minimo de 8 caracteres"
        if "@" not in correo or "." not in correo:
            return "El correo no es valido"
        nuevo_usuario = {"nombre": nombre, "contraseña": contraseña, "correo": correo, "equipo_favorito": None}
        self.gestor.guardar_usuario(nuevo_usuario)
        return None