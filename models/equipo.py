<<<<<<< HEAD
class Jugador:
    def __init__(self, nickname, nombre_real, pais, rol, foto=""):
        self.nickname = nickname
        self.nombre_real = nombre_real
        self.pais = pais
        self.rol = rol
        self.foto = foto

    def __str__(self):
        return f"{self.nickname} ({self.nombre_real}) - {self.pais} - {self.rol}"


class Equipo:
    def __init__(self, nombre, pais, ranking, jugadores=None):
        self.nombre = nombre
        self.pais = pais
        self.ranking = ranking
        self.jugadores = jugadores if jugadores is not None else []

    def get_jugador(self, nickname):
        for jugador in self.jugadores:
            if jugador.nickname == nickname:
                return jugador
        return None

    def __str__(self):
=======
class Jugador:
    def __init__(self, nickname, nombre_real, pais, rol, foto=""):
        self.nickname = nickname
        self.nombre_real = nombre_real
        self.pais = pais
        self.rol = rol
        self.foto = foto

    def __str__(self):
        return f"{self.nickname} ({self.nombre_real}) - {self.pais} - {self.rol}"


class Equipo:
    def __init__(self, nombre, pais, ranking, jugadores=None):
        self.nombre = nombre
        self.pais = pais
        self.ranking = ranking
        self.jugadores = jugadores if jugadores is not None else []

    def get_jugador(self, nickname):
        for jugador in self.jugadores:
            if jugador.nickname == nickname:
                return jugador
        return None

    def __str__(self):
>>>>>>> origin/juli-branch
        return f"{self.nombre} ({self.pais}) - Ranking #{self.ranking}"