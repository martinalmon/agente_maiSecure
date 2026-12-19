from pathlib import Path
from t3_asistente import ciclo, instrucciones

if __name__ == "__main__":
    filas = []
    for con in (True, False):
        for i, tarea in enumerate(Path("tareas.txt").read_text(encoding="utf-8").splitlines(), 1):
            print(i, con, tarea)
            respuesta, d = ciclo(tarea, [dict(role="system", content=instrucciones())], con)
            print(respuesta)
            filas.append([i, "con" if con else "sin", d["vueltas"], len(d["herramientas"]), d["tokens"]])
    print("Tarea | Versión | Vueltas | Herramientas | Tokens | Cumplió")
    for fila in filas:
        print(*fila, "?", sep=" | ")
