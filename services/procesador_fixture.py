def procesar_swiss(partidos_fase):
    equipos_stats = {}
    partidos_ui = []
    partidos_jugados_por_equipo = {}

    for p in partidos_fase:
        e1, e2 = p["equipo1"], p["equipo2"]
        res = p["resultado"]

        jugados_e1 = partidos_jugados_por_equipo.get(e1, 0)
        jugados_e2 = partidos_jugados_por_equipo.get(e2, 0)
        ronda = max(jugados_e1, jugados_e2) + 1

        partidos_jugados_por_equipo[e1] = jugados_e1 + 1
        partidos_jugados_por_equipo[e2] = jugados_e2 + 1

        if e1 not in equipos_stats: equipos_stats[e1] = {"w": 0, "l": 0}
        if e2 not in equipos_stats: equipos_stats[e2] = {"w": 0, "l": 0}
        
        # Parsear el resultado (ej. "2-1")
        s1, s2 = map(int, res.split("-"))
        if s1 > s2:
            equipos_stats[e1]["w"] += 1
            equipos_stats[e2]["l"] += 1
        else:
            equipos_stats[e2]["w"] += 1
            equipos_stats[e1]["l"] += 1
            
        fmt = "BO3" if (s1 == 2 or s2 == 2) else "BO1"
        
        partidos_ui.append({
            "r": ronda, "e1": e1, "e2": e2, "res": res, "fmt": fmt, "fecha": p["fecha"], "fase": p["fase"]
        })
        
    # Agrupar equipos por su récord final para generar las columnas
    records_agrupados = {}
    for eq, stats in equipos_stats.items():
        record_str = f"{stats['w']}-{stats['l']}"
        estado = "neutro"
        
        # En los Majors, 3 victorias clasifican y 3 derrotas eliminan
        if stats['w'] >= 3: estado = "avanza"
        elif stats['l'] >= 3: estado = "elimina"
        
        if record_str not in records_agrupados:
            records_agrupados[record_str] = []
        records_agrupados[record_str].append({"nombre": eq, "estado": estado})
        
    # Ordenar las columnas (ej: 3-0 primero, luego 3-1, 2-0, etc.)
    columnas_ui = []
    for rec in sorted(records_agrupados.keys(), key=lambda x: (int(x.split('-')[0]), -int(x.split('-')[1])), reverse=True):
        columnas_ui.append({
            "record": rec,
            "equipos": records_agrupados[rec]
        })
        
    return {
        "tipo": "swiss",
        "columnas": columnas_ui,
        "partidos": partidos_ui
    }