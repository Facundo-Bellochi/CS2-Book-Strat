# models/partido.py

class Partido:
    def __init__(self, equipo1, equipo2, fecha, stage, resultado=None):
        self.equipo1 = equipo1
        self.equipo2 = equipo2
        self.fecha = fecha
        self.stage = stage
        self.resultado = resultado  # None si no se jugo todavia

    def esta_jugado(self):
        return self.resultado is not None

    def __str__(self):
        if self.esta_jugado():
            return f"{self.equipo1} {self.resultado} {self.equipo2} | {self.stage} - {self.fecha}"
        else:
            return f"{self.equipo1} vs {self.equipo2} | {self.stage} - {self.fecha}"