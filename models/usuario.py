class Usuario():
    def __init__(self, nombre, contraseña, correo, equipo_favorito):
        self.nombre = nombre
        self.contraseña = contraseña
        self.correo = correo
        self.equipo_favorito = equipo_favorito
        
    def verificar_contraseña(self,contraseña_ingresada):
        return self.contraseña == contraseña_ingresada