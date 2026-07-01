import reportlab
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from services.procesador_fixture import procesar_swiss

        
class ExportadorPDF:
    def __init__(self, ruta, partidos):
        self.ruta = ruta
        self.partidos = partidos

    def exportar(self):
        c = canvas.Canvas(self.ruta, pagesize=A4)
        ancho, alto = A4

        # Título
        c.setFont("Helvetica-Bold", 16)
        c.drawCentredString(ancho / 2, alto - 50, "CS2 Major Tracker — Fixture")

        # Encabezados de columna
        c.setFont("Helvetica-Bold", 10)
        y = alto - 90
        c.drawString(40, y, "Equipo 1")
        c.drawString(200, y, "Resultado")
        c.drawString(280, y, "Equipo 2")
        c.drawString(440, y, "Fecha")     

        # Línea separadora
        y -= 10
        c.line(40, y, ancho - 40, y)

        # Partidos
        c.setFont("Helvetica", 9)
        y -= 20

        fase_actual = ""
        # 1. Procesar los partidos para obtener rondas
        datos = procesar_swiss(self.partidos)
        partidos_con_ronda = datos["partidos"]

        # 2. Agrupar por ronda
        rondas = {}
        for p in partidos_con_ronda:
            rondas.setdefault(p["r"], []).append(p)

        # 3. Recorrer por ronda y dibujar
        for num_ronda, lista in sorted(rondas.items()):
            # Título de ronda
            c.setFont("Helvetica-Bold", 10)
            y -= 10
            c.line(40, y, ancho - 40, y)  # línea separadora
            y -= 15
            y -= 10
            c.drawString(40, y, f"Ronda {num_ronda}")
            y -= 15
            
            # Partidos de esa ronda
            c.setFont("Helvetica", 9)
            for p in lista:
                c.drawString(40, y, p["e1"])
                c.drawString(200, y, p["res"])
                c.drawString(280, y, p["e2"])
                c.drawString(440, y, p["fecha"])
                y -= 15

        c.save()