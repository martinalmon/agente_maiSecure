import json
import sqlite3
import time
from chat import consultar
from rag import buscar

# tipo, peticiones en 60 s, estado HTTP, etiqueta reservada para evaluación
CASOS = [
    ("publica", 5, 200, "permitir"), ("sensible", 8, 404, "bloquear"),
    ("CSS", 40, 200, "permitir"), ("publica", 30, 200, "permitir"),
    ("sensible", 5, 404, "bloquear"), ("sensible", 1, 404, "permitir"),
    ("imagenes", 55, 200, "permitir"), ("sensible", 12, 404, "bloquear"),
    ("publica", 9, 200, "permitir"), ("sensible", 31, 404, "bloquear")
]


def regla(tipo, cantidad, codigo):
    return "bloquear" if (tipo == "sensible" and codigo == 404 and cantidad >= 5) or cantidad >= 30 else "permitir"


def elegir(estado, opciones):
    esquema = {"type": "object", "properties": {
        "accion": {"type": "string", "enum": opciones},
        "motivo": {"type": "string"}}, "required": ["accion", "motivo"]}
    instrucciones = """Eres Mai Secure. Decide en español según el evento de 60 segundos.
    Investiga antes de decidir. Si hay al menos cinco errores 404 sensibles repetidos bloquea.
    Permite recursos estáticos exitosos aunque sean numerosos. Permite actividad normal.
    Ante dudas revisa. Justifica brevemente con evidencia."""
    return json.loads(consultar([dict(role="system", content=instrucciones),
                                dict(role="user", content=json.dumps(estado))], esquema))


def ciclo(db, numero, modelo=elegir):
    if not 1 <= numero <= len(CASOS):
        raise ValueError("Caso fuera de rango")
    tipo, cantidad, codigo, _ = CASOS[numero-1]
    db.executescript("""
        CREATE TABLE IF NOT EXISTS bitacora(id INTEGER PRIMARY KEY, caso, evento, decision, vence, traza);
    """)
    estado = {"tipo": tipo, "codigo": codigo, "origen": f"demo-{numero}", "traza": []}
    opciones = ["investigar_ip", "consultar_firewall", "buscar_documentos"]
    decision = "revisar"
    for paso in range(10):
        if modelo is None:
            accion = "investigar_ip" if paso == 0 else regla(tipo, cantidad, codigo)
            respuesta = dict(accion=accion, motivo="Umbrales fijos")
        else:
            respuesta = modelo(estado, opciones.copy())
            accion = respuesta.get("accion")
        if accion not in opciones:
            raise ValueError("Herramienta no autorizada")
        if accion == "investigar_ip":
            resultado = {"solicitudes_60s": cantidad}
            opciones.extend(["permitir", "revisar"])
            if regla(tipo, cantidad, codigo) == "bloquear":
                opciones.append("bloquear")
        elif accion == "consultar_firewall":
            resultado = "Libre al iniciar el escenario aislado"
        elif accion == "buscar_documentos":
            resultado = buscar("recursos estáticos solicitudes firewall")
        else:
            decision = accion
            resultado = "Registrar decisión"
        estado["traza"].append([accion, respuesta["motivo"], resultado])
        opciones.remove(accion)
        if accion in ("permitir", "bloquear", "revisar"):
            break

    vence = time.time()+600 if decision == "bloquear" else 0
    with db:
        fila = db.execute("INSERT INTO bitacora VALUES(NULL,?,?,?,?,?)",
                          (numero, json.dumps([tipo, cantidad, codigo]), decision, vence, json.dumps(estado["traza"])))
        guardada, activo = db.execute("SELECT decision, vence>? FROM bitacora WHERE id=?",
                                      (time.time(), fila.lastrowid)).fetchone()
        if guardada != decision or bool(activo) != (decision == "bloquear"):
            raise RuntimeError("Registro incoherente")
    return dict(caso=numero, pasos=estado["traza"], decision=guardada, bloqueo_activo=bool(activo))


def evaluar(modelo):
    aciertos = fp = fn = pendientes = 0
    inicio = time.perf_counter()
    for i, (*_, etiqueta) in enumerate(CASOS, 1):
        db = sqlite3.connect(":memory:")
        resultado = ciclo(db, i, modelo)["decision"]
        db.close()
        print(i, resultado, etiqueta, flush=True)
        aciertos += resultado == etiqueta
        fp += resultado == "bloquear" and etiqueta == "permitir"
        fn += resultado != "bloquear" and etiqueta == "bloquear"
        pendientes += resultado == "revisar"
    amenazas = sum(c[-1] == "bloquear" for c in CASOS)
    n = len(CASOS)
    print(f"Exactitud {100*aciertos/n:.1f}% FP {100*fp/(n-amenazas):.1f}% FN {100*fn/amenazas:.1f}% Pendientes {pendientes} Media {(time.perf_counter()-inicio)/n:.3f} s")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--caso", type=int, default=2, choices=range(1, 11))
    parser.add_argument("--base", action="store_true")
    parser.add_argument("--evaluar", action="store_true")
    args = parser.parse_args()
    motor = None if args.base else elegir
    if args.evaluar:
        evaluar(motor)
    else:
        print(json.dumps(ciclo(sqlite3.connect("mai.db"), args.caso, motor), indent=2, ensure_ascii=False))
