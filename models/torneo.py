# models/torneo.py

class Fase:
    def __init__(self, nombre, partidos=None):
        self.nombre = nombre
        self.partidos = partidos if partidos is not None else []

    def agregar_partido(self, partido):
        self.partidos.append(partido)


class Torneo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.fases = []  # lista de objetos Fase

    def agregar_fase(self, fase):
        self.fases.append(fase)

    def get_partidos_por_fase(self, nombre_fase):
        for fase in self.fases:
            if fase.nombre == nombre_fase:
                return fase.partidos
        return []

    def get_todos_los_partidos(self):
        todos = []
        for fase in self.fases:
            todos.extend(fase.partidos)
        return todos