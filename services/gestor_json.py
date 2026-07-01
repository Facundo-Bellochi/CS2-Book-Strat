import json
import os

class GestorJSON:
    CARPETA_DATA = 'data'
    ARCHIVO_USUARIOS   = 'usuarios.json'
    ARCHIVO_TORNEO     = 'torneo.json'
    ARCHIVO_EQUIPOS    = 'equipos.json'
    ARCHIVO_POSICIONES = 'posiciones.json'

    def _ruta(self, nombre_archivo):
        return os.path.join(self.CARPETA_DATA, nombre_archivo)

    def _leer(self, nombre_archivo):
        ruta = self._ruta(nombre_archivo)
        if not os.path.exists(ruta):
            return []
        with open(ruta, 'r', encoding='utf-8') as f:
            contenido = f.read().strip()
            if not contenido:
                return []
            return json.loads(contenido)

    def _escribir(self, nombre_archivo, datos):
        ruta = self._ruta(nombre_archivo)
        with open(ruta, 'w', encoding='utf-8') as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)

    # ── USUARIOS ──────────────────────────────────────────────

    def obtener_usuarios(self):
        return self._leer(self.ARCHIVO_USUARIOS)

    def buscar_usuario(self, nombre_usuario):
        for usuario in self.obtener_usuarios():
            if usuario['nombre'] == nombre_usuario:
                return usuario
        return None

    def guardar_usuario(self, usuario):
        usuarios = self.obtener_usuarios()
        usuarios.append(usuario)
        self._escribir(self.ARCHIVO_USUARIOS, usuarios)

    def actualizar_usuario(self, nombre_usuario, datos_nuevos):
        usuarios = self.obtener_usuarios()
        for usuario in usuarios:
            if usuario['nombre'] == nombre_usuario:
                usuario.update(datos_nuevos)
                break
        self._escribir(self.ARCHIVO_USUARIOS, usuarios)

    # ── TORNEO / PARTIDOS ─────────────────────────────────────

    def obtener_partidos(self):
        return self._leer(self.ARCHIVO_TORNEO)

    def obtener_partidos_por_fase(self, fase):
        return [p for p in self.obtener_partidos() if p['fase'] == fase]

    # ── EQUIPOS ───────────────────────────────────────────────

    def obtener_equipos(self):
        return self._leer(self.ARCHIVO_EQUIPOS)['equipos']

    def buscar_equipo(self, nombre):
        for equipo in self.obtener_equipos():
            if equipo['nombre'] == nombre:
                return equipo
        return None

    # ── POSICIONES ────────────────────────────────────────────

    def obtener_posiciones(self):
        return self._leer(self.ARCHIVO_POSICIONES)

    def obtener_ranking_valve(self):
        return self.obtener_posiciones()['ranking_valve']

    '''def obtener_tabla_final(self):
        return self.obtener_posiciones()['tabla_final']'''
